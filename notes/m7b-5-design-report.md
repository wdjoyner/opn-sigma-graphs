# M7b.5 — Small targets, large ordinary primes and the exceptional index

27 December 2026. David Joyner, editor. ChatGPT, mathematical and
programming author. Base 7c52cbf. Revised after [independent review](m7b-5-referee-response.md).

## 1. Results and dependencies

Assume an odd perfect N in Euler form with H=2. Write f=v₃(N),
n=f+1. Whenever f≥4 write

    N = 3^f r^a p^e ∏ t²,

with r high (even a≥4), p Euler (p≡e≡1 mod 4), distinct prime
labels, and ordinary primes t. Use F(t)=t²+t+1 and I(m)=σ(m)/m.
All valuations below are at odd primes, so the input to a target
is its exponent by σ(N)=2N (Draft 19, L1). We use the same identity
for products via I(N)=2.

* **Uniform tail.** Assume H=2 and f≥4 in the displayed form, with
  every ordinary exponent exactly two. For x≥exp(24) the ordinary
  primes above x have reciprocal sum ≤ 15000000/log x. This includes
  irregular primes, with no upper bounds on f,a,e. Section 3 gives
  a self-contained proof and an abundancy version. The constant is
  too large for the numerical argument.
* **Supplier cut.** If neither r nor p is 1 mod 3, then r divides
  (3^n−1)/2 and at least two residue-two units occur there.
  In particular a prime repunit excludes this configuration.
* **Standalone arithmetic.** None of these 21 integers divides n

      59 61 65 67 73 79 83 89 91 97 101 107 109 113 127 131 137 139 149 151 157.

  For 13,71,103 dividing n, Section 5 restricts the roles and proves
  f>160. Each divisor hypothesis itself forces f≥12. These results
  require no earlier exclusions.
* **Conditional corollary.** H=2 implies **f≥162**, using also
  the [M7b.4 sieve and dependency chain](m7b-4-design-report.md#1-theorem-and-scope).
  Euler parity leaves 0,2,4,6 below 8. M7b.2 excludes zero,
  M7b.3a excludes four and k=0 at six, M7b.3c finishes six.
  At two, Nielsen gives X≥7, M7b.1 excludes k≤1 there (the earlier
  k includes all eligible exceptions), M7b.3b splits A/B/C,
  .2 excludes A, .3 reduces B and excludes C with k=2, .4 finishes
  B and .5a–d exhaust C with k=3. See [5d](m7b-3b-5d-design-report.md)
  and the [classical audit](m7a-referee-response.md) for the
  coefficient-one Nagell–Ljunggren and coefficient-three inputs.
  Nagell's odd-prime result remains checked through secondary sources.
  M7b.4 then gives f≥58 and 18 forbidden divisors. The bound gate
  replays that revised sieve and accepts the earlier proofs as premises.
  Neither Singh nor Nazarov enters. Draft 2 cites Steuerwald for H=0.
  M7a's restricted H=1 work does not exclude H=1. We infer no H≥3.

We prioritized a uniform small-target sieve because it can control
both smooth and nonsmooth sources. Next came exact supplier cuts and
persistent layer obstructions. Finite padding ranks last for generality
but gives the strongest usable numerical bound here.

## 2. Valuations and graph restrictions

Let U count ordinary primes 1 mod 3, X all ordinary primes,
Q={r,p} intersected with residue one, k=|Q|. Put w(s,u)=v_u(σ(s^b))
for actual source exponent b. At 3, each ordinary residue-one source
contributes once by substitution. A residue-two high base has an odd
alternating sum nonzero mod 3. For residue one, lifting the exponent
in the geometric sum gives the valuation of its length. For Euler
residue two apply lifting to p² and length (e+1)/2. Thus

    f = U + [r≡1 mod 3]v₃(a+1) + v₃(e+1) + [p≡2 mod 3]v₃(p+1),
    a = w(3,r)+w(p,r)+Σ_t v_r(F(t)),
    e = w(3,p)+w(r,p)+Σ_t v_p(F(t)),
    2 = w(3,u)+w(r,u)+w(p,u)+Σ_t v_u(F(t))  (ordinary u).

Every prime divisor of F(t) other than 3 has order three for t,
so is 1 mod 3. Thus residue-two targets get no ordinary input.
If p≡2 mod 3 then p≡5 mod 12, so by quadratic reciprocity 3 is a
nonresidue and its order cannot divide odd n. Hence p^e divides
σ(r^a). If r≡2 mod 3 then a=w(3,r)+w(p,r).

**Exceptional cut for k=0.** If r gets nothing from 3, then
r^a divides σ(p^e)/2. Multiplying gives 2≤I(r^a)I(p^e),
impossible since r,p≥5 give a strict upper bound (5/4)².
Thus r divides M=(3^n−1)/2. Its order for base 3 is odd, so
r≡±1 mod 12, hence 11 mod 12. As M≡1 mod 3, its residue-two
multiplicity is even and positive. This allows repeats. If v_r(M)=1
another distinct 11 mod 12 label must occur and be ordinary.
For k=1 retain either p≡2 with its entire supplier above or r≡2
with the two possible suppliers. For k=2 both can take ordinary input.
All three gaps in Section 5 force r≡1 mod 3. Thus k=0 loses all
three progressions and k=1 there requires p≡2.

Let h(t) be the valuation sent to ordinary residue-one targets.
Regular sources have h=0, equivalently F(t) supported on {3}∪Q.
Write R for their number, B for input to those U targets from
3,r,p and J=Σ_{h>0}(h−1). Summing incoming budgets gives

    2U = B + X − R + J.

For k=0, R=0. At k=1 the classical M7b.1 premises give R≤2,
and at k=2 its S-unit argument gives R≤2^34. Neither bound is
needed below. A sharper local version for any subset A of the U
targets is Σ_t h_A(t)=2|A|−B_A, with the same restricted definitions.
In particular at most 2|A|−B_A sources meet A. Section 3 uses this
for small targets. Repeats and branches cost extra units even on cycles.

**Ordered edges.** A source has at most one target larger than itself
since F(t)<(t+1)². If its non-3 part is prime it has one (t≥5).
F(313)=3·181² shows the limitation. Two smaller ordinary suppliers of
u cannot coincide, since F(t)<u². Distinct ones represent the two
roots mod u and sum to u−1, so they have opposite residues mod 3.
Thus on the U vertices the increasing edges alone form disjoint
directed paths, including isolated vertices. For U>0 there are at
most U−1 of them. At least U+1 input units must come from decreasing
edges, residue-two ordinary sources or exceptional inputs. In
particular a largest U target needs an input outside the U sources.
This rules out every arithmetic realization of the four-type
M7b.1 §7.2 family (all 2U inputs internal), even without identifying
the labels. It does not bound the corresponding LP slope with a
constant number of added suppliers. No new general LP row is asserted.

**Remark on overloads (unused in the computation).** The following
criterion is a hand argument, separate from the replay. In a graph of certified F edges with
multiplicity, mark forced roots. For each choice of at most one high
and at most one distinct Euler vertex (1 mod 4), allow either outside
the graph. Starting at the roots, stop expansion at those two vertices
and expand every other reached source once. Ignore 3 as a target for
this test. If for every choice some reached ordinary target receives
at least three units, including certified initial inputs, the roots
are impossible. Indeed the actual exceptions give one choice, and
induction on reachability forces every counted input. This also works
on subgraphs, so edges can be deleted greedily while the test holds.
A local instance uses two distinct forced 3 mod 4 roots, each supplying
u and a distinct 3 mod 4 intermediate supplying u twice. Assume all
five labels distinct and above 3. One intact pair survives the high
choice, so u must be exceptional. If u≡3 mod 4 it is high.
Distinct intermediates matter.
With a shared intermediate, making it high can stop both paths
after just two units at u. These
edges only require the two root congruences of F modulo the targets
or their squares. This is the first half of Claude's 43 obstruction.
Once high is fixed, two guaranteed units at an ordinary target plus
two further distinct forced candidate suppliers suffice if at most one
can be Euler and neither has already been counted. No assumption that
many large primes necessarily meet one such pattern is justified.

## 3. Uniform tail by a sieve with a bounded number of exceptions

Let A(x) count ordinary primes ≤x, x≥exp(24). Put D=√x,
z=D^(1/12). For every prime q≤z forbid 0 and, if q≡1 mod 3
and q∉Q, both roots of F mod q. There are exactly two in that
case by cyclicity of the multiplicative group. Let ρ(q) be the
number forbidden. At most z ordinary primes are lost to the zero
classes. A nonzero hit forces q into N, hence into the ordinary
targets by construction. The local cut loses at most z more
sources since there are at most z/2 odd primes up to z, each
taking at most two units. We retain the looser 3z total below. Write S for the remaining set.

Here are details of the large sieve estimate to specify every
constant. Use squarefree d≤D supported on primes ≤z, including 1.
Write g(q)=ρ(q)/(q−ρ(q)), extend multiplicatively, and G=Σ_d g(d).
For q take the function equal to 1 on allowed classes and −1/g(q)
elsewhere. It has mean zero and mean square 1/g(q). The product
over q|d equals 1 on S and has Fourier expansion modulo d supported
on reduced fractions a/d by CRT and zero means. With normalized
Fourier coefficients their squared sum is 1/g(d) by orthogonality.
Cauchy–Schwarz gives

    Σ_{a mod d, (a,d)=1} |T(a/d)|² ≥ g(d)|S|²,
    T(α)=Σ_{t∈S} exp(2πitα).

These points on the circle are separated by ≥1/D². On a centered
arc of length 1/D² the central value of |T|² is bounded by its
average plus the integral of the absolute derivative. Sum over
disjoint interiors. Orthogonality gives ∫|T|²=|S| and
∫|T'|²≤(2πx)²|S|. Thus G|S|²≤(D²+4πx)|S|.

For the full product P=∏_{q≤z}(1+g(q)), normalize the squarefree
weights by P. The expected log d is Σ ρ(q)log(q)/q ≤6 log z.
Indeed for m=floor(z), floor(m/q)≥m/(2q) and
Σ floor(m/q)log q ≤log(m!)≤m log m. Markov gives G≥P/2.

To bound P below let s=1+1/log z, χ the character mod 3 taking
1,−1 on 1,2. Compare with the Euler factors of ζ(s)²L(s,χ).
All products converge absolutely by s>1 and unique factorization.
At u=q^(−s) for a split prime (χ=1), (1−3/q)^−1≥(1−u)^−3.
Omitting the roots at at most two such primes costs a ratio
(q−3)/(q−1)≥2/3 apiece. For χ=−1 the comparison factor is
(1−u)^−1(1−u²)^−1, so the ratio is at least 1−q^−2.
Their product is ≥∏_{j≥2}(1−j^−2)=1/2. At 3 retain a ratio 2/3.
The omitted Euler factors beyond z cost at most the cube of
the zeta tail product. That product is ≤ζ(s)/Σ_{j≤z}j^−s
≤(1+log z)/((1−exp(−1))log z)≤4 by integral comparison.
Finally ζ(s)≥log z and L(s,χ)≥1−2^−s≥1/2 by pairing successive
nonzero terms. Hence

    P ≥ (2/3)^3 (1/2) (1/2) (log z)² / 64 = (log z)²/864,
    A(x) ≤ 3z + 14·1728·24² x/log² x ≤ 15000000 x/log² x.

For the last absorption log² x ≤ x^(1/2) in this range.
Summing 1/t by integration of the counting function gives
Σ_{t>x}1/t ≤ ∫_x^∞ A(y)dy/y² ≤ 15000000/log x.
Since log I(t²)≤(1+1/x)/t, the tail product
is ≤exp((1+1/x)15000000/log x). This is uniform for any subset
including all irregular sources. It yields effective truncation
at any prescribed positive tolerance, without a count bound.
The truncation point for a useful tolerance is enormous. A uniform
tail tending to one does not itself give a strict global deficit.

## 4. Layers and proof certificates

For q>3 prime let h=ord_q(3). Its input from 3 vanishes unless h|n,
in which case it is v_q(3^h−1)+v_q(n/h) by lifting. Thus the first
layer h carries the initial multiplicity, and hq^j for positive j
each adds one. Summation over divisors proves this rule by induction.
For every odd d>1, Φ_d(3) has a prime of order d without exception:
2 and 3 are absent, a nonprimitive prime must be the largest prime
P|d since h|q−1, and can contribute only once, whereas the product
over primitive roots has modulus >2^φ(d)≥2^(P−1)>P. Such a prime
is 1 mod 2d and ±1 mod 12. At least τ(n)−1 distinct labels occur,
giving b for a prime power of exponent b and 2^j−1 for j distinct
squarefree factors. For n=3^b m with 3∤m at least bτ(m) primitive
targets are residue one, so B≥max(0,bτ(m)−k). The earlier sieve
forces b≤1. Third units force exceptions, of which only one can
be 3 mod 4. Neither this B bound nor the increasing path restriction
forces B+J to offset 2U. A prime index need supply only one prime.

Each row uses one divisor d alone. Its listed prime multiset divides
(3^d−1)/2, hence M by a geometric sum. The record stores the quotient.
Never add two row inputs on overlapping layers. Discovery used SymPy
factorization, primality screening and primitive-root searches.
Verification instead starts with trial division below 10^10 for the
certificate leaves. In increasing order the 33 entries in orders
give g and the complete proven prime multiset of q−1. Check its
product, g^(q−1)=1 mod q and g^((q−1)/l)≠1 for each prime l|q−1.
Thus the order is q−1, forcing every nonzero residue to be a unit.
This includes the prime repunits at 71 and 103.

Use [M7b.4 §5](m7b-4-design-report.md) with three supplements.
Ordinary F values at 33034273, 465092326319 and M103=(3^103−1)/2
supply respectively 363754408557601, 216310872001284272416081
and 33703 beyond the standard witnesses. Each divides the unused
cofactor after the original trial factors and optional fully checked
residual prime below 10^14. The supplement lookup is by exact input
integer. All further remainders above one are preserved as input
and unused quotient pairs, deduplicated per row or scan.

Start with I(3^8), assigned labels empty and the certified multiset.
Close only on ordinary input above two or strict lower product above
two. Otherwise split the least pending prime other than 3 into
ordinary, vacant Euler if 1 mod 4, and vacant high. Multiply by
I(t²), I(p) or I(r^4) respectively. Expand F(t), (p+1)/2 or nothing
respectively, exactly once. The Euler quotient divides σ(p^e)/2
since e is odd. Returns to assigned labels still count. Finite
witness ranges plus finitely many supplements and initial labels
ensure termination. Induction follows any actual N to an open leaf,
including unassigned roles when the pending set empties. All 24 rows
including the new replay of 13 take 4,856 nodes. Only the following
leaves remain, with no assigned ordinary sources.

## 5. The bounded gaps

| d | possible (p,r), with * free |
|---|---|
|13| (*,797161), (797161,398581) |
|71| (*,M71) where M71=(3^71−1)/2 |
|103| (*,M103), (M103,619) |

These high sets are disjoint, so at most one of 13,71,103 divides n.
In the free cases p=5 would require 5|σ(r^a) by the supplier cut.
The order mod 5 must divide odd a+1, so r≡1 mod 5. Both prime
repunits are 3 mod 5. For 797161 this forces 5|a+1. The replay
with p=5, r=797161 and 5·2671 from Φ₅(r), dropping M, closes by
abundance. Hence p≥13 and r≥619 (we use 431).

For each of the five possible r forget p and all inputs from 3.
Try every prime seed 5≤s≤1500 except r as ordinary, expanding F(s)
once and giving s no artificial incoming unit. The 1,184 trials
(21,997 nodes) leave only 41,383,839,1093,1097,1217,1483 in union.
Both 1093 and 1217 survive for r=398581 even with p=797161 fixed
and the 13-layer input included. Indeed F(1093)=3·398581, so
1093 is regular. From 1217 the selected witnesses give the chain
1217 → 1482307 → 732411841519 → 1093. The last arrow uses only
a partial factorization of F(732411841519). Keep both seeds. Record every live
assignment even when a label exceeds the cutoff.

Use [M7b.4 §6](m7b-4-design-report.md) with f≤160. Above 1500
there are at most U residue-one and 2U irregular residue-two
ordinary primes. Pad their disjoint union to 480 factors q/(q−1)
using the first primes above 1500 through 5441. This compares
sorted lists, without asserting that the padding labels occur.
Remaining regular residue-two primes have F(t) a monomial on Q
with at most one t per exponent pair by strict increase. Pad absent
coordinates with zero exponents. The sorted lower bases 13,431
permit x=7/25,y=1/20 since 13x²,431y²>1. With L=1511 the next
prime, C=((L+1)/L)², z=(L+1)/L² and exponents i+j≥1,

    I(t²)−1 = (t+1)/t² ≤ min(z,C x^i y^j)

by √F(t)<t+1. Sum the minimum through total degree 8 and the
unmodified geometric series thereafter, obtaining exactly
T=3743974980648/423625966796875. The product is at most 1/(1−T)
by bounding each elementary symmetric sum by the corresponding
power of T. Each actual source belongs to one class. Thus

    I(N) ≤ (3/2)(13/12)(431/430) ∏_{seven seeds} I(s²)
           · ∏_{480 padding primes} q/(q−1) / (1−T) < 2.

The right side is about 1.989104325. Its exact deficit is
upper.margin in the [record](m7b-5-arithmetic-record.json).
The exact smallest lower excess across all new trees is lower_margin
(about 0.0000338675). Thirty extra slots still close, 31 fail.
The weaker 800 cutoff fails at cap 160 even using only 41 and 383.
Dropping the last initial factor at 59,61,67,79,89 leaves open
branches, as does dropping the 101 supplements. These tests measure
this proof's sensitivity only.

## 6. Coverage and remaining problem

Among all odd indices from 59 through 163, removal of multiples
of the 18 earlier divisors leaves exactly

    59 61 65 67 71 73 79 83 89 91 97 101 103 107 109 113 127
    131 137 139 149 151 157 163.

The uniform rows include both 65 and 91. The two other gaps in
this interval, 71 and 103, have f≤160. This leaves 163 as the
first untested index. The standalone 13 result is redundant for
this interval. Its only odd multiples here are 65 and 91 covered
directly, 117 divisible by 9 and 143 divisible by 11.
For every survivor f is even ≥162, and
none of the combined 39 divisors divides n. Either no gap divisor
occurs (all k subject to Section 2), or exactly one occurs with
its listed roles, p≥13, the seed restriction and k=1 or 2.
For 13 retain also the earlier restrictions. This is an exhaustive
outer disjunction, with no existence claim. Neither an upper bound
on f nor an exclusion of all large prime indices follows.

The next useful step is to sharpen Section 3 with finite sieve sums
and separate the ordinary sources whose F values have no small
ordinary factor from the at most two hits per target. Use the
ordered path endpoints to constrain those hits before further
padding. The obstacle is quantitative control at accessible cutoffs,
especially with free Euler and high roles.

## 7. Literature and reproduction

[Fletcher, Nielsen and Ochem, §3](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf)
use zero and nontrivial roots of unity as forbidden residues in a
large sieve for odd perfect numbers and also develop factor chains.
Here we charge hits to target capacities even with 3 present and
unbounded. Compare [Yamada](https://arxiv.org/abs/1706.09341) on
fixed exponents. [Stewart](https://arxiv.org/abs/1008.1274) studies
the greatest prime factor of Lucas and Lehmer terms. Size alone
does not force a second factor. For smooth values see the oriented
S-unit argument and sources in [M7b.1](m7b-design-report.md).
Increasing the smooth-support count cannot control the irregular
portion. No outside sieve or greatest-factor theorem is imported,
and no novelty claim is intended.

    python -m sigmagraph.restricted_h2_extended > /tmp/m7b5.json
    diff -u notes/m7b-5-arithmetic-record.json /tmp/m7b5.json
    python -m pytest -q tests/test_restricted_h2_extended.py
    python -m pytest -q

Digest format follows M7b.4 §8, including ordered seed/summary
pairs and preorder node lists. The pinned sorted compact JSON
digest covers the entire record. Verification requires both the pin
and equality with a fresh replay. It cannot protect against changing
the verifier and its trusted constants together.
