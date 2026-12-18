---
name: regression-testing
description: Reproduce a reported defect, add a test for a known bug fix or select and run regression checks for an affected workflow. Use for before-and-after evidence, preventing recurrence and verifying related behavior. Inventing hypothetical faults belongs to mutation testing.
---

# Regression testing

Show which observable failure the test prevents and what evidence connects it to the fix.

## Establish the target

Read the issue or user report, relevant diff, project instructions, existing tests and local changes. Identify the trigger, preconditions, expected outcome and actual symptom. Trace the expectation to an accepted requirement or reproduction. Use synthetic data for sensitive incidents.

- **Known defect or fix.** Find a confirmed affected revision, an actual pre-fix file or a reliable reproduction on the current version. Identify the candidate fix separately. Verify the base contains the bug before calling it a broken version.
- **Broader regression pass.** Map changed behavior to callers and dependent workflows. Choose the most consequential existing checks, including a nearby path expected to remain unchanged. Run them with the project runner and identify untested impacts. If a specific failure emerges, narrow it to a reproducible case.
- **Plan or review.** Respect limits on edits and execution. Distinguish a proposed test from one actually run. For test-only work leave production code untouched.

## Build the reproducer

1. Reduce the scenario to the smallest public call or sequence that still reaches the failure. Keep relevant order, state, locale, permissions and persisted effects. Freeze time or coordinate asynchronous events explicitly. Use local fixtures and avoid live services.
2. Check whether an existing test already exposes the symptom. Add or refine a test when requested. Assert the user-visible consequence with an independent expectation. For duplicate processing, deliver the same event twice and inspect the number of effects. A second distinct ID for the same account guards against suppressing legitimate work.
3. Keep test setup, assertions and selection identical across versions. For a historical comparison, use disposable copies. Never switch, reset or stash the user's working checkout to recreate a bug. Preserve pending work, including relevant untracked files, in the current snapshot. Exclude credentials, `.env*`, dependency trees and build caches. Use trusted isolated dependencies and the correct build for each version.
4. In each run verify the module path, collected test and actual assertion. For a Vitest workspace check aliases and cached builds so the two runs load their intended sources. Record any toolchain or fixture differences that limit comparability. If the user also requested a fix, make it after confirming the symptom.
5. Rerun the same test on the candidate and the relevant existing suite. Check that an adjacent working case still passes. Carry back only requested edits, verify them in the target project, and clean up your own temporary files.

## Interpret the comparison

| Observed evidence | Conclusion |
| --- | --- |
| Expected symptom on the affected version and a pass on the candidate | The test distinguishes the two versions for this incident. |
| Both pass | Verify the reproduction, selection and revision. Earlier failure remains unproven. |
| Same symptom persists | The issue is still reproducible in the candidate. |
| Different failure, missing import, empty selection or unstable result | Diagnose separately. The comparison is inconclusive. |
| Only one version available | Report that result alone. State which half is missing. |

A simulated fault can test sensitivity but cannot establish that a historical version failed. If the old API cannot run the same test, explain any adaptation and compare the same external scenario where possible.

Lead with the verification status. Include version identifiers or snapshot descriptions, the exact trigger, expected and observed outcomes, failing assertion, test location, commands, adjacent checks, files changed and remaining uncertainty.
