# Revision log: "Odd perfect numbers with at most two high exponents"

Authors: ChatGPT (OpenAI) and Fable (Claude, Anthropic). Editor: David Joyner.

## Draft 1 (January 1, 2027)

Assembled by Claude at the editor's request from three sources:

1. "Two high exponents in an odd perfect number", Draft 2 (`two-high-exponents-draft2.tex`).
   Its text is reused with small changes of wording. This paper supersedes it.
2. "Two increasing paths give insufficient abundancy", M7c.1–4, Draft 2, by ChatGPT
   (`m7c-draft2.tex`, PR #44, under review when this was written). Rewritten in the
   notation of source 1. This paper supersedes its Sections 1–5 and 8–10.
3. The balance note (`m7c-balance.md`, formerly labeled M7c.4) by Claude.

The companion paper "Odd perfect numbers with two large even exponents", Draft 4, is
quoted (Proposition 6.1, Theorem 6.2) and not reproduced. It remains a separate paper.
The graph-equivalences paper is not part of this one.

### Concordance

| Here | Source | There |
|---|---|---|
| Lemma 2.1, Corollaries 2.2, 2.4 | balance note | Lemma A, Corollaries A1–A5 |
| Lemma 2.5 | M7c Draft 2, Section 6 (statement); balance note §3 (proof) | unnumbered lemma |
| Lemma 3.1, Theorem 3.2 | two high exponents, Draft 2 | Lemma 3.1, Theorem 3.2 |
| Theorem 4.1 | two high exponents, Draft 2 | Theorem 4.1 |
| Proposition 4.2 | balance note | Proposition B, now split by rising and non-rising |
| Lemma 4.3 | M7c Draft 2, Section 8 | Lemma 1 of M7c.2 |
| Lemma 5.1 | M7c Draft 2, Section 1 | in the text |
| Theorem 5.2 | M7c Draft 2 | Theorem 1.1 |
| Lemma 5.3 | M7c Draft 2, Section 5 | Lemma 5.1 (M7c.3 Lemma 2.1) |
| Theorem 5.5 | M7c Draft 2, Section 10; balance note §4 | the uncapped valuation bound, for H = 1 only |
| Corollary 5.7 | balance note | Corollary A2 |
| Proposition 6.1, Theorem 6.2 | two large even exponents, Draft 4 | Proposition 3.1, Theorems 1.1 and 1.3 |
| Theorem 6.4 | two high exponents, Draft 2 | Theorem 2.1 |
| Theorem 6.5 | two high exponents, Draft 2 | Theorem 8.1 |
| Theorem 6.6 | two high exponents, Draft 2 | Proposition 8.2 |
| Proposition 7.1, Theorem 7.2 | two high exponents, Draft 2 | Proposition 5.1, Theorem 5.2 |
| Section 8 | two high exponents, Draft 2 | Section 6 |
| Theorems 9.1, 9.2 | two high exponents, Draft 2 | Theorems 7.1, 7.2 |

### Notation changes

- The Euler prime is p throughout (E in the M7c notes); h = (e+1)/2 (m in M7c.3).
- S, T are the split and nonsplit ordinary primes (P, Q in M7c); n = |S|.
- G(q) = F(q)/3 is the reduced image (T(p) in M7c).
- A, D are the split ordinary primes with prime and composite reduced image;
  α = |A| and δ = |D| (b and U in M7c). U is kept for the set of rising sources.
- V is the set called R in M7c.3; R is kept for the initial targets.
- "Index" means an odd divisor d > 1 of f+1. The letter n is not used for f+1.

### Changes of substance relative to the sources

- Theorem 6.6 is stated without the phrase "assume the hypotheses under which the
  companion paper proves f ≥ 240": it needs only Theorem 6.2, and the one composite
  index in range, 355 = 5·71, is named.
- Proposition 4.2 is stronger than Proposition B of the balance note: rising members
  of D get coefficient 2/3.
- Theorem 5.5 is proved here only for H = 1. The general version and the parity rows
  modulo 12 of the M7c notes are not reproduced.
- The independent proof that δ ≥ 1 (M7c.3) is reduced to an example after Lemma 5.3.

### Status

See the table in Section 1.2. Not refereed: Lemma 2.1 and its corollaries,
Proposition 4.2, Theorem 6.5, the second bound of Theorem 5.5. Checked by Claude
while assembling, with the numbers recomputed: Theorem 5.2 (1.9911), Lemma 5.3,
Lemma 4.3, the first bound of Theorem 5.5.

### Sources not consulted

- Yuan (2005) on Goormaghtigh's equation: cited from secondary descriptions; not used
  in any proof.
- The Nagell–Ljunggren theorem is quoted through Bugeaud–Mihăilescu (2007), as in
  the companion paper; the primary sources were not opened. It is used only for the
  second bound of Theorem 5.5.
- Montgomery–Vaughan (1973), Steuerwald (1937), Nielsen (2015),
  Fletcher–Nielsen–Ochem (2012) and the Ochem–Zelinsky preprint were not reread.

### Not done

- The analytic sections of the companion paper were not merged in. Doing so would
  add about 20 pages and require changing its notation (n, U, Q, calligraphic S).
- No house-style pass on the reused Sections 7–9 beyond what Draft 2 already had.
