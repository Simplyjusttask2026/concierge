import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from lead_workflow import Workflow, post_url, qualify, ZIP_CODES

class SummerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.w = Workflow(Path(self.temp.name) / 'test.sqlite')
        self.lead = self.w.intake('https://nextdoor.com/p/test-job/', 'Test Customer', 'Need furniture assembly', '32703')
        self.ident = self.lead['id']

    def tearDown(self):
        self.w.close(); self.temp.cleanup()

    def test_all_20_zip_codes(self):
        self.assertEqual(len(ZIP_CODES), 20)
        for z in ZIP_CODES:
            self.assertEqual(qualify('Need a handyman', z)[0], 'eligible')

    def test_unknown_location_is_not_assumed(self):
        self.assertEqual(qualify('Need a handyman in Orlando')[0], 'location_needed')

    def test_outside_area(self):
        self.assertEqual(qualify('Need a handyman', '33101')[0], 'out_of_area')

    def test_invalid_zip(self):
        with self.assertRaises(ValueError): qualify('Need a handyman', '3270')

    def test_commercial_needs_review(self):
        self.assertEqual(qualify('Need office cleaning', '32703')[0], 'owner_review')

    def test_regulated_work_needs_review(self):
        self.assertEqual(qualify('Need handyman for electrical work', '32703')[0], 'owner_review')

    def test_not_a_request(self):
        self.assertEqual(qualify('Furniture assembly available', '32703')[0], 'not_a_request')

    def test_skip_lost_pets(self):
        self.assertEqual(qualify('Need help lost dog near dog walker', '32703')[0], 'not_a_request')

    def test_feed_profile_and_lookalike_rejected(self):
        for url in ('https://nextdoor.com/news_feed/', 'https://nextdoor.com/profile/abc/', 'https://nextdoor.com.evil/p/abc/', 'http://nextdoor.com/p/abc/', 'https://user@nextdoor.com/p/abc/'):
            with self.assertRaises(ValueError): post_url(url)

    def test_post_query_preserved(self):
        self.assertEqual(post_url('https://www.nextdoor.com/news_feed/?post=123&utm_campaign=x'), 'https://nextdoor.com/news_feed/?post=123')

    def test_duplicate_post_not_reinserted(self):
        again = self.w.intake('https://www.nextdoor.com/p/test-job/?utm=x', 'Test Customer', 'Need assembly', '32703')
        self.assertEqual(again['id'], self.ident)
        self.assertEqual(self.w.stats()['leads'], 1)

    def test_identity_and_calendar_first_draft(self):
        self.w.draft(self.ident)
        body = self.w.queue()[0]['body']
        self.assertIn('Summer', body); self.assertIn('AI assistant', body)
        self.assertIn('cal.com/simply-justtask/simplybook', body)
        self.assertNotIn('Anthony', body); self.assertNotIn('$', body)

    def test_location_question_before_booking(self):
        lead = self.w.intake('https://nextdoor.com/p/other/', 'Other', 'Need a handyman')
        self.w.draft(lead['id'])
        body = self.w.queue()[0]['body']
        self.assertIn('ZIP code', body); self.assertNotIn('cal.com', body)

    def test_no_duplicate_pending_draft(self):
        self.w.draft(self.ident)
        with self.assertRaises(ValueError): self.w.draft(self.ident)

    def test_dm_requires_customer_invitation(self):
        with self.assertRaises(ValueError): self.w.draft(self.ident, 'dm')
        self.w.inbound(self.ident, 'Please message me', 'Customer requested a DM in their comment')
        self.w.draft(self.ident, 'dm')
        self.assertEqual(self.w.queue()[0]['channel'], 'dm')

    def test_wait_for_reply_after_manual_send(self):
        draft = self.w.draft(self.ident)
        self.w.record_manual_outbound(draft, 'Owner manually posted the reviewed draft')
        with self.assertRaises(ValueError): self.w.draft(self.ident)
        self.w.inbound(self.ident, 'Yes, I am interested')
        self.w.draft(self.ident)

    def test_opt_out_removes_queue_and_blocks_drafts(self):
        self.w.draft(self.ident)
        self.w.inbound(self.ident, 'Not interested, stop contacting me')
        self.assertEqual(self.w.queue(), [])
        with self.assertRaises(ValueError): self.w.draft(self.ident)

    def test_new_reply_supersedes_stale_draft(self):
        self.w.draft(self.ident)
        self.w.inbound(self.ident, 'Actually I need a different day')
        self.assertEqual(self.w.queue(), [])

    def test_booking_needs_consent_and_is_not_verified(self):
        with self.assertRaises(ValueError): self.w.booking_reference(self.ident, 'test-uid', '')
        self.w.booking_reference(self.ident, 'test-uid', 'Customer explicitly agreed to the appointment')
        stats = self.w.stats()
        self.assertEqual(stats['system_verified_consultations'], 0)
        self.assertEqual(stats['booking_references_pending_verification'], 1)
        with self.assertRaises(sqlite3.IntegrityError): self.w.booking_reference(self.ident, 'test-uid', 'Agreed')

    def test_revenue_requires_won_job_and_receipt(self):
        with self.assertRaises(ValueError): self.w.payment(self.ident, 10000, 'receipt-1', 'Receipt')
        self.w.outcome(self.ident, 'won', 'Customer accepted the job')
        self.w.payment(self.ident, 10000, 'receipt-1', 'Owner entered receipt evidence')
        self.assertEqual(self.w.stats()['owner_recorded_collected_revenue_cents'], 10000)
        with self.assertRaises(sqlite3.IntegrityError): self.w.payment(self.ident, 10000, 'receipt-1', 'Duplicate')

    def test_outcomes_close_queue(self):
        self.w.draft(self.ident); self.w.outcome(self.ident, 'lost', 'Customer chose another provider')
        self.assertEqual(self.w.queue(), [])
        with self.assertRaises(ValueError): self.w.draft(self.ident)

    def test_cli_stats(self):
        out = subprocess.check_output([sys.executable, str(Path(__file__).with_name('lead_workflow.py')), '--db', str(Path(self.temp.name)/'cli.sqlite'), 'stats'], text=True)
        self.assertEqual(json.loads(out)['automatic_sends'], 0)

if __name__ == '__main__': unittest.main()
