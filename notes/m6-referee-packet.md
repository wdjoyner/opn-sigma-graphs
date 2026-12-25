# M6 referee packet

Editor: David Joyner. Mathematical/programming author: ChatGPT.
Independent referee: Claude.

Review branch m6-euler-capacity against the merged PR #9 baseline
5f0b91dceb3b577c993071500faf4b7e2430cb96. Do not merge or begin M7.

## Suggested prompt

Independently referee Milestone M6 of https://github.com/wdjoyner/opn-sigma-graphs.
Read the original Clayton–Hansen paper, particularly equations
(5.13), (5.18), (5.19) and Section 6, and reconstruct the capacity
count without relying on the author's proof. Read notes/m6-design-report.md,
sigmagraph/euler_capacity.py, tests/test_euler_capacity.py, both M6 JSON
certificates, and the M5 design report and implementation.

Check whether reserving the full incoming exponent capacity at the
Euler prime when it is a single-factor image gives the stated additional
A_E demand. Verify all fresh-target disjointness claims, repeated factors,
and the residue-one capacity version. Check the modulo-12 source and
target count inequalities (not universal zero-edge rules). Verify that
the four new rows are necessary for every actual OPN, independently
expand both duals, and verify the committed compact JSON via M0.
Confirm the original M4/M5 models and stronger M4 certificates are
unchanged. Reconstruct and test all old and new extremal configurations
and the phantom example, using exact arithmetic. The witness proves
an LP optimum only. Check whether the claimed improvements are already
in the literature or implied by known bounds; no priority claim is made.

Run the full suite at the actual PR head, independently add tests as
appropriate, and give a recommendation (accept, minor revisions, or
major revisions) with concrete findings. Do not merge or start M7.

## Commands

    python -m pytest -q
    python -m pytest tests/test_euler_capacity.py -q
    python -m sigmagraph.euler_capacity
    python -m sigmagraph.euler_capacity --three-free
    python -m sigmagraph.euler_capacity --typed --three-free

Baseline CI: 838 passed, 1 skipped on both Python versions. Local clone
failed DNS; GitHub Actions supplies new full-suite evidence.
