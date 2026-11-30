"""临时 API 故障应重试，且不能损坏已收录项目或中断其他仓库。"""

import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

import requests

from scripts import collect


def response(status, data="[]"):
    result = requests.Response()
    result.status_code = status
    result._content = data.encode()
    result.url = "https://api.github.com/test"
    return result


class ApiResilienceTests(unittest.TestCase):
    def test_transient_errors_retry_then_succeed(self):
        for failure in (response(502), response(503), response(504),
                        requests.Timeout("timeout"), requests.ConnectionError("offline")):
            with self.subTest(failure=failure), patch.object(
                collect.requests, "get", side_effect=[failure, response(200)]
            ) as get, patch.object(collect.time, "sleep") as sleep:
                self.assertEqual(collect.api_get("https://api.github.com/test"), ([], None, True))
                self.assertEqual(get.call_count, 2)
                sleep.assert_called_once_with(1)

    def test_retry_budget_is_bounded(self):
        with patch.object(collect.requests, "get", return_value=response(502)) as get, \
                patch.object(collect.time, "sleep") as sleep:
            with self.assertRaises(requests.HTTPError):
                collect.api_get("https://api.github.com/test")
            self.assertEqual(get.call_count, 4)
            self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2, 4])

    def test_permanent_errors_are_not_retried(self):
        with patch.object(collect.requests, "get", return_value=response(401)) as get:
            with self.assertRaises(requests.HTTPError):
                collect.api_get("https://api.github.com/test")
            get.assert_called_once()

    def test_failed_metadata_fetch_preserves_cache_and_continues(self):
        old_project = {"full_name": "a/app", "latest_release": {"tag_name": "old"}}
        old_state = {"has_hap": True, "etag": "old-etag"}
        release = {"assets": [{"name": "app.hap"}]}
        for failure in (requests.HTTPError(response=response(502)),
                        requests.Timeout("timeout"), requests.ConnectionError("offline")):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory(dir=collect.ROOT) as directory, ExitStack() as stack:
                root = Path(directory)
                for name, value in {
                    "DATA_DIR": root, "PROJECTS_FILE": root / "projects.json",
                    "STATE_FILE": root / "state.json",
                }.items():
                    stack.enter_context(patch.object(collect, name, value))
                for name, value in {
                    "load_blocklist": set(), "load_category_overrides": {},
                    "load_seeds": set(), "discover_candidates": {"b/app"},
                    "update_readme": False,
                }.items():
                    stack.enter_context(patch.object(collect, name, return_value=value))
                api = stack.enter_context(patch.object(collect, "api_get", side_effect=[
                    ([release], "new-etag", True), failure, ([], None, True),
                ]))
                stack.enter_context(patch("sys.argv", ["collect.py"]))
                collect.save_json(collect.PROJECTS_FILE, [old_project])
                collect.save_json(collect.STATE_FILE, {
                    "candidates": {"a/app": old_state}, "processed_event_ids": [],
                })
                collect.main()
                self.assertEqual(collect.load_json(collect.PROJECTS_FILE, []), [old_project])
                states = collect.load_json(collect.STATE_FILE, {})["candidates"]
                self.assertEqual(states["a/app"], old_state)
                self.assertFalse(states["b/app"]["has_hap"])
                self.assertEqual(api.call_count, 3)
