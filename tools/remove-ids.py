#!/usr/bin/env python3
"""
Remove identity attributes from a Maude module using Full Maude's 'rm ids' command.

It runs Full Maude 3.6 (the full-maude repository next to MFE's,
../../full-maude/fm36 from this directory) as a subprocess, sends the command
on stdin, and parses the output.

Process:
1. Extract the name of the last module in the input file
2. Run fm36/full-maude on the input file (loaded as Full Maude input)
3. Send "rm ids MODULE-NAME ." on stdin
4. Parse the transformed module from stdout, and join the kind variables
   that Full Maude 3.6 prints split ('X: [Nat ]' -> 'X:[Nat]')
5. Write the result to a new file with header comments

Usage: remove-ids.py <input-file.maude>
Output: <input-file-noids.maude>

The Maude binary is $MAUDE if set, otherwise the first maude on the PATH;
MAUDE_LIB is unset.
"""

import os
import subprocess
import sys
import re
from pathlib import Path

FM36 = Path(__file__).resolve().parent.parent.parent / 'full-maude' / 'fm36'


def extract_last_module_name(maude_file):
    """Extract the name of the last module in a Maude file."""
    with open(maude_file, 'r') as f:
        content = f.read()
    
    # Match fmod, mod, fth, th, view (functional module, system module, theories, views)
    module_pattern = r'^\s*(?:fmod|mod|fth|th|view)\s+([A-Z][A-Z0-9\-_]*)'
    matches = list(re.finditer(module_pattern, content, re.MULTILINE | re.IGNORECASE))
    
    if not matches:
        raise ValueError(f"No module found in {maude_file}")
    
    last_module = matches[-1].group(1)
    return last_module


def run_maude_rm_ids(maude_file, module_name):
    """
    Run Full Maude 3.6 on the file and execute 'rm ids MODULE-NAME .'
    Returns the output of Full Maude.

    The file is loaded as Full Maude input (Full Maude 3.6 reads Core Maude
    syntax without parentheses), so a 'set include BOOL off .' in it is
    honoured.  The Maude binary is $MAUDE, or the smc-ceta build.
    """
    full_maude = FM36 / 'full-maude'
    if not full_maude.exists():
        raise FileNotFoundError(f"Full Maude 3.6 launcher not found at {full_maude}")
    env = dict(os.environ)
    env.pop('MAUDE_LIB', None)
    try:
        result = subprocess.run(
            [str(full_maude), Path(maude_file).name],
            input=f"rm ids {module_name} .\nq\n",
            capture_output=True, text=True, timeout=120,
            cwd=Path(maude_file).resolve().parent, env=env)
    except subprocess.TimeoutExpired:
        raise RuntimeError("Maude command timed out")
    return result.stdout


def fix_kind_variables(text):
    """
    Full Maude 3.6 prints its output with printTokens, which separates all
    tokens: a variable of a kind comes out as 'X: [Nat ]', which Maude cannot
    read back.  Join it again as 'X:[Nat]'.
    """
    return re.sub(r'([^\s\[\]()]+:) \[([^\]]*)\]',
                  lambda m: m.group(1) + '[' + re.sub(r'\s+', '', m.group(2)) + ']', text)


def extract_transformed_module(output, module_name):
    """
    Extract the transformed module from Maude output.
    The module appears between the command echo and the next 'Maude>' prompt.
    """
    # Find the start of the module (after the rm ids command)
    # Look for the module declaration line
    module_start_pattern = rf'((?:fmod|mod|fth|th)\s+{re.escape(module_name)}\s+is)'
    
    match = re.search(module_start_pattern, output, re.MULTILINE | re.IGNORECASE)
    if not match:
        raise ValueError(f"Transformed module {module_name} not found in output")
    
    start_pos = match.start()
    
    # Find the end: look for 'endfm' or 'endm' or 'endfth' or 'endth' followed eventually by Maude>
    # Extract from module start to the closing statement
    rest = output[start_pos:]
    
    # Match the end of the module
    end_pattern = r'\n(endfm|endm|endfth|endth)\s*\n'
    end_match = re.search(end_pattern, rest, re.MULTILINE)
    
    if not end_match:
        raise ValueError("Could not find end of transformed module")
    
    end_pos = start_pos + end_match.end()
    module_text = output[start_pos:end_pos].strip()
    
    return module_text


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <input-file.maude>", file=sys.stderr)
        sys.exit(1)
    
    input_file = Path(sys.argv[1])
    
    if not input_file.exists():
        print(f"Error: File {input_file} not found", file=sys.stderr)
        sys.exit(1)
    
    # Generate output filename
    stem = input_file.stem
    output_file = input_file.with_name(f"{stem}-noids.maude")
    
    print(f"Processing {input_file}...")
    
    # Extract last module name
    try:
        module_name = extract_last_module_name(input_file)
        print(f"Found module: {module_name}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Run Maude transformation
    print("Running Full Maude 3.6...")
    try:
        output = run_maude_rm_ids(input_file, module_name)
    except (FileNotFoundError, RuntimeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Extract transformed module
    try:
        transformed = fix_kind_variables(extract_transformed_module(output, module_name))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        print("\n--- Maude output for debugging ---")
        print(output)
        sys.exit(1)
    
    # Write to output file with header
    with open(output_file, 'w') as f:
        f.write("set include BOOL off .\n\n")
        f.write(f"---- This file was automatically generated by remove-ids.py\n")
        f.write(f"---- Source: {input_file.name}\n")
        f.write(f"---- Module: {module_name}\n")
        f.write(f"---- Transformation: Full Maude 3.6 'rm ids' command (removes identity attributes)\n\n")
        f.write(transformed)
        f.write('\n')
    
    print(f"✓ Transformed module written to {output_file}")


if __name__ == '__main__':
    main()
