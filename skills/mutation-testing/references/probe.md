# Try one edit without a mutation framework

Use this fallback for a small self-contained set of files when Python 3.9+ is available. The helper runs a trusted test command in three fresh temporary directories. It copies only named regular files from the current working directory. It applies one exact UTF-8 replacement to the middle copy. Pending local edits are included through the selected files' current contents.

**Isolation boundary.** Disposable file copies do not sandbox code. Commands inherit environment variables and host access. Review the code and command first. Use local fixtures, no secrets and no network or live services. Avoid absolute project paths, editable installs, inherited module paths, shared caches, watchers and detached workers. If a project needs a full dependency tree, prefer its configured runner in an isolated environment.

## When the test needs a JavaScript workspace

If Vitest needs a root config, path aliases or sibling packages, follow [the worked Vitest example](vitest.md). It copies current sources without `.env*` files, installs locked dependencies inside the copy and isolates npm, Vite and test caches. It shows the exact failure and replay for one boundary edit.

## Small Python example

Run from the target package. Replace `$SKILL_DIR` with the installed skill directory, and substitute real files and the trusted command for that project. Add `--include` once for each required file. Directories, parent traversal and symlinks are rejected.

```sh
python3 "$SKILL_DIR/scripts/probe.py" \
  --source fees.py --include test_fees.py \
  --old 'cents >= 5000' --new 'cents > 5000' \
  --timeout 30 -- python3 -B -m unittest -v test_fees
```

The default limit is 60 seconds per command. Set it within the remaining budget for three runs. The test command runs directly without shell expansion. For repeated fragments include enough surrounding text to identify exactly one location. You can use an empty replacement for a deletion.

## Read the logs

| Helper exit | Observation | What to verify |
| --- | --- | --- |
| 0 | All three commands exited zero. | Confirm tests ran against the copied file. A zero-test run gives no evidence. Check reachability before calling a survivor. |
| 1 | The mutant command exited with a positive status. Both original runs exited zero. | Look for the expected failing test and assertion. Syntax errors and missing imports can also produce this result. |
| 2 | Input, execution, baseline, timeout, signal or replay problem. | Fix the experiment or report the limitation. |

The helper never assigns kills or calculates a score. A nonzero mutant exit only establishes a process-level difference. When improving a test, rerun with the same edit and the proposed test in the included files. Run the broader suite separately on the original code.
