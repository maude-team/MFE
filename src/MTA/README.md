# MTA, the Maude Termination Assistant

R. Gutiérrez, J. Meseguer, S. Skeirik. *The Maude Termination Assistant*. Pre-proceedings
of WRLA 2018 (`MTA-WRLA2018.pdf`). Version v0.2, Feb. 21st 2018 (archive dated Feb 13th 2019).

The tool's page, <https://maude.cs.illinois.edu/tools/mta/>, still exists, but its archive
`mta.tar.gz` gives 404 since the Maude site moved; this copy is the archive saved by the
Wayback Machine on Aug 18th 2024
(`https://web.archive.org/web/20240818011501id_/https://maude.cs.illinois.edu/tools/mta/mta.tar.gz`),
unpacked, unchanged. It runs with Maude 3.5.1 and alpha166 (with `MAUDE_LIB` unset).

Usage: load the module, then the tool, then check (a Full Maude command):

```
load foo.maude
load mta.maude
(check-AvCrpo FOO .)
```

The precedence is the number in each operator's `metadata` (`metadata "3"`, with an optional
`lex(2 1)` status, written without a space before the parenthesis). What `acrpo.maude` does
with it, as far as the order is concerned:

- `ctor` plays no part: the precedence is the numbers alone (`fromOpDeclToNatOpDecl`), an
  operator without metadata gets 0.
- Operators are sorted by number, and each is put above all those before it in the sorted
  list (`constrWrapEqs`, `constrSmallerEqs`): equal numbers are broken by that order, so the
  precedence is total.
- A symbol is its operator name (the wrapper `(f,_)`): all the overloads of a name are one
  symbol, whatever their kinds.
- Identities are turned into rules first; `A` or `C` operators are compared as `AC` (AvC-RPO).
