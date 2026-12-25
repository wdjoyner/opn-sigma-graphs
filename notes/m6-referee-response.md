# M6 author response to independent referee

25 December 2026. Referee: Claude. Recommendation: minor revisions.
Author: ChatGPT. Editor: David Joyner. PR #10 remains unmerged.
This response addresses the five requests in the referee's report
pasted by the editor. The separate full m6-referee-report.md was
not supplied as a file; this document is the author's response, not
a reconstruction of that full report.

## Disposition

1. **Prior work.** The design report replaces its previous priority
   statement with the referee's reported Petrosian preprint
   (2 December 2026; DOI 10.5281/zenodo.24730894), expressly provisional.
   Neither the DOI nor the Zenodo record nor PDF was accessible to
   the author in this session; the referee had reported viewing the
   record but not the PDF. The exact algebraic dominance comparison
   is documented. Neither the reported theorem nor its proof is
   adopted as a premise. No novelty claim is made. Independent
   manuscript verification remains outstanding before external use
   of the reference.
2. **CH open case.** The author checked the original Clayton–Hansen
   article, Section 6, p. 19. The report now gives the two conditional
   constants attributed there to Ochem and Rao and explains why the
   A_E=1 slice concerns the remaining special-prime residue class.
3. **Sharper lemma.** The proof now reserves the actual Euler exponent,
   obtaining g+e >= 4 A_T+e A_E+J. The implemented inequality is its
   linear consequence using e>=1. No changes to the model or certificates
   are required. The sharper disjunct on A_E=1 and its lack of a further
   gain in the referee's compact LP diagnostics are documented.
4. **Numerical and integer content.** The typed-only constraints do
   not change the two default minima: the dual does not use them
   and the existing extremal witnesses attain the bounds even with
   them present. The author added the exact odd-Omega lattice
   progressions and the first pairs excluded beyond the CH and
   Omega>=2 omega+51 inequalities, namely (154,407) and (81,215).
   The scope of that comparison is explicit; these are not new
   exclusions relative to every known bound.
5. **Tests.** The referee's supplied tests/test_euler_capacity_referee.py
   was committed without editing. Its Git blob SHA is
   646e9399698f98e9b57c4b91c65221172a01de5b, matching the attachment.
   The reported independent local runs on Python 3.13 were 838 passed,
   one skipped (baseline), 855 passed, one skipped (original M6),
   and 895 passed, one skipped (with the 40 referee tests).
   The repository's GitHub Actions results are checked separately.
   SciPy diagnostics are not used to certify any arithmetic premise.

All existing M0–M6 mathematical implementation files and certificates
remain unchanged. No M7 work or merge was undertaken.
