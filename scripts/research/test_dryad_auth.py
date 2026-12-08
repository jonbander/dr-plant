import os
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from unittest.mock import patch
import dryad_auth


class _Response:
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self): return b'{"access_token":"test-token","token_type":"Bearer","expires_in":36000}'


class DryadAuthTests(unittest.TestCase):
    def setUp(self):
        for key in ("DRYAD_API_TOKEN", "DRYAD_CLIENT_ID", "DRYAD_CLIENT_SECRET"):
            os.environ.pop(key, None)

    def tearDown(self):
        for key in ("DRYAD_API_TOKEN", "DRYAD_CLIENT_ID", "DRYAD_CLIENT_SECRET"):
            os.environ.pop(key, None)

    def test_missing_credentials_fails_before_download(self):
        with self.assertRaisesRegex(RuntimeError, "requires an API bearer token"):
            dryad_auth.dryad_headers()

    def test_existing_bearer_token_is_used(self):
        os.environ["DRYAD_API_TOKEN"] = "secret-value"
        self.assertEqual(dryad_auth.dryad_headers()["Authorization"], "Bearer secret-value")

    @patch("dryad_auth.urlopen", return_value=_Response())
    def test_client_credentials_exchange(self, mocked):
        os.environ["DRYAD_CLIENT_ID"] = "client-id"
        os.environ["DRYAD_CLIENT_SECRET"] = "client-secret"
        self.assertEqual(dryad_auth.dryad_headers()["Authorization"], "Bearer test-token")
        request = mocked.call_args.args[0]
        self.assertEqual(request.full_url, dryad_auth.TOKEN_URL)
        self.assertIn(b"grant_type=client_credentials", request.data)
        self.assertNotIn("client-secret", str(dryad_auth.dryad_headers()))


if __name__ == "__main__":
    unittest.main()
