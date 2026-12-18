"""Run with python3 mutation_lab.py [--details | --json]. Python 3.9+, no dependencies.

A teaching example. Inputs are positive integer subtotals in cents and a boolean
membership flag. Members always ship free. For guests, shipping costs 499 cents
below 5000 cents and zero at or above 5000. A second example tests receipt
deduplication. The script compiles only its own fixed strings in memory.
It uses no external services. No source files are edited or read from a project.
"""
import argparse
import json
import sys
import unittest

SOURCE = """\
def shipping_fee(cents, member):
    if member or cents >= 5000:
        return 0
    return 499
"""

# Each mutation starts from the original. A-F are the initial set.
MUTATIONS = {
    "A": (">= 5000", "> 5000"),
    "B": (">= 5000", ">= 4999"),
    "C": ("member or cents", "cents"),
    "D": ("return 499", "return 599"),
    "E": ("member or cents", "member and cents"),
    "F": ("return 499", "return 0"),
}
# Keep these separate from the score to show what the first six cannot tell us.
EXTRA = {
    "G": ("member or cents", "(member and cents >= 2000) or cents"),
    "H": (">= 5000", "> 4999"),  # Equivalent for integer cents.
}


def mutate(edit):
    old, new = edit
    if SOURCE.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    return SOURCE.replace(old, new)


BASIC = ("test_guest_pays", "test_large_guest")
# Keep the same two inputs while replacing only the fee assertion.
EXACT = ("test_guest_exact", "test_large_guest")
FOCUSED = EXACT + ("test_below", "test_at", "test_member")
EXTENDED = FOCUSED + ("test_small_member",)


def run(source, names):
    namespace = {}
    # No external input is accepted. Never use exec with untrusted source.
    exec(compile(source, "<shipping.py>", "exec"), namespace)
    fee = namespace["shipping_fee"]

    class ShippingTests(unittest.TestCase):
        def test_guest_pays(self):
            self.assertGreater(fee(2500, False), 0)

        def test_guest_exact(self):
            self.assertEqual(fee(2500, False), 499)

        def test_large_guest(self):
            self.assertEqual(fee(6000, False), 0)

        def test_below(self):
            self.assertEqual(fee(4999, False), 499)

        def test_at(self):
            self.assertEqual(fee(5000, False), 0)

        def test_member(self):
            self.assertEqual(fee(2500, True), 0)

        def test_small_member(self):
            self.assertEqual(fee(1500, True), 0)

        def test_copied_expectation(self):
            # Deliberately WRONG, only used in the last counterexample.
            self.assertEqual(fee(5000, False), 499)

    hits = set()

    def trace(frame, event, arg):
        if frame.f_code is fee.__code__:
            if event == "line":
                hits.add(frame.f_lineno)
            return trace
        return None

    suite = unittest.TestSuite(ShippingTests(n) for n in names)
    result = unittest.TestResult()
    previous = sys.gettrace()
    try:
        sys.settrace(trace)
        suite.run(result)
    finally:
        sys.settrace(previous)
    if result.errors or result.skipped or result.testsRun != len(names) or not names:
        raise RuntimeError(f"Inconclusive test run: {result.errors} {result.skipped}")
    # Specific to this four-line example. This is NOT a general coverage engine.
    return {
        "body_lines": sorted(hits.intersection({2, 3, 4})),
        "return_paths": len(hits.intersection({3, 4})),
        "failures": {case.id().split(".")[-1]: tb.strip().splitlines()[-1]
                     for case, tb in result.failures},
    }


def compare(names, edits):
    base = run(SOURCE, names)
    if base["failures"]:
        raise RuntimeError(f"Failing baseline: {base}")
    outcomes = {}
    for key, edit in edits.items():
        result = run(mutate(edit), names)
        outcomes[key] = {
            "edit": " -> ".join(edit),
            "status": "killed" if result["failures"] else "survived",
            "failures": result["failures"],
        }
    if run(SOURCE, names) != base:
        raise RuntimeError("Original results changed on replay")
    return {"tests": list(names), "baseline": base, "mutants": outcomes,
            "killed": sum(m["status"] == "killed" for m in outcomes.values())}


# A second example. The list supplied to accept represents a local recording of
# outgoing receipts. The deduplication set belongs to the service implementation.
EVENT_SOURCE = """\
def make_service(emit):
    seen = set()

    def accept(account_id, event_id):
        key = event_id
        if key not in seen:
            emit(event_id)
            seen.add(key)
        return "accepted"

    return accept
"""


def receipt_experiment():
    """One account sends E1 twice and E2 once. Event IDs are globally unique."""
    edits = {
        "original": EVENT_SOURCE,
        "no_deduplication": EVENT_SOURCE.replace("if key not in seen:", "if True:"),
        "account_key": EVENT_SOURCE.replace("key = event_id", "key = account_id"),
        "tuple_key_control": EVENT_SOURCE.replace("key = event_id", "key = (event_id,)"),
    }
    output = {}
    for label, version in edits.items():
        scope = {}
        exec(compile(version, "<receipts.py>", "exec"), scope)
        queued = []
        accept = scope["make_service"](queued.append)
        statuses = [accept("A", event) for event in ("E1", "E1", "E2")]
        # Compare event multiplicities without making delivery order part of the rule.
        output[label] = {
            "statuses": statuses, "receipts": queued,
            "status_check": statuses == ["accepted"] * 3,
            "receipt_check": sorted(queued) == ["E1", "E2"],
        }
    baseline = output["original"]
    if not (baseline["status_check"] and baseline["receipt_check"]):
        raise RuntimeError("Receipt baseline failed")
    return output


def experiment():
    first = compare(BASIC, MUTATIONS)
    exact = compare(EXACT, MUTATIONS)
    second = compare(FOCUSED, MUTATIONS)
    extra = compare(FOCUSED, EXTRA)
    extended = compare(EXTENDED, EXTRA)
    # A separate demonstration. A test that copies a defect rejects its repair.
    mistaken = ("test_copied_expectation",)
    return {
        "receipts": receipt_experiment(),
        "initial": first, "assertion_only": exact, "improved": second,
        "challenge_before": extra, "challenge_after": extended,
        "copied_expectation": {
            "buggy_original": run(mutate(MUTATIONS["A"]), mistaken)["failures"],
            "corrected_code": run(SOURCE, mistaken)["failures"],
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--details", action="store_true", help="show failing tests and assertions")
    mode.add_argument("--json", action="store_true", help="print machine-readable evidence")
    args = parser.parse_args()
    data = experiment()
    if args.json:
        print(json.dumps(data, indent=2))
        return
    print("Shipping fee | cents | members free | guests free from 5000, otherwise 499")
    for key in ("initial", "assertion_only", "improved", "challenge_before", "challenge_after"):
        item = data[key]
        base = item["baseline"]
        print(f"\n{key} | {len(item['tests'])} tests | baseline passed | "
              f"{len(base['body_lines'])}/3 body lines | {base['return_paths']}/2 return paths")
        for label, m in item["mutants"].items():
            print(f"  {label}  {m['status']:9} {m['edit']}")
            if args.details:
                for test, reason in m["failures"].items():
                    print(f"       {test}: {reason}")
        if key in ("initial", "assertion_only", "improved"):
            print(f"  Killed {item['killed']}/{len(item['mutants'])} selected mutants")
    print("\nG adds a minimum for members. H is equivalent on the integer domain.")
    print("Both challenges are outside the original six.")
    print("\nA deliberately wrong test expects a fee of 499 at the cutoff.")
    for version, failures in data["copied_expectation"].items():
        print(f"  {version}: {failures or 'passed'}")

    print("\nReceipts | one account sends E1, E1, E2 | expect one receipt per event")
    for version, row in data["receipts"].items():
        print(f"  {version:19} status OK={row['status_check']!s:5} "
              f"receipts OK={row['receipt_check']!s:5} {row['receipts']}")


if __name__ == "__main__":
    main()
