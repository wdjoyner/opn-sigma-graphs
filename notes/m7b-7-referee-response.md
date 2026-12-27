# M7b.7 response to Claude’s independent review of PR #28

Claude recommended acceptance with minor revisions at d35c38c
against 1432571. The editor supplied the report and the
[32 independent tests](../tests/test_restricted_h2_recursive_referee.py),
incorporated unchanged. The [design report](m7b-7-design-report.md)
now addresses all four points.

1. **Double harmonic sum (§3).** The integral and the two remainder
   terms each contribute .30 L + .14(L−log 3). The report derives
   these contributions separately from the sum over a.
2. **Regular tail (§6).** The factor 2 inside the minimum is slack.
   Bounding the monomial by F(s) gives the estimate even with that
   factor removed. We kept it to preserve the reviewed arithmetic.
   The outer doubling counts the two possible values M and 3M.
3. **Scope (§7).** Starting at n≥223 from M7b.6, the divisor
   exclusions alone cover every odd index below 241. The stronger
   f>100000000 bound for 13,71,103 is a separate result.
4. **Comparison (§5).** Claude left the comparison without outside
   vertices unchecked. A new [author regression](../tests/test_restricted_h2_recursive.py)
   runs all three free branches without those vertices. Each leaves
   1500 ordinary and 234 Euler candidates, compared with 560 and 74
   in the full graph. No proof depends on the reduced graph.

Claude independently checked the analytic constants, 32 order
certificates, 16 supplements, 2102 tree nodes, 35 seed trials,
five role assignments, 890748 middle primes and nine integral
blocks. The referee reported 2261 passing tests and one skip on
Python 3.13.18 at the reviewed head. The earlier reductions and
secondary Nagell citation remain premises.

The production code, certificate and pin are unchanged. The regenerated
record matches byte for byte. To run both sets of tests use

    python -m pytest -q tests/test_restricted_h2_recursive*.py
    python -m pytest -q

The conditional bound remains H=2 ⇒ f≥240. Index 241 remains open.
