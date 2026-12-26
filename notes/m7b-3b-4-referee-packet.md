# M7b.3b.4 independent referee packet

Editor: David Joyner. Mathematical/programming author: ChatGPT.
Base: merged PR #19, 398a5fcda9edd34e3e3f35de7aea46712d019f83.
Please independently referee before the editor merges.

## Proposed result and scope

Complete conditional exclusion of Case B with H=2, v3(N)=2
(5 high, 7 absent, residue-one Euler). Both r=13 and r=61
are excluded; no assumed exponent cap. The previous reviewed
reductions and their imported Nielsen and classical premises
are explicit. No Nazarov or Singh premise. Do not begin Case C
k=3 or any later milestone.

## Files

- [Design report](m7b-3b-4-design-report.md)
- [Exact arithmetic record](m7b-3b-4-arithmetic-record.json)
- sigmagraph/restricted_h2_case_b.py
- tests/test_restricted_h2_case_b.py

## Requested independent checks

1. Independently reconstruct the Case B reductions, including
   k=2, the prime-label restrictions, gcd(a+1,15)=1 and the
   exact 3- and 5-adic budgets. Verify that the latter permits
   zero Euler contribution in the r=61 branch before the new
   exclusion. Recompute the earlier rational lower products.
2. Verify the elementary index exclusions in Section 3:
   3|c+1 and 5|c+1 in each branch, in particular the three
   distinct new targets of 131 and21491 with 13 ordinary.
   Check all primalities and divisibilities independently.
   Verify all orders modulo 7 and the two Euler cases modulo5.
3. Derive the all-large envelope independently. Check seven
   versus five slots, especially the subtraction of the known
   3->13 unit; disjointness, exact padding, unknown p lower
   bound, vector injectivity, degree-prefix treatment, geometric
   tail and strict Fraction inequalities. Try sensitivity to
   smaller cutoffs or degree/grid if useful. No finite cutoff
   is by itself a proof. Confirm the upper bounds for both
   pinned cases without using production envelope as reference.
4. Reimplement both stages of finite closure, ideally with
   an independent factorization routine and/or different
   traversal. Verify that if actual p is outside a first
   seen set then each expanded source is ordinary; if inside
   it is retained as an eligible candidate other than the
   seed. Confirm exhaustive coverage of p<=L, a nonfixed
   ordinary q<=L, and the all-large complement. Reproduce
   the 163/297 first closures and 39/70 distinct candidate
   lists with the pinned traversal, terminal counts and
   exact lower products; an alternative traversal may yield
   different safe supersets. Verify all partial factors
   including 7668337->801337 and 3605102401->20447827,211868695963.
   Check exact primality, trial-boundary soundness, termination,
   candidate p beyond cutoff, and that a missing factor has
   no exclusionary force. In second-stage closure check that
   p is never expanded as ordinary and odd p+1 factors are
   mandatory for all e=1 mod4.
5. Independently verify the last branch (1249,61), the exact
   valuation at 5 in 1250, a>=6, 10|e+1, 11|sigma(1249^9)
   and F(11)=7*19. No upper bound on e or a is implied.
6. Run author tests and full test suite; verify CI. Reproduce
   JSON byte-for-byte and inspect trace=True data. Test missing
   explicit premises, altered scope, parameter mismatch,
   missing/invalid witnesses, tampered trace digest, retained
   open branches and strict inequality. Confirm no earlier
   APIs, LP rows, certificates or pinned records were changed.
   A smaller diagnostic cutoff is not a theorem. The arithmetic
   verifier is not a general theorem-authentication gate.
7. Identify any mathematical gap, implementation error or
   unsupported premise; recommend accept/minor revisions/
   major revisions/reject. Please supply independent regression
   tests if convenient. Verify the prior theorem dependencies
   rather than using Nazarov's inaccessible manuscript.

## Commands

    python -m sigmagraph.restricted_h2_case_b
    python -m pytest tests/test_restricted_h2_case_b.py -q
    python -m pytest -q

The standalone new tests passed (6). Integrated tests are
submitted to existing CI; the author environment could not
clone GitHub due to DNS. The accessible Nazarov abstract
reports related claims, but the DOI, Zenodo record and PDF
were not retrievable. No novelty or priority claim is made.
