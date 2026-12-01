# Removing identity attributes

`tools/remove-ids.py` runs Full Maude's `rm ids` command on the last module of a file
and writes the result to `<file>-noids.maude`.

```bash
tools/remove-ids.py <input-file.maude>
```

## How it works

1. Takes the name of the last module in the input file.
2. Runs Full Maude 3.6 (`../full-maude/fm36/full-maude`, from the repository next to MFE's) on the file,
   which Full Maude 3.6 reads as its own input (Core Maude syntax, no parentheses), so
   a `set include BOOL off .` in the file is honoured.
3. Sends `rm ids MODULE .` on standard input.
4. Takes the module from the output. Full Maude 3.6 prints with `printTokens`, which
   separates all tokens, so kind variables come out as `X: [Nat ]`; the script joins
   them again (`X:[Nat]`) so that Maude can read the file.
5. Writes the module, preceded by `set include BOOL off .` (the module is flat and
   already contains what it imported).

The Maude binary is `$MAUDE`, or the first `maude` on the `PATH`; `MAUDE_LIB` is
unset.

## Limitations of Full Maude 3.6 that matter here

See `KNOWN-ISSUES.md` in Full Maude 3.6. In short: a variable declared on the fly in
the lefthand side cannot be used without its sort in a condition.

## History

A version through the Python bindings, with Full Maude 3.5.1 at the metalevel
(`removeIds`), was retired in November 2026: the bindings embed an older Maude, which
cannot load Full Maude 3.6 (it uses `_` wildcards). The previous version of
`remove-ids.py` used Full Maude 4.
