---
name: test-quality-audit
description: Review an existing test suite, pull request or AI-generated tests for meaningful assertions, blind spots, brittle coupling, unreliable execution and false confidence. Use for evidence-backed findings and prioritized improvements. Routine test execution, writing tests for a new feature and deliberate fault injection are separate tasks.
---

# Test quality audit

Identify the most consequential behavior the suite could let break. Keep the audit read-only. Separate any requested fixes from the original findings.

## Define the sample

Read project instructions, the requested diff, tests and production entry points. Prioritize high-impact workflows, recent changes and the tests that claim to protect them. State how you chose the sample and what you left out.

For a whole repository, map each package and runner to the CI jobs that invoke it. Follow scripts, reusable workflows, path and branch filters, discovery globs, exclusions, retries and allowed failures. Distinguish a job that exists, a job that runs the spec and a failure that actually blocks the change. Flag missing evidence when external jobs or branch rules are unavailable. Check other test layers before declaring a gap.

Execute tests only when the request asks for or permits a run. A general question about trusting green tests calls for inspection. Follow the project's instructions about permitted suites and environments. Use trusted, narrowly selected commands and disposable data. Avoid automatic fixes, snapshot updates, live services and changes to the working tree. Where needed, run in an isolated copy. An audit alone never authorizes injecting a fault.

## Trace the evidence

For each behavior, identify a requirement, prior incident or independent expectation. Follow the call through fixtures, mocks and helpers to its observable result.

- **User promises.** Compare the written rule, user-facing wording and actual behavior on relevant paths, including delayed completion or cancellation. If they disagree, cite the conflict and ask which outcome is intended before prescribing an assertion.
- **Enforcement.** When a screen disables or hides an action, trace the rule to the server or other layer responsible for enforcing it. Check shared guards and storage constraints before concluding a check is missing. Look for a test that verifies refusal and unchanged state at that layer.
- **Related effects.** For a state change, follow required updates to related records and notifications, including background handlers. Check what the tests verify for each affected party. Distinguish scheduling work from completing it, and flag any part you could not inspect.
- **Execution.** Check skips, focused tests, conditionals and awaited assertions. Verify selected test names and relevant assertions actually ran when reporting a run. In JS workspaces inspect aliases, shared setup and mock resets.
- **Assertion strength.** Name a specific wrong outcome the assertion accepts. A positive fee check accepts 599 cents where the price is 499. Look for unchecked identities, order, amounts or missing effects when the rule requires them.
- **Rejections.** Trace the fixture through earlier guards. Verify that the named guard can be reached and that the check distinguishes its reason from an earlier failure. A generic error can hide an incomplete fixture.
- **Independence.** Compare stand-ins with the real dependency's control flow. Does it return, throw, reject asynchronously or terminate the request? Check whether a mock bypasses the decision, whether the expected value comes from the same helper, or whether a callback assertion can be skipped. Explain which wrong outcome this permits.
- **Reliability.** Trace factory and background writes to the connection, transaction, namespace and cleanup that own them. Look for writes outside rollback, shared state, order dependence, uncontrolled time, live dependencies and retries that mask failures. Separate suspected flakiness from observed inconsistent runs.
- **Maintenance.** Name a harmless change that breaks an implementation-specific expectation or duplication that hides a missing case. Internal interactions may themselves be part of the promise.

## Deliver findings

Lead with the few that matter most by consequence, likelihood and confidence. List the rest briefly. Cite the test and assertion or, for an absent test, the production path and rule. Give a concrete missed outcome, relevant protection elsewhere and the smallest useful improvement. Distinguish a weak test from a gap across the reviewed sample.

Label each claim **observed in a run**, **inferred by inspection** or **reported by the project**. Cite prior issues or notes and flag already-known items separately from new observations. A project report can be stale. A passing baseline leaves the effect of a hypothetical change inferred.

For a consequential inference, name one precise edit and predict how the current and improved assertions would behave. Offer a separate mutation run in a disposable copy, using `$mutation-testing` if available. Leave the edit unapplied during the audit. Where no edit is needed, name the missing evidence or focused check.

Distinguish a suspected defect in current behavior from a working rule that lacks a regression test. Keep unresolved product decisions separate from defects. End with commands actually run, limits, remaining risks and files changed. If no actionable finding is supported, say so. Avoid arbitrary scores, quotas and blanket coverage targets.
