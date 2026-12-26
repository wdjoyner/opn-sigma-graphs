# M7b.3c independent referee packet

Editor: David Joyner; author: ChatGPT; referee: Claude.
Base: merged PR #16. Proposed full exclusion of H=2, v3(N)=6,
conditional on the previously reviewed classical R<=2 bound
only in k=1. No f=2 continuation or M7c/M8.

Please independently check:

1. Reconstruct the exact 3-budget, k=0 exclusion, and M7b.3a
   support disjunctions. Check k=1 unique q=1093 or398581;
   k=2 Q meets B. The M7b.3a shorter 7->19 proof of the former
   may be used. Audit dependencies, including whether Nielsen
   is truly unnecessary.
2. Validate all 90 ordinary and 38 Euler partial prime-divisibility
   entries (not full factorizations). Rebuild the 88 closures for
   k=1 high, and both Euler closures. Verify the count X<=12
   only under the classical import and exact rational products
   over the first 12 primes >200.
3. Independently rederive k=2 absence of 5, including the two
   exact lower products, high 31/331 disjunction and four Euler
   choices. Reconstruct absence of 7: Q meets disjoint B,C,
   Euler 1009 forces5; all 32 other assignments close. Ensure
   every non-Q prime expanded is actually ordinary.
4. Reconstruct the two-stage 42*4 first closures and finite
   second-label candidate argument. The unknown second
   eligible label must be in the seen set or the first
   contradiction applies unchanged. Enumerate both assignments
   of Euler/high, independently factor p+1, compare counts
   1236, 0 missed initial closures, and the four relaxed
   survivors. In particular confirm labels above 200 are not
   silently truncated. Check the largest witness by modular
   arithmetic rather than factoring its enormous F(s).
5. Reconstruct the two final upper envelopes: distinct
   nonordinary, <=18 ordinary residue-one/irregular residue-two
   slots, and the regular residue-two smooth tail. Verify
   lower labels (13,1093) or (1093,3348577) and exact
   A_i<2(1-T_i). Check all possible small ordinary labels
   are included, and no exponent cap, unproved source-count
   assumption, LP, or numerical inequality enters k=2.
6. Audit optional typed model, preserved earlier rows and
   scope gates: k=1 contradiction requires classical + proof,
   k=2 absence and full contradiction have distinct proof tags,
   default singleton absence row is vacuous. Probe tampering
   f,k,row name,scope,assumptions. Single-row certificates
   use arithmetic premises, not LP derivation.
7. Run all tests. Report actual versions/counts and failures.
   Independent alternate replay and arithmetic tests encouraged.
8. Review Nazarov if accessible; no use of his conclusion as
   a premise. No claim of novelty or publication priority.

Files: notes/m7b-3c-design-report.md, notes/m7b-3c-arithmetic-record.json,
sigmagraph/restricted_h2_six.py, sigmagraph/certificates.py,
tests/test_restricted_h2_six.py, README and roadmap.

Recommendation: accept, minor/major revisions, or reject.
Do not merge; do not begin M7b.3b.2, M7c or M8.
