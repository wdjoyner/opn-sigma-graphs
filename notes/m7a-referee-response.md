# M7a author response to independent referee

Editor: David Joyner. Author: ChatGPT. Referee: Claude.
Recommendation: minor revisions. PR #12, prior head
`17abb54e2076126faefaf0cb9d92c7b6dfd02ff1`. No merge and no M7b, M7c or M8 implementation.

## Disposition

1. **Classical citation.** Added the odd-prime divisor / power-of-two
   reduction and checked Bennett–Walsh Theorem 1.2 directly. The unique
   positive solution of 4Y^4−3Z²=1 is (1,1). For t with an odd prime
   divisor use Nagell's odd-prime result as stated in secondary references.
   Bugeaud–Mihăilescu Theorem NL covers the coefficient-one equation;
   Theorem 2 is a reduction, not a standalone coefficient-three
   theorem. Ribenboim (3.4)(b) states the full coefficient-three
   exclusion. Nagell's original is not inspected. Bibliographic years
   differ: Bugeaud–Mihăilescu [12] lists 1920; 1921 is also reported.
   The square case at (313,181) is genuine.
2. **Scopes.** Added RESTRICTED and IMPORTED to Scope. New M7a rows
   are separately marked, and the optional theorem hypothesis is not
   carried by the other slice rows. In-memory verification requires
   model assumptions; the explicit model constructor supplies them.
   Serialized verification requires caller acceptance in addition
   to row and record metadata. An unused imported row does not
   require accepting the imported theorem. The default verifier still
   refuses nonzero conjectural multipliers. The old arithmetic verifier,
   rows and committed certificates retain their semantics. A deliberately
   dishonest scope label is not detectable by a metadata gate.
3. **Square-full example.** Corrected attribution: the example settles
   Question 9, was reportedly found by several people, and has five
   distinct factors. The attached referee suite proves primality and
   checks the identity. The two-prime question is not answered.
4. **Singh.** Documented the referee's limited inspection, native
   compiler trust and absence of independent replication. No assumption
   of H=1 nonexistence is added.
5. **Tests.** Incorporated the supplied test_restricted_referee.py
   without editing it. Added scope-specific regression and negative tests
   and updated the author record test for explicit opt-in. The referee
   reported 1119 passed, one skipped on Python 3.13. Prior CI on Python
   3.10 and 3.12: 1084 passed, one skipped, no failures
   ([run](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51866722346)).
   The revised branch uses the same workflow. Local git DNS unavailable;
   no local full-repository test run is claimed.

## Further research

The referee's regular/irregular split and S-unit direction are recorded
in Section 5, with the explicit S-unit reduction and its outstanding
source/constant check. The fixed-H=2, 3-free, both-exceptional-primes
residue-two exclusion is recorded as a proposed next-stage lemma.
The unbounded family remains a limitation of the stated relaxation;
no uniform linear bound or nonexistence theorem is asserted.

The full separate m7a-referee-report.md was not supplied; this is
a response to the editor's pasted referee summary, not the full report.
