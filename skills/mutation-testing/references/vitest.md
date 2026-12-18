# One Vitest mutation in an npm workspace

Use this example when the test needs workspace packages, path aliases or Vite transforms. It uses the project's locked dependencies and runs one test file in a disposable copy. No mutation framework is required.

## Pick the rule and the target

Suppose the checkout policy promises free shipping from 5,000 cents and a 499-cent fee below that. The root has `package.json`, `package-lock.json`, `vitest.config.ts` and npm workspaces under `packages/`. Vitest is a root dev dependency. The `@pricing` alias resolves to `packages/pricing/src` relative to the config.

```ts
// packages/pricing/src/shipping.ts
export function shippingFee(cents: number) {
  return cents >= 5000 ? 0 : 499
}
```

```ts
// packages/pricing/test/shipping.test.ts
import { expect, it } from 'vitest'
import { shippingFee } from '@pricing/shipping'

it('charges below the threshold', () => expect(shippingFee(4999)).toBe(499))
it('ships free at 5000 cents', () => expect(shippingFee(5000)).toBe(0))
```

The edit changes `>=` to `>`. Predict the result first. Only the 5,000-cent order should switch from free to 499 cents.

## Prepare the copy

Run the Bash block from the workspace root on macOS or Linux with Node, npm and rsync. Adapt the copy list and test path to the actual repo. Include shared packages, tsconfig files and setup modules the test imports. Review the selected trees for other credentials. The example needs public registry packages and no install scripts.

Check the config, aliases, plugins, setup and lockfile for absolute paths, external links, custom `envDir`, dotenv loaders or live services. Resolve them inside the copy or stop. Use a trusted Node installation outside the checkout. File copies and a clean environment do not sandbox a test process.

Here is the example's root config. In your project, keep the existing aliases and setup. The `PROBE_VITE_CACHE` variable works only when the config reads it. If your config uses a shared cache, redirect its top-level `cacheDir` **in the copy only**, before starting Vitest. With the default path, Vite uses the copy's own `node_modules/.vite`. Vitest's `--no-cache` disables its test results cache.

```ts
// vitest.config.ts
import { defineConfig } from 'vitest/config'
import { fileURLToPath } from 'node:url'
export default defineConfig({
  cacheDir: process.env.PROBE_VITE_CACHE,
  resolve: {
    alias: { '@pricing': fileURLToPath(new URL('./packages/pricing/src', import.meta.url)) }
  },
  test: { environment: "node" },
})
```

## Run the comparison

The copy skips `.env`, `.env.local`, `.env.test` and other dotfiles, including `.npmrc`, at any depth. The clean environment drops inherited tokens, `NODE_OPTIONS` and `NODE_PATH`. If the test needs a flag, pass a reviewed synthetic value explicitly. The example installs once in the copy, then starts a new Vitest process for each phase. Only installation needs registry access.

```bash
(
  set -eu
  repo=$(pwd -P)
  bin=$(dirname "$(command -v node)")
  tmp=$(mktemp -d /tmp/testbench-vitest.XXXXXXXX)
  trap 'rm -rf -- "$tmp"' EXIT
  mkdir -p "$tmp/project" "$tmp/home" "$tmp/install"

  # Copy current files, including pending edits. Skip dotfiles at every depth.
  # -rt skips symlinks. Do not add -L or link the checkout's node_modules.
  rsync -rt --exclude='.env*' --exclude='.*' --exclude=node_modules \
    --exclude=dist --exclude=coverage --exclude=build \
    package.json package-lock.json vitest.config.ts packages "$tmp/project/"
  cd "$tmp/project"
  test -z "$(find . \( -name '.env*' -o -name node_modules -o -type l \) -print -quit)"

  isolated() {
    env -i PATH="$bin:/usr/bin:/bin" HOME="$tmp/home" CI=1 \
      TMPDIR="$tmp/install" npm_config_cache="$tmp/npm" \
      XDG_CACHE_HOME="$tmp/cache" "$@"
  }
  isolated npm ci --include=dev --ignore-scripts --no-audit --no-fund
  # If needed, adjust only the copied config's cacheDir here.
  test -x ./node_modules/.bin/vitest

  src=packages/pricing/src/shipping.ts
  spec=packages/pricing/test/shipping.test.ts
  cp "$src" "$tmp/original.ts"
  cp "$spec" "$tmp/original.test.ts"
  run_case() {
    echo "=== $1 ==="
    mkdir -p "$tmp/$1/temp" || return 2
    isolated TMPDIR="$tmp/$1/temp" XDG_CACHE_HOME="$tmp/$1/cache" \
      PROBE_VITE_CACHE="$tmp/$1/vite" ./node_modules/.bin/vitest run \
      --config vitest.config.ts --no-cache --reporter=verbose "$spec"
  }

  run_case baseline
  isolated node - "$src" <<'JS'
const fs = require('node:fs')
const file = process.argv[2]
const input = fs.readFileSync(file, 'utf8')
const parts = input.split('cents >= 5000')
if (parts.length !== 2) throw Error('Expected one matching cutoff')
fs.writeFileSync(file, parts.join('cents > 5000'))
JS
  result=0
  run_case mutant || result=$?
  cp "$tmp/original.ts" "$src"
  run_case replay
  cmp "$tmp/original.test.ts" "$spec"
  cmp "$tmp/original.ts" "$repo/$src"
  cmp "$tmp/original.test.ts" "$repo/$spec"
  echo "Mutant exit $result. Inspect the assertion before classifying."
)
```

## Read the three runs

| Phase | Expected evidence |
| --- | --- |
| Baseline | Both named tests run and pass in the copy. |
| Mutant | Only `ships free at 5000 cents` fails. Expected 0, received 499. |
| Replay | Both tests pass again on the restored source. |

Observed on a sample npm workspace with Node 24, Vitest 4.1.12 and Vite 7.3.7. The script prints the mutant exit for inspection. Its own exit status does not classify a mutation.

Confirm both tests ran in every phase. A nonzero exit alone proves nothing about the rule. A missing import, empty selection, skipped target, timeout or failed replay makes the comparison inconclusive. If both tests stay green, check the resolved import and test selection before calling a survivor. If the cutoff test was missing, propose it in the copy and repeat the same comparison.

Keep only sanitized results or an authorized test patch. The subshell removes its temporary tree on exit. Compare the original checkout with its starting state, including pending edits.

For a different package manager, use its locked install and redirect its store and caches into scratch space. If the project requires private credentials, lifecycle scripts or an unavailable dependency, use an approved isolated build environment or report the unmet prerequisite. Never borrow a live checkout's dependency tree or copy its environment files.

[Vitest cache](https://vitest.dev/config/cache) · [Vite cacheDir](https://vite.dev/config/shared-options.html#cachedir) · [Vite environment loading](https://vite.dev/guide/env-and-mode) · [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
