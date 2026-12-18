"""Run one controlled edit in copies of explicitly selected files. Python 3.9+.

This isolates file edits only. The test process must be trusted. It inherits
the environment and system access of the caller. See references/probe.md.
"""
import argparse
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time


def read_inputs(paths):
    """Freeze current file contents once, including unsaved-to-Git changes."""
    files = {}
    for path in paths:
        if path.is_absolute() or ".." in path.parts or ".git" in path.parts:
            raise ValueError(f"Use a relative project file: {path}")
        if any(p.is_symlink() for p in (path, *path.parents)) or not path.is_file():
            raise ValueError(f"Expected a regular file with no symlinks: {path}")
        files[path] = (path.read_bytes(), path.stat().st_mode & 0o777)
    return files


def trial(label, files, command, timeout):
    print(f"\n--- {label} ---", flush=True)
    start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="testbench-") as folder:
        root = Path(folder).resolve()
        for rel, (data, mode) in files.items():
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as handle:
                handle.write(data)
            target.chmod(mode)
        # Invoke the supplied command directly in a fresh directory.
        process = subprocess.Popen(
            command, cwd=root, env={**os.environ, "PWD": str(root)},
            stdin=subprocess.DEVNULL, start_new_session=(os.name == "posix"),
        )
        try:
            status = process.wait(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            try:
                if os.name == "posix":
                    os.killpg(process.pid, signal.SIGKILL)
                else:
                    process.kill()
            except ProcessLookupError:
                pass
            process.wait()
            if isinstance(exc, KeyboardInterrupt):
                raise
            status = None
    outcome = "timeout" if status is None else f"exit {status}"
    print(f"{label}: {outcome} ({time.monotonic() - start:.2f}s)", flush=True)
    return status


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="relative file to mutate")
    parser.add_argument("--include", type=Path, action="append", required=True,
                        help="relative test or dependency file, repeat for each file")
    parser.add_argument("--old", required=True, help="unique UTF-8 source fragment")
    parser.add_argument("--new", required=True, help="replacement, can be empty")
    parser.add_argument("--timeout", type=float, default=60, help="seconds per command")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- command and arguments")
    args = parser.parse_args(argv)
    if args.command[:1] != ["--"] or len(args.command) < 2:
        parser.error("Supply a trusted local test command after --")
    if not args.old or args.old == args.new:
        parser.error("Provide a nonempty original fragment and a different replacement")
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be positive and finite")

    try:
        original = read_inputs([args.source, *args.include])
        data, mode = original[args.source]
        old = args.old.encode()
        index = data.find(old)
        if index < 0 or data.find(old, index + 1) >= 0:
            parser.error("The original fragment must match exactly once")
        changed = dict(original)
        changed[args.source] = (data.replace(old, args.new.encode(), 1), mode)
        command = args.command[1:]
        if trial("baseline", original, command, args.timeout) != 0:
            print("Inconclusive baseline. No mutant executed.")
            return 2
        result = trial("mutant", changed, command, args.timeout)
        replay = trial("replay", original, command, args.timeout)
        if replay != 0 or result is None or result < 0:
            print("Inconclusive comparison. Check the command logs.")
            return 2
        print("Inspect collection, code paths and failure details before classifying.")
        return 1 if result else 0
    except (ValueError, OSError) as exc:
        print(f"Probe could not complete: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
