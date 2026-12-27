# M7b.3b.5a independent referee packet

Base: merged PR #20, 1d14ea4640a33d8ff98f776a427552c25f559b83.
This increment is a partial Case C k=3 exclusion. Please do not merge
or commence the remaining unknown-label research increment.

## Proposed result

Under the previously reviewed H=2, v3(N)=2, Case C k=3
reductions: Euler 61 is impossible; Euler 97 is impossible
when 19 or127 is high; and for Euler outside {13,61,97},
three of the nine high pairs are impossible. The remaining
support disjunction is explicit, not presumed realizable.

## Files

- [Design report](m7b-3b-5a-design-report.md)
- [Arithmetic record](m7b-3b-5a-arithmetic-record.json)
- sigmagraph/restricted_h2_case_c_three.py
- tests/test_restricted_h2_case_c_three.py

## Requested independent checks

1. Reconstruct the exact 3-adic budget and the mandatory
   intersections with A0 and B0. Verify all small factorizations,
   Euler-61 reduction (including the strict lower product),
   Euler-97 disjunction, and the three immediate high-pair
   exclusions. Confirm the residual disjunction is exhaustive.
   Review the scope of the five explicit prior premises; the
   new result does not re-prove them or use Nazarov/Singh.
2. Derive the fixed-support regular-source envelope independently:
   968 nonzero degree-prefix vectors, inverse square root rounding,
   exact quadratic solutions, treatment of t=5 and multiples of5,
   and infinite geometric tail. Verify the two prefix solutions
   and each exact tail. In particular F(2819) lies beyond the
   label cutoff but must not be discarded. Check that removing an
   assigned prefix label from the remaining bound is legitimate.
3. Independently reimplement the finite replay. Check pending
   closure beyond cutoff, multiplicity of p+1 (especially 7^2
   at p=97), ordinary incoming capacities, and the smoothness
   stripping test when both residue-one slots are known.
   Verify every node bound and leaf contradiction. Reproduce
   the eight node counts 51/19/35/69/29/5/17/1, terminal reason
   counts, and zero open leaves. The cutoff is not a bound
   on possible primes.
4. Re-derive the disjoint finite-slot count and strict rational
   upper and lower pruning tests. Investigate alternative
   traversal, cutoff and degree where useful. Confirm that
   weaker bounds can leave explicit unresolved leaves without
   falsely implying nonexistence.
5. Regenerate the canonical JSON and transcript digests. Check
   missing premises, altered scope, falsely claiming complete
   Case C exclusion, omitted residual branches, tampered digest,
   altered arithmetic/parameters, and smaller diagnostic cutoff.
   Confirm no changes to earlier modules, LP rows or certificates.
6. Run the author tests and full suite; verify the PR head's
   Python 3.10/3.12 CI. If possible supply an independent
   regression test file, using a separately written search.
7. Report any mathematical gap, implementation error or unsupported
   premise, and recommend accept/minor revisions/major revisions/reject.

## Commands

    python -m sigmagraph.restricted_h2_case_c_three
    python -m pytest tests/test_restricted_h2_case_c_three.py -q
    python -m pytest -q

The 19 new author tests passed locally on Python 3.13.5.
The integrated suite is submitted to existing CI. Do not
begin M7b.3b.5b, M7b.4, M7c or M8 before this review.
