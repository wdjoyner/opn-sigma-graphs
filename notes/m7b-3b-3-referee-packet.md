# M7b.3b.3 independent referee packet

Editor: David Joyner. Mathematical/programming author: ChatGPT.
Base: merged PR #18, 7d439183e085f80b50add2fca7209bef4edb4c09.
Please independently review before merging. Do not begin M7c/M8.

## Proposed result

Exclude the entire Case C k=2 branch of H=2 and v3(N)=2
(5 absent, 7 present, exactly two nonordinary residue-one labels),
conditional on the previously reviewed four-assignment reduction.
Two further elementary partial reductions concern Case C k=3
and Case B; neither of those branches is claimed excluded.

## Files

- [Design report](m7b-3b-3-design-report.md): mathematical proof,
  exact arithmetic and coverage, scope and limitations.
- [Arithmetic record](m7b-3b-3-arithmetic-record.json): all four
  replay summaries, exact tails, five retained leaf status lists
  and products, and their five order/divisibility witnesses.
- sigmagraph/restricted_h2_residue_one.py: standalone exact verifier.
- tests/test_restricted_h2_residue_one.py: 18 author-written
  regression tests, including independent-style numerical checks.

## Requested independent checks

1. Derive the exact 3-adic and high residue-two incoming budgets.
   Verify the forced root statuses, U=2, and the two index
   nondivisibilities by 3. Check the parity/order condition for
   possible suppliers, including the order-one case.
2. Recompute the regular-source envelope from scratch, including
   all 152 nonzero prefix vectors for each ordered assignment
   and the infinite remainder. Verify the injectivity argument,
   inverse square-root rational rounding, and product bound.
   Do not interpret the empty prefix as an unrestricted
   nonexistence theorem about smooth values.
3. Independently reimplement the finite search (do not call
   production replay as the reference). Verify all four trees,
   the 241/483/419/28 node counts if using the same traversal,
   and the five retained leaves. Check forced ordinary-label
   closure outside the cutoff, multiplicities including those
   at 3 and p+1, already-used target capacity, the two-slot
   smoothness stripping test, and strict lower/upper tests.
   Check that padding covers all unprocessed actual labels,
   not just labels below the cutoff. Investigate alternate
   traversal/cutoff/degree choices if useful; a retained
   diagnostic leaf is not an OPN or a proof of feasibility.
4. For each retained high label, prove that p is its sole
   possible supplier and compute the exact order and LTE base
   valuation. Verify the five divisibility witnesses with
   integer arithmetic and primality. Confirm that each
   witness contradicts U<=2 for its entire fixed-support
   high-label branch, without assuming any exponent cutoff.
5. Recompute the secondary-case paper deductions and four
   lower abundance products. In Case C k=3, check the
   finite disjunction for Euler 61. In Case B check the
   exclusion of all Euler labels in {13,61,97}, the high
   97 exclusion, and the sole-source 5-adic budget if r=13.
   No claim is made for the remaining configurations.
6. Run the full tests on the PR head and inspect Python
   3.10/3.12 CI. Exercise malformed or edited records, missing
   or invalid witnesses, and a smaller cutoff that retains
   unresolved configurations. Confirm that the previous
   APIs and arithmetic records and certificates.py are
   unchanged; no typed-model constraint or altered scope
   gate is proposed.
7. Identify any mathematical gap or unsound pruning and
   provide a recommendation. An independent regression test
   file is welcome. Review the previous M7b.3b.2 reduction
   rather than assuming an unreviewed statement from Nazarov.

## Commands

    python -m sigmagraph.restricted_h2_residue_one
    python -m pytest tests/test_restricted_h2_residue_one.py -q
    python -m pytest -q

The standalone new tests passed on Python 3.13.5 (18 passed).
The local repository clone was blocked by DNS, so the full
suite is submitted to the unchanged CI workflow. The
Nazarov full manuscript and supplements were not retrievable;
no result from that paper is a premise. No priority claim.
