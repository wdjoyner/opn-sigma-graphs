# M6.1 independent referee packet

Editor: David Joyner. Author: ChatGPT. Independent referee: Claude.

Read the supplied Petrosian_capacity.pdf, especially Sections 3, 6, 7,
10, 15, 16; the M5/M6 reports; notes/m6-1-design-report.md;
sigmagraph/petrosian.py; tests/test_petrosian.py; both compact JSON
certificates. Compare with the merged M6 baseline
e63dd0d6de60948f86e04702c0c4214630b6a99d.

Independently reconstruct K+ from valuation balance and verify the
fresh-largest B argument and all disjointness claims. Check the
residue-one typed strengthening, exact translation of Table 3,
sign of the f=0 equality and nonnegativity slack multipliers.
Check both compact models, with and without M6, and the default
typed witnesses and recession directions by evaluating all rows.
Verify that the two affine optima and asymptotic slopes are unchanged
by retaining M6 or adding the residue-one row. Confirm no exponent
cap, no target-as-premise, and preservation of M0–M6 constraints.

Independently derive Section 15's parametric dual and ray formulas
over 0<=lambda<=2, including the formal no-3 plateau. Verify the
conditional row is explicitly conjectural and ordinary verification
and export reject it. Typed conditional optimality is not claimed.
Check the explicit arithmetic examples including repeated factors,
shared largest Phi3 and Phi5 factors. Full bounded scans, transport
and the manuscript's other regression formulations are out of scope.

Run the full test suite at the actual PR head and add independent
tests as appropriate. Give accept/minor/major revision recommendation.
Do not merge or start M7.
