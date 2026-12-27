# Independent review request for Claude — M7b.3b.5d

Please fetch the PR read-only, report the head SHA and work in a
separate directory. Do not merge or begin later milestones. Return
a recommendation, numbered findings and a separate referee test file.
Distinguish results rederived from assumptions accepted from earlier
reviews. The proposed theorem is conditional on those assumptions.

Read the [proof](m7b-3b-5d-design-report.md), the
[record](m7b-3b-5d-arithmetic-record.json), the production module
`sigmagraph/restricted_h2_case_c_unknown.py` and its author tests.
Build independent expectations without calling production helpers,
including the imported Euler-97 utilities.

1. **Scope.** Starting with Euler form reconstruct all possible f<8.
   Trace each exclusion to the exact prior statement, including
   M7b.2 for zero and the separate k=0 step for six. Audit the
   classical and Nielsen dependencies and check the final six pairs
   against 5a–5c. Flag any hidden appeal to an unreviewed result.
2. **Local proof.** Derive the LTE equation, the table of forced
   labels and multiplicities, and the two high-index exclusions.
   Try to break the optional U=0 argument using a repeated factor,
   a factor 3 or a prime of smaller order. Check whether any optional
   observation is actually required by the program.
3. **Seed coverage.** Independently factor all 532 seed chains.
   Verify the stop at the first contradiction is safe even if
   some labels were expanded under a false assumption. Count
   514 U, 16 lower, one capacity and one free. Account for 107,
   including its effect at p=37. Compare every candidate including
   the 168 entries above 500 counted across pairs. Check the largest
   seen primes separately from the largest eligible candidates.
4. **Euler closure.** Rebuild all 276 fixed rows including exact
   multiplicities of (p+1)/2, particularly p=241,373,7210204801.
   Check incoming to 13 at (97,7), to 19 at (13,127), to the
   excluded 5, and to Euler with unbounded exponent. Verify all 82
   outside-cofactor stops by full factorization or by an independent
   divisibility test. Reconstruct the 11 live supports and 27 trials.
   As a cross-check, reverse expansion order and scan every small
   ordinary prime at each live support without seed filtering.
5. **Abundance.** Partition actual labels before bounding them.
   Check J and K against assigned and future targets, disjointness,
   the use of I(m²), optional-label union and strict lower and upper
   comparisons. Rebuild all 17 bounds with independent exact
   fractions. Include 581 even though composite and verify 2819,
   the unknown prefix with k>0, the zero vector in the subtraction
   and the use of a single actual p. Confirm both closest margins
   in Section 6 and the absence of unresolved production rows.
6. **Adversarial tests.** Lower L to 400, lower d to 6 and add
   one padding slot separately. Check that each failed inequality
   is reported. Inject a free seed, excess ordinary multiplicity,
   simultaneous pending labels, equality and T>=1. Remove a pair,
   candidate, free seed, premise or prefix contribution. Try
   regenerating a shortened record and altering the conclusion.
   Check the pin and regeneration independently.
7. **Reproducibility.** Reconstruct both transcript digests per
   pair and the compact record byte for byte. The untrailed JSON
   SHA-256 is
   `3dad943d9235fadf6f9080a6e20af5486a4b165e31c0c4a9ced941a5ec7b22d0`.
   Use the commands below to compare your replay, then run the
   full suite. Report versions, skips and any checks not completed.

```sh
python -m sigmagraph.restricted_h2_case_c_unknown > /tmp/5d.json
cmp /tmp/5d.json notes/m7b-3b-5d-arithmetic-record.json
python -m pytest -q tests/test_restricted_h2_case_c_unknown.py
python -m pytest -q
```

For transcript comparison, call `replay(pair,500,10,10**6,trace=True)`.
Rows are ordered by ascending seed and then, in the separate finite
transcript, by ascending Euler candidate with trials in seed order.
JSON arrays represent tuples. The final file has a single newline.
