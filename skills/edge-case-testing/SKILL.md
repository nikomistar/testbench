---
name: edge-case-testing
description: Identify and test concrete boundary values, exceptional inputs, state transitions and risky combinations in a change or feature. Use for off-by-one behavior, empty or missing values, time cutoffs and limits. Prefer a known-bug reproduction for a specific incident and generated properties for broad invariants.
---

# Edge case testing

Find the smallest set of examples that separates the intended behavior from plausible mistakes at a boundary.

## Locate the decision

Read the requested code, callers, project instructions and nearby tests. Start at the public entry point that owns the rule. A validated internal helper may never receive malformed input. Check rejection where validation actually happens.

Extract the unit, allowed values, inclusivity, starting state and expected effect from the requirement, schema or agreed examples. Separate observations of today's behavior from promises. Mark unresolved cases as questions and continue with the supported ones. Respect planning and review-only requests. When adding tests, preserve unrelated work and leave production behavior alone unless asked to change it.

## Select cases that earn their place

- Find the point where the result should change. Pick its nearest meaningful neighbors and the point itself. For a limit of 10 items inclusive, use 9, 10 and 11. For a monetary threshold use the smallest supported currency unit. For timestamps establish precision, timezone and the meaning of the endpoint.
- Partition values only when the system distinguishes them. Omitted, `null`, zero, empty and whitespace can have separate meanings. Follow the real parser or serializer. Distinguish a valid minimum, a value outside the domain with defined rejection, and an unspecified input.
- For stateful behavior, compare the first action with a retry or the last allowed transition with the next attempt. Check stored or emitted effects as well as return values. Use a controlled clock or explicit synchronization instead of sleeps.
- Cross boundaries only where one condition could mask another. Isolate each factor with a control case. For example, a member exemption can hide a guest cutoff error. Exercise guests at the cutoff and members below it. Drop duplicate cases that cannot distinguish another relevant fault.

For a large surface, rank decisions by impact, likelihood and existing assertion strength. Start with the highest-risk gap. Keep a short table of input or prior state, expected result and source, current protection and action. Include only relevant rows.

## Verify the distinction

Run the focused baseline with the project's runner. Confirm the intended workspace and tests were selected. When implementing, follow its parameterized test style, give each row a diagnostic name and use literal independent expectations. In Vitest, give each `it.each` row a fresh fixture and await async work. Avoid deriving the expected result with the same threshold expression as production.

Check both sides of each decision and any promised absence of effects on rejection. Keep external interactions local and deterministic. Run the focused tests and relevant neighbors. Investigate missing, skipped or unstable cases. If a case exposes a defect, show the mismatch and preserve the agreed expectation.

Report the most important boundary first, then the selected rows with observed outcomes, test locations, commands, edits and open decisions. Label unexecuted cases as proposed.
