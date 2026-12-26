# M7b.3b.3 — author response to independent referee

Editor: David Joyner. Author: ChatGPT. Referee: Claude.
Reviewed head: 4bb157e5b47e3987cd79199a25afc6b453a56d45 (PR #19).
Recommendation reported by referee: accept with minor revisions.

## Revisions

1. The degree-16 square test has six distinct unfiltered positive integer
   values (ten hits when assignment/vector pairs are counted). Section 3
   and README now state explicitly that none passes the required
   t>=5, t=5 mod6 filter. No change to the exact envelope.
2. Section 1 attributes the Euler residue-one reduction to M7b.3b
   and retains the Nielsen and reviewed classical imports.
3. Section 2 and the supplier code comment note that order one is
   vacuous: the prime divisors of the four pairs' predecessors are
   all among 2, 3, 7, while s>=11.
4. Runtime defaults for limit, degree and grid are now resolved at
   call time. The diagnostic replay accepts explicit degree/grid as
   keyword arguments; record and replay use the same defaults. The
   verifier refuses noncanonical parameter settings even if a
   diagnostic run happens to exclude all its leaves. Added three
   parameter regression tests. The original referee monkeypatch
   interface replay(Q) is retained.
5. The chain dictionary follows the committed JSON's numeric label
   order, with a byte-for-byte regeneration regression. The pinned
   record's arithmetic values and key order are unchanged.
6. The supplied independent 93-test file is included unchanged,
   with Git blob SHA da679b190d204ce288a358b0407bfa32fd3fdf2f.
7. Verified original-head GitHub Actions run
   [52008339669](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/52008339669):
   Python 3.10 and 3.12 both succeeded. This is not a claim about
   the revised head. The referee separately reported 1535 passed,
   1 skipped, no failures on Python 3.10.20, 3.12.3 and 3.13.18
   with the independent file included.

The referee reported independent search counts 241/483/419/28,
identical five leaves and exact products, matching envelopes, a
second traversal with no high label above 300, valid witnesses,
27 rejected record mutations and 15 rejected invalid witness rows.
The referee summary's phrase about four ordinary residue-one labels
is stronger than needed: the pinned witnesses force at least three
distinct ordinary residue-one labels against U<=2, and the
independent file verifies precisely that contradiction.
The full separately named referee-report Markdown was not supplied;
this response records the pasted report summary and supplied code.

No new premise, exclusion, exponent cap, typed row, or later
milestone is introduced. Case B and Case C k=3 remain open.
No Nazarov result is imported. Do not merge before editor review.
