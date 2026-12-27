# Independent review request — M7b.4

David Joyner is editor. ChatGPT is author. Claude is asked to
referee the proof and code independently. Please work read-only
against the PR head and report its SHA. Do not merge or start later
milestones. Use scratch code for independent calculations before
comparing the author's implementation.

Read [the proof](m7b-4-design-report.md), [the exact record](m7b-4-arithmetic-record.json),
[the module](../sigmagraph/restricted_h2_layers.py) and
[the tests](../tests/test_restricted_h2_layers.py). Base 2c98f1f.

1. Reconstruct the dependency chain through PR #24. Check all f<8
   cases, Nielsen, the classical small-support assumptions and the
   secondary Nagell qualification. Distinguish the standalone f≥8
   step from the combined theorem. Check the status of H<2.
2. Re-derive the budgets, the cut with B and J, the primitive-divisor
   argument for odd indices and the residue-one count b τ(m).
   Identify anything used by the tree that is stronger than Euler
   form, elementary arithmetic and exact balance.
3. Check every layer product against (3^d−1)/2 with multiplicities.
   Verify selected factors independently. Check that a missing
   cofactor can only weaken closure. For d=9 inspect all seven role
   pairs at 13 and 757. Look for duplicate suppliers, returning edges,
   overfull pending labels, premature use of ordinary status and
   equality at the lower threshold.
4. Write a separate traversal. Rebuild incoming counts from assigned
   sources at each node. Try a different order, for example increasing
   bit length then decreasing prime within a bit length. Check all
   open assignments rather than just their number. For the canonical
   order compare counts, least lower bounds and transcript digests
   using §8. Avoid expanding arbitrarily long chains ahead of small
   forced labels. A search timeout cannot close a branch.
5. For 13 and 43 verify the forced fifth layer for p=5. Check that
   the occupied p=797161 option is treated separately. Replay all
   ordinary seeds, including 431 in its own row. Check 41, 383,
   the large Euler choice and the free Euler cases. Confirm that a
   seed creates no extra incoming edge. Test a weaker cutoff.
6. Recompute the upper product from scratch with exact fractions.
   Check 240 slots, all three actual classes, padding, both possible
   support sizes and zero support, degree-zero subtraction and the
   infinite tail. Locate the closest lower excess. Try 248 and 249
   slots. Check the disjunction at every odd index 9 through 57
   and the claimed restrictions beyond that interval.
7. Probe missing premises, changed assignments, a shortened layer
   list, altered transcripts, self-consistent regeneration, failed
   envelopes and stronger conclusions. Run the focused and full
   suites with versions and skipped-test reasons. State precisely
   what was independently recomputed.

Please return a recommendation, findings by severity with reproducible
counterexamples where applicable, exact counts and margins, and
a standalone regression test file. No novelty assessment is required.
