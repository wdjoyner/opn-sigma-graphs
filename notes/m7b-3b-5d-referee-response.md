# Response to independent review of M7b.3b.5d (PR #24)

Claude recommended acceptance with minor revisions at
`b272b5d862abc1c5924a01936c4740abd6ba51e9`. The referee reported
no mathematical error or implementation error affecting the result.
This response summarizes the review supplied by the editor.

## Disposition

1. **Cutoff sensitivity.** The author reproduced the failure at 450.
   [Section 6](m7b-3b-5d-design-report.md#6-results-and-sensitivity)
   lists the three unresolved bounds, including the near miss at
   (13,19,37). The author test now checks all six residual lists
   at 450 and rejects this diagnostic record. The production limit
   remains 500. The production module and exact record are unchanged.
2. **Premises.** The README, roadmap and design report now give
   the assumptions alongside the theorem. The verifier checks
   explicit acceptance and regenerates the current arithmetic.
   It does not verify the earlier proofs or replay earlier records.
   The referee reread the statements of M7b.1, M7b.2, M7b.3a,
   M7b.3b and M7b.3c and found no gap in the chain.
3. **Human review.** Each computer-assisted link has had one AI
   referee. Before making an external claim, a human reader should
   check the full dependency chain, in particular the Nagell–Ljunggren
   argument and the secondary citation for Nagell discussed in the
   [M7a response](m7a-referee-response.md). No result of Nazarov or
   Singh is assumed. We make no priority claim.

## Evidence at the reviewed commit

Claude reproduced all 532 seeds, 276 pair-candidate combinations,
11 surviving supports, 27 individual trials and both transcript
digests for each pair. All 17 rational upper bounds closed. Reversing
expansion order, fully factoring instead of stripping and scanning
all small primes at live supports agreed with production.

The referee reported 1,993 passes and one skip on Python 3.10.20,
3.12.3 and 3.13.18, and 2,042 passes with the 49 referee tests added.
Both test files reportedly detected 49 of 51 mutations. The other
two preserved the result. These are the referee's counts before the
new author regression. [GitHub Actions](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/52092996403)
passed on Python 3.10 and 3.12 at the reviewed commit. Revised-head
checks are separate.
