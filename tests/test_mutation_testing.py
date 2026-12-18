"""Behavioral checks for the examples and the installed skill's portable probe."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROBE = ROOT / "skills/mutation-testing/scripts/probe.py"
LAB = ROOT / "docs/mutation-testing/mutation_lab.py"
SOURCE = """\
def fee(cents):
    return 0 if cents >= 5000 else 499
"""
WEAK = """\
import unittest
from fees import fee

class Fees(unittest.TestCase):
    def test_large(self):
        self.assertEqual(fee(6000), 0)

    def test_small(self):
        self.assertGreater(fee(3000), 0)
"""
STRONG = WEAK + """
    def test_boundary(self):
        self.assertEqual(fee(5000), 0)
"""


class ProbeTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.source = self.root / "fees.py"
        self.tests = self.root / "test_fees.py"
        self.source.write_text(SOURCE)
        self.tests.write_text(WEAK)

    def run_probe(self, old="cents >= 5000", new="cents > 5000",
                  source="fees.py", command=None, timeout="5"):
        command = command or [sys.executable, "-B", "-m", "unittest", "-v", "test_fees"]
        return subprocess.run(
            [sys.executable, "-B", str(PROBE), "--source", source, "--include",
             "test_fees.py", "--old", old, "--new", new, "--timeout", timeout,
             "--", *command],
            cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, timeout=20, check=False,
        )

    def test_survivor_then_verified_boundary_failure(self):
        before = self.run_probe()
        self.assertEqual(before.returncode, 0, before.stdout)
        self.assertEqual(before.stdout.count("Ran 2 tests"), 3)
        self.tests.write_text(STRONG)
        after = self.run_probe()
        self.assertEqual(after.returncode, 1, after.stdout)
        self.assertEqual(after.stdout.count("Ran 3 tests"), 3)
        self.assertIn("FAIL: test_boundary", after.stdout)
        self.assertIn("499 != 0", after.stdout)
        self.assertEqual(self.tests.read_text(), STRONG)
        self.assertEqual(self.source.read_text(), SOURCE)

    def test_current_changes_and_selected_files_only(self):
        self.source.write_text(SOURCE.replace("499", "600"))
        (self.root / "unrelated.txt").write_text("local only")
        inspect = """from pathlib import Path
import fees
assert Path(fees.__file__).resolve().parent == Path.cwd()
assert fees.fee(1) == 600
assert not Path("unrelated.txt").exists()
with open("exclusively_created", "x") as f:
    f.write("temporary build product")
"""
        result = self.run_probe(command=[sys.executable, "-B", "-c", inspect])
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertFalse((self.root / "exclusively_created").exists())
        self.assertEqual(self.source.read_text(), SOURCE.replace("499", "600"))

    def test_failing_baseline_aborts(self):
        self.tests.write_text(STRONG.replace("fee(5000), 0", "fee(5000), 499"))
        result = self.run_probe()
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertEqual(result.stdout.count("Ran 3 tests"), 1)

    def test_ambiguous_or_invalid_edit_aborts_before_any_run(self):
        for old, new in [("missing", "x"), ("cents", "x"), ("", "x"), ("fee", "fee")]:
            with self.subTest(old=old):
                result = self.run_probe(old, new)
                self.assertEqual(result.returncode, 2)
                self.assertNotIn("test_large", result.stdout)

    def test_refuse_unsafe_paths(self):
        for source in ("../fees.py", str(self.source), "."):
            with self.subTest(source=source):
                self.assertEqual(self.run_probe(source=source).returncode, 2)

    def test_refuse_symlink(self):
        try:
            (self.root / "linked.py").symlink_to(self.source)
        except OSError as exc:
            self.skipTest(str(exc))
        self.assertEqual(self.run_probe(source="linked.py").returncode, 2)

    def test_timeout_does_not_count_as_a_difference(self):
        result = self.run_probe(timeout="0.5", command=[
            sys.executable, "-B", "-c",
            "from fees import fee; import time; time.sleep(5 if fee(5000) else 0)"
        ])
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("mutant: timeout", result.stdout)
        self.assertIn("replay: exit 0", result.stdout)

    def test_missing_runner(self):
        self.assertEqual(self.run_probe(command=["no-such-testbench-bin"]).returncode, 2)

    def test_replay_failure_invalidates_result(self):
        # A local fixture deliberately simulates state leaking between processes.
        sentinel = self.root / "marker"
        command = [sys.executable, "-B", "-c", """
import sys
from pathlib import Path
from fees import fee
marker = Path(sys.argv[1])
if fee(5000):
    marker.touch()
    sys.exit(1)
sys.exit(2 if marker.exists() else 0)
""", str(sentinel)]
        result = self.run_probe(command=command)
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("replay: exit 2", result.stdout)


class LabTests(unittest.TestCase):
    def test_one_stronger_assertion_detects_only_the_price_increase(self):
        data = json.loads(subprocess.check_output([sys.executable, "-B", str(LAB), "--json"]))
        before, after = data["initial"], data["assertion_only"]
        self.assertEqual(before["baseline"], after["baseline"])
        self.assertEqual(after["baseline"]["body_lines"], [2, 3, 4])
        self.assertEqual(after["baseline"]["return_paths"], 2)
        self.assertEqual(len(after["tests"]), 2)
        self.assertEqual(after["killed"], 3)
        changed = {k for k, m in after["mutants"].items()
                   if m["status"] != before["mutants"][k]["status"]}
        self.assertEqual(changed, {"D"})
        self.assertEqual(after["mutants"]["D"]["failures"],
                         {"test_guest_exact": "AssertionError: 599 != 499"})

    def test_observable_results(self):
        report = json.loads(subprocess.check_output([sys.executable, "-B", str(LAB), "--json"]))
        self.assertEqual(report["initial"]["baseline"], report["improved"]["baseline"])
        self.assertEqual(report["initial"]["killed"], 2)
        self.assertEqual(report["improved"]["killed"], 6)
        self.assertEqual(report["challenge_before"]["killed"], 0)
        self.assertEqual(report["challenge_after"]["mutants"]["G"]["status"], "killed")
        self.assertEqual(report["challenge_after"]["mutants"]["H"]["status"], "survived")
        self.assertFalse(report["copied_expectation"]["buggy_original"])
        self.assertTrue(report["copied_expectation"]["corrected_code"])
        rows = report["receipts"]
        self.assertTrue(all(r["status_check"] for r in rows.values()))
        self.assertEqual({k for k, r in rows.items() if not r["receipt_check"]},
                         {"no_deduplication", "account_key"})


if __name__ == "__main__":
    unittest.main()
