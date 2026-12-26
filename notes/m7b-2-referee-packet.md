# M7b.2 referee packet

Editor: David Joyner. Author: ChatGPT. Independent referee: Claude.

Please independently referee the M7b.2 pull request (branch
m7b-2-smooth-abundancy) against merged PR #13. Read
notes/m7b-2-design-report.md, notes/m7b-2-three-free-arithmetic-record.json,
sigmagraph/restricted_h2_refined.py, the changes to certificates.py,
and tests/test_restricted_h2_refined.py.

1. Independently reconstruct the proposition: if 3 does not divide
   an OPN then H>=3. Check Euler residue, all ordinary sources
   being residue two, smoothness over the k eligible nonordinary
   primes, the other-prime factor C_k, and coverage of H<=2.
2. Derive the analytic tail from first principles. Check injectivity
   into exponent vectors, binomial counts, the 2*(2/5)^d inequality,
   the infinite geometric generating function, and the rational
   product bound. Look for any missing large-source range or
   assumptions on the exceptional exponents.
3. Prove the support-compression lemma, including collisions among
   padding primes, residue classes, and small-source support
   preservation. Independently regenerate all three finite maxima,
   counts and rational bounds. Use a separate implementation
   (e.g. SymPy/Sage and exact integers). Test corrupted summaries.
   Confirm that the largest upper bound is <19/10<2.
4. Verify that the scope-gated optional contradiction row does not
   claim to follow from the original relaxation. Check case opt-in,
   the separate arithmetic-proof acceptance, preservation of M7b.1
   models and certificates, and negative tests.
5. Reconstruct the largest-source inequality U-B1+Z>=1 conditional
   on U>0. Verify its imported assumptions in exceptional k=0,1
   and that neither k>=2 nor an unproved Euler residue restriction
   is asserted. Independently check the old-family violation, the
   swapped edges, exact feasible points and directions. Distinguish
   abstract feasibility from actual prime-labeled realization.
6. Review the literature/novelty claims, especially Nazarov's
   December 15 preprint DOI 10.5281/zenodo.25257677, if accessible.
   The reported stronger results are NOT premises. The uniform
   source-count target R<=6 is not claimed. Investigate whether
   this weaker exact proof is already present in the literature.
7. Run the tests and report recommendation and issues, including
   any independent regression tests. Suggest the next M7b arithmetic
   objective, particularly f=2,4,6 and exceptional 3. Do not merge,
   begin M7c/M8, or claim general OPN nonexistence.

Please distinguish which proofs and source texts you independently
checked, which computations you reproduced, and what remains open.

## Follow-up review after the minor revisions

See [the author response](m7b-2-referee-response.md). Please check the
referee's smallest-source row, its case/assumption gate, and the new
exact four-type witness after both ordering cuts. Check the stated
dependence on the pinned parameters and Euler residue. The default
M7b.2 benchmark is preserved. No disjointness or f=2,4,6 extension is
implemented in this revision.
