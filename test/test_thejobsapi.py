import os
import unittest
from unittest.mock import patch

from fetchers.thejobsapi import fetch


@patch.dict(os.environ, {"THEJOBSAPI_KEY": "test-only"})
@patch("fetchers.thejobsapi.requests.get")
class JobsApiTest(unittest.TestCase):
    def test_no_key_skips_daily_fetch(self, get):
        del os.environ["THEJOBSAPI_KEY"]
        self.assertEqual(fetch(), [])
        get.assert_not_called()

    def test_sample_never_uses_account(self, get):
        get.return_value.status_code = 200
        get.return_value.json.return_value = {"jobs": []}
        self.assertEqual(fetch(sample=True), [])
        self.assertEqual(
            get.call_args.args[0], "https://api.thejobsapi.com/v1/demo/jobs"
        )
        self.assertEqual(get.call_args.kwargs["headers"], {})

    def test_one_page_preserves_posting_and_remote_location(self, get):
        row = dict(
            title="Technical Writer",
            organization="Example",
            country="US",
            posted_at="2026-12-01T00:00:00Z",
            url="https://example.org/42",
            locations=[{"label": "Denver, CO"}],
            remote=True,
        )
        get.return_value.status_code = 200
        get.return_value.json.return_value = {
            "jobs": [
                row,
                dict(row, url=""),
                dict(row, posted_at=None),
                dict(row, country="CA"),
            ],
            "next_cursor": "another-page",
        }
        self.assertEqual(
            fetch(),
            [
                {
                    "title": row["title"],
                    "company": "Example",
                    "location": "Remote (Denver, CO)",
                    "posted": row["posted_at"],
                    "url": row["url"],
                    "source": "The Jobs API",
                    "tags": [],
                }
            ],
        )
        get.assert_called_once()
        self.assertEqual(get.call_args.kwargs["params"]["country"], "US")
        self.assertEqual(
            get.call_args.kwargs["headers"]["Authorization"], "Bearer test-only"
        )

    def test_account_failure_does_not_substitute_sample_jobs(self, get):
        get.return_value.status_code = 429
        with self.assertRaisesRegex(RuntimeError, "HTTP 429"):
            fetch()
        get.assert_called_once()
