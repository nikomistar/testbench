# Choosing and tuning a run

Inspect the project's scripts, lockfile and runner version. Use an existing fast test target. A new framework or CI dependency is a separate adoption decision. These examples assume the named tools are already installed and configured. Substitute actual project paths and confirm nonempty selection.

| Project | Targeted starting point | Verify |
| --- | --- | --- |
| JavaScript or TypeScript | [StrykerJS](https://stryker-mutator.io/docs/stryker-js/incremental/) with `npx stryker run --incremental --force --mutate src/fees.ts` | Local binary available, runner plugin supports the required test reporting, fresh results for this file. |
| Python | [mutmut](https://mutmut.readthedocs.io/en/latest/) with `mutmut run "fees.shipping_fee*"` | Confirm the mutant name pattern and pytest discovery. Avoid applying mutants in the source checkout. |
| JVM with Maven | [PIT](https://pitest.org/quickstart/maven/) with `mvn test-compile org.pitest:pitest-maven:mutationCoverage` | Inspect `targetClasses` and `targetTests` first. Without filters the goal may cover the whole project. |
| C# | [Stryker.NET](https://stryker-mutator.io/docs/stryker-net/configuration/) with `dotnet stryker --mutate "**/ShippingFee.cs"` | Run from the relevant test project and verify the source glob. |
| Rust | [cargo-mutants](https://mutants.rs/in-diff.html) with `cargo mutants --in-diff changes.diff` | Generate the diff against the agreed base. Inspect any pending edits and untracked files separately. |

If a JavaScript project uses Vitest without Stryker, try [one isolated Vitest mutation](vitest.md) before adding a new dependency.

## Three independent choices

1. **Where to mutate.** A PR diff reduces scope. Test-only edits, dependency upgrades and shared fixtures can change protection for code outside the diff. Fall back to the affected package when mapping is uncertain.
2. **Which tests to run.** Prefer coverage-based selection when reliable. Inspect setup-time code, shared state and filters. Recheck important survivors against a broader suite within budget.
3. **What to reuse.** Record tool, configuration, test selection and cache provenance. Refresh after shared setup, environment, dependency or runner changes the cache cannot see. Schedule an occasional fresh package run to detect drift.

## Interpret the denominator

For example, [Stryker](https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/) includes timeouts in detections and uncovered cases in valid mutants. With 80 kills, 5 timeouts, 10 survivors and 5 uncovered, the overall score is 85/100. Its covered-code score is 85/95. Only 80 produced failing tests. Other tools can count differently. Report a missing denominator as no result.

## Tune an advisory pilot

Start with one package and a named maintainer. A possible trial is ten eligible changes or two weeks, a five-minute PR budget, up to three distinct findings per change and a fresh weekly run. Track completed jobs, reviewer time, incremental CI delay and findings that lead to accepted behavior tests or confirmed defects. Record unresolved cases separately. Review one known historical regression when available. Expand where the evidence justifies the cost. Agree on exceptions and ownership before making any check blocking.
