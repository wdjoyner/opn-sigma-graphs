# M7b.3a author response to independent referee

26 December 2026. Editor: David Joyner. Author: ChatGPT.
Referee: Claude. PR #15, reviewed head 408f227603fcb9d931b488bd7a06a02646ee8380.
Recommendation: accept with minor revisions. The referee found no
mathematical or implementation error in M7b.3a. The f=4 proof is
conditional on Nielsen and the M7b.1 classical exclusions; f=6,k=0
needs neither. The PR remains unmerged.

## Required revisions

1. Fixed the pre-existing regression in
   tests/test_restricted_h2_refined_referee.py. Two comment lines contained
   literal backslash-n escapes (and one backslash-apostrophe); they
   swallowed the assignment of B3 and two assertions. Restored the
   actual line breaks and apostrophe, matching the editor's supplied
   test_restricted_h2_refined_referee_fixed.py at the affected function.
   All other tests and arithmetic code are unchanged. The supplied
   fixed file passes Python syntax compilation locally. The referee
   reported 33 passes in that repaired file.
2. Credited Ochem–Zelinsky, arXiv:2607.19746v1, Section 3 explicitly
   for the factor-tree and XS/F abundancy pruning method (their f=2,
   H=1 case); Section 2 remains the smooth-value tail precedent.
   This is independent reconstruction in an H=2 setting, not a
   priority claim or transfer of their theorem.
3. Documented the referee's exact sensitivity tests: the f=4 search
   also closes with (U cap, slots)=(5,12) and (6,13). At (8,16)
   37 leaves survive. The pinned production certificate, hypotheses,
   cutoff, and tree statistics remain unchanged. The referee also
   confirmed the original 1,649-node result at L=500,1000,1500,2000.
   This robustness observation does not remove the imported premises.
4. Retained the original valid f=6,k=1 proof for correspondence with
   the existing certificate, but note the shorter argument: once
   32668561 is the unique eligible nonordinary label, 1621 is ordinary
   and forces 7,13,9631. Prime 7 must then be ordinary, so F(7)=3*19
   forces the eighth distinct residue-one label 19. Thus at least seven
   are ordinary, contradicting U<=6, without considering the Euler
   residue or p+1. This is the referee's direct closure alternative.
5. CI on the reviewed head: Python 3.12, 1260 passed, 1 failed,
   1 skipped (91.21 s); Python 3.10 job cancelled. The author checked
   the actual [CI run 51951490646](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51951490646)
   and confirmed the sole failure was the above B3 NameError.
   The independent referee found the same failure on main and on
   the PR using Python 3.13.18 (1260 passed, 1 failed, 1 skipped).
   The repaired revision is submitted to the unchanged CI workflow.

## Independent tests and deferred work

The referee reports 18 new M7b.3a tests passing in about 4 seconds.
The editor supplied the repaired M7b.2 file only in the current
message; the separate test_restricted_h2_small_v3_referee.py was
not available. Do not claim it was incorporated or rerun by the author.

The referee's floating-point HiGHS feasibility checks in the remaining
f=2,k=2,3 and f=6,k=1,2 slices are diagnostics, not exact feasibility
certificates or OPN examples. The existing optional smallest-source cut
is already accessible via smallest_source=True for exceptional k=0,1.
No new optional constraints or research on M7b.3b/c, M7c or M8 are
included in this revision. Nazarov remains unverified.
