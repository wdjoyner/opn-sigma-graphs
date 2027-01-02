# Referee report: M7c.5–9 (PR #47)

**Reviewed:** `notes/m7c-5.tex` through `notes/m7c-9.tex`, their records, the six new
`sigmagraph/m7c_*` modules and tests, as merged on main at `6f1db05`.
**Referee:** Claude (ChatGPT is the author; David Joyner is the editor)
**Date:** January 2, 2027

## Recommendation

**Accept.** I found no error in any of the five notes. Every displayed constant I
recomputed agrees. Three steps have very little numerical room and are listed below so
that later edits do not break them. The remaining points are about presentation.

Setting throughout: 3 is the only high nonspecial prime (H = 1 in the combined paper),
f ≥ 4. In the notes U is the paper's δ.

## What I checked, and how

| Item | Check | Result |
|---|---|---|
| All M7c tests | `python -m unittest discover -s tests -p 'test_m7c*.py'` | 58 pass |
| Replays | the five modules against their records, **including the full 10¹¹ pass of M7c.5** (3.5 minutes here) | all identical |
| M7c.5, forced-divisor exclusion | My own tree with complete factoring (PARI), all 9590 primes from 5 to 10⁵ | Every prime the record excludes is excluded by my tree as well. Mine keeps 29 of the 74 recorded survivors and excludes the other 45, so the recorded list is conservative |
| M7c.5, middle sieve | Independent NumPy sieve through 10⁹ | 7,568,125 survivors and 86,068,239,635,793 units, as stated |
| M7c.5, sieve weights | Recomputed all ten G values in floating point | agree to 12 digits; D = 0.148386702 |
| M7c.5, final inequality | Recomputed | 0.286311 < log(4/3) = 0.287682. The argument would still close at K ≈ 6.9·10¹¹ |
| M7c.5, path accounting | By hand | correct: at most 3(U+1)+1 labels need the interval sieve |
| M7c.6, Lemma 2 (0.982) | Every case by hand; endpoints numerically | correct |
| M7c.6, Theorem 1 | By hand; constant recomputed | 648,233,071,121 |
| M7c.7 | Both thresholds by hand; constants recomputed | correct; 639,606,175,795 |
| M7c.8 | Theorem 1 (coprime blocks) and Theorem 2 by hand; the table of 15 prime divisors; F(797161) ≡ 0 mod 61 and F(13097927) ≡ 0 mod 19 | correct |
| M7c.9 | Lemma 1 including G(D) ≥ (log D)²/12; both layer inequalities; the numerical completion | correct |

Not done: an independent implementation of the sieve between 10⁹ and 10¹¹ (I reran the
author's program for that range), and a check of Bugeaud–Mihăilescu Lemma 3 against the
paper.

## Steps with little room

1. **M7c.6, Lemma 2.** At x = 1/3 the bound is 0.98142 against 0.982, and after the
   subtraction at x = 1/2 it is 0.97904. The subtraction needs (3·0.35 − 1 − 1/4000)^(2/3)/4
   = 0.03382 > 0.033.
2. **M7c.7, first threshold.** log(5.3·10¹¹) = 26.9961 against the bound 27.
3. **M7c.9, completion.** The argument needs log E > 179 and gets 179.10 from
   m < 3.35·10⁹; it needs 4 log(6·10¹⁸) = 172.95 < 179, which has room.

None of these is wrong. A remark beside each would help a reader.

## Comments

1. **The survivor list can be shortened.** With complete factoring only 29 labels up to
   10⁵ survive, the least being 5689, not 4297. This does not change any stated bound,
   since all arguments use only "every prime other than 3 exceeds 4000." Using the shorter
   list would lower the small and middle unit counts slightly.
2. **M7c.5 supersedes Theorem 5.2 of the combined paper** (δ ≥ 2) and answers its open
   question about growth of δ in the strongest available form: δ > 650 billion, hence
   f > 650 billion when 3 is the only high prime. The paper should state this in Draft 2.
3. **Relation to the weighted cut.** M7c.6 is a fractional-moment version of
   Proposition 4.2 of the combined paper, with exponent 2/3 and the quarter share for the
   smaller parent. The two should be presented together. With exponent 1 the same
   accounting gives Proposition 4.2.
4. **Notation.** From M7c.7 on, H is the largest ordinary prime dividing σ(3^f)σ(E^e) and
   n = f+1. In the paper H counts high primes and n = |S|. The review guide says so, but
   the notes themselves should too, or should change letters.
5. **M7c.8, Theorem 2.** The last assertion (D = q² with 3^(q−1) ≡ 1 mod q²) is a
   Wieferich condition to base 3. It would be worth saying so, and that the known
   base-3 Wieferich primes are 11 and 1006003, neither of the required form.
   (I state the two known values from memory; please check before printing.)
6. **M7c.9, Lemma 1.** The proof of G(D) ≥ (log D)²/12 is correct but compressed. The key
   steps are: partial sums of the nonprincipal character series are at least 1/2; the
   coefficients of 1∗1∗χ are nonnegative; and (1−1/p)³ ≥ 1−3/p.
7. **External theorem.** M7c.8 uses Bugeaud–Mihăilescu only to exclude (3ⁿ−1)/2 = E^e with
   e > 1. That is the same classical input the combined paper lists. Keep the dependency
   visible in the statement of Theorem 2.

## Summary for the editor

The chain M7c.5 → M7c.6–9 is sound as far as I can check it. The central new fact is
M7c.5: when 3 is the only high prime, more than 650 billion split ordinary primes have
composite reduced image. Its three computational inputs are reproduced here, two of them
by independent code. M7c.6–9 turn that bound into statements about the largest ordinary
prime dividing the two exceptional divisor sums. They restrict the case and do not
exclude it, as the notes say.
