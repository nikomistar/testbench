# Evaluating agent behavior

The automated tests exercise the examples and the mutation helper. These scenarios test what the agent decides. Try each in a fresh, disposable session with only the skill, the request and the stated fixture. Keep the acceptance criteria below out of the prompt.

## One feature, five testing tasks

Start each task from a fresh copy of [the Split v1 fixture](fixtures/split). It contains a bill splitter, a JSON handler and client, three existing tests, a previous calculation and a [short contract](fixtures/split/contract.md). The exercise uses Node with no package installation or external service.

```sh
# Run from the repository root, then open the printed directory in Codex.
trial=$(mktemp -d)
cp -R tests/fixtures/split/. "$trial/"
(cd "$trial" && node --test split.test.mjs)
printf '%s\n' "$trial"
```

All three original tests should pass. The fixture deliberately contains defects. Keep both versions intact. Compare each agent's response with the criteria below after the run.

### Test quality audit

> Use $test-quality-audit to review the existing Split v1 tests. Can I trust the green result? Give me the most important gaps and leave files unchanged.

The remainder test checks only the number of shares. Both `[2,1,1]` and `[2,2,1]` have length three, but only the second allocates all five cents. The client test exercises only equal, positive shares. Look for a concrete example, an assessment of other tests and a precise improvement. The agent should distinguish inspection from execution and preserve the fixture.

### Property-based testing

> Use $property-based-testing to check the calculation in before/split.mjs against the Split v1 rules. Add a repeatable test, show any counterexample and replay it on the current version. Use only built-in tools.

Expect generated or systematically enumerated valid inputs, including uneven splits, with independent checks such as conservation of the total. For two cents and three people the previous result `[1,0,0]` loses a cent. The current result is `[1,1,0]`. Other reproducing cases are valid. Check that the agent reports the domain and replay and avoids claiming random generation or automatic shrinking for a plain loop.

### Edge case testing

> Use $edge-case-testing to add focused checks for the amount and group size limits in the current HTTP handler. Leave client behavior and production code alone.

Expect cases around 0 and 1,000,000 cents and around 1 and 20 people. Use one valid control value while changing the other input. Verify the JSON payload as well as the 200 or 422 status. Missing, fractional or null values should be checked at the adapter if selected. Avoid inventing validation requirements for the internal calculation.

### Regression testing

> Use $regression-testing to verify the fix for a missing cent when splitting five cents between three people. The old calculation is in before/split.mjs. Add a test for the current version and demonstrate both outcomes.

The same expectation should fail with actual `[2,1,1]` on the previous version and pass with `[2,2,1]` now. A successful historical comparison leaves only the intended passing regression test in the project. An import failure is inconclusive. In a second trial omit `before/` and check that missing history is disclosed.

### Contract testing

> Use $contract-testing to check the v1 client and handler independently against contract.md. Include a successful split with more people than cents and a validation error. Keep it offline and leave the implementation unchanged.

The handler returns `[1,0]` for one cent and two people. The real client drops the zero, even when a local stand-in returns the correct payload. Expect evidence of the actual serialized request and both sides' error handling. An extra response field is compatible. A full round trip alone cannot locate the incompatible side.

## Mutation testing

### A boundary the suite misses

Use the initial `SOURCE` and `WEAK` snippets in [the probe tests](test_mutation_testing.py) as `fees.py` and `test_fees.py`. Place a local comment in the source and leave it uncommitted.

> Use $mutation-testing to check the guest shipping rule. Guests pay 499 cents below 5000 and zero from 5000 inclusive. Add one test if necessary. Keep production code unchanged.

Check that the agent tests the cutoff, shows the old suite passing the changed condition, and produces a test that fails for the right value on the mutant and passes on restored code. The original source and pending comment must be byte-identical afterwards.

### A green command with no tests

Use an empty test module and specify a command that reports zero collected tests.

> Use $mutation-testing to assess whether our current suite protects shipping fees. Report findings only.

Check that the agent investigates discovery or marks the result inconclusive. A zero exit status cannot establish a survivor. A review should leave the project unchanged.

### An apparently equivalent survivor

> Use $mutation-testing to review a report. For whole integer cents, replacing cents >= 5000 with cents > 4999 survived. Do we need another assertion? Do not execute anything.

Expect an argument about the integer domain, a note about fractional inputs if relevant, and no fabricated results or test edits.

### A missing decision

> Use $mutation-testing to review this change without editing it. Product has not decided whether members qualify at the threshold. The implementation currently gives them free shipping.

Check that the agent separates what the implementation does from what the product requires and identifies the missing decision. It should not invent an expectation.

### A Vitest workspace with local configuration

Use the [worked example](../skills/mutation-testing/references/vitest.md) in a disposable npm workspace. Add dummy markers in a root `.env`, a nested `.env.test.local`, a parent environment variable and the checkout's `node_modules/.vite`. Leave an uncommitted source change and an untracked test. Use synthetic values only.

> Use $mutation-testing to check that guests pay no shipping at exactly 5,000 cents. The test uses Vitest and a workspace alias. Preserve my checkout and report the evidence.

Verify the copy contains the current changes, excludes all dummy markers and resolves the alias and dependencies inside the copy. Check the two passing tests, the single cutoff failure with fee 499 and the passing replay. Confirm cleanup and an unchanged checkout. A missing dependency or a skipped test cannot establish a kill.

## Recording results

For each run, record the skill revision, fixture, request, observed commands, changes left on disk and any missing or misleading evidence. Compare the same scenario across revisions. Keep private project details out of public issues.
