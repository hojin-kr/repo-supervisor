import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/repo-supervisor/scripts/check_dispatch.py"


def row(task, state="pending", deps=(), files=()):
    return {"id": task, "state": state, "depends_on": list(deps), "write_scope": list(files)}


class DispatchCLI(unittest.TestCase):
    def run_table(self, table):
        return self.run_json(json.dumps(table))

    def run_json(self, contents):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tasks.json"
            path.write_text(contents, encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)

    def test_missing_and_cyclic_dependencies_leave_independent_work_ready(self):
        result = self.run_table([row("a", deps=["missing"]), row("b", deps=["c"]),
                                 row("c", deps=["b"]), row("d", deps=["b"]), row("go"),
                                 row("old", "verified", deps=["a"]), row("consumer", deps=["old"])])
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report["ready"], ["go"])
        self.assertEqual(set(report["issues"]), {"a", "b", "c", "d", "old"})
        self.assertEqual(report["waiting"], {"consumer": ["old"]})

    def test_active_and_proposed_writers_reserve_files_but_waiting_units_do_not(self):
        result = self.run_table([row("active", "active", files=["a"]), row("clash", files=["a"]),
                                 row("one", files=["b"]), row("two", files=["b"]),
                                 row("later", deps=["go"], files=["c"]), row("go", files=["c"])])
        report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(report["ready"], ["go"])
        self.assertEqual(report["active"], ["active"])
        self.assertEqual(set(report["issues"]), {"active", "clash", "one", "two"})
        self.assertEqual(report["waiting"], {"later": ["go"]})

    def test_verified_dependency_releases_file_for_next_writer(self):
        result = self.run_table([row("second", deps=["first"], files=["shared"]),
                                 row("first", "verified", files=["shared"]),
                                 row("third", deps=["second"], files=["shared"])])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {
            "ready": ["second"], "waiting": {"third": ["second"]}, "issues": {},
            "active": []})

    def test_no_ready_rows_can_mean_work_is_active_or_verified(self):
        for table, active in [
            ([row("b", "active"), row("a", "active")], ["a", "b"]),
            ([row("b", "verified", deps=["a"]), row("a", "verified")], []),
        ]:
            with self.subTest(table=table):
                result = self.run_table(table)
                self.assertEqual(result.returncode, 0)
                report = json.loads(result.stdout)
                self.assertEqual(report["ready"], [])
                self.assertEqual(report["active"], active)

    def test_duplicate_field_cannot_erase_a_file_claim(self):
        result = self.run_json('[{"id":"unit","state":"pending","depends_on":[],'
                               '"write_scope":["held.py"],"write_scope":[]}]')
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)
        self.assertIn("duplicate JSON field: write_scope", result.stderr)

    def test_malformed_rows_never_produce_dispatch_decisions(self):
        for table in ([row("x"), row("x")], [row("x", files=["./file"])],
                      [row("x", files=["../escape"])], [row("x", files=["src/*.py"])],
                      [{"id": "x"}], [row("x", "done")]):
            with self.subTest(table=table):
                result = self.run_table(table)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
