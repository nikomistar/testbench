# Mutation testing for AI-assisted changes

Use the first prompt on a pull request that changes a rule people rely on. Replace the bracketed inputs. When a requirement is missing, record the uncertainty. An observation from the current implementation alone cannot establish what the user should get.

**Try the example first.** Run `python3 mutation_lab.py --details` with Python 3.9 or later. The lab only runs its built-in example and needs no packages. Use `--json` for test names, assertions and results. The initial tests catch 2 of 6 selected changes. Three more checks bring that to 6 of 6. A separate member minimum still slips through until the suite checks a smaller order. A second example shows why repeated requests need checks on outgoing receipts, even if every status is correct.

## Quick start for a single change

```text
Review [diff] against [requirement or approved example]. Pick the most
consequential changed rule. Derive a valid input and its expected result
from that source. If the rule is ambiguous, flag the decision for its owner.

Run the relevant tests on the unchanged snapshot. Stop on failure, flakiness
or zero tests. In a disposable copy, change one production decision that
would violate the rule. Leave the tests fixed. Run them and show the result.
Do not touch the live checkout, external services, secrets or real data.

If the mutation survives, add one public-behavior test in the copy. Show it
passing on the original, failing on the mutant for the predicted reason,
and passing after restoration. Report the exact commands, test name, input,
expected and actual outcomes, and a tests-only patch for review. Treat runner
errors and timeouts as inconclusive. Report any step you could not execute.
```

## Five prompts for a recurring workflow

### 1. Choose a rule

```text
Read [diff], [acceptance criteria] and the relevant tests. Make no edits.
Rank up to three changed decisions by the harm a wrong result would cause.
For each, cite the rule, give a valid input, predict the public result and
name the test that should catch a violation. Flag any missing requirement.

Pick one decision. Propose a single change that violates its rule, the
smallest distinguishing input and the exact local test command. Reserve
a different plausible mistake for a later review. Identify the installed
mutation tool, if any. Explain any limits on test selection or isolation.
```

### 2. Run a bounded experiment

```text
Use [scope], [test command] and a five-minute limit. Preserve pending edits.
Work in a disposable copy of the exact snapshot, with local fixtures and no
live services, credentials or deployments. Stop if isolation is unavailable.
Record the revision, pending diff, tool version, options and test count.
Run the original twice. Stop if either run fails, differs or finds no tests.

Use the configured runner or try up to five reviewed edits, one at a time.
Start each edit from the same original. Keep tests fixed. Capture the diff,
test selection, duration, failing test and assertion, or the survivor.
Separate uncovered code, invalid runs, timeouts and unrun cases. Discard
the copy after saving evidence. Check the original files are unchanged.
```

### 3. Turn a survivor into a test

```text
For [survivor and diff], use [independent rule] to find a supported input
that changes an observable result. Trace whether the test reaches the edit,
the value changes, that change reaches the public output and an assertion
checks it. If no input is known, explain the domain argument or mark the
case unresolved. Never infer equivalence just from a passing run.

In an isolated copy, reproduce the survivor with the old suite. Add the
smallest test that checks the rule. Run it on the original, the mutant and
the restored original. Show actual values and the failing assertion.
Rerun the package tests on restored code. Return a tests-only patch. If the
original violates the rule, report the potential defect separately.
```

### 4. Challenge the proposed test

```text
Review [test patch] against [contract] without relying on the author's
explanation. Look for expected values copied from production, mocks that
replace the decision, snapshots of incidental details and skipped tests.
Name the exact customer-visible mistake the assertion would detect.

In isolation, try a fresh plausible fault outside the original set and a
behavior-preserving refactor. Keep the test fixed. It should reject the
fault and accept the refactor. Explain surprising outcomes and failures
unrelated to the assertion. Label unexecuted checks as proposals. Keep
these results separate from the original score and discard both edits.
```

### 5. Design a pilot for this repository

```text
Inspect [repository], [CI configuration] and [recent fixes]. Propose one
internal package with consequential rules, fast deterministic tests and a
named owner. Verify compatible tooling and pin versions in the proposal.
Give exact baseline and mutation commands. Make no CI changes yet.

Draft an advisory job with a five-minute budget, a change filter, a path
for test-only changes, cache invalidation and a scheduled fresh package run.
Report fresh, reused and skipped work separately. Limit the review to three
findings. Define how we measure useful test changes, reviewer time, failed
runs and incremental latency, and when to narrow, expand or stop the pilot.
```

## Practice with a stateful service

In the second lab example, one account submits events E1, E1 and E2 in order. Each submission is acknowledged. The contract requires one receipt per distinct event ID. E1 is a retry on its second appearance. The change from event key to account key loses E2 because both events come from the same account.

```text
Inspect receipt_experiment in mutation_lab.py. Before running it, predict the
outgoing receipts after E1, E1 and E2 for one account. Assume global event IDs
and sequential delivery. Explain why checking only the acknowledgement misses
two distinct bugs. Run the example and compare predictions with observations.

Suggest one test at the boundary where receipts leave the service. It must
detect duplicates and omissions, allow a change in internal key representation
and avoid assuming order. Explain which failure modes need integration tests.
```

## Suggested project instruction

Merge this paragraph into the project's existing agent instructions after adapting the scope. Keep normal test and review requirements.

> For changes to [package or rule], cite the requirement and identify one plausible violation. In a disposable copy, verify a passing baseline, try one targeted mutation and record the outcome. Keep the tests fixed for that run. For a meaningful survivor, propose a behavior test and show it passes the original, fails the mutant for the expected reason and passes after restoration. Keep production changes out of the proposed test patch. Report errors, skips, uncertainty and limits. Never change exclusions, weaken checks or edit unrelated files to raise a score. Do not use live services or data.

## Pull request evidence

```text
Rule, source and impact
Revision or snapshot, package, tool/version and options
Ordinary test command, baseline count and stability
Mutation command or isolated edit and exact test selection
Input, expected behavior and mutant result
Old tests on mutant | new test on original | mutant | restored original
Failing test and relevant assertion
Counts by status, fresh vs reused, scope skipped and duration
Decision, owner and follow-up date for any exception
Cleanup check and link to report or tests-only patch
```

**Example from the lab.** Members always ship free. Removing membership from the condition left both original tests green. At 2,500 cents with membership enabled, `test_member` expects 0 and gets 499 on mutant C. It passes before and after that edit. The separate minimum-order fault G motivates an additional case at 1,500 cents.

## Pilot log

Start with one package. Review after two weeks or ten eligible changes, whichever comes first. These are suggested limits. Revise them for local build times and risk.

| Change | Rule | Fresh / reused / unrun | Findings reviewed | Useful test changes | Added minutes | Review minutes | Errors or flakes | Owner / decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | |

- Count a finding as useful when it leads to a maintainer-accepted behavior test or a confirmed defect. Group duplicate mutants for one missing rule. Log unclear requirements separately.
- Record completion across all eligible changes, including timeouts and empty selections. Compare median and slowest incremental delay with normal CI. Track worker minutes separately from elapsed time.
- For a test-only diff, map the tests to the exercised package. If mapping is unreliable, run the package or flag the missing analysis. Discard stale cache entries when tool, configuration, dependencies or shared fixtures change.
- Review one recent regression by running its test against the broken and fixed versions if available. Keep this evidence separate from the mutation score.
- Expand only if the team sees distinct useful findings at an acceptable cost. Otherwise narrow the scope, improve test isolation or stop. Any future blocking rule should cover specific agreed behaviors with an owner and a documented exception path.

## Official references

[Mutant states and scoring](https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/) · [Incremental StrykerJS](https://stryker-mutator.io/docs/stryker-js/incremental/) · [Stryker.NET](https://stryker-mutator.io/docs/stryker-net/configuration/) · [mutmut](https://mutmut.readthedocs.io/en/latest/) · [PIT for Maven](https://pitest.org/quickstart/maven/) · [cargo-mutants](https://mutants.rs/in-diff.html)
