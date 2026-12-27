# M7b.7 — Recursive exclusions and interval sieves

27 December 2026. Editor David Joyner. Mathematical and programming
author ChatGPT. Base 1432571. Claude recommended acceptance with minor
revisions at d35c38c. See the [response](m7b-7-referee-response.md).

## 1. Results

Let N be odd perfect, H count nonspecial exponents at least four,
f=v₃(N), n=f+1. For H=2 and f≥4 write

    N = 3^f r^a p^e ∏ t²,   F(t)=1+t+t²,   I(m)=σ(m)/m.

All labels are distinct primes, f and a even, a≥4, p≡e≡1 mod 4.
Call the t ordinary. At odd targets incoming valuations equal exponents
by σ(N)=2N (Draft 19, L1). We also use I(N)=2.

* Under H=2, **none of 169,197,199,211,213,223,227,229,233,239,309
  divides n**. In particular three of the six M7b.6 families close for
  every f. These trees need no earlier exclusions.
* For **13,71,103** dividing n, **f>100000000**. The five assignments
  below use the reviewed M7b.5–6 arithmetic. Each divisor hypothesis
  already makes 3 high. Only 1093 can be ordinary through 1500, and
  only in the fixed Euler case at 13. In all five branches p≥3217.
* For H=2 with 3 high and x≥exp(24), the sum of ordinary reciprocals
  above x is ≤ **67/log x**, improved to **40/log x** on those five
  branches. All ordinary sources count, including irregular ones.
  Multiply either bound by 1+1/x for the corresponding log abundancy.
  No upper bound on any exponent enters this assertion.
* With the earlier small-valuation premises in §7, **H=2 implies
  f≥240**. Index 241 is open. Neither H=2 nor H=1 is eliminated.

The [record](m7b-7-arithmetic-record.json) checks finite arithmetic.
The sieve and the coverage arguments require mathematical review.

## 2. Choice of methods and the previous sieve

Write Q={r,p} intersected with the primes 1 mod 3 (called split).
Except at 3 every factor of F(t) is split by order three. A split
ordinary t supplies exactly one unit to 3. Let U count these sources.
An irregular ordinary hits an ordinary target. At the U targets let
B count exceptional input including 3 and J the excess over one unit
per hitting ordinary. Thus X−R=2U−B−J≤2f with X ordinary labels and
R regular ones. A decreasing edge or repeated factor consumes capacity,
but a chain of single increasing edges need not provide any excess
before its endpoint. This leaves the count dependent on f.

Locally take the ordinary split targets A through D. Subtract from
2|A| all exceptional input, ordinary input from sources ≤D and the
excess over one hit in A per hitting source above D. The result counts
exactly the large sources hitting A. In particular ≤2|A|≤D hit it.
All remaining large sources avoid 0 at every prime q≤D, and both
roots of F at split primes outside Q. Indeed the target is either absent
or ordinary. This argument also covers irregulars with only large targets.

Here and below G(D) sums squarefree multiplicative weights through D,
including 1, with g(q)=ρ/(q−ρ) for ρ=3 at split primes outside Q and
1 elsewhere. On any interval of m consecutive integers the sifted
count is ≤(m+2D²)/G(D). To recall [M7b.6 §§2–3](m7b-6-design-report.md),
use the local function 1 on allowed classes and −1/g on forbidden
ones. Its mean is zero and squared mean norm 1/g. CRT products for
d have reduced Fourier support and squared norm 1/g(d). Cauchy on each
product gives g(d)|S|² bounded by the sum of squared exponential sums
on S over that denominator. Include frequency zero at d=1. The
frequencies are spaced by D⁻². For h=ceil(D²), convolve the indicator
of [2−h,m] with uniform mass on [0,h−1], translating with the interval.
The majorant equals one on [1,m], has mass m+h−1 and off zero its
Fourier modulus is ≤1/(4h||θ||²) by geometric summation. The two
directions and Σj⁻²≤2 give off-diagonal row sum ≤D⁴/h. Expanding the
weighted squared norm, using 2|ab|≤|a|²+|b|² and taking the adjoint
gives the stated estimate. Allow 2D extra sources for small labels
and the local hits. Translation will matter in §6.

The previous global bound used G≥log²(D)/16 and D=√x/4. Its finite
argument instead discarded roots of 110 absent targets through 1500,
padded U plus irregular residue-two sources by 3f sifted primes, and
bounded regular residue-two sources geometrically. The 150000 slots
ended at 9558191. No fixed finite set of strikes supplies a convergent
reciprocal majorant by this method. We pursued three complementary
approaches. Additional layer factors give persistent exclusions.
Recursive role tests reduce the finite product. Translated sieve counts
replace the much longer padding list. Merely using 2f/end at end=10⁸
would cost 2 at the new cap. Treating successive hits as independent
would also be unsafe, since their moduli can coincide.

## 3. Strengthening the uniform bound

All logarithms are natural. Put L=log D. For L≥6 we claim

    W(D) = Σ_{abc≤D} χ₃(c)/(abc) ≥ 0.295 L²,

where χ₃ is the nonprincipal character mod 3. The harmonic sum H(y)
through floor(y) is ≥log y+0.30 for y≥1 with an extra 0.14 for y≥3.
Indeed H(k)−log(k+1) increases, so check k=1,3. Apply this bound
to H(D/a) in the double harmonic sum. The extra .14 occurs for a≤D/3.

    T(D) = Σ_{a≤D} H(D/a)/a
         ≥ ∫₁ᴰ H(t)dt/t + .30 H(D) + .14 H(D/3).

The integral equals Σ_{a≤D} log(D/a)/a by integrating each 1/a
from a to D against dt/t. Inside the integral apply the harmonic
bound again, including the extra .14 from 3 onward. For the two
remaining terms it suffices to use H(y)≥log y. Thus

    ∫₁ᴰ H(t)dt/t          ≥ L²/2 + .30 L + .14(L−log 3),
    .30 H(D) + .14 H(D/3) ≥        .30 L + .14(L−log 3).

Adding gives T(D)≥L²/2 + .60 L + .28(L−log 3). The weaker
T(y)≥log²(y)/2 holds for all y≥1 by using H(t)≥log t throughout.
Pairing 1/(3j+1)−1/(3j+2) gives lower bounds .5,.55,.575,.590
for the character sum with reciprocal weights starting at cutoffs
1,5,11,23 respectively. Hence W dominates

    .5 T(D) + .05 T(D/5) + .025 T(D/11) + .015 T(D/23).

The loss in the shifted quadratic terms is at most
(.05·1.62+.025·2.4+.015·3.14)L, covered by .44L−.14·1.1.
This proves the claim. All decimal inequalities here are rational,
with upper bounds for logs checked by lower Taylor sums for exp.

Group W by product. Its local series in u are (1−u)^−3 at split
primes, (1−u)^−1(1−u²)^−1 at inert primes and (1−u)^−2 at 3.
Coefficients are nonnegative. Separate the quadratic factors at inert
primes, one linear factor at 3 and two at each split exception.
For the remainder group by radical d≤D and extend the exponent sums
on its support without limit. The local nonconstant weight b(q) at
u=1/q equals g(q) for single factors and (1−1/q)^−3−1≤g(q) for triples.
Thus the squarefree sum with b in place of g dominates W times

    K = ∏_{inert q}(1−q⁻²) · (2/3) · ∏_{q in Q}(1−1/q)².

Indeed after fixing any separated multiplier the remaining cutoff
only decreases, and the separated series sum to 1/K. The inert product
exceeds .705 by taking primes through 500 and all integers thereafter
(tail 500/501). The last product is ≥(72/91)² in general.

For the five branches both possible exceptions are ≥619. Recover
some surplus at q=7,13. In the expansion g=b+(g−b) retain the terms
using the surplus at just one of those primes. The b sum through D/q
avoiding q is at least the unrestricted b sum there divided by
1+b(q), by separating terms divisible by q. The gains
(g(q)−b(q))/(1+b(q)) exceed .10 and .022 respectively. When L≥10,
log(D/7)≥.8L and log(D/13)≥.74L. Hence multiply the lower bound
.295 L²·.705·(2/3)·(618/619)^4 by 1+.10·.8²+.022·.74² here.

Take D=√x/5. Then L≥10 and L≥.432 log x. For either coefficient c
of L² just proved, the count through x divided by x/log² x is at most

    (27/25)/(.432² c) + (2/5)·24²/2¹²,

since log²(x)/√x decreases here. The two rational bounds are below
67 and 40. Integrating the counts against dy/y² proves §1. This
improves the constant while retaining the same order of decay.

## 4. Persistent layers and exceptional roles

For d|n the value M_d=(3^d−1)/2 divides σ(3^f). The new layers
are separate hypotheses, never summed together. Discovery used
[Wagstaff's Cunningham tables, 3−, November 2026](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt),
SymPy and FLINT. No primality status from these sources is assumed.
For each order witness in increasing order, verify the full prime
factorization of q−1, the power at q−1 and nonidentity at every
prime-index quotient. Order q−1 gives q−1 units and proves primality.
Small leaves (<10⁹) and supplements use trial division. The record
gives the unused quotient at each root. For instance 223 uses both
the 26-digit factor and the 81-digit complementary prime.

Use the unchanged [M7b.4 traversal](m7b-4-design-report.md) with
supplemented divisors. Start at I(3^8) since d≥169. At the least
unassigned forced label try ordinary, Euler when vacant and 1 mod 4,
and high when vacant. Multiply the lower product by I(t²), I(p)
or I(r⁴). Expand once by selected factors of F(t), (p+1)/2 or 1
respectively. The Euler half divides σ(p^e)/2 since e is odd.
Count returns and repeated factors even after assignment. Close only
on ordinary input above two or lower product above two. Unused
quotients contribute nothing. The finite label pool follows from
the old witness cutoff and the finite extra list. An actual N follows
one child at every split. All 2102 nodes together leave zero open
leaves. Removing supplements reopens 169 and 227. At 227 one useful
factor is 167641 from F(86695423725589885803695742296342497463).

This procedure covers both roles free, either one fixed, or both
fixed. For the remaining three divisors we start from these accepted
alternatives, where * is vacant.

| d | p | r | ordinary through 1500 | ordinary through 100000 |
|---|---|---|---|---:|
|13|*|797161|none|560|
|13|797161|398581|1093|448|
|71|*|M₇₁|none|560|
|103|*|M₁₀₃|none|560|
|103|M₁₀₃|619|none|447|

By [M7b.6 §§4–5](m7b-6-design-report.md) Euler 5 is excluded
(including the required Φ₅ trials), and through 1500 only 17,53,1237
passed its relaxed filter. Euler 1237 forces 619, possible only as
high with another Euler fixed. At 17 or 53 no ordinary supplies p
by order three, and 3 has even order since it is a quadratic nonresidue
at primes 5 mod 12. Hence p divides σ(r^a), requiring odd order for
r modulo p. That requires r≡1 mod 17 or r¹³≡1 mod 53 respectively.
Every free row fails both checks. No assumption on a+1 beyond oddness
is needed. For arbitrary unknown a it would be unsafe to force F(r)
without 3|a+1.

## 5. Recursive propagation

Retry each of the seven old small ordinary candidates with its actual
M_d input, fixed roles, no invented seed input and the additional
trial factors. The resulting small sets appear in §4. Keep all larger
ordinary candidates initially, apart from fixed exceptions.

For each prime s from 5 through L₀=100000, sieve F(s) by all split
primes through L₀. Generate the two roots at q by taking a nonidentity
cube root of unity b^((q−1)/3) and its partner q−1−u. Such a b exists
by the polynomial root bound. Keep every valuation. Remove also
the single 3 when applicable. A remaining factor above one is prime,
since all its prime factors exceed L₀ and F(s)<(L₀+1)². Include these
outside vertices. For their F-values and Euler halves take just
the factors from 5 through 1500, with repetition. For inside Euler
halves take the full factorization. In all graphs input at 3 is
unrestricted. Missing factors are ignored. For fixed Euler include
the factors of its half in the vertex set as initial input, once.
The M_d layer itself points to a fixed exception.

Let O and E denote possible ordinary and free Euler labels. Initially
E contains only graph primes above 1500 congruent to 1 mod 4 other
than r, and is empty when p is fixed. Delete simultaneously

* s from O if any recorded target is outside O∪E∪{3,r,p},
* s from E if any half target is outside O∪{3,r}.

In the second rule s itself would fill the Euler slot. The operator
is monotone under inclusion and contracting. Induction preserves every
actual assignment. Each strict round removes a membership, so the
limit is the greatest fixed point below the initialization. A label
lost from O alone can still be exceptional. For the infinite version
with fixed roles or the same free-role relaxation, intersect all
finite rounds. Each target has finitely many role options, so a
surviving option at every stage has one surviving in the intersection
by nesting. This gives a fixed point, with each deletion witnessed at
finite depth. It gives no bound on depth, density or global realizability.

For each remaining inside seed in each candidate role, maintain
a set of expanded ordinary labels, one Euler label or vacancy, and
an incoming counter. When a new target is forced, try Euler if
available in E, otherwise or alternatively ordinary if in O. Expand
each assigned source once. Fixed high and 3 remain unrestricted.
Discard paths with ordinary input above two, including returns to a
seed. A vacant role at termination is allowed. This searches every
necessary alternative until one survives. It need not enumerate
irrelevant choices outside the graph. Two seeds surviving separately
may still require different Euler primes. We take an upper product
over the union only after checking each forced chain consistently.

In each free row the inside (O,E) counts after strict rounds are
(2201,1180), (625,293), (567,92), (562,87). The common-role and
capacity search then removes ordinary 6229 and 13103 and 13 more
Euler candidates, leaving (560,74), least Euler 3217. Omitting the
outside vertices and edges to them gives (1500,234) after closure in
each free branch. The author test
`test_free_branches_without_outside_vertices` reproduces this
comparison. No exclusion depends on the comparison.
The record stores each round as total deletions
in O,E followed by remaining inside counts. The digest covers the
two sorted lists of inside survivors.

## 6. Products and interval counts

Use scale 10¹⁸, rounding up after each multiplication. Take the
largest ordinary product through L₀ among the five branches, using
F(s)/s². It is 1.031441850772983347. For a common upper bound on
(L₀,Y], Y=10⁸, keep the union of possible split targets through L₀
in all roles (322 primes). Sieve odd positions for primality and
strike both roots at every other split prime through L₀. The 890748
remaining primes contribute at most 1.073951257579503078 using
s/(s−1). Including mutually incompatible labels here only increases
the bound.

For v≥Y count ordinary sources in (Y,v]. For each listed level D≤Y
§2 gives the bound

    2D + (v−Y+2D²)/G₀.

Compute a lower bound G₀ by rounding the full weights down at scale
10¹⁸ after each local step, then multiplying by (616/619)². Indeed
discarding all terms containing a given exceptional split q loses at
most the fraction g(q)/(1+g(q))=3/q by removing q from the terms,
also after earlier omissions. Integrate against dv/v² over [A,2A],
A=2^j Y. This costs at most

    (.694−Y/(2A))/G₀ + (2D+2D²/G₀)/(2A).

These are cumulative counts from Y in every interval. For an
**f-independent** bound sum all nine blocks, then use 40/24 for
the remainder since 512Y>exp(24) (e<11/4 by the factorial series).
Multiplying by 1+1/Y gives a log product above Y below 1.893.
Here 40/24 bounds the integral from 512Y to infinity of the count
**through v** divided by v² by §3. This includes the missing boundary
mass of sources below 512Y. Just using a reciprocal sum over later
sources would miss that mass. Thus a uniform upper bound on the full
ordinary product is the two finite bounds above times exp(1.893).
This still exceeds what is needed by a wide margin.

For **f≤10⁸** apply only the first six blocks to irregular sources.
Integrate 2f/v² thereafter, by §2. The total reciprocal bound is
below .181346. For regular s>Y, F(s) is a monomial in Q times 1 or 3.
Order the at most two bases with floors 619,1501, padding a missing
coordinate by exponent zero. If Q is empty there are no such s.
Each pair i,j with i+j≥1 occurs at most twice by strict increase
of F. Put x=1/24, y=1/38. Since √F(s)<s+1 and the inverse square
roots of the bases are ≤x,y, respectively,

    I(s²)−1 ≤ min((Y+1)/Y², 2((Y+1)/Y)² x^i y^j).

To see the slack in the second term, write M for the monomial.
Since M≤F(s)<(s+1)²,

    I(s²)−1 = ((s+1)/s)²/(s+1) ≤ ((Y+1)/Y)²/√M
             ≤ ((Y+1)/Y)² x^i y^j.

The factor 2 inside the minimum is therefore optional. We keep it
to reproduce the reviewed certificate exactly. Sum the minimum
through degree twelve, then sum the second term geometrically for
higher degrees. The separate doubling of this sum accounts for
both F(s)=M and F(s)=3M.
This gives a regular log bound below .000000457.
Let u be this exact upper estimate plus 1+1/Y times the irregular
reciprocal bound. For 0≤u<1, exp(u)≤1+u+u²/(2(1−u/3)) by successive
term ratios. Multiply that rational bound by the two rounded products
and (3/2)(619/618)(1501/1500). The result is below **1.996531**,
contradicting perfection. Changing only the cap to 110 million gives
an upper estimate above two. This identifies a limitation of this
envelope, with no assertion about existence.

## 7. Dependencies and residual set

The sieve verifier replays [M7b.6](m7b-6-design-report.md) and
[M7b.5](m7b-5-design-report.md) for the small filter and roles.
The bound verifier additionally replays the revised [M7b.4](m7b-4-design-report.md)
and requires explicit acceptance of the earlier premises. For clarity,
Euler parity below eight leaves 0,2,4,6. M7b.2 excludes zero,
M7b.3a excludes four and k=0 at six, M7b.3c finishes six. At two
Nielsen gives X≥7, M7b.1 excludes k≤1, M7b.3b partitions A/B/C,
.2 eliminates A, .3 reduces B and eliminates C at k=2, .4 finishes
B and .5a–d eliminate C at k=3. See [5d §1](m7b-3b-5d-design-report.md)
and the [classical citation audit](m7a-referee-response.md), including
the secondary-source Nagell premise. These proofs are accepted inputs.

M7b.6 already gives f≥222, hence n≥223. The previous 46 exclusions
plus the 11 in §1 leave only 241 among odd indices 223 through 241.
In particular, 225 is divisible by 9, 231 by 11, 235 by 47 and 237 by
79. The new trees exclude 223,227,229,233,239 directly. Thus f≥240
without invoking the new bound in §6. None of 13,71,103 divides an
odd index in this interval. The separate result f>10⁸ for those
families uses the earlier role and seed restrictions and applies
independently of the small-valuation reductions. The software gate
checks the entire record, including this separate result.

Over the wider range of odd indices 9 through 241 the same 57
divisors leave 13,71,103,241. For all higher indices retain the
57 nondivisibilities and the earlier
restrictions. Either none of 13,71,103 occurs or just one occurs
(disjoint high choices), with the corresponding §4–6 conditions.
In particular that divisor occurs only to the first power for 13
and cannot occur with 3 in any of the three cases (39,213,309).
No general upper bound on f,a,e,X follows. Even forcing high 7
would leave its exponent free. At 241 exploratory use of the two
Cunningham factors left such an assignment. This observation is
uncertified and unused. There is no general treatment here forcing
an exceptional role from every possible index.

Draft 2 cites Steuerwald at H=0. M7a addresses the exceptional-3
restrained slice. The Ochem–Zelinsky exponent lower bound is not
an exclusion of that slice. Neither Singh nor Nazarov is assumed.
The general H≥3 objective would require both an H=1 exclusion and
completion of H=2.

## 8. Literature and scope of imports

* [Ochem–Zelinsky, Theorem 1](https://arxiv.org/abs/2607.19746)
  concerns exactly one large even exponent. Its numerical threshold
  does not apply here.
* [Yamada, Theorem 1](https://arxiv.org/abs/math/0511410) bounds a
  small factor for fixed exceptional count and finite half-exponent
  set in the multiperfect problem. Here 3 is already known.
  [Fletcher–Nielsen–Ochem §§2–4](https://mathdept.byu.edu/~pace/OPNSieves_web.pdf)
  use split residue classes and a large sieve. Their main theorem
  requires every nonspecial exponent plus one divisible by 3 or 5.
  We cannot impose that on both high components.
* [Montgomery–Vaughan, The large sieve §1](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
  gives the separated frequency framework. We retain the elementary
  sampling estimate proved above. [Hare](https://arxiv.org/abs/math/0501070)
  gives factor-chain context for bounds on total prime multiplicity.
  Our pruning uses only the specified divisibilities and valuations.
* [Ford, Theorem 1](https://www.ford126.web.illinois.edu/wwwpapers/recurs.pdf)
  gives a power saving for a proper prime set closed under prime
  factors of p−1. [Ford–Konyagin–Luca](https://arxiv.org/abs/0904.0473)
  study chains with the next prime 1 modulo the preceding prime.
  Here F can force larger targets and cycles and the exceptional
  vertices have different rules. Neither result licenses a power saving.
* [Deshouillers–Iwaniec](https://doi.org/10.5802/aif.891) obtain large
  prime factors of n²+1 infinitely often. This is a different quadratic
  and gives no universal constraint on our selected prime sources.

No new literature theorem is needed for the arithmetic or analytic
arguments. No novelty claim is intended.

## 9. Replay

    python -m sigmagraph.restricted_h2_recursive > /tmp/m7b7.json
    diff -u notes/m7b-7-arithmetic-record.json /tmp/m7b7.json
    python -m pytest -q tests/test_restricted_h2_recursive.py
    python -m pytest -q

The record pin uses sorted compact JSON, SHA-256 and fresh canonical
comparison as in M7b.6. Tree events follow M7b.4 §8. The verifier
trusts its own code and constants. Independent reconstruction matters.
