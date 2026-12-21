---
name: mutation-testing
description: Check whether tests detect plausible behavior changes in a diff, package or specific rule. Use for targeted mutation runs, survivor triage, improving weak or AI-generated tests, and planning incremental mutation checks. Ordinary feature work and routine test runs do not require this skill.
---

# Mutation testing

Find a behavior the current tests would let break. Show the evidence for a specific rule and the limits of the experiment.

## Establish the assignment

- For a plan, read-only review or existing report, respect that scope. Distinguish predicted results from measured ones. For CI design or interpreting runner metrics, read [the runner guide](references/runners.md).
- For a run, inspect the requested diff, project instructions, test setup and local changes. Prioritize a high-impact decision with a fast deterministic test. For a test-only diff, trace the tests to the production rule they exercise.
- Name the rule, its independent source, a valid input and the expected observable result. Use acceptance criteria, a documented invariant, an approved example or an earlier defect. If only the implementation defines the expected value, label the assumption. Do not turn a disputed result into a regression assertion.
- Honor the requested scope and budget. For an open-ended first pass, try one to three distinct faults in one package within about five minutes. Prefer different failure modes over many edits to the same expression.

For AI-generated tests, ask which two plausible interpretations of the feature would pass the current examples but disagree for a real user. Predict the distinguishing outcome before editing. A domain mistake such as deduplicating by buyer instead of by order may be more revealing than changing an operator. Keep a different fault in reserve when assessing whether the new test generalizes.

## Run a controlled comparison

1. Prefer the project's configured mutation runner. Check its isolation, test selection and cache semantics. For a manual mutation, use [the single-edit probe](references/probe.md) for a few self-contained files or [the isolated Vitest example](references/vitest.md) for JavaScript or TypeScript projects that need the workspace dependency tree. Otherwise use a disposable copy of the relevant snapshot.
2. Preserve staged, unstaged and relevant untracked work. Keep injected changes out of the working checkout. Use trusted local commands and fixtures. Check that imports, build outputs and database paths stay inside the experiment. Avoid live services, credentials and production data. If execution cannot be isolated, give a proposed experiment and the limitation.
3. Establish a passing baseline with relevant tests actually collected and run. Investigate empty selections, skips that remove the target, failures or instability before drawing conclusions. Match the environment and test selection across runs.
4. Change one production decision per trial. Keep the tests and fixtures fixed. Examples include moving a cutoff by one unit, omitting a required side effect, or using an account key where an event ID is required. Record the exact edit. Check that the tested artifact really includes it.
5. Restore the original snapshot between trials. Replay the original after a manual mutation. If the replay is inconsistent, mark that trial inconclusive. Stop at the budget and list unfinished work. Remove only the experiment's temporary artifacts and verify the user's changes remain intact.

## Interpret the evidence

- **Killed** means a test failed with the mutant active. Inspect the failure. An unrelated snapshot, runner crash or flaky assertion is weak evidence for the rule. Preserve the runner's raw status separately from your conclusion.
- **Survived** means the selected tests passed. Check whether they reached the edit, the input changed an intermediate value, the change propagated to a public result and the assertion examined it. If the runner reports no coverage, keep that separate. Widen the selection before claiming a suite-wide gap.
- **Equivalent** needs an argument over the supported input domain. For integer cents, `>= 5000` and `> 4999` agree. A passing run alone leaves equivalence unresolved.
- Treat build errors, timeouts, empty runs, test infrastructure failures and unverified execution as inconclusive for assertion quality. Do not convert a nonzero process exit into an automatic kill.

## Improve the tests when requested

Reproduce a meaningful survivor with the old tests. Add the smallest public-behavior check justified by the rule. Verify that it passes on the original, fails on the same mutant for the predicted reason and passes again after restoration. Rerun the relevant package tests. If the original violates the contract, report a possible product defect instead of copying its output into the expectation.

For high-risk cases, challenge the new assertion with another plausible fault and a behavior-preserving refactor. Keep those results separate. Avoid tests tied to internal call order, weakened assertions, new exclusions or threshold changes to increase a score.

For review-only work, return findings or a suggested patch. When the task includes improving tests, carry back only the intended test changes and verify them in the target project. Never commit a mutant.

## Report

Lead with the highest-impact finding. Give the contract source, example input, original and changed outcomes, exact command and scope, relevant test name, assertion evidence, replay result and residual uncertainty. State which files changed. Group mutants exposing the same missing rule. For scores, include raw counts, exclusions, reused results and the denominator. A sample of hand-picked edits describes only that sample.
