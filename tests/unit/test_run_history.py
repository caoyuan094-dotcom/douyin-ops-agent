import tempfile
import unittest
from pathlib import Path

from douyin_ops_agent.run_history import append_run, list_runs


class RunHistoryTest(unittest.TestCase):
    def test_append_and_list_runs_newest_first(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            history_path = Path(tmpdir) / "agent_runs.jsonl"

            first = append_run("日报", {"rows": []}, {"status": "ok", "agent": "data_insight"}, history_path)
            second = append_run("选品", {"candidates": []}, {"status": "ok", "agent": "product_selection"}, history_path)

            runs = list_runs(10, history_path)

        self.assertEqual([run["id"] for run in runs], [second["id"], first["id"]])
        self.assertEqual(runs[0]["text"], "选品")
        self.assertEqual(runs[0]["agent"], "product_selection")


if __name__ == "__main__":
    unittest.main()
