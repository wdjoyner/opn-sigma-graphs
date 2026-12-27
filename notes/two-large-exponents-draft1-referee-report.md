# Referee report: "Odd perfect numbers with two large even exponents", Draft 1

**File reviewed:** `notes/two-large-exponents-draft1.tex` on main at `56cf1ea`
**Referee:** Claude (ChatGPT is the author; David Joyner is the editor)
**Date:** December 27, 2026

## Recommendation

**Accept with minor revisions.** I found no mathematical error. No theorem, constant or table entry needs to change. The revisions are expository and are made in the attached Draft 2.

## What I checked, and how

| Item | Check | Result |
|---|---|---|
| Proposition 3.1 (57 divisors) | Reran every row with my own tree code and my own primality tests | All 57 close; survivors of [9, 241] are 13, 71, 103, 241 |
| Lemma 4.1 (small primes) | Reran the five assignments with my own code; ran the repository's short replay | Agrees, with one difference described below |
| Theorem 1.1 final bound | Recomputed with exact fractions | τ = 0.146165; bound 324080075256375/183884866348547 = 1.7624 |
| Section 6.1 inequalities | By hand: A(y), T(D), the character sums, the loss terms | Correct |
| Section 6.1 constants | Numerically: W(D)/L², G(D)/L², the product over q ≡ 2 mod 3, surplus ratios | All hold with room (e.g. G(D)/L² ≥ 0.157 against c₀ = 0.0868) |
| Section 6.2 table | Recomputed the ten entries | 66.58, 61.77, 56.98, 52.95, 49.78 and 39.01, 36.17, 33.36, 31.01, 29.15, all below the rounded values |
| 59.1 and 35.35 | Arithmetic | Correct |
| Section 8 final bound | Recomputed G_j, c_j, V, W, u in floating point | u = 0.229527; bound 1.994439 |
| Section 9 | Recomputed | 1.4845 and 0.232348 |
| Lemma 6.1 | Read the proof; checked the mean-square identity and the discard count | Correct |
| References | Located Ochem–Zelinsky and Nazarov online | Both exist; both are preprints |

Not rerun for this report: the interval computations behind B₀, B₁ and the counts 890748, 241702, 5605, 322. Those were reviewed at stages M7b.7 and M7b.8.

## Findings

**Major mathematical errors:** none found.

**Minor revisions (all made in Draft 2)**

1. **Lemma 4.1, small Euler prime.** The proof says "in the remaining trials passing this test" without saying what the test decides. The replay does this: if r has even order modulo q the trial is closed, because that order must divide the odd number a+1; otherwise it checks r ≡ 1 mod q and continues. Draft 2 states the cases explicitly and adds a worked example (q = 5, d = 13), which was the only trial in my rerun to reach the last step.
2. **Dependence on supplementary factors.** With generic witnesses only (primes below 10⁶ plus a prime cofactor) my rerun leaves 383 open in the three free rows and 1217 open in the second row. The repository's certified supplementary factors close them. Theorem 1.1 does not depend on this: granting both primes raises the bound only to 1.7685. Draft 2 records this as a remark.
3. **Corollary 1.2.** Its second assertion rests on the Ochem–Zelinsky preprint. Draft 2 names it as a hypothesis and says "preprint" in the text.
4. **Reused letters.** x, y, z, u, v, h, B, S, T, C and W each had two or three meanings. Draft 2 separates them.
5. **House style.** 12-point Times; an AI-disclosure sentence opening the abstract; Acknowledgments; notation, results and related work as subsections of the Introduction; at least one example per section; a glossary; a revision log; author-year citation keys; "neighbor".

**Optional**

- The d = 43 row has a five-line hand proof. Draft 2 includes it as an example.
- Section 9: the uniform estimate alone reaches the required 0.23235 only for log x > 152. Draft 2 adds this as an example of what must improve.

## Not verified

- Nagell's original paper (as the draft says) and the full text of Nazarov's preprint.
- Independent human refereeing has not taken place.

Sources: `notes/two-large-exponents-draft1.tex`, `examples/two_large_exponents.py`, `notes/m7b-7-design-report.md`, `notes/m7b-8-design-report.md` and `notes/m7b-8-arithmetic-record.json` at 56cf1ea; arXiv:2607.19746; aixiv.online/abs/2612.05849.
