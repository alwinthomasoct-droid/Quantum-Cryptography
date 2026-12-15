"""Django integration tests covering routes, APIs, quizzes, crypto flow, and CSV/PDF reports."""
import json
from django.test import Client, TestCase
from digital_twins.twins_catalog import DIGITAL_TWINS
from reports.models import ExperimentRecord


class DjangoEndToEndTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_cover_and_all_main_pages_return_200(self):
        routes = [
            '/',
            '/lab/',
            '/architecture/',
            '/learn/',
            '/learn/module/why-secure-comm/',
            '/learn/module/superposition/',
            '/digital-twins/',
            '/digital-twins/01-complete-qkd/',
            '/digital-twins/12-trusted-network/',
            '/protocols/',
            '/protocols/bb84/',
            '/protocols/b92/',
            '/protocols/e91/',
            '/security/',
            '/qrng/',
            '/qber-analytics/',
            '/secure-comm/',
            '/network/',
            '/assistant/',
            '/reports/',
            '/reports/compare/',
        ]
        for url in routes:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed route: {url}")

        cover = self.client.get('/')
        self.assertContains(cover, 'ENTER THE LAB')
        # Ensure main lab dashboard is NOT placed underneath the cover page
        self.assertNotContains(cover, '7-Level Progressive Learning Journey')

    def test_bb84_api_and_report_csv_pdf_export(self):
        resp = self.client.post(
            '/protocols/api/run-bb84/',
            data=json.dumps({
                'num_qubits': 64,
                'eve_intercept_prob': 0.0,
                'channel_noise_prob': 0.0,
                'seed': 42,
                'save_record': True,
            }),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        payload = resp.json()
        self.assertEqual(payload['metrics']['qber_full_sifted_pct'], 0.0)
        rec_id = payload['saved_record_id']
        self.assertTrue(ExperimentRecord.objects.filter(id=rec_id).exists())

        csv_resp = self.client.get('/reports/export/csv/')
        self.assertEqual(csv_resp.status_code, 200)
        self.assertIn('BB84', csv_resp.content.decode('utf-8'))

        pdf_resp = self.client.get(f'/reports/export/pdf/{rec_id}/')
        self.assertEqual(pdf_resp.status_code, 200)
        self.assertTrue(pdf_resp.content.startswith(b'%PDF'))

    def test_quiz_submission_tracks_session_progress(self):
        resp = self.client.post(
            '/learn/api/quiz-submit/',
            data=json.dumps({
                'slug': 'why-secure-comm',
                'answers': {'q1': 0, 'q2': 0},
            }),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.json()['passed'])
        self.assertEqual(resp.json()['completed_count'], 1)

    def test_secure_comm_encrypt_and_decrypt_workflow(self):
        enc_resp = self.client.post(
            '/secure-comm/api/establish-and-encrypt/',
            data=json.dumps({
                'num_qubits': 256,
                'eve_intercept_prob': 0.0,
                'channel_noise_prob': 0.0,
                'message': 'Hello Quantum World!',
                'aad': 'TEST-AAD',
                'seed': 42,
            }),
            content_type='application/json',
        )
        self.assertEqual(enc_resp.status_code, 200)
        enc_data = enc_resp.json()
        self.assertTrue(enc_data['established'])

        dec_resp = self.client.post(
            '/secure-comm/api/decrypt/',
            data=json.dumps(enc_data['transmission']),
            content_type='application/json',
        )
        self.assertEqual(dec_resp.status_code, 200)
        self.assertEqual(dec_resp.json()['plaintext'], 'Hello Quantum World!')

    def test_ai_assistant_safe_fallback(self):
        resp = self.client.post(
            '/assistant/api/chat/',
            data=json.dumps({
                'message': 'Explain BB84 and QBER',
                'page_context': 'BB84 Protocol Lab',
            }),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertIn('BB84', resp.json()['reply'])

    def test_all_13_digital_twins_and_simulation_modes(self):
        self.assertEqual(len(DIGITAL_TWINS), 13)
        for twin in DIGITAL_TWINS:
            page = self.client.get(f"/digital-twins/{twin['slug']}/")
            self.assertEqual(page.status_code, 200, f"Twin page failed: {twin['slug']}")
            sim = self.client.post(
                '/digital-twins/api/simulate/',
                data=json.dumps({'mode': twin['mode'], 'num_qubits': 32}),
                content_type='application/json',
            )
            self.assertEqual(sim.status_code, 200, f"Twin sim failed: {twin['mode']}")
