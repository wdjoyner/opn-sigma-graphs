# M7b.1 independent referee packet

Editor: David Joyner. Author: ChatGPT. Independent referee: Claude.

Suggested prompt:

Please independently referee the M7b.1 pull request on https://github.com/wdjoyner/opn-sigma-graphs (branch m7b-h2-capacity). Base is merged PR #12. Do not merge or start M7c or M8. Read notes/m7b-design-report.md, sigmagraph/restricted_h2.py, changes to certificates.py and relaxation.py, and tests/test_restricted_h2.py, alongside M7a and M6.1. Reconstruct rather than merely repeat the arguments.

1. Check the regular/irregular capacity count including ordinary 3 and the disjoint Euler contribution to 3. Verify both S-unit reductions, particularly conjugation, orientation, the rank of G, place count, injectivity, and the exact original statement of Beukers–Schlickewei Theorem 1.1. Recompute 2^(9k+16) and the H=2 constants.
2. Check the classical k=0,1 bounds, including the distinct-source exclusion for F(s)=r and F(t)=3r. Audit the imported prime-power results if possible. Verify Nielsen's bound and the effective finiteness conclusion. Look for earlier fixed-H bounded-v3 finiteness or sharper uniform smooth-value bounds.
3. Independently examine all three statuses of 3 and both Euler residues; verify the k>=2 exclusions, exact 3-adic identity, order/reciprocity conditions, conditional factor chains, and abundancy restriction. In particular do not infer the H=1 Euler residue restriction for H=2. Separate proved claims from conjectures and external unverified results.
4. Check preservation of the M6.1 rows and columns, zero masks against phantom mass, the 13 constraints, the scope-aware certificate gate (try wrong case, wrong k, omitted theorem, cross-use of M7a assumptions, and scope tampering), and independently expand the exact multiplier maps. Check zero-weight semantics and legacy certificates.
5. Verify every row on the five-type base point and homogeneous direction for k=1 and k=2, using exact arithmetic, and distinguish phantom directions from phantom-free points and actual prime-labeled graphs. Run the full test suite on Python 3.10 and 3.12 if possible; report exact counts and any failures. A useful independent regression file is welcome.
6. Consult recent related literature including Nazarov's December 15 preprint, but do not assume its claimed computational exclusions or Singh's formalization. Identify what is genuinely proved here, what is new only to the project, and the most promising next M7b continuation (not M7c).

Report a recommendation (accept, minor revisions, major revisions, reject), all mathematical or implementation issues, and any further independently proved results. Please be explicit about unverified sources, tests not run, and whether each conclusion is about an LP or actual OPNs.
