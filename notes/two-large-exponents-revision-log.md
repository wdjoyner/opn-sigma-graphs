# Revision log: "Odd perfect numbers with two large even exponents"

Authors: ChatGPT (OpenAI) and Fable (Claude, Anthropic). Editor: David Joyner.

## Draft 3 to Draft 4 (December 28, 2026)

Prepared by Claude from the referee reports on Draft 3 by Gemini and by ChatGPT.
No theorem, table entry or proved constant changed.

Corrections

- Section 6.1: the decimal bounds were `c_0 > 0.0867` and `c_1 > 0.1482`. The first is too
  coarse to certify the table entries 57 and 53 (it gives 57.036 and 53.004). They are now
  `c_0 > 0.08679` and `c_1 > 0.14823`, and the text says the table is evaluated from the
  exact rational values. The table itself was correct. (Gemini)
- Example 10.5: the sentence saying the orientation divisor does not show which primes are
  ordinary was wrong; coefficient one identifies them. Replaced. (ChatGPT)
- Remark 10.7: the Eisenstein-integer cover was stated as if constructed. It is now posed
  as a question, with the two obstructions spelled out. (Gemini, ChatGPT)
- Section 1.2: all three assertions of Theorem 1.3 are computer-assisted, not two. Added
  what Theorem 1.4 uses for each constant. (Gemini)
- Section 8.1: the step from "split" to "not divisible by three" now cites the exponent
  conditions it needs. (Gemini)

Additions

- Proposition 10.6 (nonnegative rank if and only if a directed cycle), with proof,
  contributed by ChatGPT. Checked on all 2838 connected graphs below 3000 by the script.
- Section 10.2 (definitions of chip-firing and linear equivalence) and Example 10.2
  (the graph of 6 worked by hand).
- Remark 3.4: `M_13`, `M_71`, `M_103` are the prime values of `M_d` for prime `d` in
  [9, 240]; and 39, 213, 309 in the divisor set give `3 ∤ n` in the families.
- Short clarifications in the proofs of Lemma 4.1 and Theorem 1.1, Example 5.1,
  Lemma 6.1 (hypothesis and a one-paragraph outline), Sections 2, 7.1 and 8.2.
- Glossary entries: chip-firing and linear equivalence, effective divisor, canonical divisor.
- Appendix A names the routine for the 70 exponent trials and the commit of the rank script.

Other changes

- Numbering: Sections 1 through 9 keep their Draft 3 numbers. Section 10 was reorganized;
  Draft 3's Lemma 10.2, Proposition 10.3, Example 10.4 and Remark 10.5 are now Lemma 10.3,
  Proposition 10.4, Example 10.5 and Remark 10.7.
- Author line: ChatGPT and Fable (Claude) as authors, David Joyner as editor.
- Section 10 writes `rk` for divisor rank and `m` for a general integer.
- Proposition 10.4 renamed "Orientation divisors of an odd perfect number".
- The revision log moved from an appendix of the paper to this file.

Referee suggestions not adopted

- Moving the AI-disclosure sentence out of the opening of the abstract (both referees).
  The house style keeps it first.
- A diagram of a role tree in Section 3 (ChatGPT). Left for a later draft.

Verified for this draft

- Baker–Norine, Theorem 1.12, is the Riemann–Roch theorem for graphs, and their graphs are
  loopless multigraphs.
- Backman's paper exists as cited (arXiv:1401.3309); its journal pages were not checked.
- The three free rows have identical propagation counts (560, 74) and least Euler
  candidate 3217, from `notes/m7b-7-arithmetic-record.json`.

## Draft 2 to Draft 3 (December 27, 2026)

- Section 10 added by Claude at the editor's request: the divisor-sum graph as an oriented
  multigraph, a connectivity lemma, the orientation-divisor proposition, a table of ranks
  and a scope remark. Nothing in Sections 1 through 9 depends on it.
- Three glossary entries, four references, and one sentence each in the abstract and outline.
- `examples/orientation_rank.py` added.

## Draft 1 to Draft 2 (December 27, 2026)

Following Claude's referee report (`notes/two-large-exponents-draft1-referee-report.md`).

- No theorem, constant or table entry changed. The referee found no mathematical error.
- The proof of Lemma 4.1 was rewritten to state the cases for a small Euler prime. Draft 1
  did not say that an even order of `r` closes a trial.
- Examples 3.3 (the row `d = 43` by hand) and 4.2 (`q = 5`), and Remark 4.3 (robustness),
  are new, from the referee's separately written rerun.
- Corollary 1.2 names the Ochem–Zelinsky preprint as a hypothesis of its second assertion.
- Reused letters were separated.
- The Introduction gained subsections for notation, results and related work. Examples,
  a glossary and Acknowledgments were added. The text is set in 12 point Times.

## Sources not consulted

- Nagell's original paper (the result is taken from secondary sources).
- The full text of Nazarov's preprint (only the abstract and author summary).

## Not independently reviewed by a human

All refereeing to date is by AI models.
