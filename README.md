# Testbench

A collection of reusable testing skills for coding agents. Each skill lives in its own folder so you can install one, try it on a real change and tune it independently.

| Skill | Use it when |
| --- | --- |
| [Test quality audit](skills/test-quality-audit/SKILL.md) | You want to know which important failures a green suite could miss. Start here for a read-only review. |
| [Edge case testing](skills/edge-case-testing/SKILL.md) | A limit, time window or state transition could behave differently at the boundary. |
| [Property-based testing](skills/property-based-testing/SKILL.md) | A rule should hold across many inputs and you want a small example that breaks it. |
| [Regression testing](skills/regression-testing/SKILL.md) | A specific bug has a fix and you want the same test to fail before it and pass afterwards. |
| [Contract testing](skills/contract-testing/SKILL.md) | Two components must agree on requests, responses, errors or events across versions. |
| [Mutation testing](skills/mutation-testing/SKILL.md) | You want evidence that a test will catch a plausible regression, or need to turn a surviving mutation into a useful test. |

## Try it in Codex

Install just the skill you need. Replace the final folder name to choose another one.

```text
Use $skill-installer to install https://github.com/nikomistar/testbench/tree/main/skills/test-quality-audit
```

### Start with a review

```text
Use $test-quality-audit on the tests for my latest change. Show the most
important failure they could miss, where the assertion falls short and
the smallest useful improvement. Leave files unchanged.
```

### Pick a follow-up

Adapt the examples to a single feature or package. To compare the skills on the same code, try the [bill splitting exercise](tests/evaluations.md#one-feature-five-testing-tasks).

```text
Use $edge-case-testing on the upload size limit. Check just below, at
and above the limit. Add missing tests for the response and whether
an upload is saved. Leave production code unchanged.
```

```text
Use $property-based-testing on our bill splitter. Each person's share
must be nonnegative and the shares must sum to the original amount.
Add a repeatable test and show the smallest failing input you find.
```

```text
Use $regression-testing on the duplicate receipt fix in this diff.
Replay a retry with the same event ID, then a second distinct event.
Add a test and compare the affected and fixed versions.
```

```text
Use $contract-testing to check the v1 client against the changed API.
Test a success and a validation error offline. Tell me which side
breaks, if either. Leave files unchanged.
```

```text
Use $mutation-testing to review this diff. Pick the highest-risk rule,
run one targeted mutation and show which test catches it. Leave my files unchanged.
```

```text
Use $mutation-testing on the receipt handler. Each event ID should produce
one receipt, even on retry. If a realistic fault survives, add a regression
test. Keep the production code unchanged and show the failing assertion.
```

## Mutation testing lab

The mutation testing skill uses the project's runner when available. Its optional [single-edit helper](skills/mutation-testing/references/probe.md) needs Python 3.9+ and trusted, self-contained test commands. It works on temporary copies of selected files. Those copies isolate edits, but commands still inherit host access.

For a larger JavaScript or TypeScript project, follow the [worked Vitest example](skills/mutation-testing/references/vitest.md). It runs one test file in an npm workspace with fresh dependencies and isolated caches while keeping local `.env` files out of the copy.

### See the difference

A shipping rule makes delivery free from 5,000 cents. Changing `>=` to `>` charges customers at exactly the cutoff. Two tests execute every line of the function body while missing that mistake.

| Shipping example | Body lines reached | Selected mutations detected |
| --- | ---: | ---: |
| Two guest orders at \$25 and \$60 | 3/3 | 2/6 |
| Same two orders, exact fee at \$25 | 3/3 | 3/6 |
| Add two cutoff tests and one member order | 3/3 | 6/6 |

At \$25, checking that the fee equals \$4.99 catches a \$1 overcharge that a positive-fee check accepts. No new input was needed. After adding the three cases, an extra fault outside the six still slips through. Run the [example](docs/mutation-testing/mutation_lab.py) to see why. It also shows how checking only the return status can miss duplicate receipts.

```sh
python3 docs/mutation-testing/mutation_lab.py --details
```

Read the [research guide (PDF)](docs/mutation-testing/mutation-testing-guide.pdf) or use the [prompts, pull request template and pilot log](docs/mutation-testing/mutation-playbook.md).

## Tune a skill

For local development, clone the collection and link the skills you want to tune. The loop skips existing installations, including symlinks. [Codex supports linked skill folders](https://developers.openai.com/codex/skills/).

```sh
git clone https://github.com/nikomistar/testbench.git
cd testbench
mkdir -p "$HOME/.agents/skills"
for name in test-quality-audit edge-case-testing property-based-testing \
            regression-testing contract-testing mutation-testing; do
  dest="$HOME/.agents/skills/$name"
  if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
    ln -s "$PWD/skills/$name" "$dest"
  fi
done
```

Each link follows edits to the checkout. Review incoming changes before updating it. If discovery does not refresh, restart Codex.

- Edit the chosen skill's `SKILL.md` to tune scope, defaults and how the agent handles uncertainty. Put project-specific choices in the request or the project's own instructions.
- Try a [behavioral evaluation](tests/evaluations.md) before and after a change. Record the observable difference that justified the edit.
- Run the dependency-free checks from the repository root. The Python tests cover the mutation lab and helper. The Node tests check the teaching fixture, including its deliberate defects.

```sh
python3 -m unittest discover -s tests -v
node --test tests/fixtures/split/split.test.mjs tests/test_split_fixture.mjs
```

To add another skill, create `skills/<skill-name>/SKILL.md` with matching frontmatter, give it a concrete evaluation, and add it to the table. Keep each skill usable when its directory is installed on its own.
