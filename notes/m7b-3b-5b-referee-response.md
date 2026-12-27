# Response to independent review of M7b.3b.5b (PR #22)

**Recommendation received:** accept with minor revisions. The
referee found no mathematical gap, implementation error or
unsupported premise in the conditional Euler-97 exclusion.

Reviewed head: `a7799265b76739cfd4109210ccbe1c6eb0abb4b7`.

## Revisions

1. Sections 5 and 6 of the design report now explain parameter
   sensitivity. At D=16 and the pinned grid the tight s=307 row
   closes with irregular prime floor 907 but fails with 887.
   Degree 8 at the production floor gives a ratio about 2.00073.
   The all-large complement remains open at L=900 (ratio about
   2.00196); L=800 also leaves the s=307 row open. These are
   limitations of the chosen envelope, not bounds on actual prime
   labels. No claim of global parameter minimality is made.
2. Committed all 73 independent referee tests unchanged in
   `tests/test_restricted_h2_case_c_euler97_referee.py`.
   The Git blob hash b7f1471e45737f0c13ee9f13d44cc187841e6b4e
   matches the supplied file byte for byte.
   The tests detect omission of the finite tail inequality,
   unresolved finite candidates and unresolved special-search leaves.
3. Retained the synthetic free-seed, free-irregular-seed and
   61^2 rejection tests in the independent file. Section 3 now
   explains why they are needed and distinguishes their synthetic
   inputs from actual F(t) values.
4. Section 1 explicitly names the five premises inherited from
   the accepted M7b.3b.5a residual disjunction. The verifier's
   explicit premise remains that disjunction; no additional
   theorem is assumed.
5. [GitHub Actions run 52033551320](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/52033551320)
   passed on Python 3.10 and 3.12 for the reviewed head.

## Independent verification

The referee reproduced the 39 compatible seeds, 109 candidates,
all finite inequalities and their digest, both exact special
searches (29 and 23 nodes) and their transcript digests, the
unbounded complement, and the byte-identical canonical record.
The tightest finite bound is approximately 1.9997577717 at s=307,
and the all-large bound approximately 1.9944697888. No unresolved
Euler-97 configuration remains under the accepted premise.

The referee reported 1826 passed, 1 skipped and 0 failed on
each of Python 3.10.20, 3.12.3 and 3.13.18, including the 73
independent tests. All supplied tests are committed without
modification. The production module and arithmetic record
are unchanged. Reviewed-head CI and the referee's reported
local suite are not revised-head CI results; the revised
integrated suite is submitted separately to GitHub Actions.

The referee did not re-prove M7b.3b.5a or its inherited premises,
and did not investigate Euler 13 or the outside-A0 branches.
The latter cases remain open. No new typed-model row or
certificate API change is included. No merge or M7b.3b.5c
work has been performed.
