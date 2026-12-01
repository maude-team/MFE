# libceta crash on AC tree automata

**Status (2026-12-01):** root cause found, fixed and tested; reported to Rubén
(fadoss/ceta), who will fix it upstream. The fix is `fix-zero_complement-overflow-and-empty-vector-access.patch`
(against fadoss/ceta `e0c231a`), with `posidx[dim]` as Rubén prefers.

**Installed (2026-12-01):** the patched `libceta.dylib` and `libceta.a` are in
`/opt/homebrew/lib`; the originals are kept there as `libceta.*.bak-20261028`. To undo:
`cd /opt/homebrew/lib && mv libceta.dylib.bak-20261028 libceta.dylib && mv libceta.a.bak-20261028 libceta.a`.

## Symptom

`test-emptiness` (the `CetaSymbol` hook) traps with EXC_BREAKPOINT / SIGTRAP (exit 133)
in `ceta::intersect(const linear_set_group&, const linear_set_group&)` on tree automata
with an AC symbol. This is what SCC builds for, e.g., `NAT-PRESBURGER-0`. Inside a full
MFE session the crash was nondeterministic. `ceta-ac-crash.maude` reproduces it on every
run, with only the CETA hook (no SCC or MFE).

Backtrace (all frames inside libceta except the hook):
`test_emptiness` → `subset_constructor_impl::work` → `semilinear_ac_impl_t::explore` →
`complement(semilinear_set)` → `complement(linear_set_group)` / `intersect(...)`.

## Root cause: two bugs in libceta (`ceta/sls.cc`)

1. **Stack buffer overflow in `zero_complement`** (found with AddressSanitizer):

   ```cpp
   size_t posidx[dim-1];
   ```

   The loops that follow store up to `dim` indices: positive periods among the first
   `np` columns, plus the nonzero columns in `[np, dim)`. With `dim == 1` the array has
   length 0. The write past its end corrupts the stack, which explains the
   nondeterminism.

2. **`&v[0]` on empty vectors.** With `dim == 0`, `intersect` calls
   `make_linear_transform(dim, xnp, &ix[0], ...)` on an empty constant vector. The
   hardened libc++ in current Xcode checks `operator[]` even in release builds and
   traps (`brk #1`). That is the original crash site.

## Fix

- `posidx` gets `dim` entries: `size_t posidx[dim];` (Rubén's choice; a first version of
  the fix used `vector<size_t>(dim)`). It is not among the zero-length arrays below:
  `zero_complement` is not reached with `dim == 0` in these tests.
- Every `&v[0]` becomes `v.data()` (sls.cc, ac_parser.hh, parikh.hh; 15 places).

Left as is: UBSan still reports zero-length variable-length arrays (`int a[0]` when
`dim == 0`) in `ldsolver.cc`, `matrix.hh` and `sls.cc`. These are undefined behaviour in
C++, but harmless with clang. They would go away by replacing the VLAs with vectors.

## Tests (patched libceta, loaded with `DYLD_LIBRARY_PATH` into `<maude with the CETA hook>`)

| Test | Unpatched | Patched |
|---|---|---|
| `ceta-ac-crash.maude`, ASan + UBSan build | stack-buffer-overflow | no ASan errors |
| same, `_LIBCPP_HARDENING_MODE_DEBUG` build | vector index out of bounds | `accepting('_+_['0.NatTree, '1.NatTree], ...)` (correct: `0 + 1` is not a constructor term) |
| same, release build, 20 runs | 133 every run | 0 every run |
| MFE SCC on `NAT-PRESBURGER-0`, `NAT-ARITHMETIC-0`, `COMBINATIONS-0`, `REVERSING-PALINDROMES-0` | crash | no counterexamples |
| MFE SCC on `NAT-PEANO`, Peano without one equation, `MYNAT3`, `NAT-OWISE`, `INT-PRESBURGER` | — | same results as unpatched |

## Not our merge

The crash is entirely inside libceta, which we did not touch.
`src/Meta/cetaSymbol.{cc,hh}` in our `smc` + `mfe-hooks` build is byte-identical to
fadoss/maudesmc `mfe-hooks`, and the 2026-10-28 plain `mfe-hooks` build crashes the same
way.

## Side notes for Rubén

- If a module declares `test-emptiness` without `op-hook qidSetSymbol`, the hook
  dereferences a null `qidSetSymbol` in `create_set_dagnode` (segmentation fault) once
  a counterexample has more than one state. An early check in the hook would turn this
  into `invalid-input`.
- The `scc.maude` shipped with `mfe-hooks` never reaches this code for AC modules: its
  `sca` leaves `pta-state-decls(...)` unreduced, so `test-emptiness` returns
  `invalid-input`.

## Run

```bash
env -u MAUDE_LIB <maude with the CETA hook> -no-banner ceta-ac-crash.maude
# with the patched library, without installing it:
env -u MAUDE_LIB DYLD_LIBRARY_PATH=<dir with patched libceta.dylib> <maude with the CETA hook> -no-banner ceta-ac-crash.maude
```
