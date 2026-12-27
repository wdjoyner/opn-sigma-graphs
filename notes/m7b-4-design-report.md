# M7b.4 — A divisor sieve for the exponent of 3

27 December 2026. David Joyner, editor. ChatGPT, mathematical and
programming author. Base 2c98f1f (PR #24). Revised after independent review of 4e04bce. See the [response](m7b-4-referee-response.md).

## 1. Theorem and scope

Let N be odd and perfect with exactly two nonspecial components of
exponent at least four. Write f = v₃(N), n = f+1.
**Standalone sieve.** None of the following integers divides n:

    D = {9,11,15,17,19,21,23,25,29,31,35,37,39,41,43,47,49,53}.

Moreover if 13 divides n, then f > 80. For any index d tested here,
d|n already implies f≥d−1≥8. Thus 3 is high in every divisor proof.
The sieve uses Euler form, elementary arithmetic and exact odd
valuation balance alone.

**Conditional corollary.** Under the earlier exclusions below, H=2
implies **f ≥ 58**.

For the implication H=2 ⇒ f≥58, assume the reviewed chain in
[M7b.3b.5d §1](m7b-3b-5d-design-report.md). Specifically, Euler parity
leaves 0,2,4,6 below 8. M7b.2 excludes 0, M7b.3a excludes 4 and the k=0
part of 6, and M7b.3c excludes the other two parts of 6. At 2, Nielsen
(2015) gives X≥7, so M7b.1 excludes k≤1 by X≤2U+R≤6. Here k counts
all eligible exceptional labels in that earlier slice. M7b.3b reduces
to A, B and C. M7b.3b.2 excludes A, .3 reduces B and excludes C with
k=2, .4 finishes B, and .5a–d exhaust C with k=3 (including Euler
61, 97, 13 and the last six pairs). The small-support results used
there include the coefficient-one Nagell–Ljunggren result and the
coefficient-three exclusion above exponent two. See the
[M7a citation audit](m7a-referee-response.md) for Bugeaud–Mihăilescu,
Ribenboim and Bennett–Walsh. Nagell's original was not inspected.
The odd-prime step relies on secondary sources. The gate requires
explicit acceptance of this chain. It does not certify those proofs.
Neither Singh nor Nazarov is used. No claim of priority is intended.

This is a statement about H=2. Computational discharging Draft 2 cites
Steuerwald for H=0. M7a studies H=1 in the exceptional-3 slice, with
an optional imported lower bound and an abstract unbounded family.
A lower bound on f in that slice does not exclude H=1. No full
restrained-case exclusion is assumed or proved here. Even a complete
H=2 exclusion would require a separate justification for H<2 before
deducing H≥3.

## 2. Why test divisors first?

Write N = 3^f r^a p^e ∏ t² with r high, p Euler, and X ordinary
primes t. All labels are distinct. Here a≥4 is even and p≡e≡1 mod 4.
Let I(m)=σ(m)/m and F(t)=t²+t+1. We ranked the following approaches
by their ability to survive an increase in f.

1. A forced divisor of σ(3^f) persists on a whole progression. An
   overfull ordinary target or a lower product above 2 also persists.
   These tests can avoid using f as an upper bound anywhere.
2. When that closure stops, test individual ordinary sources and cover
   the remaining large primes by a disjoint product. This costs slots
   growing with f but can bridge gaps in a divisor sieve.
3. The general S-unit estimate controls regular sources only. The
   typed recession directions allow U to grow with f. A count alone
   loses the coincidences among actual targets that drive step 1.

For example 9|n forces 13 and 757. If both are ordinary, 13 forces
61. If 61 too is ordinary then 3, 757 and 61 each supply 13. Its
capacity is only two. Hence an exceptional role must occur among
13, 757, 61. The full tree below continues this argument without
requiring any further layer of 3.

## 3. Exact budgets and a cut

Use Draft 19, Lemma L1. Write w(s,t)=v_t(σ(s^b)) for source exponent b.
Self-edges vanish. With U ordinary labels ≡1 mod 3, one has

    f = U + [r≡1 mod 3] v₃(a+1) + v₃(e+1) + [p≡2 mod 3] v₃(p+1),
    a = w(3,r) + w(p,r) + Σ_t v_r(F(t)),
    e = w(3,p) + w(r,p) + Σ_t v_p(F(t)).

Indeed v₃(F(t)) is one for residue one and zero otherwise. For r≡2
the sum of an odd number of alternating terms is nonzero mod 3.
For a base ≡1 apply lifting the exponent to the quotient. For p≡2
apply it to p² and (e+1)/2. Each other prime divisor of F(t) has
order three for t and is ≡1 mod 3. Thus for an ordinary target u≡2
one has exactly w(3,u)+w(r,u)+w(p,u)=2. If p≡2 then p≡5 mod 12,
so 3 has even order modulo p by quadratic reciprocity and e=w(r,p).
If r≡2 then a=w(3,r)+w(p,r). These equalities may force suppliers
even for unbounded exponents.

Let Q be the residue-one subset of {r,p}, k its size. Call a source
regular if F(t) has no prime divisor outside {3}∪Q. Let R count them.
At the U ordinary residue-one targets let B be the total incoming
valuation from 3,r,p. For each irregular ordinary source let h(t) be
its mass to those targets and put J=Σ(h(t)−1) over irregular sources.
The incoming cut gives the exact refinement

    X = 2U + R − B − J.

Every h(t)≥1. Thus repeated targets and forced exceptional inputs
consume separate units. For k=0, R=0 and both exceptional budgets
above have no ordinary supplier. For k=1 the reviewed M7b.1 result
gives R≤2, subject to its classical premises. For k=2 the oriented
S-unit bound there is 2^34. We use none of these imports in the new
tree. All k are covered together. A path can return to an assigned
label without contradiction. We add the valuation even on such a
return and expand a source just once. A cycle by itself is permissible.
The cut with actual prime identities is stronger here than a total
weighted-degree test. Summing logarithmic balances with defects
restores the product I(N)=2. We use that equality through lower and
upper products and make no extra assumption about cut signs.

## 4. Orders, multiplicities and the sieve

For odd n and prime q>3 put h=ord_q(3)>1. Then

    w(3,q) = 0 if h does not divide n,
    w(3,q) = v_q(3^h−1) + v_q(n/h) otherwise.

This follows by lifting the exponent. In particular a third unit
forces an exceptional label. Even a second unit rules out every other
supplier if q is ordinary. At most two distinct targets can take
three or more units from 3, and at most one such target can be 3 mod 4.

Here is an elementary primitive-divisor argument for exactly the
indices needed, independent of the computational proof. For every
odd d>1, Φ_d(3) has a prime of order d, with no exceptions in this
range. Indeed 2 is absent from (3^d−1)/2, and 3 is absent too.
By the preceding valuation formula and the cyclotomic product, a
prime q>3 occurs first at h with its initial valuation, then once
at each h q^j for j≥1 and nowhere else. To see uniqueness, summing
these proposed layer valuations over divisors of any odd index gives
the displayed formula, which determines them inductively. A
nonprimitive divisor at d must therefore be its largest prime P
since h divides q−1, and contributes only one unit. But each
primitive d-th root ζ has |3−ζ|>2, so Φ_d(3)>2^φ(d)≥2^(P−1)>P.
This proves the claim. We invoke no general primitive-divisor theorem.

Consequently at least τ(n)−1 distinct labels occur. For n prime this
guarantees just one, for a prime power ℓ^b at least b, and for a
squarefree product of j primes at least 2^j−1. The labels of order
divisible by 3 are residue one. Writing n=3^b m with 3∤m gives
B≥max(0,b τ(m)−k) from distinct primitive suppliers' targets alone.
The sieve below in fact forces b≤1, v₅(n),v₇(n)≤1, at most one of
3,5,7 dividing n, and excludes 3 together with 13. Large prime
indices remain an obstruction to any inference of bounded f.

## 5. Reproducible tree proof

For each d in (D∖{43})∪{13}, the original record gives a multiset of primes whose
product divides (3^d−1)/2. This number divides σ(3^f) whenever d|n,
by a geometric sum. Start the incoming counter with this multiset.
A record row uses only its own d. Adding rows for different divisors
could count the same layer twice.

Maintain assigned ordinary labels O, an optional p and an optional r.
The counter includes selected factors of F(t) for every t in O and
of (p+1)/2 when p is assigned, since e is odd. This last quotient
is odd. Ignore the unknown high output. At each node:

1. Close if an assigned ordinary target receives more than two units.
2. Close if I(3^8) times the assigned ordinary factors, I(p) if
   assigned and I(r^4) if assigned exceeds 2 strictly. These are
   disjoint lower bounds. Equality alone never closes.
3. Choose the least pending target outside {3} and the assigned
   labels. Visit its ordinary child, its Euler child if vacant and
   1 mod 4, and its high child if vacant. With no pending target,
   retain the entire assignment with any vacant roles free.

Every actual example follows a child until an open leaf, by induction
on assigned labels. The tree is finite because new witnesses are
restricted to primes below 10^14, and an assignment never recurs
on its own path. Trial division strips primes below 20000 and accepts
a remaining factor below 10^14 only after exact primality checking by
trial division. All unused cofactors are recorded, with repetitions
of the same input suppressed. They imply no contradiction. Neither
threshold bounds an actual label. The procedure needs no upper bound
on U, f, a, e or X. A terminal with both exceptional roles occupied
and an unexpanded forced label necessarily has an ordinary child.

For f=8, σ(3^8)=9841=13·757. The two ordered roles can be
ordinary/ordinary, ordinary/high, ordinary/Euler, high/ordinary,
high/Euler, Euler/ordinary or Euler/high. Reusing the same exceptional
role twice is impossible. The tree can close before the second label
is assigned. In particular the ordinary chain at 13 can intervene
first. The d=9 replay has 129 splits, five capacity leaves, 31
abundant leaves and no open leaf. It applies unchanged to every 9|n.
The 17 tree rows in D other than 43 have zero open leaves.
For 13 the only open (p,r) assignments are (free,797161) and
(797161,398581). A free label need not occur in any finite list.
In particular 13|n rules out k=0.

### Direct proof for 43

Claude observed that the unused cofactor in the original 43 row
is prime. Here is a proof independent of the earlier partial tree.
Write Q₄₃ = 380808546861411923 and b = 402546032623057. Then

    (3^43−1)/2 = 431 Q₄₃,
    Q₄₃−1 = 2·11·43·b,    b−1 = 2⁴·3·7·167·1811·3961333.

For (m,g)=(b,13) and then (Q₄₃,2), modular powering gives
g^(m−1) ≡ 1 mod m and g^((m−1)/ℓ) ≢ 1 mod m for every distinct
prime ℓ in the displayed factorization of m−1. The small primes
are checked by trial division. Thus g has order m−1, so all m−1
nonzero residues are units and m is prime. The function proof43
checks these computations exactly.

Suppose 43|n. Both 431 and Q₄₃ occur, and both are 3 mod 4.
At least one is ordinary. The following divisibilities suffice:

    7·67·397 | F(431),        7·19·79 | F(Q₄₃),
    7²·31 | F(67),            7² | F(79).

Hence 7 occurs. If 7 is ordinary, each ordinary source among
431 and Q₄₃ forces respectively 67 or 79. These intermediate
primes cannot be Euler. If one large source is high, the other
source and its intermediate are ordinary. If both sources are
ordinary, at least one intermediate is ordinary. Either way 7
receives at least 1+2 units, a contradiction.

Thus 7 is high. Both large labels are now ordinary. Every forced
prime 3 mod 4 other than 3 and 7 is ordinary. In particular 67
supplies 31, and the chain 19 → 127 → 5419 → 31 supplies a
second unit. Also 31 → 331 → 5233, while 431 supplies 397.
At most one of 397 and 5233 is Euler, and both F values are
divisible by 31. This gives a third unit at ordinary 31, again
impossible. The arrows mean prime divisibility of F at ordinary
sources. This completes the uniform exclusion without a gap
estimate for 43.

## 6. Closing the 13 gap for f≤80

If p=5 then r=797161. Only r can supply 5 since 3 has order four
modulo 5 and ordinary sources cannot supply 5. As r≡1 mod 5,
5|a+1 and Φ₅(r) divides σ(r^a). In the fixed p=5 replay use the
selected factors 5,2671. Keep the Euler input and omit the original
layer inputs, a relaxation. The tree closes by a strict lower
product. In particular p≥13.

Now test each prime s in [5,800] as an additional ordinary source
in the 13 tree, even if already forced. Assign s once,
add F(s)'s witnesses once and give it no artificial incoming unit.
Of 137 trials only 41 and 383 reach any open leaf.
Their complete assignments are in the record. In particular 41
allows a free Euler prime, and 383 permits Euler 7210204801.
Both small sources are retained in the upper product regardless of
compatibility. The small-source restriction and the exclusion of
Euler 5 hold for unbounded f.

For the remaining ordinary primes above 800 use three disjoint
classes. There are at most U residue-one primes, at most 2U irregular
residue-two primes by incoming capacity, and the regular residue-two
primes. For f≤80 the first two classes together use at most 240
slots. Bound them by ∏ q/(q−1) over the first 240 primes above 800.
Padding factors may overlap other bounds as numerical majorants.
Each actual component is assigned to only one class.

For the last class F(t) is a monomial in Q, with at most one t per
exponent vector by monotonicity. Sorted bases are at least 13 and
431 (we retain the weaker reviewed constant since r≥398581),
with absent coordinates padded at exponent zero. Put x=7/25,
y=1/20, L=809 the first prime above 800, C=((L+1)/L)² and z=(L+1)/L².
Then x²·13>1, y²·431>1. Since √F(t)<t+1,

    (t+1)/t² ≤ min(z, C x^i y^j)    for i+j≥1.

Use the minimum through degree 8, then the full geometric tail.
Equivalently start with C/((1−x)(1−y))−C and subtract the excess
of each weight above z in degrees 1 through 8. The exact sum is

    T = 281647891017 / 19429904687500 < 1.

For nonnegative increments with sum ≤T, the product of one plus
each is ≤1/(1−T), by expanding and bounding each degree by the
corresponding power of T. We obtain

    I(N) ≤ (3/2)(13/12)(431/430) I(41²) I(383²)
           × ∏_{800<q≤q240} q/(q−1) / (1−T) < 2,

where q240 is the 240th prime above 800. This is approximately
1.993472467. The exact margin is two minus this displayed rational
product, expanded in upper.margin. The least strict lower excess
over all tree tests is

    6709373156805655300254202441 / 214886783492639700614761841828539.

Adding eight padding primes still gives about 1.9995102, nine give
2.0002574 and fail. Reducing the seed limit to 200 with the same cap
leaves f=12 open in the target interval. These are failures of
the chosen envelope. No optimality is claimed.

## 7. Residual disjunction and limits

Among odd n from 9 through 57 only 13 avoids D. Section 6 excludes
it. For every remaining candidate:

* f is even and ≥58, and no d in D divides f+1.
* If 13 does not divide f+1, retain k=0,1,2 subject to
  Section 3 and Euler form. The first index left is 59.
* If 13 divides f+1, retain f>80 and the two assignments in Section 5,
  with p≥13 and ordinary primes ≤800 confined to {41,383}.

This is an exhaustive outer disjunction. It does not imply realizability.
The sieve removes infinitely many arithmetic instances of unbounded
typed families. It neither eliminates every recession direction nor
justifies a new linear inequality for an unrestricted typed model.
The padding product grows with f and the regular-source estimate
does not control the remaining irregular class uniformly. Next,
test n=59 and 61 by the same divisor method, then seek a uniform
bound on the small ordinary labels compatible with a fixed high
role. Do not infer uniformity from a finite scan of prime indices.

## 8. Replay

The [revised sieve record](m7b-4-sieve.json) pins the retained
transcripts and exact margins. The original arithmetic record
preserves all detailed rows including the superseded 43 gap.
The revised verifier computes only the 13 gap. Run from the root:

    python -m sigmagraph.restricted_h2_sieve > /tmp/sieve.json
    diff -u notes/m7b-4-sieve.json /tmp/sieve.json
    python -m pytest -q tests/test_restricted_h2_sieve.py

To reproduce the previously reviewed version:

    python -m sigmagraph.restricted_h2_layers > /tmp/layers.json
    diff -u notes/m7b-4-arithmetic-record.json /tmp/layers.json
    python -m pytest -q tests/test_restricted_h2_layers.py
    python -m pytest -q

The verifier pins premises, layer inputs, gap assignments, parameters
and the canonical record digest, then regenerates and compares the
full result. SHA-256 uses sorted compact JSON. Each preorder node
contains sorted O, p, r (zero for vacant), sorted incoming pairs,
the rational lower product as a string, reason and chosen prime
(zero on leaves). Child order is ordinary, Euler, high. Seed digests
cover ordered pairs of seed and complete replay summary. Digests
detect changes relative to the reviewed code. They do not authenticate
a modified verifier. Earlier APIs and certificates are unchanged.
