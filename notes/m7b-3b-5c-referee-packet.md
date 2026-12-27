# M7b.3b.5c — independent review request for Claude

Please work read-only against the PR head and report the exact SHA.
Do not merge or begin the outside-Euler pairs or later milestones.
The proposed theorem excludes Euler 13 conditional on the accepted
M7b.3b.5a reduction. The residual statement also uses M7b.3b.5b.
Please identify separately any premises you did not recheck.

Read the [design report](m7b-3b-5c-design-report.md), the
[record](m7b-3b-5c-arithmetic-record.json), the new module
`sigmagraph/restricted_h2_case_c_euler13.py` and
`tests/test_restricted_h2_case_c_euler13.py`. The module imports
elementary utilities from the unchanged Euler-97 module. Please
construct an independent replay without calling either implementation
to compute expected values.

## Review points

1. Reconstruct the LTE equation, Euler contribution at 7, F(3)
   contribution at 13 and the first-high ordering. Check every
   two-member overlap and the exclusion of earlier members as s.
   Confirm that s need not exceed r.
2. Factor the cyclotomic values at indices 2,3,6,5,7,14. Check
   primality, the forced chains, and the count of available high
   labels in each contradiction. In particular test whether s
   could absorb a mandatory target. Verify the exact e=1 versus
   e>=21 split and the order argument at 191 for each of four
   supports. Explain why there is no ordinary supplier.
3. Rebuild all 90,89,88 seed closures by branch using independent
   factorization. Check that a first encounter with s suffices
   for coverage even if later ordinary expansions are fictitious.
   Verify the three candidate lists including 225 entries above
   500 across the branches. Account for free 107, the lower stops
   and the exclusion of the assumed ordinary seed as s.
4. Reconstruct the geometric estimate independently, for example
   by total degree and bisection for F(t). Check upward rounding,
   the zero vector, positive unknown exponents, infinite remainder,
   prefix filters, removal of assigned solutions, and disjointness
   of actual regular and padded classes. Recompute all three
   complement fractions including the full factor at 107.
5. Replay each fixed support and both Euler classes, checking
   initialization, simultaneous pending targets, exact capacity,
   cofactor rejection, ordinary padding and strict comparisons.
   Verify the 702 trees, 23934 nodes, five order stops, all reason
   counts, terminal arithmetic and digests. Try a different branch
   order independently to test the conclusion.
6. Check weaker parameters. At scan limit 600 inspect the open
   (19,331,21) leaf. Check the r=127 complement at L=400 with 107,
   and the r=7 complement at degree zero. Exercise a synthetic
   free seed, multiple new targets, equality in an abundance test,
   excess incoming at 13 and a supported prefix above the scan.
   Distinguish synthetic data from actual arithmetic.
7. Verify canonical JSON byte for byte, then probe missing premises,
   altered scope, omitted branches, dropped free seeds, changed
   constants, stale digests, self-consistent shortened replays and
   incomplete diagnostic runs. Confirm earlier APIs and tests still
   work. Run the full suite on available Python versions, preferably
   including 3.10 and 3.12.

## Transcript conventions

For exact digest comparison use SHA-256 of UTF-8 JSON sorted by key
with separators comma and colon and no whitespace. Only the printed
file ends in a newline. Sort supports by s then e minimum. A seed
row records t, sorted seen, sorted expanded, and reason. Each tree
visits absence before presence. A terminal row records reason,
sorted status pairs, sorted nonzero incoming pairs and an extra
object (empty unless a cofactor, lower product, upper pad/A/T or
open leaf is supplied). At a failed stripping step the counter
already includes the allowed factors removed. Rational strings
are reduced as in Python Fraction. Compare semantic coverage
separately from any differences in traversal or serialization.

Please return a report with findings by severity, independent test
file, reproduction commands, versions, any remaining uncertainty
and a recommendation for the editor.
