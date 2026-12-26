# M7b.3b referee packet

Editor: David Joyner. Author: ChatGPT. Referee: Claude.
Base: merged PR #15. Proposed partial f=2 investigation only.

Please independently check the following before recommending merge.

1. Reconstruct the exact 3-budget and k>=2 reduction from M7b.1,
   the elementary ordinary-5 and 5/7 incompatibility proofs.
   Check the two exact lower products, Euler residues, and scope
   of Nielsen and the imported classical exclusions.
2. Verify the finite slot lemma: all unprocessed nonordinary,
   ordinary residue-one, and irregular residue-two labels are
   disjoint, and known incoming valuations at assigned ordinary
   residue-one targets reduce their remaining capacity. Forced
   pending residue-one labels must occupy the same slots.
   Check the monotone smallest-unprocessed-label envelope.
3. Independently reconstruct the regular residue-two smooth-value
   sum. Check ordering of unknown labels, strict rational
   reciprocal-square-root rounding, the low-degree exact
   square test, all vectors of higher degree via geometric
   series, and the final product bound. Explain why overlap of
   artificial padding across upper envelopes is harmless but
   cannot be interpreted as arithmetic realizability.
4. Independently replay the six searches and compare exact counts.
   The four substantive searches exclude p!=5 when E2=1,
   p=5,e=1, and 5/7 both absent in E2=0,k=2 or3. The
   ordinary-5 searches are redundant with the elementary proof.
   Verify branching coverage, pending-label handling, local
   lower/upper products, and no cutoff-based pruning. Check
   that unknown high/Euler exponents remain unbounded. If any
   leaf is unresolved, report it rather than claiming exclusion.
5. Verify Phi_6(5)=21 and the implication e>=9, the exact
   residual 3-budget and the 5-adic LTE budget. Confirm that
   the remaining disjunctions are not complete exclusions.
6. Inspect the optional typed rows on coarse and singleton
   partitions, including vacuous rows. Independently expand
   single-row certificates; probe changes to row name, f, k,
   scopes, assumptions and acceptance. Verify old M7b.3a
   rows/columns and certificate semantics are preserved.
7. Run the full suite and new tests; report versions and counts,
   and identify any failing legacy tests separately. Independent
   tests and alternative cutoff/rounding diagnostics are welcome.
8. If accessible, obtain and review Nazarov's manuscript and
   supplements independently. The reported conclusion is not
   a premise. Ochem–Zelinsky Sections 1–3 are the method precedent.

Files: notes/m7b-3b-design-report.md, notes/m7b-3b-arithmetic-record.json,
sigmagraph/restricted_h2_ordinary_three.py, sigmagraph/certificates.py,
tests/test_restricted_h2_ordinary_three.py, README and roadmap.

Recommendation requested: accept, minor/major revisions, or reject.
Do not merge or begin M7b.3c/M7c/M8 in the referee session.
