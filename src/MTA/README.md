# MTA, the Maude Termination Assistant

R. Gutiérrez, J. Meseguer, S. Skeirik. *The Maude Termination Assistant*. Pre-proceedings
of WRLA 2018 (`MTA-WRLA2018.pdf`). Version v0.2, Feb. 21st 2018 (archive dated Feb 13th 2019).

The tool's page, <https://maude.cs.illinois.edu/tools/mta/>, still exists, but its archive
`mta.tar.gz` gives 404 since the Maude site moved; the archive saved by the Wayback Machine
on Aug 18th 2024
(`https://web.archive.org/web/20240818011501id_/https://maude.cs.illinois.edu/tools/mta/mta.tar.gz`)
is the origin of these files (it is in the history of this repository, unchanged, in the
commit that added them).

## In MFE

MTA is a tool of MFE, on Full Maude 3.6. Its checks (`acrpo.maude`, `poly.maude`,
`substitution.maude`, `prelude-aux.maude`, `vs-wf-check.maude`) are those of the archive,
with these changes:

- they import Full Maude 3.6's modules, and MFE's `lib/narrowing.maude` (`NS-...`), in
  place of those of Full Maude 2.7, which the archive included;
- the pair of an operator name and a type list is `qtl(Q, TL)` (it was `(Q, TL)`, which
  clashes with Full Maude 3.6's pairs), the nonempty term sets are Full Maude's
  `TermNeSet`, the map of strings is `MAP{String,String}` itself, `unwrap` in `poly.maude`
  is `unwrapPoly`, and `NZNAT-AC` imports `TRUTH-VALUE`, so that MTA can be loaded with
  the rest of MFE without clashes;
- the user interface (a Full Maude 2.7 loop) is replaced by MFE's: `mta.maude` defines the
  commands and the checks, and `MFE-MTA` in `../mfe.maude` the tool.

Usage, in MFE:

```
MFE> load foo.maude
MFE> select tool MTA .
MFE> check-AvCrpo FOO .
MFE> check-poly FOO .
```

The tests of the archive are in `tests/mta` (all of them give the results of the original
MTA, except `poly/idem-semigroup.maude`, a theory with equations, on which Full Maude 3.6
hangs; see Full Maude's `fm36/bug-reports/theory-with-statements-hangs`).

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
