# Index 103 with M high — extended finite sieve and conditional bounds

Proposed addendum to M7b.13 for independent review. The case remains open.

## Hypotheses and conclusion

Assume N is odd perfect with exactly two nonspecial exponents at least
four, f=v₃(N), 103 dividing f+1, and

    N = 3^f M^a p^e ∏ s²,     M = (3^103−1)/2,

where p is the Euler prime. The result applies to this case directly.
Applying it to all of index 103 requires the earlier role reduction
and the [M7b.13 fixed Euler exclusion](m7b-13-report.md).

Let n count the ordinary s congruent to 1 modulo 3. Subject to the
M7b.7–8 numerical and role premises specified below, n exceeds
115 billion using the elementary sampling bound, or 178 billion using
Montgomery–Vaughan. Each such s contributes one unit at 3, so f≥n.
No assumption is made about small prime divisors of a+1.

## 1. Finite interval

Take L=100000 and Y=4000000000. The following inherited inputs are
required from [M7b.7](m7b-7-design-report.md) and
[M7b.8](m7b-8-design-report.md).

* The product of I(s²)=σ(s²)/s² through L is at most
  1.031441850772983347. Also p≥3217.
* The 322 split labels in index103-retained.txt cover every possible
  prime divisor of N congruent to 1 modulo 3 through L. This is the
  retained field of notes/m7b-7-arithmetic-record.json, including the
  exceptional possibilities. Primes from 5 through 1500 other than
  619 and 1093 are absent in every role. Call the absent list A.
* The regular log abundancy above 100000000 is at most 457/10⁹, so
  the same allowance holds above Y. Regular means that F(s)=s²+s+1
  hits no ordinary target.

The replay pins the supplied list. It does not reprove its coverage
or the other earlier inputs.

For each prime s in (L,Y], reject s if F(s) hits a split prime through
L outside the list. For each surviving s remove all factors 3 of
F(s) and strip all powers of each possible split target through Y.
Above L use as targets the survivors of the first rejection step
together with primes t congruent to 1 modulo 4 for which no member
of A divides t+1. This covers Euler by (p+1)/2 dividing N. M is
larger than Y²+Y+1. There is no other high target to include.

If s is actually ordinary, every remaining prime factor must exceed
Y since all non-3 factors of F(s) are split by order three. The
remaining cofactor is below (Y+1)². It must be 1 or a prime v>Y.
In the latter case test 2^(v−1) ≡ 1 modulo v and require either

* no member of A divides F(v), for the ordinary role, or
* v ≡ 1 modulo 4 and no member of A divides v+1, for the Euler role.

A Fermat pass never certifies a prime. Keeping spurious candidates
only increases the upper product. Euler assignments need not be
simultaneously compatible for this estimate.

The C++ program uses packed odd-prime masks. The index of a surviving
source is the number of earlier set bits, evaluated by block offsets
and a population count. For each split prime t the two nontrivial
cube roots give the source progressions. Unsigned 64-bit arithmetic
suffices for Y²+Y+1. Modular products and the product accumulator
use unsigned 128-bit intermediates. Rounded multiplication by
s/(s−1) at scale 10¹⁸ gives the following upper products.

| Endpoint | First pass | Final | Cofactor 1 | Upper product |
|---:|---:|---:|---:|---:|
| 100000000 | 890748 | 241700 | 5605 | 1.022702839214004794 |
| 4000000000 | 29328751 | 6916683 | 158556 | 1.029534399049267753 |

At the old endpoint two fewer labels survive than in M7b.8. Adding
back the alternative high labels 398581 and 797161 in the target
union reproduces the earlier 241702 and 1.022702908006110815.
The present branch has neither high label.

## 2. Tail and contradiction

Use [M7b.12 §§1–3](m7b-12-design-report.md) with the high-M
substitutions in M7b.13. The large-sieve option uses Montgomery
and Vaughan, [The large sieve](https://doi.org/10.1112/S0025579300004708),
Theorem 1 (1973), equation (1.4). It does not require M7b.11.

For completeness, for D≤Y take the sum through D of squarefree
multiplicative weights with g(l)=ρ/(l−ρ) on primes, ρ=3 at split
primes and 1 otherwise. Include 1, round down at scale 10¹⁸ at
each prime multiplication, then multiply by 3214/3217 to obtain G.
The correction covers omitting p, since p≥3217 and M>D.
For irregular sources in (Y,v], the cumulative count is bounded by

    min(2n, 2D + (v−Y+kD²)/G).

The first bound follows because each irregular hits at least one
ordinary split target with capacity two. For the second, remove
sources hitting small ordinary targets through D, then sieve out zero
and the two roots at each nonexceptional split prime, and zero at
other primes. The M7b.12 sampling argument uses k=2 elementarily
or k=1 with the cited theorem.

On successive blocks [b,c] starting at Y, set c=9b/8 and
D=floor sqrt((17b/16−Y)/(13k)). All levels are ≤1300000.
Integrate the second count bound against dv/v², rounding up

    log(9/8)/G + (2D+(kD²−Y)/G)(1/b−1/c).

Use the five-term atanh expansion and geometric remainder of M7b.12.
Under n≤C add 2C/c after the last block to get V. With
u=457/10⁹+(1+1/Y)V the abundancy upper bound is

    (3/2)(M/(M−1))(3217/3216)
    · 1.031441850772983347 · 1.029534399049267753
    · (1+u+u²/2+u³/6+u⁴/(24(1−u/5))).

The exponential bound follows from successive term ratios. All
ceilings in the following table are upward rounded.

| k | Blocks | Assumed C | Upper bound for I(N) |
|---:|---:|---:|---:|
| 2 | 66 | 115000000000 | 1.999690172213434708 |
| 1 | 71 | 178000000000 | 1.999956286415134780 |

Both contradict I(N)=2. Raising the caps by one billion with the
same blocks gives upper estimates above two. This is a limitation
of the calculation. Larger n is not excluded. The last integral
still depends on n, and no uniform upper bound on n is proved.
The previous proposed 685 million threshold is thus strengthened,
without establishing that 103 cannot divide f+1.

## 3. Reproduction and review

From the repository root use Python 3.12 and GNU C++17 with unsigned
128-bit integer support. Allow roughly 2 GB of memory for full replay.

    g++ -O3 -std=c++17 sigmagraph/high103.cpp -o /tmp/high103
    python -m sigmagraph.high103_tail --replay /tmp/high103 > /tmp/high103.json
    diff -u notes/high103-record.json /tmp/high103.json
    python -m unittest discover -s tests -p test_high103.py -v

The alternative --tail-only option trusts the recorded finite row.
The eight tests do not replace the full replay. The finite row fields
are endpoint, initial count, survivor count, unit count and scaled
product. Each tail row is D, scaled sum before correction, scaled
upper cost. Upper ceilings use the same scale.

For independent review check the retained list against the earlier
record, the coverage of large Euler targets, conditional primality,
mask indexing, directed rounding and the final integral endpoint.
The small independent test divides F(s) directly instead of computing
roots. The tail tests separately reconstruct the weights in reverse
prime order via largest prime factors and check all integrals using
70-digit decimal arithmetic. The proof uses rational bounds.
