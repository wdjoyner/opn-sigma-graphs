# Revision log: "Two high exponents in an odd perfect number"

Authors: ChatGPT (OpenAI) and Fable (Claude, Anthropic). Editor: David Joyner.

## Draft 1 to Draft 2 (January 1, 2027)

Prepared by Claude from its referee report on Draft 1
(`two-high-exponents-draft1-referee-report.md`). No theorem, table entry or
proved constant of Draft 1 changed. Statement numbers of Draft 1 are unchanged.
The new statements are Theorem 8.1 and Proposition 8.2.

Correction

- Section 7: the displayed choice of K was too small for small W (at W = 245,000
  and p = 3217 it gave K = 1 while J = 15 is allowed and 3217^15 > M). The paper
  now states the range sqrt(2W) >= 13·715 in which the formula holds, says to add
  one below it, and records the example. `sigmagraph/ordinary_inputs.py` adds one
  in the small range; a test at W = 245,000 was added. No recorded sample changes.

Additions

- Section 8, "Prime indices above 241" (Claude): Theorem 8.1 excludes the 21 primes
  from 251 through 373 as divisors of f+1 under H = 2, by role trees. Proposition 8.2
  combines this with the earlier conditional results to raise f >= 240 to f >= 378.
  Code `sigmagraph/index_frontier.py`, data `m7b-16-certificates.json`, record
  `m7b-16-record.json`, note `m7b-16-index-frontier.md`. **Not yet refereed.**
- Section 1 now has subsections for notation, for the results and their hypotheses
  (three groups: unconditional, 3 high, conditional on M7b.5–8), and for earlier work.
- The hypotheses "H = 2 and f >= 4" are stated in Theorems 3.2 and 4.1; the inherited
  inputs are stated in Section 6 and Theorem 7.2.
- Theorem 5.2: the sieve inequality and the sum G(D) are displayed, with two sample
  values; the role of each finite product is stated; rows 3 and 4 of the table are
  marked as superseded.
- Examples: after Theorem 4.1 (R inside {601}; the near-extremal q = 631), Section 6.3
  (n = 2·10^11), after Theorem 7.2 (W = 10^6 M), and in Section 8 (index 251).
- Glossary rewritten with fuller entries; added absent, retained, regular and
  irregular, rising, capacity, index, role tree, weight.
- Bibliography: added the companion paper (two large even exponents, Draft 4),
  Steuerwald, Ochem–Zelinsky, Fletcher–Nielsen–Ochem and Nielsen.
- Abstract and acknowledgments name both AI models and the editor.
- Small wording fixes in the proofs of Theorems 2.1 and 4.1 and Proposition 5.1.

Authorship

- Claude is added as second author because Section 8 is a new result. The editor
  may prefer to keep Claude as referee only and move Section 8 to a separate note.

Sources not consulted

- Montgomery–Vaughan (1973) was not opened. The statement used, N + 1/δ in
  inequality (1.4), was checked against secondary descriptions only.
- Steuerwald (1937), Nielsen (2015), Fletcher–Nielsen–Ochem (2012) and the
  Ochem–Zelinsky preprint are cited as in the companion paper and were not reread.
- The Cunningham table was read through an automated excerpt. Every factor used was
  verified by division, and every prime by a certificate in the repository.

Not done

- The M7b.5–8 premises were not re-examined.
- The sieve was cross-checked independently at 10^8 and 10^9, not at 4·10^9.
- README and roadmap history sections were left as written; a new section was
  appended to each.
