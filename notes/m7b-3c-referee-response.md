# M7b.3c author response to independent referee

26 December 2026. Editor: David Joyner. Author: ChatGPT. Referee: Claude.
PR #17; reviewed head d81e13d4bdd2e35ba00df010f72024dff9b75d8c.
Recommendation: accept with minor revisions. The referee reported
no mathematical or implementation errors and independently reproduced
the finite closures, exact envelopes and required scope acceptances.
The PR remains unmerged pending the editor's decision.

## Disposition

1. The report now distinguishes the elementary k=0 and k=1 Euler
   arguments, the k=1 high argument using the reviewed classical
   R<=2 theorem, and the k=2 argument with no external import.
   The author independently computed the sensitivity products:
   at cutoff 200 both bounds remain <2 with 16 slots but exceed
   2 with 17; at cutoff 150 even 12 slots do not suffice.
   A proved R<=6 would therefore suffice for k=1. The production
   proof retains R<=2 and the twelve-slot envelope. The referee's
   finite observation for support 398581 (powers j<40) is recorded
   as exploratory, not an exhaustive count. No claim that 200 is
   the minimal sufficient cutoff is made.
2. The README and report now explicitly state the trust boundary:
   the scope gate checks required assumption subsets and the
   submitted linear combination, not canonical provenance of every
   row. Extra unaccepted hypotheses or a changed relation may pass
   when the stated conditions and linear combination still verify.
   This is a limitation, not proof of an altered theorem. The gate
   is deliberately unchanged in this revision; canonical model
   reconstruction and arithmetic replay remain necessary.
3. Section 2 now says explicitly that the nine-label union uses the
   exact M7b.3a factorizations of F(1621) and F(32668561), not the
   partial witness table (which records only 7 at those sources).
   An exact factor-set regression reinforces this distinction.

Both optional enhancements were implemented. The design report
records k=1 and k=2 abundancy margins. Tests pin the exact
16/17-slot and cutoff-150 comparisons, a rational k=2 margin,
and require that the independent un-truncated candidate count
is at least 1236. These are author-written tests, not copies of
Claude's test file. No production arithmetic or certificate
scope was altered.

## Verification

The author retrieved the original CI logs from
[run 51993164079](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51993164079):

- Python 3.10: 1364 passed, one skipped, zero failed (168.47 s).
- Python 3.12: 1364 passed, one skipped, zero failed (148.42 s).

Claude reported the same counts on Python 3.13.18 and 39 passing
separate independent referee tests. The editor subsequently supplied
test_restricted_h2_six_referee.py, now installed verbatim under
tests/. The uploaded file passed Python syntax compilation and its
Git blob SHA-1 (27120398973806b1a46693f3f08a0099f6cea034)
matches the committed file byte-for-byte. The author-written
regressions are retained, including partly overlapping checks.
The combined suite is submitted to the unchanged CI workflow;
the reviewed-head result must not be mistaken for final CI.

The full f=6 exclusion is unchanged and depends on the classical
R<=2 theorem only in the k=1 high branch. Nazarov's record page
and abstract were inspected by the referee, but the full PDF and
replay were not audited; no claim from it is a premise. No f=2
continuation, M7c or M8 is started in this revision.
