# M7b.3b.5b — independent referee packet

Review the proposed complete Euler-97 exclusion under the
accepted M7b.3b.5a residual Case C k=3 disjunction.

Files:
- notes/m7b-3b-5b-design-report.md
- notes/m7b-3b-5b-arithmetic-record.json
- sigmagraph/restricted_h2_case_c_euler97.py
- tests/test_restricted_h2_case_c_euler97.py

Please work read-only, independently reconstruct the proof
and computations, and do not merge or begin later research.

## Review points

1. Scope: confirm the accepted residual p=97 branch and the
   distinction between this exclusion and complete Case C.
2. Capacity: rederive forced ordinary 13 and61 when s is
   neither, the two incoming units at13 and one at61,
   and the one-irregular-source bound. Verify the base K.
3. Finite disjunction: independently factor all eligible
   small F(t); verify 39 compatible seeds, no free seed,
   109 distinct s candidates, and coverage of unbounded s.
   In particular a threshold on ordinary labels is not a
   bound on s; do not drop the free-seed check.
4. Fixed-support prefix and tail: verify the rounding,
   all degree vectors, the quadratic filter, and the
   geometric sum bound. Check all 109 exact inequalities
   and the maximum ratio at s=307, including the correct
   smallest possible irregular source for each candidate.
5. All-large complement: independently verify the
   two-variable zero-s prefix/tail and the sum over every
   positive-s vector, and the strict rational inequality.
6. Special s=13,61: independently reproduce the exact
   29/23-node searches, terminal counts, leaf arithmetic,
   and transcript digests using the reviewed M7b.3b.5a
   fixed-support method. Check the initial 7 multiplicity.
7. Replay/scope: check canonical record and finite-row
   digest, missing premise, changed parameters, altered
   candidates or scope, and weaker parameter runs. Check
   the full suite, preferably on Python 3.10 and3.12 as
   well as the available local version. Provide an
   independent regression test file and referee report,
   with any unverified points clearly marked.

The preceding five premises of M7b.3b.5a are inherited;
this increment does not independently reprove them.
No Nazarov or Singh premise is used.

## Commands

    python -m sigmagraph.restricted_h2_case_c_euler97
    python -m pytest tests/test_restricted_h2_case_c_euler97.py -q
    python -m pytest -q

Expected new author suite: 9 passed. Local author run was
Python 3.13.5 in a standalone repository layout.
