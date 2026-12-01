#!/usr/bin/env python3
"""
Regression tests of MFE.

Each test is a file NAME.fm of MFE input (modules, load and tool commands)
under this directory (scc/, mta/, ...); its expected output is NAME.expected.
The test is run with the launcher ../mfe, from the directory of the test
(load NAME.fm, then quit), and its output is normalized (no banner, prompts,
final "Bye." or configuration) before comparing.

Usage:
    run-tests.py [-u] [-t SECONDS] [PATH ...]

    PATH      test files or directories (default: all the tests)
    -u        write NAME.expected from the current output instead of comparing
    -t        timeout per test (default 300 s)

The Maude binary is $MAUDE (default: the first maude on the PATH); the SCC
tests need a Maude with the CETA emptiness hook.
"""

import argparse
import difflib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MFE = HERE.parent / 'mfe'

# lines of the banner
BANNER = re.compile(r'^\s*(Full Maude \d|The Maude Formal Environment|Church-Rosser Checker'
                    r'|Coherence Checker|Sufficient Completeness Checker'
                    r'|Maude Termination Assistant)')


def normalize(out):
    lines = []
    for line in out.splitlines():
        line = re.sub(r'^(MFE> |> )+', '', line)
        line = re.sub(r'^(MFE>|>)$', '', line)
        if BANNER.match(line) or line == 'Bye.' or line.startswith('result Configuration'):
            continue
        if line.strip() == '':
            continue
        lines.append(line.rstrip())
    return '\n'.join(lines) + '\n'


def run(test, timeout):
    proc = subprocess.run([str(MFE)], input=f"load {test.name}\nq\n", capture_output=True,
                          text=True, cwd=test.parent, timeout=timeout)
    return normalize(proc.stdout + proc.stderr)


def collect(paths):
    tests = []
    for p in paths or [HERE]:
        p = Path(p).resolve()
        tests += sorted(p.rglob('*.fm')) if p.is_dir() else [p]
    return tests


def main():
    ap = argparse.ArgumentParser(description='Regression tests of MFE.')
    ap.add_argument('paths', nargs='*')
    ap.add_argument('-u', '--update', action='store_true')
    ap.add_argument('-t', '--timeout', type=int, default=300)
    args = ap.parse_args()
    tests = collect(args.paths)
    failed = []
    for test in tests:
        name = test.relative_to(HERE)
        expected_file = test.with_suffix('.expected')
        try:
            out = run(test, args.timeout)
        except subprocess.TimeoutExpired:
            print(f"TIMEOUT {name}")
            failed.append(name)
            continue
        if args.update:
            expected_file.write_text(out)
            print(f"written {expected_file.relative_to(HERE)}")
            continue
        if not expected_file.exists():
            print(f"MISSING {expected_file.relative_to(HERE)}")
            failed.append(name)
            continue
        expected = expected_file.read_text()
        if out == expected:
            print(f"ok      {name}")
        else:
            print(f"FAIL    {name}")
            sys.stdout.writelines(difflib.unified_diff(
                expected.splitlines(True), out.splitlines(True),
                fromfile=str(expected_file.relative_to(HERE)), tofile='output'))
            failed.append(name)
    if not args.update:
        print(f"\n{len(tests) - len(failed)} of {len(tests)} tests passed")
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
