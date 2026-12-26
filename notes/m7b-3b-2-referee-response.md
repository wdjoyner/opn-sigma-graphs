# M7b.3b.2 author response to independent referee

26 December 2026. Editor David Joyner; author ChatGPT; referee Claude.
PR #18, reviewed head 1febee627ac5bf9dc75da947280101ad07a81de6.
Recommendation: accept with minor revisions. The referee found no
mathematical error or implementation error affecting the result.
The proof and pinned arithmetic record are unchanged. PR remains
unmerged for the editor.

## Disposition of the eight minor revisions

1. Removed the cache on verify_witnesses. The source tables remain
   mutable for compatibility with tests and diagnostic use; every
   call now checks their current entries. The pure primality cache
   remains. Added mutation-after-success tests for both tables,
   checking rejection by verify_witnesses and verify_record, then
   successful verification after restoring the original entry.
2. Explicitly identified Lemma 2 as a paper proof. The arithmetic
   replay checks the numeric facts of Lemma 1, not the logical
   deduction of Lemma 2.
3. Corrected the preliminary level count: the ordinary-13 capacity
   contradiction uses levels j=2 and j=3, not three levels.
4. Clarified the 33 total fixed-support checks as eight small
   high-label branches plus 25 second-stage assignments.
5. Removed the ad hoc JavaScript check from the verification evidence.
   It was not a committed reproducibility artifact. The Python
   production replay and supplied independent Python implementation
   are the retained evidence; no claim of a separately reproducible
   JavaScript test is made.
6. Retrieved both reviewed-head CI logs. Python 3.10: 1424 passed,
   1 skipped, 0 failed, 195.49 s. Python 3.12: 1424 passed,
   1 skipped, 0 failed, 117.89 s.
   [CI run 51997742553](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51997742553).
7. The optional Euler absence row is redundant for k=0,1,3
   (not an identically zero row). The first two slices are already
   excluded by the imported eligible-min inequality, and k=3
   requires all three nonordinary primes to be residue one.
   The row is informative in k=2 and the unsplit model.
8. Explicit status and dependencies below; no unconditional
   assertion of the previously imported exclusions.

## Optional enhancements

Added verify_canonical_certificate, a deliberately narrow helper
that rebuilds this model and its canonical single-row certificate,
compares the entire canonical serialization and calls the existing
gate with explicit accepted assumptions. It rejects consistently
edited RHS/bound records; it does not authenticate arbitrary
certificates or prove the mathematical premises. The generic gate
and its earlier semantics are untouched.

The three partial ordinary and three partial cyclotomic witness
entries are marked in the table and report. Added exact sensitivity
regressions for six/seven slots, D=2 and cutoff 380; the design
report distinguishes successful and unsuccessful upper bounds.
Added tests for check()'s lower and survive diagnostics (neither
is reached in the production trace).

The editor supplied the independent referee file
tests/test_restricted_h2_ordinary_three_refined_referee.py,
included verbatim. Its uploaded Git blob SHA-1 is
fa445de4d560f52c5685cae55326222069508e84; syntax compilation
succeeded locally and the repository blob matches byte-for-byte.
Claude reported 82 passed separately on 3.12.3 and 3.13.18;
1506 passed, one skipped with the original PR suite plus the
referee file on 3.13.18. These counts precede the author revisions.

The referee additionally confirmed all witness counts and exact
fractions, four closure traversal orders, the 43-pair superset
closure, a separate factorization-based replay, and unchanged
scope gate semantics for the earlier identifiers.

## Status of the restricted investigation

All entries refer to H=2 and assume the OPN Euler form.
See the original reports for individual arithmetic premises.

| v3(N) / slice | Project status and dependencies |
|---|---|
| 0 | Excluded by M7b.2 exact smooth-support proof (elementary plus finite replay). |
| 2, residue-two Euler | Excluded subject to M7b.3b, Nielsen, classical small-support exclusions and the independently reviewed M7b.3b.2 arithmetic. Conditional on Case A alone, the new proof is elementary plus finite replay. |
| 2, B or C | Necessary reductions only; open. |
| 4 | Excluded subject to Nielsen, classical small-support exclusions and the M7b.3a exact proof. |
| 6 | Excluded by M7b.3a/3c exact proofs; classical R<=2 bound required only in k=1 high branch. |
| >=8 | Open. |

No full Nazarov manuscript or supplements were audited, and
none of his claims is a premise. No priority claim is made.
No work beyond M7b.3b.2, including M7c/M8, is begun.

The local repository clone still fails DNS. The revised suite is
submitted to the existing Python 3.10/3.12 workflow; do not infer
a revised pass from the original reviewed-head results.
