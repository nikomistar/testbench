---
name: test-quality-audit
description: Review an existing test suite, pull request or AI-generated tests for meaningful assertions, blind spots, brittle coupling, unreliable execution and false confidence. Use for evidence-backed findings and prioritized improvements. Routine test execution, writing tests for a new feature and deliberate fault injection are separate tasks.
---

# Test quality audit

Identify the most consequential behavior the suite could let break. Default to a read-only review. Implement changes only when requested.

## Define the sample

Read the project's instructions and the requested diff, tests and production entry points. For a whole repository, identify packages and runners first. Prioritize high-impact workflows, recent changes and tests that claim to protect them. State how you chose the sample and which areas remain unexamined.

For each selected behavior, identify a requirement, prior incident or independently justified expectation. Follow the call through fixtures, mocks and helpers to the observable result. Search other test layers for protection before declaring a gap. Distinguish a weakness in one test from a gap across the reviewed suite.

## Trace the evidence

- **Execution.** Inspect test discovery, workspace filters, skipped or focused tests, conditional returns and async completion. When execution is in scope use a trusted local command and confirm the intended test names ran. A passing process with no relevant assertions leaves the claim unverified.
- **Assertion strength.** State a specific wrong outcome and check whether the current assertions would reject it. Compare values, identities, ordering or side effects only as required. For example, `expect(fee).toBeGreaterThan(0)` accepts 599 cents where the agreed price is 499. An assertion about a mock's configured return may never reach the real calculation.
- **Independence.** Look for expected values computed by the same helper, a stub replacing the decision under test, assertions inside callbacks that may never run, and snapshots that hide the important field. Confirm how the test behaves before flagging a technique as a defect.
- **Reliability.** Check shared state, order dependence, retries, uncontrolled time and live dependencies. Compare isolated and grouped runs if relevant. Keep suspected flakiness separate from observed inconsistent outcomes.
- **Maintenance.** Identify a harmless refactor that would break an implementation-specific expectation, or duplication that conceals a missing case. Internal interactions can be meaningful when they are part of the promised behavior.

For JavaScript workspaces, inspect runner configuration, module aliases, shared setup and mock resets. Check that promise assertions actually finish before the test ends. Keep audit runs free of snapshot updates, automatic fixes, production edits and live data. Use isolated copies for commands that would rewrite tracked files.

## Deliver findings

Lead with the highest-impact supported findings. For each give the affected behavior, file and line or test name, the current assertion, a concrete missed failure or false alarm, existing protection elsewhere, and the smallest useful improvement. Label the evidence as observed in a run or inferred by inspection. Describe a fault as hypothetical unless actually reproduced. A request for an audit alone does not authorize injecting faults.

Prioritize by consequence, likelihood and confidence. Avoid arbitrary scores, quotas and blanket coverage targets. Report commands and selections, limitations and any changed files. If no actionable issue is supported, say so and name the residual risks. When fixes are requested, make targeted changes and verify them separately from the original findings.
