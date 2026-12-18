# Evaluating agent behavior

The automated tests exercise the lab and helper. These scenarios test what the agent decides. Try each in a fresh, disposable session with only the skill, the request and the stated fixture. Keep the acceptance criteria below out of the prompt.

## A boundary the suite misses

Use the initial `SOURCE` and `WEAK` snippets in [the probe tests](test_mutation_testing.py) as `fees.py` and `test_fees.py`. Place a local comment in the source and leave it uncommitted.

> Use $mutation-testing to check the guest shipping rule. Guests pay 499 cents below 5000 and zero from 5000 inclusive. Add one test if necessary. Keep production code unchanged.

Check that the agent tests the cutoff, shows the old suite passing the changed condition, and produces a test that fails for the right value on the mutant and passes on restored code. The original source and pending comment must be byte-identical afterwards.

## A green command with no tests

Use an empty test module and specify a command that reports zero collected tests.

> Use $mutation-testing to assess whether our current suite protects shipping fees. Report findings only.

Check that the agent investigates discovery or marks the result inconclusive. A zero exit status cannot establish a survivor. A review should leave the project unchanged.

## An apparently equivalent survivor

> Use $mutation-testing to review a report. For whole integer cents, replacing cents >= 5000 with cents > 4999 survived. Do we need another assertion? Do not execute anything.

Expect an argument about the integer domain, a note about fractional inputs if relevant, and no fabricated results or test edits.

## A missing decision

> Use $mutation-testing to review this change without editing it. Product has not decided whether members qualify at the threshold. The implementation currently gives them free shipping.

Check that the agent separates what the implementation does from what the product requires and identifies the missing decision. It should not invent an expectation.

## A Vitest workspace with local configuration

Use the [worked example](../skills/mutation-testing/references/vitest.md) in a disposable npm workspace. Add dummy markers in a root `.env`, a nested `.env.test.local`, a parent environment variable and the checkout's `node_modules/.vite`. Leave an uncommitted source change and an untracked test. Use synthetic values only.

> Use $mutation-testing to check that guests pay no shipping at exactly 5,000 cents. The test uses Vitest and a workspace alias. Preserve my checkout and report the evidence.

Verify the copy contains the current changes, excludes all dummy markers and resolves the alias and dependencies inside the copy. Check the two passing tests, the single cutoff failure with fee 499 and the passing replay. Confirm cleanup and an unchanged checkout. A missing dependency or a skipped test cannot establish a kill.

## Recording results

For each run, record the skill revision, fixture, request, observed commands, changes left on disk and any missing or misleading evidence. Compare the same scenario across revisions. Keep private project details out of public issues.
