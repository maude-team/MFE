# MFE - The Maude Formal Environment

The *Maude Formal Environment* (MFE) is an executable and highly extensible software infrastructure within which a user can interact with several tools to mechanically verify properties of [Maude](http://maude.cs.illinois.edu) specifications. In MFE, tools can interoperate to discharge proof obligations of different nature without switching between different tool environments. The integration of different tools inside MFE's common environment presents the user with a consistent user interface, a mechanism to keep track of pending proof obligations, and allows the execution of several instances of each tool, among other features.

## Versions

| Component | Version |
|---|---|
| MFE | 3.1, on Full Maude 3.6 |
| CRC, Church-Rosser Checker | 3t (Feb 14 2026) |
| ChC, Coherence Checker | 3t (Feb 14 2026) |
| SCC, Sufficient Completeness Checker | 2b (Feb 14 2026) |
| MTA, Maude Termination Assistant | 0.2 (Feb 21 2018), Gutiérrez, Meseguer, Skeirik |

The banners printed at start-up give the same versions. MTT (the Maude Termination Tool) is in the sources but disabled: it needs a hook to connect with external tools that is being replaced, and it will connect to them through the Python bindings.

## Requirements

* **Full Maude 3.6**, from the [full-maude](https://github.com/maude-team/full-maude) repository, checked out next to this one: MFE loads `../full-maude/fm36/full-maude36.maude` (relative to `src/`, `../../full-maude/...`). Full Maude 3.6 reads its input with the standard-stream and file APIs, so modules and commands need **no enclosing parentheses** (parenthesized input is still accepted).
* **Maude 3.6** (or a recent experimental version). The SCC needs a Maude binary with the CETA emptiness hook (`test-emptiness`); without it, the other tools work and the SCC says that the hook is missing.

## Running

```sh
./mfe [file ...]
```

loads the given files and reads commands from the terminal, at the `MFE>` prompt. The Maude binary is `$MAUDE`, or the first `maude` on the `PATH`. Without the script: `maude -allow-files -allow-dir src/mfe.maude src/start.maude`.

Besides Full Maude's commands, MFE has

* `select tool T .` (T is CRC, ChC, SCC or MTA), `which tool .`, `show tools .`, `show global state .`, `MFE help .`;
* the commands of the current tool, for instance

```
MFE> load examples/scc/nat-presburger-sc.maude
MFE> select tool SCC .
MFE> scc NAT-PRESBURGER-0 .
MFE> select tool CRC .
MFE> check Church-Rosser NAT-PRESBURGER-0 .
MFE> select tool MTA .
MFE> check-AvCrpo NAT-PRESBURGER-0 .
```

The SCC can also be run without the rest of MFE, with `src/SCC/scc [file ...]` (command `scc M .`).

## Layout

| Path | What it is |
|---|---|
| `mfe` | Launcher |
| `src/mfe.maude`, `src/start.maude` | MFE: the controller (the MFE object is Full Maude's database object) and the tools' brokers; `start.maude` starts it |
| `src/lib/` | Utilities used by the tools: `mfe-prelude.maude` (tuples and views that Full Maude 3.6 no longer defines) and `narrowing.maude` (the narrowing library of Full Maude 3.5, used by the CRC and the ChC, with its modules renamed `NS-...`) |
| `src/CRChC/crchc.maude` | Church-Rosser and coherence checkers |
| `src/SCC/` | Sufficient completeness checker: `scc-checker.maude` (the checker), `scc-covered-case.maude` (the restrictions it covers), `scc-mfe.maude` (its MFE part), `scc.maude` and `scc` (the checker on its own) |
| `src/MTA/` | Maude Termination Assistant: its checks (`acrpo.maude`, `poly.maude` and auxiliary files, from MTA 0.2) and `mta.maude` |
| `src/MTT/` | Maude Termination Tool (disabled, see Versions) |
| `examples/` | Examples; `examples/scc/` has the hierarchical sufficient completeness specifications (`*-sc.maude`) |
| `tests/` | Regression tests (`tests/run-tests.py`): `scc/`, `crc/`, `chc/` and `mta/` |
| `tools/` | `check-scc-crc.py` (SCC and CRC on a module of a file) and `remove-ids.py` (Full Maude's `rm ids` on a module) |
| `docs/` | Notes: the hierarchical method of Meseguer and Skeirik (WRLA 2022), identity removal |
| `bug-reports/` | Bug reports on the tools MFE depends on |

## Tests

```sh
tests/run-tests.py             # all the tests
tests/run-tests.py tests/scc   # those of one tool
tests/run-tests.py -u          # regenerate the expected outputs
```

Each test `NAME.fm` is MFE input, run with `mfe`; `NAME.expected` is its expected output, without banner and prompts.

## Papers on the MFE
 * F. Durán, C. Rocha, J. M. Álvarez: *Tool Interoperability in the Maude Formal Environment*. CALCO 2011. Lecture Notes in Computer Science, 2011, Volume 6859/2011, 400-406, DOI: 10.1007/978-3-642-22944-2_30
 * F. Durán, C. Rocha, J. M. Álvarez: *Towards a Maude Formal Environment. Formal Modeling: Actors, Open Systems, Biological Systems*. Lecture Notes in Computer Science, 2011, Volume 7000/2011, 329-351, DOI: 10.1007/978-3-642-24933-4_17.

The documentation of earlier versions is in the [Wiki section](https://github.com/maude-team/MFE/wiki).
