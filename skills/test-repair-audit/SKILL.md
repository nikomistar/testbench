---
name: test-repair-audit
description: Audit a proposed fix to a failing test, including AI or self-healing changes to locators, assertions, retries, snapshots or mocks. Compare what the old and new checks reject and detect repairs that hide a product regression. Use for a specific repair or before-and-after test diff.
---

# Test repair audit

Decide whether a repaired test still rejects the user-visible mistake it was meant to catch. Default to review only. Preserve both versions and any pending work.

## Reconstruct the failure

Read project instructions, the original failure, the test diff and the independent requirement. Record the user action, expected result and the specific wrong result that matters. Look for an approved change in behavior. Identify which expectations still apply, which were retired and who must settle any ambiguity.

Find the first point of failure. Did the old check reach the assertion, hit a stale locator, fail during setup or expose a real defect? Track changes to discovery, fixtures, permissions, navigation, waits, mocks, error paths and assertions. A new locator must identify the same logical item and trigger the intended action. A different item can display the same text.

Express the old and new conditions in plain language. Look for a wrong result that satisfies the new condition. Check for removed assertions, early returns, skipped interactions, swallowed exceptions, broader matching, blind snapshot updates and retries that hide the first failure. Check equivalent protection elsewhere before declaring a suite-wide loss.

## Compare like with like

For inspection, give predicted outcomes and one concrete replay plan. Run only when requested or permitted. Use trusted local artifacts in isolation. Leave live data, tracked snapshots, shared environments and the user's checkout alone. Use supplied examples or a known broken revision first. Creating a fault requires separate authorization.

- Reproduce the old check on the last compatible working version when available. Verify the original protection on a corresponding bad example. Keep historical evidence separate from a hypothetical replay.
- Hold the user, item, initial state and business rule fixed. Run each proposed repair on a valid result and on the same meaningful wrong result through the supported interface. If a locator or shape changed, adapt only that boundary in a disposable comparison and disclose the adaptation.
- Check collection, skips, first attempt, final status and the exact failure. Require the valid case to pass and the bad case to fail at the intended assertion. A timeout, import error or stale locator leaves sensitivity unresolved. For a browser repair, verify the affected record or external effect when available.
- When useful, try a harmless variation such as another row or an unrelated response field. Reject a repair that only recognizes one snapshot of a valid result.

## Give a verdict

Lead with **protection preserved**, **weakened**, **changed requirement**, **product defect** or **inconclusive**, scoped to the behavior and evidence. State whether the verdict comes from inspection or execution. Show the distinguishing input and actual or predicted outcomes per version. Explain what the passing run alone misses.

Recommend the smallest repair that retains the independent expectation. If asked to implement it, keep test changes separate from product fixes, rerun the focused comparison and report remaining uncertainty. Never accept a new baseline merely because it makes the run green.
