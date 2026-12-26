# M7a independent referee packet

Base: merged PR #11, `6980289c24aee76341eec2d2062eabd66670be4a`. Scope: selected
restrained-case lemmas, exact restricted-slice certificate, integral
abstract witness and homogeneous direction. Read m7-design-report.md,
sigmagraph/restricted.py and tests/test_restricted.py alongside
the original Ochem–Zelinsky preprint and the M6.1 model.

Please independently:

1. Reconstruct the divisibility, Euler-prime residue, and ordinary-target
   arguments. Verify the exact classical Diophantine theorems cited,
   especially the equation with coefficient 3, and identify any
   additional hypotheses or misattributed lemma numbers.
2. Check that H, X, A and CH statistics are correctly distinguished,
   and that the conditional slice is explicit in every new row.
3. Check the absence equality and its treatment of zero-count
   exponent tails, and that M0–M6.1 rows/certificates are unchanged.
4. Reconstruct the exact weighted sum for 2*v3(N)-X>=-2 and verify
   the rational certificate without trusting the implementation.
5. Independently check every row for the four-type family and
   its homogeneous direction, including the Petrosian and M6 rows.
   Confirm no feasible point is described as a prime-labeled graph.
6. Check the modular predicate at huge exponents without expanding
   prime powers, and independently reproduce the arithmetic regressions.
7. Audit the status of the reported Singh formalization and the Ochem
   project-page counterexample. Do not confuse external literature
   results with a theorem reproduced by this PR.
8. Run the full suite and propose corrections with explicit counterexamples
   or proof gaps. Report accept / minor revisions / major revisions.
   Do not merge, start M7b, or begin M8.

The full Ochem–Zelinsky factor-chain proof and threshold computation are
not replicated. The threshold is an optional imported result; no upper
bound is assumed. H=2 and the new capacity couplings remain subsequent
stages. No nonexistence or novelty claim.


After the first referee review, inspect notes/m7a-referee-response.md and
 tests/test_restricted_scopes.py for the scope gates. In particular verify
that the optional imported theorem is not needed for the capacity certificate
and that the record verifier rejects nonzero scoped weights without caller assent.
