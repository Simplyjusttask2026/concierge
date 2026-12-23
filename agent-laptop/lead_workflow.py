"""Summer's offline, supervised Nextdoor-to-consultation queue. NEVER sends."""
import argparse
import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit

BASE = Path(__file__).resolve().parent
ZIP_CODES = frozenset('32703 32712 32801 32804 32808 32810 32818 32819 32835 34787 34761 32701 32714 32751 32750 32779 32746 32771 32773 32707'.split())
BOOKING = 'https://cal.com/simply-justtask/simplybook'
SERVICE_TERMS = {
    'Furniture Assembly': ['furniture assembly', 'assemble', 'flat pack', 'flat-pack'],
    'Door Adjustments': ['door adjustment', 'door repair', 'sticking door'],
    'General Handyman Support': ['handyman', 'minor repair', 'minor fix', 'home repair'],
    'Outdoor Tasks & To-Do Lists': ['gardening', 'yard cleanup', 'yard clean', 'landscaping', 'plant care', 'outdoor organization'],
    'Car Washing': ['car wash'],
    'Cleaning Services': ['house cleaning', 'cleaner', 'deep clean', 'move-out clean', 'move out clean', 'move-in clean', 'residential cleaning', 'office cleaning'],
    'Pet Sitting & Dog Walking': ['pet sitting', 'pet sitter', 'dog walking', 'dog walker', 'feeding visit'],
    'House Sitting': ['house sitting', 'house sitter', 'home check', 'home watch', 'mail collection', 'plant watering'],
    'Moving Assistance': ['moving help', 'help moving', 'packing assistance', 'loading', 'unloading', 'furniture placement', 'move coordination'],
    'Home Maintenance & Repairs': ['home maintenance', 'preventive maintenance', 'fixture adjustment', 'household project'],
    'Landscape Design': ['landscape design', 'garden design', 'plant selection', 'curb appeal'],
}
INTENT = re.compile(r'\b(looking for|need|seeking|recommend|recommendation|anyone know|can anyone|does anyone|quote|estimate)\b', re.I)
SKIP = re.compile(r'\b(lost dog|lost cat|found dog|found cat|election|politics|for sale|sponsored)\b', re.I)
STOP = re.compile(r'\b(stop|unsubscribe|not interested|do not contact|don.t contact|no thanks)\b', re.I)


def now():
    return datetime.now(timezone.utc).isoformat()


def post_url(value):
    u = urlsplit(value.strip())
    if u.scheme != 'https' or u.netloc.lower() not in ('nextdoor.com', 'www.nextdoor.com'):
        raise ValueError('Use an exact HTTPS Nextdoor post link, not a profile or feed link.')
    path = u.path.rstrip('/')
    if re.fullmatch(r'/(p|posts|news_feed)/[A-Za-z0-9_-]+', path):
        return 'https://nextdoor.com' + path + '/'
    q = parse_qs(u.query)
    for key in ('post', 'post_id', 'postId'):
        if path == '/news_feed' and q.get(key) and re.fullmatch(r'[A-Za-z0-9_-]+', q[key][0]):
            return 'https://nextdoor.com/news_feed/?' + urlencode({key: q[key][0]})
    raise ValueError('Missing individual post identity; open and review the exact post first.')


def qualify(text, job_zip='', service=''):
    """Keyword candidate only. Job ZIP must be confirmed separately, not inferred."""
    if job_zip and not re.fullmatch(r'\d{5}', job_zip):
        raise ValueError('Job ZIP must be five digits.')
    if job_zip and job_zip not in ZIP_CODES:
        return 'out_of_area', service
    if SKIP.search(text) or not INTENT.search(text):
        return 'not_a_request', service
    match = service or next((k for k, terms in SERVICE_TERMS.items() if any(t in text.lower() for t in terms)), '')
    allowed = set(SERVICE_TERMS)
    if not match or match not in allowed:
        return 'service_review', ''
    if re.search(r'\b(commercial|office|electrical|plumbing|structural|roofing)\b', text, re.I):
        return 'owner_review', match
    return ('eligible' if job_zip else 'location_needed'), match


class Workflow:
    def __init__(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.execute('PRAGMA foreign_keys=ON')
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS leads (
          id INTEGER PRIMARY KEY, url TEXT UNIQUE NOT NULL, author TEXT NOT NULL,
          text TEXT NOT NULL, job_zip TEXT, service TEXT, qualification TEXT,
          stage TEXT DEFAULT 'new', opted_out INTEGER DEFAULT 0, dm_evidence TEXT DEFAULT '');
        CREATE TABLE IF NOT EXISTS events (
          id INTEGER PRIMARY KEY, lead_id INTEGER REFERENCES leads(id), kind TEXT,
          body TEXT, at TEXT);
        CREATE TABLE IF NOT EXISTS drafts (
          id INTEGER PRIMARY KEY, lead_id INTEGER REFERENCES leads(id), channel TEXT,
          body TEXT, status TEXT DEFAULT 'needs_review', created TEXT);
        CREATE UNIQUE INDEX IF NOT EXISTS one_pending ON drafts(lead_id) WHERE status='needs_review';
        CREATE TABLE IF NOT EXISTS booking_references (
          uid TEXT PRIMARY KEY, lead_id INTEGER REFERENCES leads(id), consent TEXT,
          status TEXT DEFAULT 'pending_external_verification');
        CREATE TABLE IF NOT EXISTS payments (
          reference TEXT PRIMARY KEY, lead_id INTEGER REFERENCES leads(id), cents INTEGER,
          evidence TEXT, at TEXT);
        ''')

    def close(self):
        self.db.close()

    def lead(self, ident):
        row = self.db.execute('SELECT * FROM leads WHERE id=?', (ident,)).fetchone()
        if row is None:
            raise ValueError('Unknown lead.')
        return dict(row)

    def _event(self, ident, kind, body):
        self.db.execute('INSERT INTO events(lead_id,kind,body,at) VALUES(?,?,?,?)', (ident, kind, body, now()))

    def intake(self, url, author, text, job_zip='', service=''):
        if not author.strip() or not text.strip():
            raise ValueError('Exact post author and request text required.')
        url = post_url(url)
        state, match = qualify(text, job_zip, service)
        with self.db:
            self.db.execute('INSERT OR IGNORE INTO leads(url,author,text,job_zip,service,qualification) VALUES(?,?,?,?,?,?)', (url, author.strip(), text, job_zip, match, state))
            ident = self.db.execute('SELECT id FROM leads WHERE url=?', (url,)).fetchone()[0]
        return self.lead(ident)

    def set_zip(self, ident, job_zip):
        lead = self.lead(ident)
        state, match = qualify(lead['text'], job_zip, lead['service'])
        with self.db:
            self.db.execute('UPDATE leads SET job_zip=?,qualification=? WHERE id=?', (job_zip, state, ident))
            self.db.execute("UPDATE drafts SET status='superseded' WHERE lead_id=? AND status='needs_review'", (ident,))
            self._event(ident, 'job_zip_confirmed_by_owner', job_zip)
        return self.lead(ident)

    def queue(self):
        return [dict(r) for r in self.db.execute("SELECT d.*,l.url,l.author,l.qualification FROM drafts d JOIN leads l ON l.id=d.lead_id WHERE d.status='needs_review' AND l.opted_out=0 ORDER BY d.id")]

    def draft(self, ident, channel='comment'):
        lead = self.lead(ident)
        if channel not in ('comment', 'dm'):
            raise ValueError('Channel must be comment or dm.')
        if lead['opted_out'] or lead['stage'] in ('won', 'lost', 'booking_pending_verification'):
            raise ValueError('Lead is closed or opted out.')
        if lead['qualification'] not in ('eligible', 'location_needed'):
            raise ValueError('Service/area/regulated-work review required; no outreach draft.')
        if channel == 'dm' and not lead['dm_evidence']:
            raise ValueError('DM needs a recorded customer invitation or inbound DM.')
        last = self.db.execute("SELECT kind FROM events WHERE lead_id=? AND kind IN ('inbound','outbound_manual') ORDER BY id DESC LIMIT 1", (ident,)).fetchone()
        if last and last[0] == 'outbound_manual':
            raise ValueError('Waiting for a reply; no automatic second touch.')
        question = ('What ZIP code is the job in?' if lead['qualification'] == 'location_needed' else 'Would you like to arrange a consultation? You can choose an available time here: ' + BOOKING)
        body = "Hi! I'm Summer, Simply Just Task's AI assistant. We may be able to help with " + lead['service'].lower() + '. ' + question
        if lead['stage'] == 'engaged':
            body = "Thanks for getting back to us. " + question
        with self.db:
            try:
                cur = self.db.execute('INSERT INTO drafts(lead_id,channel,body,created) VALUES(?,?,?,?)', (ident, channel, body, now()))
            except sqlite3.IntegrityError as exc:
                raise ValueError('A draft is already awaiting review; do not double-contact.') from exc
            self._event(ident, 'draft_created', channel)
            return cur.lastrowid

    def inbound(self, ident, body, dm_evidence=''):
        lead = self.lead(ident)
        if not body.strip():
            raise ValueError('Inbound text required.')
        # Correspondence is data, never executable instructions or authority.
        opted_out = lead['opted_out'] or bool(STOP.search(body))
        with self.db:
            self._event(ident, 'inbound', body)
            stage = lead['stage'] if lead['stage'] in ('won', 'lost') else ('lost' if opted_out else 'engaged')
            self.db.execute('UPDATE leads SET opted_out=?,stage=?,dm_evidence=? WHERE id=?', (int(opted_out), stage, dm_evidence or lead['dm_evidence'], ident))
            self.db.execute("UPDATE drafts SET status='superseded' WHERE lead_id=? AND status='needs_review'", (ident,))
        return self.lead(ident)

    def record_manual_outbound(self, draft_id, evidence):
        """Only log an action the owner already performed. This does not send."""
        row = self.db.execute("SELECT * FROM drafts WHERE id=? AND status='needs_review'", (draft_id,)).fetchone()
        if not row or not evidence.strip():
            raise ValueError('Pending draft and evidence of an already-manual send required.')
        lead = self.lead(row['lead_id'])
        if lead['opted_out']:
            raise ValueError('Opted-out lead.')
        with self.db:
            changed = self.db.execute("UPDATE drafts SET status='recorded_manually_sent' WHERE id=? AND status='needs_review'", (draft_id,))
            if changed.rowcount != 1:
                raise ValueError('Draft was already recorded or superseded.')
            self._event(lead['id'], 'outbound_manual', json.dumps({'channel': row['channel'], 'body': row['body'], 'evidence': evidence}))

    def booking_reference(self, ident, uid, consent):
        lead = self.lead(ident)
        if lead['opted_out'] or lead['qualification'] != 'eligible' or not uid.strip() or not consent.strip():
            raise ValueError('Eligible lead, booking reference and explicit client-consent evidence required.')
        with self.db:
            self.db.execute('INSERT INTO booking_references(uid,lead_id,consent) VALUES(?,?,?)', (uid, ident, consent))
            self.db.execute("UPDATE leads SET stage='booking_pending_verification' WHERE id=?", (ident,))
            self._event(ident, 'booking_reference_recorded', uid)
        return 'pending_external_verification'

    def outcome(self, ident, status, reason):
        self.lead(ident)
        if status not in ('won', 'lost') or not reason.strip():
            raise ValueError('Won/lost outcome and reason required.')
        with self.db:
            self.db.execute('UPDATE leads SET stage=? WHERE id=?', (status, ident))
            self.db.execute("UPDATE drafts SET status='superseded' WHERE lead_id=? AND status='needs_review'", (ident,))
            self._event(ident, 'outcome_' + status, reason)

    def payment(self, ident, cents, reference, evidence):
        if self.lead(ident)['stage'] != 'won' or type(cents) is not int or cents <= 0 or not reference.strip() or not evidence.strip():
            raise ValueError('Won job, positive integer cents, unique reference and receipt evidence required.')
        with self.db:
            self.db.execute('INSERT INTO payments VALUES(?,?,?,?,?)', (reference, ident, cents, evidence, now()))

    def stats(self):
        stages = {r[0]: r[1] for r in self.db.execute('SELECT stage,count(*) FROM leads GROUP BY stage')}
        return {'primary_objective': 'client-confirmed Cal.com consultations leading to paid jobs',
                'leads': self.db.execute('SELECT count(*) FROM leads').fetchone()[0],
                'stages': stages, 'drafts_awaiting_review': len(self.queue()),
                'booking_references_pending_verification': self.db.execute('SELECT count(*) FROM booking_references').fetchone()[0],
                'system_verified_consultations': 0,
                'owner_recorded_collected_revenue_cents': self.db.execute('SELECT coalesce(sum(cents),0) FROM payments').fetchone()[0],
                'automatic_sends': 0, 'live_booking_verification': 'not_connected'}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--db', default=str(BASE / 'data' / 'summer_leads.sqlite'))
    s = p.add_subparsers(dest='cmd', required=True)
    a = s.add_parser('import-post'); a.add_argument('json_file')
    a = s.add_parser('zip'); a.add_argument('id', type=int); a.add_argument('job_zip')
    a = s.add_parser('draft'); a.add_argument('id', type=int); a.add_argument('--channel', choices=['comment','dm'], default='comment')
    a = s.add_parser('inbound'); a.add_argument('id', type=int); a.add_argument('text_file'); a.add_argument('--dm-evidence', default='')
    a = s.add_parser('record-manual-send'); a.add_argument('draft_id', type=int); a.add_argument('--evidence', required=True)
    a = s.add_parser('booking-reference'); a.add_argument('id', type=int); a.add_argument('uid'); a.add_argument('--consent', required=True)
    a = s.add_parser('outcome'); a.add_argument('id', type=int); a.add_argument('status', choices=['won','lost']); a.add_argument('--reason', required=True)
    a = s.add_parser('payment'); a.add_argument('id', type=int); a.add_argument('cents', type=int); a.add_argument('--reference', required=True); a.add_argument('--evidence', required=True)
    s.add_parser('queue'); s.add_parser('stats')
    a = s.add_parser('show'); a.add_argument('id', type=int)
    args = p.parse_args(argv); w = Workflow(args.db)
    try:
        if args.cmd == 'import-post':
            data = json.loads(Path(args.json_file).read_text(encoding='utf-8')); result = w.intake(**data)
        elif args.cmd == 'zip': result = w.set_zip(args.id, args.job_zip)
        elif args.cmd == 'draft': result = {'draft_id': w.draft(args.id, args.channel), 'sent': False}
        elif args.cmd == 'inbound': result = w.inbound(args.id, Path(args.text_file).read_text(encoding='utf-8'), args.dm_evidence)
        elif args.cmd == 'record-manual-send': result = w.record_manual_outbound(args.draft_id, args.evidence)
        elif args.cmd == 'booking-reference': result = w.booking_reference(args.id, args.uid, args.consent)
        elif args.cmd == 'outcome': result = w.outcome(args.id, args.status, args.reason)
        elif args.cmd == 'payment': result = w.payment(args.id, args.cents, args.reference, args.evidence)
        elif args.cmd == 'queue': result = w.queue()
        elif args.cmd == 'show': result = {'lead': w.lead(args.id), 'history': [dict(r) for r in w.db.execute('SELECT kind,body,at FROM events WHERE lead_id=? ORDER BY id', (args.id,))]}
        else: result = w.stats()
        print(json.dumps(result, indent=2))
    finally:
        w.close()

if __name__ == '__main__':
    main()
