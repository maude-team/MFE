#!/usr/bin/env python3
"""
Run the Sufficient Completeness Checker (SCC) and the Church-Rosser Checker
(CRC) of MFE on a module of a Maude specification.

The file is loaded in MFE (../mfe), and then

    select tool SCC .
    scc MODULE .
    select tool CRC .
    check Church-Rosser MODULE .

The Maude binary is --maude, or $MAUDE, or the first maude on the PATH; the
SCC needs a Maude with the CETA emptiness hook.

Usage:
    check-scc-crc.py FILE [MODULE] [--tool scc|crc|both] [--maude PATH]
                     [--timeout SECONDS]

MODULE is by default the last module of the file.
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

MFE = Path(__file__).resolve().parent.parent / 'mfe'
BANNER = re.compile(r'^\s*(Full Maude \d|The Maude Formal Environment|Church-Rosser Checker'
                    r'|Coherence Checker|Sufficient Completeness Checker'
                    r'|Maude Termination Assistant)')


def last_module(spec):
    names = re.findall(r'^\s*(?:fmod|mod|fth|th|omod|smod)\s+([A-Za-z][A-Za-z0-9\-_]*)',
                       Path(spec).read_text(), re.M)
    if not names:
        raise ValueError(f"no module found in {spec}")
    return names[-1]


def commands(tool, module):
    cmds = []
    if tool in ('scc', 'both'):
        cmds += ['select tool SCC .', f'scc {module} .']
    if tool in ('crc', 'both'):
        cmds += ['select tool CRC .', f'check Church-Rosser {module} .']
    return cmds


def run_mfe(spec, cmds, maude, timeout):
    env = dict(os.environ)
    if maude:
        env['MAUDE'] = maude
    spec = Path(spec).resolve()
    proc = subprocess.run([str(MFE), spec.name], input='\n'.join(cmds + ['q']) + '\n',
                          capture_output=True, text=True, cwd=spec.parent, env=env,
                          timeout=timeout)
    lines = []
    for line in (proc.stdout + proc.stderr).splitlines():
        line = re.sub(r'^(MFE> |> )+', '', line)
        if (not line.strip() or BANNER.match(line) or line == 'Bye.'
                or line.startswith('result Configuration') or line.startswith('Introduced module')):
            continue
        lines.append(line.rstrip())
    return '\n'.join(lines) + '\n'


def main():
    ap = argparse.ArgumentParser(description='Run the SCC and the CRC of MFE on a module.')
    ap.add_argument('spec')
    ap.add_argument('module', nargs='?')
    ap.add_argument('--tool', choices=('scc', 'crc', 'both'), default='both')
    ap.add_argument('--maude')
    ap.add_argument('--timeout', type=float, default=300)
    args = ap.parse_args()
    try:
        module = args.module or last_module(args.spec)
        sys.stdout.write(run_mfe(args.spec, commands(args.tool, module), args.maude, args.timeout))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
