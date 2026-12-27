# Response to independent review of M7b.3b.5a (PR #21)

**Recommendation received:** accept with minor revisions. The referee
found no mathematical gap, implementation error affecting a result,
or unsupported premise within this increment. The earlier five
premises were not independently re-proved, apart from the Case C
triple argument; the residual branches were not investigated.

Reviewed head: `e6cd00a5fe02b1525262e554217ca55f5dedb067`.

## Revisions

1. Section 2.2 now gives the five distinct Euler-97 high pairs
   requiring computational exclusion. The pair {19,127} is already
   impossible by the ordinary-label budget, since 7,13,61 would all
   be ordinary. The eighth fixed-support search, (97,19,127),
   is retained as a redundant one-node regression. No arithmetic
   record or transcript is changed.
2. The partial verifier now explicitly pins FIXED and OUTSIDE_EXCLUDED
   against the literal reviewed tuples before replay. A0 and B0 are
   pinned as well, since they determine the residual disjunction.
   Self-consistent records regenerated after a support-list mutation
   are rejected, not merely mutations of the committed JSON.
3. The regular-bound docstring and Section 3 distinguish the absent
   prime 5 from its proper multiples, which are excluded because
   they are composite. In particular F(35)=13*97, and the valid
   filter removes 35. The numerical envelope is unchanged.
4. The author's pytest parametrization now materializes the zip
   as a list, eliminating the deprecation warning.
5. [GitHub Actions run 52020331202](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/52020331202)
   succeeded on Python 3.10 and 3.12 for the reviewed head.

## Independent tests and verification

Added `tests/test_restricted_h2_case_c_three_referee.py`, containing
the 87 tests supplied by Claude. Only the structural-mutation test
was updated: a self-consistent truncated FIXED replay must now fail,
as must a replay with OUTSIDE_EXCLUDED enlarged. The independent
arithmetic, search, and other assertions are unchanged. The Git blob
hash of the revised attachment matches the committed file.

The referee independently reproduced the 226 nodes, all terminal
reason counts and eight transcript digests, checked each terminal
contradiction, and regenerated the canonical JSON byte for byte.
The three-label envelope and residual disjunction were independently
confirmed. All eight searches close with up to four additional
padding slots. The referee reported 1730 passed, 1 skipped,
0 failed on Python 3.10.20, 3.12.3 and 3.13.18, including 87
referee tests, for the reviewed code plus the original referee file.

The revised integrated suite is submitted to GitHub CI. The author
container cannot resolve github.com, so a local clone and a revised
integrated local test run were not possible. Reviewed-head CI and
referee results are not asserted to be revised-head test results.

The theorem and residual disjunction are unchanged. This remains
a partial exclusion of Case C k=3; M7b.3b.5b has not begun.
No merge, new typed row, Nazarov/Singh premise, or later milestone
work is included.
