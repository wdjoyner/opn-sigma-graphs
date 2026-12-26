# M7b.3b author response to independent referee

26 December 2026. Editor: David Joyner. Author: ChatGPT.
Referee: Claude. PR #16, reviewed head f6429b63f0e74cf98ccbde56aff2e87200812ac3.
Recommendation: accept with minor revisions. The referee independently
reproduced all six search trees, reconstructed the mathematical lemmas,
and found no mathematical or implementation error. The result is a partial
f=2 reduction under H=2, not a complete exclusion. PR remains unmerged.

## Disposition of the six minor revisions

1. Added Section 5's sensitivity discussion and test-only alternate replays
   in tests/test_restricted_h2_ordinary_three.py. These check the combined
   D=6, B=10^4 weakening, two extra slots, threefold T, relaxed U cap,
   D=12, and the alternate cutoffs for the p=5,e=1 search. Any surviving
   leaf is explicitly counted as unresolved, not pruned at the cutoff.
   The installed proof retains (D,B)=(10,10^6), the exact slot rule
   and the original arithmetic record. The diagnostics are not alternate
   proof certificates or assertions of optimality of each parameter.
2. Considered L=3000 in the p=5,e=1 branch. The referee reports an
   identical complete tree for L=2000 and L=3000. Kept the pinned
   L=2000 (which is already independently verified) to avoid changing
   the reviewed record unnecessarily. The L=3000 test requires identical
   counts to the production replay, and the L=1000,1200,1500,1800
   tests pin the reported cutoff sensitivity. These are label cutoffs,
   not exponent caps.
3. Named the two vacuous default-partition rows explicitly:
   ordinary5-absent (0=0) and euler2-five (0>=0).
   The other three rows are non-vacuous where installed. Added a direct
   regression of these properties. The single-row certificates use
   the arithmetic row itself as a premise (weight one), rather than
   deriving it from earlier LP rows. No mathematical coverage or
   provenance is authenticated by this linear combination.
4. Explicitly stated that the necessity of exactly one of 5 and 7,
   p=5 when p is residue two, the exponent lower bound, and the k=3
   consequence depend on Nielsen and the classical exclusions, along
   with the verified finite search where relevant. The ordinary-5
   exclusion and incompatibility of 5 and 7 do not use those imports.
5. Added direct finite brute-force smoothness checks up to s=400000:
   enumerate actual prime sources, repeatedly divide F(s) by the
   specified actual support, and compare the exact sum against the
   tail bound. Some actual unknown support labels are strictly larger
   than their lower labels; several cases have nonzero sums. This
   is independent of exponent-vector enumeration but is only a bounded
   diagnostic, not a proof of the infinite-tail lemma. The separate
   alternate replay still shares the proof design.
6. Confirmed the actual reviewed-head CI logs in
   [run 51971904227](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51971904227):
   Python 3.10, 1284 passed and one skipped (137.82 seconds);
   Python 3.12, 1284 passed and one skipped (107.57 seconds).
   The independent referee reports 1284 passed, one skipped, no failures
   on Python 3.13.18 in 79 seconds. The revised suite is submitted to
   the unchanged CI workflow.

## Independent test attachment

The referee reports 32 passing tests in
test_restricted_h2_ordinary_three_referee.py (about 14 seconds).
The initial message contained only the text report, so the first revised
suite used author-written adaptations of the reported experiments.
The editor subsequently supplied the referee's original file, now
installed as tests/test_restricted_h2_ordinary_three_referee.py.
Its Git blob SHA-1 (bd183de26d211e954d3c2cc53c92767a4f6cabf4)
matches the supplied file byte-for-byte, and Python syntax compilation
was checked locally. The independent file is unchanged; the earlier
author tests are retained as additional, partly overlapping checks.
The author confirmed that both Python 3.10 and 3.12 passed all 1303
tests with one skipped and zero failures before addition of the
referee file, in [CI run 51988389138](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51988389138).
The final combined suite is submitted to CI; do not claim it passes
until that run completes.

## Deferred research

The suggested cyclotomic chain is a natural next step for the surviving
p=5 case: if 3125 divides a+1 for a high nonspecial prime r, then
Phi_{5^j}(r) divides sigma(r^a) for 1<=j<=5 by the divisor-sum
cyclotomic factorization. Each such level has a primitive prime
divisor by the project's earlier cyclotomic lemma, so five distinct
prime targets of orders 5,25,125,625,3125 are required. This is a
research lead, not an exclusion or a new installed row. No exponent
cap is imposed. Further f=2 research, M7b.3c, M7c and M8 are not begun
by this revision. Nazarov's manuscript remains unaudited; the referee
could access the record page and abstract only.
