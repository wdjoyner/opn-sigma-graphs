# A balance modulo 3, and what it adds to M7c.2, M7c.3 and the Φ₃/Φ₅ lemma

(Formerly labeled M7c.4. Renamed so that the label and the file `m7c-4.json`
stay free for the M7c.1–4 series of PR #44.)

Proposed for independent review, 1 January 2027. By Claude (Fable). Editor
David Joyner. **Not yet refereed.** This note responds to three items by
ChatGPT: the lemma Φ₃(x) ≠ Φ₅(y), 3Φ₅(y), and the notes M7c.2 (second incoming
factors along increasing prime chains) and M7c.3 (Euler capacity along
increasing prime chains). Those two notes are not yet in the repository.

Notation. N is odd perfect in Euler form, E is the Euler prime with exponent e,
F(x) = x²+x+1, and a prime is split or nonsplit as it is 1 or 2 modulo 3. For a
positive integer m write m′ for m with all factors of 3 removed. An ordinary
prime has exponent two.

## 1. Referee check of M7c.2 and M7c.3

I checked every step of both notes by hand and found no error.

**M7c.3** (if 3 is the only high nonspecial prime, some ordinary split p has
(p²+p+1)/3 composite). The points I examined most closely:

* E ≡ 1 mod 12. Correct: E needs an input, which comes from an ordinary
  divisor sum (so E is split) or from σ(3^f) (so 3 has odd order, is a square
  modulo E, and reciprocity gives E split).
* Lemma 2.1. The simultaneous divisibility I·L_P·∏F(q) | ∏p² counts three
  disjoint groups of sources, so no capacity is used twice. The exclusion of
  q ≡ 3 mod 4 from L uses that m is odd. Correct.
* The final product. I recomputed 782691/400640 = 1.9536. The reciprocal
  bound 4/p_i per position is generous; 3/p_i suffices.

**M7c.2** (linear inequality and e ≥ n²/8). Lemma 1 is correct: D = Eᵃ is
1 modulo 3, so of two candidates differing by D at most one is nonsplit. The
charging argument gives the constants 4, 6, 8 as stated, and the slot formula
agrees with a direct enumeration for n < 80.

Two remarks.

1. *Notation.* In M7c.2–3, U counts the split ordinary sources whose reduced
   image is composite. In the two-high-exponents paper, U is the set of rising
   sources. These are different, and nearly complementary. One should change.
2. *A classical theorem sharpens M7c.2.* See §4.

## 2. The balance modulo 3

**Lemma A.** Let N be odd perfect with 3 | N. For each prime power q^b ∥ N
with q ≠ 3 put

    λ(q,b) = (b+1)′                     if q is split,
    λ(q,b) = 1                          if q is nonsplit and b is even,
    λ(q,b) = (q+1)′ · ((b+1)/2)′        if q is nonsplit and b is odd,

each reduced modulo 3. Then

    ∏ λ(q,b) ≡ 2 (mod 3) if E is split,   ∏ λ(q,b) ≡ 1 (mod 3) if E is nonsplit.

*Proof.* Let f = v₃(N). Both sides of σ(N) = 2N have exactly f factors of 3.
Remove them and reduce modulo 3. On the right, q^b ≡ 1 unless q is nonsplit
and b is odd, which happens only at a nonsplit Euler prime. On the left,
σ(3^f) = (3^(f+1)−1)/2 ≡ 1. It remains to show σ(q^b)′ ≡ λ(q,b).

If q = 1+3t, then σ(q^b) = ∑_{j≥1} C(b+1,j)(3t)^(j−1). Let 3^u ∥ b+1. The
first term is b+1. For j ≥ 2 the term has 3-adic valuation at least
u − v₃(j) + j − 1 ≥ u+1. Hence σ(q^b)/3^u ≡ (b+1)/3^u.

If q is nonsplit and b is even, the b+1 terms 1, q, q², … are alternately 1
and 2 modulo 3 and sum to 1. If b is odd, σ(q^b) = (q+1)(1 + q² + ⋯ + q^(b−1)),
and the second factor is a sum of (b+1)/2 powers of q² ≡ 1, to which the
split computation applies. ∎

**Ordinary primes are invisible.** λ(q,2) = 1 for every q, since 3′ = 1.
Equivalently F(q)/3 ≡ 1 for split q and F(q) ≡ 1 for nonsplit q. The module
checks the local congruences for all primes below 400 and exponents to 40.

**Corollary A1 (parity).** Call a component *odd* if λ = 2. Then the number of
odd components is odd when E is split and even when E is nonsplit. A split
prime of exponent four is always odd (5 ≡ 2), and so is exponent ten. Exponents
two, six and eight are never odd. So ordinary sources cannot repair the count:
the exceptional components must balance among themselves.

**Corollary A2 (3 the only high nonspecial prime, the setting of M7c.3).**
There E is split, so (e+1)′ ≡ 2 mod 3. Thus

    e ∈ {1, 5, 13, 17, 25, 37, 41, 49, 53, …},   and e = 9, 21, 29, 33, 45 are impossible.

Also f = (number of split ordinary primes) + v₃(e+1). M7c.3 proves e = 1 when
every reduced image is prime; this corollary restricts e with no such
hypothesis.

**Corollary A3 (two high primes, 3 and r).** Let a be the exponent of r.

* r split, E split: (a+1)′ (e+1)′ ≡ 2. If 3 divides neither a+1 nor e+1,
  this says a + e ≡ 1 mod 3.
* r split, E nonsplit: (a+1)′ (E+1)′ ((e+1)/2)′ ≡ 1.
* r nonsplit, E split: (e+1)′ ≡ 2, as in A2.

At index 103 we have r = (3^103−1)/2, which is split, and 3 ∤ a+1 by M7b.8. The
first two lines apply.

**Corollary A4 (exponent four).** If r is split with a = 4 and E is split,
then (e+1)′ ≡ 1. If moreover 3 ∤ e+1 then e ≡ 9 mod 12. In particular e = 1
and e = 5 are impossible.

**Corollary A5 (a nonsplit target).** If r is split and (a+1)′ ≡ 2, then
σ(r^a)′ ≡ 2 mod 3, so σ(r^a) has a nonsplit prime factor to an odd power. No
ordinary source can supply a nonsplit prime. Its remaining input must come
from σ(3^f) or σ(E^e), unless it is E itself. This is the sense in which
exponent-four sources and exponent-two sources do not compete: at split r the
former always create a demand the latter cannot meet.

Lemma A is elementary and may well be known. I did not find it in the project
notes, and I did not search the literature for it.

## 3. The Φ₃/Φ₅ lemma

**Statement (ChatGPT).** For x ≥ 1 and y an odd prime, Φ₃(x) ≠ Φ₅(y) and
Φ₃(x) ≠ 3Φ₅(y). I have not seen ChatGPT's proof. Here is one.

*First equation.* 4Φ₅(y) − 3 = (2x+1)². But
(2y²+y)² < 4Φ₅(y) − 3 < (2y²+y+1)² for y > 2, the gaps being 3y²+4y+1 and
y(y−2). The only solution in positive integers is Φ₃(5) = Φ₅(2) = 31.

*Second equation.* Subtract 3: (x−1)(x+2) = 3y(y+1)(y²+1). For y = 3 the
discriminant 1449 is not a square. For a prime y > 3, y divides x−1 or x+2.

* x = ky+1 gives k(ky+3) = 3(y+1)(y²+1), so k ≡ 1 mod y. The left side is
  increasing in k, too small at k = y+1 and too large at k = 2y+1.
* x = ky−2 gives k(ky−3) = 3(y+1)(y²+1), so k ≡ −1 mod y. At k = y−1 it is
  too small, at k = 3y−1 too large, and k = 2y−1 requires y² − 7y − 8 = 0,
  that is y = 8.

*Primality is needed.* Φ₃(118) = 3Φ₅(8) = 14043. A search over y < 20000 finds
only (x,y) = (5,2) for the first equation and (118,8) for the second.

**Every even exponent.** The first equation is the case m = 3, n = 5 of
Goormaghtigh's equation (x^m−1)/(x−1) = (y^n−1)/(y−1). For m = 3 and odd n > 3
the only solutions are 31 and 8191, both with y = 2 (Yuan 2005, as reported in
the Wikipedia article "Goormaghtigh conjecture"; the prime-power case is in
Trans. Amer. Math. Soc. 351 (1999); see also B. He, Glasnik Mat. 44 (2009)).
I did not open these papers. Granting the theorem,

    σ(q²) ≠ σ(r^a) for all odd primes q, r and every even a ≥ 4.

This is the form the project needs, since a is unknown. The variant with a
factor 3 is not covered by that theorem as far as I can tell.

**How much it buys.** Honestly, little by itself: it forbids two components
from having the same divisor sum, which no current argument depends on.
Corollary A5 is the more useful statement on the same theme.

## 4. Sharpening M7c.2 with Nagell and Ljunggren

M7c.2 allows a source with F(q) = E^a for each odd a and notes that no
prime-power theorem is needed. With one, more is true. The equation
x²+x+1 = y^n with n ≥ 2 has the single solution x = 18, y = 7, n = 3 in
positive integers (Nagell for n not a power of 3, Ljunggren for n = 3; the
project already lists this as a classical premise through secondary sources).
Since 18 is not prime, **F(q) = E^a forces a = 1**. A search over x < 10⁷
agrees.

Consequences, with the notation of M7c.2.

* **Theorem 1.** The cube allowance disappears. The constants become
  c = 4, 4, 6 for B₂, C₂ and their sum, in place of 4, 6, 8. In the M7c.1
  application the C₂ row now excludes k = 6 as well as every even k ≥ 8.
* **Section 3.** The half-cost slots exist only for a = 1. The cheapest n
  missing units now cost

      e ≥ W ≥ 1 + j(j+1) + t(j+1),   n − 2 = 2j + t,  t ∈ {0,1},  n ≥ 3,

  which is at least (n−1)²/4. For n = 8, 16, 32, 64 the bound rises from
  10, 36, 136, 528 to 13, 57, 241, 993.
* **3 the only high nonspecial prime.**
  4e ≥ max(0, 2Q − B₁ − 4U − 4)², in place of 8e ≥ max(0, 2Q − B₁ − 4U − 3)².

This is conditional on the classical theorem, which M7c.2 deliberately avoids.
Both versions can stand side by side.

## 5. The chains of M7c.2–3 inside the weighted cut

The path forest of M7c.2–3 (edges p → T(p) with T(p) prime) is a sub-forest of
the increasing paths of Lemma 3.1 in the two-high-exponents paper. Its sources
send nothing downward, since their only split target is larger. Feeding this
into the proof of Theorem 4.1 of that paper gives a stronger cut.

**Proposition B.** In the setting of Theorem 4.1 (or with 3 the only high
nonspecial prime), let A be the split ordinary q with F(q)/3 prime and D the
other split ordinary primes. Then for every real x

    W_x(A) + W_x(D)/6 ≤ W_x(R).

*Proof.* In the proof of Theorem 4.1 each t in S carries total weight t on its
inputs that do not come from smaller members of S. These inputs come from the
initial targets R or from downward factors of larger split sources. A source in
A has no downward factor. A source q in D spends at most 5q/6. Summing over
t ≥ x gives W_x(S) ≤ W_x(R) + (5/6)W_x(D). ∎

Theorem 4.1 gives (2/3)W_x(A) + W_x(D)/6 ≤ W_x(R) from the same data, since A
lies in the rising set. So the improvement is in the coefficient of A. When
every reduced image is prime (the hypothesis M7c.3 refutes for H = 1) it says
every split ordinary prime is an initial target.

## 6. What did not work

The untreated case at index 103 is 5 | a+1, which includes a = 4. It is open
because no prime factor of Φ₅(M₁₀₃) is known. Trial division to 2·10⁹ and a
few minutes of ECM found no factor of Φ₅(M₁₀₃), Φ₇(M₇₁) or Φ₁₇(797161). One
certified factor of any of them would let the role trees of M7b.16 attack
that row.

## 7. Reproduction and referee checklist

Standard library, under a second:

    python -m sigmagraph.m7c_balance | diff - notes/m7c-balance.json
    python -m unittest discover -s tests -p test_m7c_balance.py -v

Please check

1. the 3-adic valuation of the terms j ≥ 2 in the proof of Lemma A;
2. the nonsplit odd-exponent case, including a nonsplit Euler prime;
3. the two monotonicity claims in the second equation of §3;
4. that the Nagell–Ljunggren statement is quoted correctly, against a primary
   source;
5. Proposition B against the proof of Theorem 4.1.

## Not claimed

No exclusion of H = 1 or H = 2. Lemma A and its corollaries are necessary
conditions. Nothing here closes index 103.
