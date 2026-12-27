# M7b.6 — A uniform sieve for irregular sources

27 December 2026. David Joyner, editor. ChatGPT, mathematical and programming
author. Based on c5e05bc. Claude recommended acceptance with minor
revisions at 085b2a3. See the [response](m7b-6-referee-response.md).

## 1. Results and scope

Assume Euler form and exact odd valuation balance from σ(N)=2N.
With H=2 and f=v₃(N)≥4 write N=3^f r^a p^e ∏t², where r is the
other high prime, a≥4 even, p≡e≡1 mod 4, and all labels are distinct
primes. Write n=f+1, F(t)=t²+t+1, I(m)=σ(m)/m. Ordinary means one
of the t. Put Q={r,p} intersected with the primes 1 mod 3.

* For x≥exp(24), the sum of reciprocals of ordinary primes above x
  is at most **94/log x**, uniformly in f,a,e,r,p. This includes all
  irregular sources. The proof in §§2–3 is analytic and requires human
  review. The finite examples are independently reproducible.
* **None of 163,167,173,179,181,191,193 divides n.** Each row stands
  alone. For **13,71,103,197,199,211**, divisibility implies **f>50000**.
  We use the M7b.5 role restrictions for the first three. Each divisor
  hypothesis d|n gives f=n−1≥d−1≥12, so the starting lower bound
  I(3^8) in §4 applies. The upper estimate in §5 uses direct finite
  residue sieving and a convergent regular tail. It does not depend
  on the analytic constant.
* Conditional on the earlier results in §6, **H=2 implies f≥222**.
  Index 223 remains open. No general H≥3 conclusion follows.

## 2. Reconstructing the small-target argument

An ordinary prime t sends v_q(F(t)) units to q. Except for 3, such
targets are 1 mod 3 by order three. A source is irregular if it
hits any ordinary target. Let A be the ordinary targets 1 mod 3 up
to level D, B their total input from 3,r,p, and L their total
input from ordinary sources ≤D. In particular L includes all incoming
increasing ordinary edges there. Two smaller suppliers of one q must
represent distinct roots (F(t)<q²), summing to q−1, so at most one
is 1 mod 3. For sources above D, if J sums their multiplicity beyond
the first hit per hitting source over the whole set A, the number of
such sources hitting A is exactly

    2|A| − B − L − J.

This is a local count, unaffected by cycles. For a tail above x≥D
their reciprocal contribution is at most that number divided by x.
No deduction for an unknown increasing edge is safe. All other sources
above D avoid zero mod every prime q≤D and both roots of F at split
primes (q≡1 mod 3) outside Q. This includes irregular sources with
only larger ordinary targets. At most 2D sources altogether lie outside
this sifted set, counting ≤D and using 2|A|≤D.

For clarity, [M7b.5 §3](m7b-5-design-report.md#3-uniform-tail-by-a-sieve-with-a-bounded-number-of-exceptions)
used only primes ≤z=x^(1/24), with denominator limit √x. Let ρ count
the forbidden classes (1 or 3), g(q)=ρ/(q−ρ) and extend g
multiplicatively on squarefree integers. Write G for their sum of
weights through the denominator limit, including g(1)=1, using only
the sieving primes. On allowed classes put 1 and on forbidden classes
−1/g(q). This has mean zero and mean square 1/g(q). CRT products for
d have reduced frequencies only and squared Fourier norm 1/g(d).
Summing over sifted S through x and using Cauchy gives

    G |S|² ≤ Σ_α |Σ_{t∈S} exp(2πitα)|²

over the reduced fractions, including zero. With spacing 1/x, averaging
on disjoint arcs and integrating the absolute derivative of the squared
modulus costs at most (1+4π)x|S| by Parseval and Cauchy.

In the old full product P=∏(1+g), the normalized expected log d is
Σρ log q/q≤6 log z by bounding Σ floor(m/q) log q by log(m!)
for m=floor(z) and floor(m/q)≥m/(2q). Thus G≥P/2. At s=1+1/log z,
comparison with ζ(s)²L(s,χ₃) loses at most a factor 3/2 at each
exception and 3, 2 over inert primes by telescoping, and 4³ beyond
z since ζ(s)/Σ_{j≤z}j^(-s)≤(1+log z)/((1−exp(−1))log z)≤4.
The split comparison uses 1−3/q≤(1−1/q)³. Pairing gives L≥1/2
and integration gives ζ≥log z. Hence P≥log²z/864. The old leading
constant was 14·1728·24²=13934592 before absorbing discarded sources.
The next proof avoids both the shortened prime range and the
comparison at s>1.

## 3. Full squarefree sum and a sampling estimate

Now take all primes through D and all squarefree d≤D. Let χ be the
nonprincipal character mod 3. Consider the finite sum

    W = Σ_{abc≤D} χ(c)/(abc) ≥ (log D)²/4.

Indeed every partial sum of χ(c)/c through a real cutoff ≥1 is
at least 1/2 by consecutive pairs. For each integer a≤D, the inner harmonic sum through floor(D/a)
is at least log(D/a) by integration of 1/t through floor(D/a)+1.
Put h(t)=log(D/t)/t and M=floor(D). On [1,D] this function is
nonnegative and decreasing. For a<M, h(a) covers the integral on
[a,a+1]. The last term h(M) covers the integral on [M,D] since
D−M<1. Thus the double harmonic sum dominates
∫₁ᴰ h(t) dt=(log D)²/2, including for nonintegral D.

Group W by integer abc. The formal local factors with variable u
are (1−u)^−3 at split primes, (1−u)^−1(1−u²)^−1 at inert primes,
and (1−u)^−2 at 3. All coefficients are nonnegative. Separate out
(1−u²)^−1 at inert primes, (1−u)^−1 at 3, and (1−u)^−2 at split
exceptions. For the remaining product group each integer ≤D by its
radical d and allow all positive exponents on d. At u=1/q the
nonconstant local sum is g(q) for the single factors and at most
g(q) for the triple factors. The radical is ≤D. Thus the remaining
partial sum is at most G, even after fixing any separated multiplier.
Sum those multipliers without truncation. The inverse losses are

* at least (1−1/4)∏_{j≥5}(1−1/j²)=3/5 for inert primes,
* 2/3 at 3,
* at least (6/7)²(12/13)² at the two possible split exceptions.

Consequently G≥(3/5)(2/3)(72/91)²(log D)²/4 ≥ (log D)²/16.
The exact coefficient is 2592/41405 = (1/16)(1+67/41405).
The relative margin above 1/16 is only about 0.162%.
No assertion of absolute convergence at 1 for the original series
is involved.

Here is a short sampling proof. Let m=floor(x), h=ceil(D²). Majorize
the indicator of [1,m] on the integers by the convolution of the
indicator of [2−h,m] with the uniform mass on [0,h−1]. It equals
one throughout [1,m] and has mass m+h−1. Its Fourier transform at
nonintegral θ is bounded in modulus by 1/(4h||θ||²) by the two
geometric sums, where || || denotes distance to an integer.
For the spaced frequencies above, the jth neighbor on either side
within half a circle has distance ≥j/D². Each off-diagonal absolute
row sum is at most D⁴/h using Σ j^−2≤2. Expanding the weighted
square of any linear combination of the exponentials and applying
2|ab|≤|a|²+|b|² therefore bounds the squared operator norm by
m+h−1+D⁴/h≤x+2D². The adjoint has the same norm. Applying it to
the indicator of S yields |S|≤(x+2D²)/G.

Take D=√x/4. Then log D≥0.44 log x for log x≥24, and the count
through x is at most

    2D + (9/8)·16 x/(0.44 log x)² ≤ 94 x/log² x.

Indeed (log x)²/(2√x) decreases here and is ≤288/2¹².
Integrating the count against dy/y² from x to infinity proves
the claimed reciprocal bound. The tail abundancy product is at most
exp((1+1/x)94/log x) since log I(t²)≤(1+1/x)/t. Even this estimate
requires log x roughly 9400 for a log-product budget of 0.01.
It supplies no useful deficit by itself at the seed cutoff.

For finite G the worst omissions are the smallest split primes.
Exchange an omission at b for one at a<b. Terms containing just
one of them lose at least as much at a since
3/(q−3)−1/(q−1) decreases and more cofactors fit. Terms containing
both also decrease since 3(q−1)/(q−3) decreases. The implementation
rounds each nonnegative weight down at scale 10^18, then divides
and floors the count. At x=10^10 and D=10000 the total bounds for
0,1,2 allowed omissions are 394090806, 542084009, 614540859.
These illustrative upper bounds need not improve direct prime counts.

## 4. Layer search

The [record](m7b-6-arithmetic-record.json) lists each initial multiset
and the unused quotient of (3^d−1)/2. Divisibility d|n supplies these
units by a geometric sum. Never combine overlapping rows. Discovery
used SymPy. Replay uses trial division except for the two labels
at 163. There the bases 10 and 5 respectively have full order
modulo 5227348213873 and 8882811705390167. The verifier checks the
complete prime factorization of each predecessor, the full power and
all prime-index powers. Order q−1 gives q−1 units, proving primality.

Use the unmodified [M7b.4 traversal](m7b-4-design-report.md) starting
with I(3^8). Split the least pending label other than 3 into ordinary,
vacant Euler if 1 mod 4, or vacant high. Multiply by I(t²), I(p) or
I(r⁴), respectively. Expand once using certified factors of F(t),
(p+1)/2 or nothing, respectively. The Euler quotient divides σ(p^e)/2.
All returns count. Only input above two at an ordinary label or
a strict lower product above two closes a node. Unused cofactors give
no edges. Thus an actual configuration follows some live branch by
induction. The unchanged finite witness range bounds the expanded
label set, including the initially supplied primes.

There are 1363 nodes in ten rows. Dropping either input at 163 or
the last input at 191 leaves an open branch. The only live outcomes
in the production rows are below. A star means free.

| d | (p,r) | assigned ordinary |
|---|---|---|
|197| (*,9851) | none |
|199| (*,349) | 1360648969 |
|199| (*,1360648969) | none |
|211| (*,2111) | none |

Include the five [M7b.5 §5 outcomes](m7b-5-design-report.md) at
13,71,103. The six sets of high choices are disjoint, hence at most
one such divisor occurs. A fixed Euler there already exceeds 5.
For free p=5 the ordinary inputs vanish by order three and the input
from 3 vanishes by order four. Thus 5|σ(r^a), forcing r≡1 mod 5
since a+1 is odd, then 5|a+1. This forces Φ₅(r). In the three
free cases r=2111,9851,797161, replay its certified factors with
p=5 and r fixed, dropping all inputs from 3. All close. The fixed
case r=398581 has p=797161 and does not require this trial.

## 5. Sieved padding for the six families

For each of nine high choices forget all incoming layer units and
free the Euler role. Try every prime 5≤s≤1500 other than r as an
ordinary seed with its expansion and no invented input. The 2131
trials (39591 nodes) leave as possible small ordinary labels only

    41 383 839 1093 1097 1217 1483.

For Euler p≤1500 we now require p≥13 and all prime factors of
(p+1)/2 to lie among 3, these seven labels and the nine high
choices. Trial division leaves 17,53,1237. Thus p≥17, r≥349.
In fact (1237+1)/2=619. This prime is absent from the ordinary
list and can be high only at d=103 with p already fixed to
(3^103−1)/2. Thus 1237 cannot be Euler in these families.
We retain it in the relaxed filter to reproduce the reviewed bound.
The split targets retained through 1500 are 349,619,1093,1237,1483.
This union allows incompatible assignments, which is safe for an
upper bound. Every other split prime through 1500 is absent, so
even a single hit is impossible. Strike the two root classes for
each of these 110 primes from the primes above 1500.

Let U count ordinary labels 1 mod 3. Each contributes exactly once
at 3, so U≤f. Every irregular residue-two ordinary label uses at
least one of the 2U incoming units at the U labels. For f≤50000
there are at most 150000 labels above 1500 in the disjoint union
of all residue-one and irregular residue-two ordinary labels.
Their sorted values dominate the corresponding initial segment of
the sifted primes. Pad to 150000 and replace I(s²) by s/(s−1).
Eratosthenes through ten million suffices, ending the list at 9558191.
The endpoint bounds only the padding. The actual primes can be
arbitrarily large. The program fails if too few padding primes exist.

Start at 10^18 and round up after multiplying by each s/(s−1).
The resulting product bound is 1.199225825824267724. A separate
author check enumerated primes via SymPy and tested F(s) directly
against every absent target, reproducing the whole list digest.

For regular residue-two sources t>1500, F(t) is supported on Q.
Sort the bases, with lower bounds 17,349 if both occur. For one
base use the first coordinate and set the other exponent to zero.
For no bases there are no such sources. Each exponent pair occurs
at most once by strict increase. Put x=1/4, y=1/18, L=1511,
C=((L+1)/L)² and z=(L+1)/L². Since 17x²>1 and 349y²>1 and
√F(t)<t+1, for i+j≥1 we have

    I(t²)−1 = (t+1)/t² ≤ min(z, C x^i y^j).

Sum the minimum through total degree eight, then the unmodified
geometric remainder. This gives T=5216715/621008912. Each elementary
symmetric sum of degree j is ≤T^j, hence the product is ≤1/(1−T).
The full upper bound is

    (3/2)(17/16)(349/348) ∏_{seven small s} I(s²)
       · 1.199225825824267724 / (1−T) < 1.99548 < 2.

The exact margin is upper.margin. The least lower excess over the
new layer rows, Euler-5 trials and seed scans is about 0.00001222,
attained in the seed scan for r=349. Replacing the padding list by
the first 150000 primes above 1500 without striking any roots gives
an upper bound above two, as checked in the independent tests.
Thus f>50000 on these families. The argument uses f to count slots
and cannot discard that hypothesis. With unbounded f the fixed list
of absent primes alone supplies no such padding length.

## 6. Dependencies and coverage

The arithmetic gate replays the [M7b.5 record](m7b-5-arithmetic-record.json)
for the old roles. The conditional gate additionally replays the
revised [M7b.4 sieve](m7b-4-sieve.json) and requires the reviewed
premises in [M7b.3b.5d §1](m7b-3b-5d-design-report.md).
Euler parity leaves 0,2,4,6 below 8. M7b.2 excludes zero, M7b.3a
excludes four and k=0 at six, M7b.3c finishes six. At two, Nielsen
gives X≥7, M7b.1 excludes k≤1 by X≤2U+R≤6 (k there counts all
eligible exceptional primes), M7b.3b splits A/B/C, .2 excludes A,
.3 reduces B and excludes C at k=2, .4 finishes B, and .5a–d
eliminate C at k=3. These use the classical coefficient-one and
coefficient-three inputs in the [citation audit](m7a-referee-response.md).
Nagell's odd-prime step remains a secondary-source premise. Earlier
proofs are accepted explicitly, not re-certified by these functions.

M7b.4 and M7b.5 give f≥162. Removing multiples of the combined
46 forbidden divisors from odd indices 163 through 223 leaves

    169 197 199 211 213 223.

The first is 13² and 213=3·71. All but 223 contradict §5.
Thus f≥222. Beyond this interval retain all 46 nondivisibilities,
and either none of the six bounded divisors occurs or exactly one
occurs with the listed roles, seed restrictions and f>50000.
There is no upper bound here on n, a, e or X.

Draft 2 cites Steuerwald for H=0. [M7a](m7-design-report.md)
reproduces selected restrained-case lemmas and a capacity bound
in the H=1 exceptional-3 slice. The opt-in Ochem–Zelinsky lower
bound does not exclude that slice. No general H=1 exclusion or
Singh or Nazarov result enters. H=2 itself remains open. One
direction for further work is to propagate the forbidden targets
through intermediate ordinary primes while tracking a single common
Euler choice. The free roles outside the six families remain a
separate obstacle.

## 7. Reproduction

    python -m sigmagraph.restricted_h2_uniform > /tmp/m7b6.json
    diff -u notes/m7b-6-arithmetic-record.json /tmp/m7b6.json
    python -m pytest -q tests/test_restricted_h2_uniform*.py
    python -m pytest -q

Transcript conventions follow M7b.4 §8. Padding hashes the increasing
JSON array of integers. The record pin uses sorted compact JSON and
SHA-256. The gates require both the pin and fresh canonical equality.
The trusted code and constants require independent review.
