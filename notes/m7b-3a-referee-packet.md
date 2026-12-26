# M7b.3a referee packet

Editor: David Joyner. Author: ChatGPT. Independent referee: Claude.
Base: merged PR #14. Review before merging; do not start M7c or M8.

Please review the mathematical proof independently of the implementation.
The principal claim is H=2, v3(N)=4 impossible; the other valuation
branches have only partial results. No Nazarov theorem is assumed.

1. Reconstruct Euler form, the exact LTE 3-adic budget, the ordinary
   capacity bound X<=2U+R, and the k=0/1 bounds using M7b.1.
   Check all imported assumptions (Nielsen and classical Nagell-type
   exclusions) and that no exponent cap is used. Verify the three
   exact lower-abundancy products forcing 11 high and excluding 5,7,
   the residue of the Euler prime, and X<=10.
2. Independently design or replay the f=4 search. Verify coverage
   of each status assignment, closure of F(s) and p+1, pending
   label accounting, all incoming multiplicities, and the upper
   envelope of at most 11 distinct labels outside 3,11. The
   envelope is essential: check that no nonordinary label is
   double-counted and that labels above L are covered regardless
   of exponent. Equality is not pruned. Compare the pinned
   1000-cutoff tree statistics to the record. Reproduce the
   alternate 1500-cutoff replay or implement another independent
   one. If a branch survives, report it rather than treating a
   resource limit as a contradiction.
3. Independently factor 13^2+13+1, 61^2+61+1 and the four
   f=6 values in Section 5. Verify f=6,k=0 exclusion, the
   f=6,k=1 forced two-label disjunction (including the argument
   that 32668561 would have to be Euler and that its p+1
   forces 19), the general four-label disjunction, and f=2
   three-label and Euler-residue-two disjunctions. Confirm that
   they do not exclude every remaining branch.
4. Reconstruct the regular-source tail when 3 is present; check
   the factor of two and the product inequality. No use of this
   tail in the f=4 proof. Assess future disjoint compression.
5. Verify the typed rows on default and refined partitions.
   A union of types is not a prime-level identification. Check
   the exact outgoing valuations and zero mask, label-union
   coefficients (no duplicate type counts), assumptions and
   serialized gates, and that previous rows/columns/certificates
   are unchanged. Try mutations of f, k, case, names, scopes and
   missing accepted assumptions. Do not mistake a scope gate
   for authentication. Check the single-row dual proof only
   after checking the separate arithmetic theorem.
6. Run the entire suite, independently regenerate the arithmetic
   record, and report Python versions, test counts and failures.
   New independent tests are welcome. Check CI on 3.10 and 3.12.
7. If accessible, retrieve Nazarov's manuscript and supplements
   at DOI 10.5281/zenodo.25257677. Compare the method and verify
   any claims independently. No obligation to reproduce the
   manuscript before reviewing this self-contained partial result.
   Distinguish literature precedent from project contributions.

Files: notes/m7b-3a-design-report.md, notes/m7b-3a-arithmetic-record.json,
sigmagraph/restricted_h2_small_v3.py, sigmagraph/certificates.py,
tests/test_restricted_h2_small_v3.py. README and roadmap updated.

Please recommend accept, accept with minor/major revisions, or reject,
and identify any mathematical or computational gap. In particular,
if the f=4 proof is invalid, the contradiction row must not be merged.
