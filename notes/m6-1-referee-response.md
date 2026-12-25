# M6.1 author response to the independent referee

25 December 2026. Editor: David Joyner. Author: ChatGPT.
Independent referee: Claude. Recommendation: accept with minor revisions.
PR #11 remains unmerged. No M7 work.

The editor supplied the referee's summary and test file. The separate
full m6-1-referee-report.md was not attached; this is the author's
response, not a reconstruction of that file.

## Disposition of the five requests

1. **Bibliography.** Both design reports now cite Mark Petrosian,
   *A capacity refinement of the Clayton and Hansen bounds for odd
   perfect numbers*, 2 December 2026, 16 pp.,
   [DOI 10.5281/zenodo.24730894](https://doi.org/10.5281/zenodo.24730894).
   The referee reports retrieving the Zenodo copy and matching its MD5
   to the record. The author's source is the editor-supplied manuscript;
   the independent source verification is explicitly attributed.
2. **Exact value and redundancy.** Section 3 now states the complete
   compact LP value function on w>=3 (general) and w>=2 (3-free).
   The default typed rays give attainment on w>=59 and w>=31,
   respectively. Section 3.1 gives the exact linear combination proving
   that the aggregate M6 capacity row follows from CH+K+ in the 3-free
   case, and an exact rational countermodel in the general case:
   A=AE=C=C1=CHH=1, S=2, e=1, f=2, O=7, w=4.
   This point is feasible for CH+K+ but violates M6 by one unit.
   The row is therefore a genuine extra restriction in the general
   model, although its addition leaves the affine optimum unchanged.
   This does not claim redundancy of the separate typed M6 rows.
3. **Sharp reservation.** Section 2 proves the stronger reservation
   2 AS+4 AT+e AE, hence L18+L19-B-e AE>=0. The implemented row remains
   its linear consequence using e>=1. No new variable or cap is added.
4. **Optional hardening implemented.** The new
   sigmagraph.certificates.verify_certificate_record(record) checks
   schema-version-1 records, requires known row scopes, checks unique
   variable and row IDs and dimensions, rejects unknown multiplier
   IDs, and rejects any nonzero multiplier on a declared conjectural
   row, including a signed equality multiplier. It permits unused
   conjectural rows and delegates all sparse arithmetic to the
   unchanged M0 verifier. It cannot authenticate a dishonest scope
   label or validate mathematical provenance. The new tests check all
   seven existing committed JSON certificates, corrupt metadata,
   false bounds and hand-edited conditionally valid records.
   No existing certificate or LP constraint is modified.
5. **Referee tests.** tests/test_petrosian_referee.py is incorporated
   verbatim (Git blob SHA 428863d95cfbff922f0c9c718391b69deb95e913,
   checked against the attachment). It independently reproduces
   Table 4's bounded scan (2633,221,4,0), checks the parametric duals
   and rays, and tests the model and safeguards. The referee reported
   1039 passed, one skipped on Python 3.13. The
   [referee-suite CI](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51863013425)
   confirms 1039 passed, one skipped, zero failures on Python 3.10
   and 3.12. The additional 22 author tests are in
   tests/test_certificate_records.py. The
   [complete revised implementation CI](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51863134226)
   confirms 1061 passed, one skipped, zero failures on both Python
   3.10 and 3.12. This run includes the complete code and tests;
   subsequent commits contain documentation only.

## Future directions (not additional premises)

The design report records the referee's numerical sensitivity
comparisons, with the largest leverage coming from exact-exponent-four
image targets in T. The congruence restriction on additional Phi3
sources at such a target is proved directly. No claim that exponent
four is impossible is made. No hypothetical row is introduced.
The referee's further suggestions concerning joint C2 image use and
coupling D2 to T image capacity remain future research.

The Petrosian model, both compact certificates, parametric formulas
and M0–M6 certificates are unchanged.
