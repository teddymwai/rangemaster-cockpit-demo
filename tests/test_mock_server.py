import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

from mock_server import MAX_BODY_BYTES, RangeMasterHandler


class TestRangeMasterMockServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), RangeMasterHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def _request(self, method: str, path: str, body: bytes | None = None, headers: dict | None = None):
        url = f"http://127.0.0.1:{self.port}{path}"
        req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            return err.code, json.loads(err.read().decode("utf-8"))

    def test_get_deployments_catalog_and_plan(self):
        status, deps = self._request("GET", "/api/deployments")
        self.assertEqual(status, 200)
        self.assertEqual(deps["default"], "mock-staging-alpha")

        status, cat = self._request("GET", "/api/catalog?dep=demo-range-eu")
        self.assertEqual(status, 200)
        self.assertTrue(cat["suites"]["EV-01"]["locked_out"])

        status, plan = self._request("GET", "/api/plan?suites=CAT-01")
        self.assertEqual(status, 200)
        self.assertIn("AUTH-01", plan["dag_plan"])

    def test_post_runs_normal_and_oversized_body_413(self):
        payload = json.dumps({"suites": ["AUTH-01"]}).encode("utf-8")
        status, res = self._request(
            "POST",
            "/api/runs",
            body=payload,
            headers={"Content-Type": "application/json"},
        )
        self.assertEqual(status, 201)
        self.assertEqual(res["status"], "started")

        # Verify MAX_BODY_BYTES cap returns HTTP 413 without reading oversized payloads
        oversized_len = str(MAX_BODY_BYTES + 1)
        status, err_res = self._request(
            "POST",
            "/api/runs",
            body=b"{}",
            headers={"Content-Type": "application/json", "Content-Length": oversized_len},
        )
        self.assertEqual(status, 413)
        self.assertIn("exceeds", err_res["error"])


if __name__ == "__main__":
    unittest.main()
