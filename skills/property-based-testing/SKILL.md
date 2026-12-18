---
name: property-based-testing
description: Design or run property-based tests for rules that must hold across generated inputs or operation sequences. Use for invariants, metamorphic relations, generator design, shrinking and replaying counterexamples. A single known incident or a handful of named boundaries usually needs example tests.
---

# Property-based testing

Choose a property that can fail for a realistic mistake. Make any failure easy to reproduce.

## Define what must hold

- Start with the requested change, package or failing seed. For an open-ended run, choose one high-impact rule with a fast local test. Read the project's test instructions, nearby examples and dependency manifest. Honor review-only requests. When adding tests, keep the changes in test code unless the user asks for a fix.
- Write down the supported domain, preconditions, observable result and source of truth. Use a specification, trusted examples, a simpler independent model or a relation between two calls. If the rule is disputed, describe the competing expectations and test the agreed subset.
- Name a wrong implementation that would pass a weak version of the property. Strengthen it to exclude that behavior. For example, a sorter returning an empty list always produces sorted output. Check that each value also occurs the same number of times. A round trip can hide matching encoder and decoder mistakes, so add a known wire example when compatibility matters.

## Generate meaningful inputs

1. Prefer an existing property library such as fast-check in a Vitest package or Hypothesis in a Python suite. Follow the installed version and repository conventions. Without a library, use a small deterministic enumeration or reproducible seeded sample if it serves the task. Describe its limits. Avoid adding dependencies just for a trial.
2. Construct valid cases directly. Generate related fields together, such as a start plus a nonnegative duration. Mix typical values with extremes, duplicates and cases that take different paths. Generate invalid cases separately when the rejection behavior is defined. Check that preconditions, filters and early returns leave meaningful assertions running.
3. For sequences, generate legal operations from the current model state. Compare observable state after each step and start each example from fresh state. Keep time and randomness controlled, isolate external effects locally and await asynchronous assertions.
4. Run the smallest relevant suite before and after adding the property. In a monorepo, use the owning workspace's configuration. Verify the property ran, inspect representative input classes and distinguish test count from generated cases. Bound sizes and runtime to the task. A sample cannot establish the rule for the whole domain.

## Investigate a failure

Replay the failing example under the same setup. Let the runner shrink it or reduce it manually while preserving validity and the same symptom. For operation sequences, keep the prerequisite actions. Recheck the reduced input against the rule. Distinguish a product defect from a false property, invalid generator, state leak or runner failure. Avoid filtering out a valid counterexample to get a green run.

When edits are requested, preserve a confirmed example in the suite using the project's regression convention. Keep the general property. Report any still-failing test explicitly. Never change the expected value just to match current output.

Give the property and its source, domain and exclusions, runner command, cases actually checked when known, outcome and files changed. On failure include expected and actual results, the smallest example found and available replay details such as library version, seed and shrink path or the exact input. State what was replayed and any remaining uncertainty.
