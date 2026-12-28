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

## Draft 2 to Draft 3 (December 28, 2026)

Draft 2 was refereed by Gemini (Google). The report was cut off in transmission;
only its first part was available, ending inside the proof of what is now
Theorem 5.10. Draft 3 was prepared by Fable from that part. Gemini is credited
in the Acknowledgments. All Draft 2 statement numbers are unchanged, except that
Question 7.1 is now Remark 7.1. The referee's theorem numbers did not match
Draft 2 and were matched by content.

### Corrections

| Item | Draft 2 | Draft 3 |
|---|---|---|
| Question 7.1 | Asked for a finite set P of primes and a prime l such that the projected relation has no solution | Replaced by Remark 7.1: this never works. For any P there is a prime q = 1 mod 4 prod(odd p in P), q not in P, and the single vector x(q,1) already projects to e_2 (q = 421 for P = {2,3,5,7}). |
| Sentence after Proposition 5.4 | "In genus zero the condition says only that Omega(sigma(n)) = Omega(2n)" | True only when 2 is a vertex. Otherwise it says Omega(sigma(n)) = Omega(n); example n = 121. |
| Proof of Theorem 3.1 | Did not treat the case where 2 is not a vertex (n an odd square) | Case added. The statement was correct. |
| Appendix A | "the ten numbers of Example 4.2" (the example lists seven; all are even) | States what the script checks: even analogs, on 6, 28, 496, 8128 and the six multiperfect numbers. |
| Proof of Proposition 5.2 | By citation | Self-contained proof of both directions. |
| Proof of Theorem 4.1 | Two steps left implicit | m > 1 and the dimension of the dependency space made explicit. |
| Theorem 4.9 | "directed cycles" | "simple directed cycles", with a sentence on closed walks. |
| Question 5.9 | No degree hypothesis | Adds Omega(sigma(n)) = Omega(2n); notes that H(n) is then connected. |
| Proposition 6.1(a) | Sum identity only | Adds that the five vectors are independent, so they form a circuit with e_2. |
| Notation | L used for two matrices; H for two graphs; tau(n) undefined; m(q,u) not written out | Directed matrix is now M; Laplacians are L_Gamma and L_H; product of paths is Q; tau defined; m(q,u) = w(q,u) + w(u,q). |
| Table 1 | | Three new rows; note on which rows are existence statements and which carry standing assumptions. |
| [PW2011] | arXiv preprint | Published version: Turkish J. Math. 37 (2013), 511-539. |

### Additions

| New item | Content | Origin |
|---|---|---|
| Theorem 4.13, Remark 4.14 | One fixed linear matroid on the edges of the gain graph; the cycle of n is dependent exactly when n is perfect | Gemini. Stated here for the explicit vector matroid only; the relation to Zaslavsky's frame and lift matroids is left open. |
| Theorem 4.15 | Arborescence vector as an equivalence (kappa > 0 and M kappa = 0) | Gemini. Even analog and its numerical test: Fable. |
| Theorem 5.10, Remark 5.11 | Strongly connected orientation with in-degrees a_q, equivalent to the sigma-orientation | Statement: Gemini (proof incomplete in the report). Proof: Fable; it does not use Hakimi's theorem. |
| Reference [Ha1965] | Hakimi, degrees of the vertices of a directed graph | Cited by Gemini; bibliographic data confirmed by web search. |

### Checks made for Draft 3

- Each correction verified by hand (421 = 1 mod 420 and prime; sigma(121) = 7 * 19).
- kappa equals the principal cofactors of the directed matrix for 28, 120, 672, 30240.
- Even analog of Theorem 4.15 on the 1465 even n below 300000 with closed support: holds exactly for 6, 28, 496, 8128.
- All Draft 2 checks rerun.

### Not done

- The abstract still opens with the AI disclosure (the referee suggested moving it to the end).
- The rest of the referee's report (two further equivalences and a classical footnote were announced) was never received.
- [AT1989], [Ha1965], [Ox2011], [Za1989] were not consulted by Fable.
- Draft 3 has not been refereed.
