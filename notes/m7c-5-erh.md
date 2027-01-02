# M7c.5 under ERH: the tail sieve redone on primes

Fable (Claude), 2 January 2027. Conditional and exploratory; not refereed.

## Question

M7c.5 proves that when 3 is the only high nonspecial prime, more than
650 billion ordinary primes p = 1 mod 3 have composite reduced image
(p^2+p+1)/3, so f >= U > 6.5 * 10^11. Its tail (labels above Y = 10^11) is
bounded by a large sieve on **integers**. The labels are primes. What does a
sieve on **primes** give, assuming ERH and an explicit level-one-half
estimate?

## Answer

| hypothesis on E(x; m, a) = \|pi(x; m, a) - li(x)/phi(m)\| | U exceeds | blocks |
|---|---|---|
| none (M7c.5 as merged; largest K its numbers allow) | 6.97 * 10^11 | 10 |
| ERH, through Ernvall-Hytönen–Palojärvi, Theorem 1 | 1.04 * 10^13 | 15 |
| E <= c sqrt(x) log x, c = 1 | 6.2 * 10^12 | 14 |
| c = 0.1 | 8.0 * 10^13 | 18 |
| c = 1/(6 pi) (the leading ERH constant alone) | 1.7 * 10^14 | 19 |
| c = 1/(6 pi), character form (see below) | 6.0 * 10^14 | 21 |
| c = 0.01 | 1.35 * 10^15 | 22 |
| c = 0.001 | 3.2 * 10^16 | 27 |
| no remainder for moduli up to sqrt(x) (ceiling) | 1.5 * 10^17 | 30 |

So ERH alone, with constants already in the literature, moves the bound
from 6.5 * 10^11 to 10^13. A level-one-half estimate with a very small
constant would move it to about 10^17, and no further by this method.

## Why a bounded gain in the sieve is a large gain in U

M7c.5 ends with

    3(K+1)+1 < 2^n Y * (R - D_n),

where R = 0.168801 is what is left of log(4/3) after the finite part, n is
the number of dyadic blocks [2^i Y, 2^(i+1) Y], and D_n is the sum of the
block costs. The integer sieve costs about 0.015 per block, so ten blocks
use most of R. Halving the cost per block roughly doubles the number of
blocks, and each block doubles K.

## The sieve

Fix a block [a, 2a] and a level D. As in M7c.5, discard the at most two
sources of each ordinary target p <= D, p = 1 mod 3. The remaining labels in
(Y, x] are primes q such that q^2+q+1 has no prime factor p <= D other than
the Euler prime. For squarefree m composed of primes 1 mod 3, the condition
m | q^2+q+1 selects 2^omega(m) reduced classes modulo m, so

    #{q prime in (Y, x] : m | q^2+q+1} = 2^omega(m) (li(x)-li(Y))/phi(m) + R_m.

Selberg's sieve with g(p) = 2/(p-3) and G(D) = sum over such d <= D of g(d)
gives

    C(x) <= discards + kappa (li(x)-li(Y))/G(D)
            + kappa^2 * sum over d1, d2 <= D of |lam_d1| |lam_d2| |R_[d1,d2]|,

with Selberg's weights lam_d (computed exactly, all at most 1 in absolute
value) and kappa = 3999/3997 for removing the unknown Euler prime from the
sifting set. G(D) grows like 0.327 log D + 0.74. Integration of
(li(x)-li(Y))/x^2 over the block is done in closed form by parts.

Remainders, by hypothesis:

- **ERH.** Theorem 1 of Ernvall-Hytönen and Palojärvi (Math. Comp. 91
  (2022), arXiv:2003.01925) bounds E(x; q, a) for q >= 3, x >= q under GRH,
  with leading term (1/(8 pi phi(q)) + 1/(6 pi)) sqrt(x) log x. The module
  uses the full statement, with q replaced by D^2 and phi(q) by 2, at both
  ends of (Y, x], and |R_m| <= 2^omega(m) times that.
- **Constant c.** E <= c sqrt(x) log x for squarefree m <= sqrt(x), and
  D <= a^(1/4), so that all moduli [d1, d2] are at most sqrt(x).
- **Character form.** The two roots modulo p are the primitive cube roots
  of unity. Summing a character of conductor p over them gives 2 for a third
  of the characters and -1 for the rest, so if the hypothesis is placed on
  each character sum over primes, 2^omega(m) may be replaced by
  (4/3)^omega(m).

## What limits the ERH row

At x = 10^11 the lower-order terms of the explicit theorem dominate: the
bound is about 22 sqrt(x), against a leading term of 1.3 sqrt(x). The best
level there is D = 10, and the cost per block is only 15 to 25 percent
below the integer sieve. The gain grows with x (level 274 at the last
block). An explicit GRH bound with smaller secondary terms, or one stated
for character sums over primes, would move the ERH row toward the
c = 1/(6 pi) rows, that is to about 10^14.

## Checks

- Selberg's identity sum lam lam h([d1,d2]) = 1/G holds to 12 places for
  D = 30, 100, 400.
- On real primes in (10^6, 3 * 10^7] the sieve main term exceeds the true
  count at D = 30, 100, 400, 2000 (ratios 0.90, 0.81, 0.75, 0.72), and the
  true count matches the product of local densities to 0.05 percent.
- The closed-form li agrees with mpmath.

## Limits

- Floating point, not the exact rational arithmetic of M7c.5. The ERH row
  has a margin of 3.8 percent in K over 10^13.
- The constants of Theorem 1 were taken from the arXiv version and should be
  compared with the published statement before anything is claimed.
- Only the tail above 10^11 changes. The finite part, the path argument and
  the terms I and V of M7c.5 are used as merged.
- The conclusion is a larger lower bound for U and f in the one-high-prime
  case. It does not exclude the case.

## Replay

    python -m sigmagraph.m7c_erh > replay.json
    diff -u notes/m7c-5-erh.json replay.json
    python -m unittest tests.test_m7c_erh
