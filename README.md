# Testbench

A collection of reusable testing skills for coding agents. Each skill lives in its own folder so you can install one, try it on a real change and tune it independently.

| Skill | Use it when |
| --- | --- |
| [Mutation testing](skills/mutation-testing/SKILL.md) | You want evidence that a test will catch a plausible regression, or need to turn a surviving mutation into a useful test. |

## Try it in Codex

Ask Codex to install the skill from this repository.

```text
Use $skill-installer to install https://github.com/nikomistar/testbench/tree/main/skills/mutation-testing
```

Then try one of these requests in a project.

```text
Use $mutation-testing to review this diff. Pick the highest-risk rule,
run one targeted mutation and show which test catches it. Leave my files unchanged.
```

```text
Use $mutation-testing on the receipt handler. Each event ID should produce
one receipt, even on retry. If a realistic fault survives, add a regression
test. Keep the production code unchanged and show the failing assertion.
```

The skill uses the project's runner when available. Its optional [single-edit helper](skills/mutation-testing/references/probe.md) needs Python 3.9+ and trusted, self-contained test commands. It works on temporary copies of selected files. Those copies isolate edits, but commands still inherit host access.

For a larger JavaScript or TypeScript project, follow the [worked Vitest example](skills/mutation-testing/references/vitest.md). It runs one test file in an npm workspace with fresh dependencies and isolated caches while keeping local `.env` files out of the copy.

## See the difference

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

For local development, clone the collection and link the skill from the repository root. Use this option with an empty destination so you have a single installation. [Codex supports linked skill folders](https://developers.openai.com/codex/skills/).

```sh
git clone https://github.com/nikomistar/testbench.git
cd testbench
mkdir -p "$HOME/.agents/skills"
dest="$HOME/.agents/skills/mutation-testing"
if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
  ln -s "$PWD/skills/mutation-testing" "$dest"
fi
```

The link follows edits to the checkout. Review incoming changes before updating it. If discovery does not refresh, restart Codex.

- Edit [SKILL.md](skills/mutation-testing/SKILL.md) to tune scope, defaults and how the agent handles uncertainty. Put project-specific choices in the request or the project's own instructions.
- Try a [behavioral evaluation](tests/evaluations.md) before and after a change. Record the observable difference that justified the edit.
- Run the dependency-free checks from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

To add another skill, create `skills/<skill-name>/SKILL.md` with matching frontmatter, give it a concrete evaluation, and add it to the table. Keep each skill usable when its directory is installed on its own.
