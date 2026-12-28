# Revision log: Graph-theoretical equivalences to the odd perfect number conjecture

## Draft 1 to Draft 2 (December 28, 2026)

Draft 1 was written by Fable (Claude, Anthropic) and refereed by ChatGPT (OpenAI).
Draft 2 was prepared by Fable from that report. ChatGPT is now a co-author.
All Draft 1 statement numbers are unchanged. New statements were placed at the
ends of Sections 4 and 5.

### Corrections

| Item | Draft 1 | Draft 2 |
|---|---|---|
| Proposition 6.1 (spoof) | Claimed the Descartes spoof satisfies Theorems 3.1, 3.2, 3.5, 4.1, 4.3, 5.1 | Split in two. (a) It satisfies the forms that use only the product of local factors (3.2, 4.6, the sum identity of 4.1, 4.9, 4.11). (b) It does not satisfy the sigma-graph forms (3.1, 3.5, 4.3, 5.1): the label 22021 receives no edge, and 19 and 61 receive 2 and 1. The Draft 1 proof had combined factors of three different local sums into one label. |
| Abstract | "Every reformulation is satisfied by the known spoof perfect numbers" | Replaced by the two-part statement above, for the Descartes spoof only. |
| Proposition 5.4 (census) | 2007 values below 60000, restriction not stated | Restricted explicitly to connected graphs containing the vertex 2. Adds the 85 disconnected cases (componentwise equivalence), first ones 605, 726, 1210, 2645, 2989. |
| Table 1 | "row-stochastic"; "unit-coefficient circuit through e_2" | Conditions stated more fully; a sentence says the table abbreviates. |
| Question 7.1 | Reduction of valuation vectors modulo a fixed integer | Projection to finitely many coordinates followed by reduction modulo a prime. |

### Additions

| New item | Content | Origin |
|---|---|---|
| Definition 4.8, Theorem 4.9, Remark 4.10 | One fixed gain graph; directed cycles correspond to odd integers, gain I(n)/2 | Theorem and proof: ChatGPT. Remark (directed cycles are essential; 135 and 819): Fable. |
| Theorem 4.11, Remark 4.12 | Enlarged vectors form an ordinary circuit exactly for perfect n | Theorem and proof: ChatGPT. |
| Theorem 5.6, Remark 5.7, Example 5.8, Question 5.9 | Linear equivalence plus strict cut inequalities | Theorem and proof: ChatGPT. Remark, the even analog and its numerical test, the remark that the hypotheses are not met by any odd n below 300000: Fable. Question: after ChatGPT. |
| Reference [Za1989] | Zaslavsky, Biased graphs I | Supplied by ChatGPT; bibliographic data confirmed by web search. |
| Glossary | Gain graph, cut inequality, critical group | |

### Checks made for Draft 2

- Referee's census figures reproduced: 2007 connected, 85 disconnected, same first five examples.
- Theorem 5.6: proof read line by line. Even analog tested on all 1465 even n below 300000 with closed support: both conditions hold exactly for 6, 28, 496, 8128; (i) alone for 3276 and 24948; (ii) alone for 15 values.
- Theorem 4.11: checked on ten perfect and multiperfect numbers; the enlarged vectors are independent for every odd n from 3 to 1999.
- Spoof: product exactly 2; the 162 formal divisors are distinct and sum to 2D; no local sum is divisible by 22021.

### Not done

- Referee's research-priority ranking (report Section 8) was not adopted in the paper.
- [AT1989], [Ox2011], [Za1989] were not consulted by Fable. ChatGPT reports checking [AT1989] and Section 6 of [PW2011].
- Draft 2 has not been refereed.
