# M7b.3b.5d — The six remaining Euler-prime families

27 December 2026. Editor David Joyner. Mathematics and programming
by ChatGPT. Base 8a1bf30 (merged PR #23).
Claude recommended acceptance with minor revisions at b272b5d.
See the [response to review](m7b-3b-5d-referee-response.md).

## 1. Conditional theorem and dependencies

**Premises.** Assume Euler form, exact odd valuation balance, Nielsen
(2015), the M7a/M7b.1 classical prime-power exclusions and the
reviewed reductions M7b.2, M7b.3a, M7b.3b through 5c and M7b.3c
specified below.

**Conditional theorem (computer-assisted).**
If N is odd and perfect and exactly two nonspecial exponents are at
least four, then 3^8 divides N.

Write f=v3(N). In Euler form the special prime p and its exponent e
are both 1 modulo 4. In particular 3 cannot be special, so f is zero
or positive even. To prove the theorem it suffices to exclude exactly
the following four values.

* f=0 contradicts [M7b.2](m7b-2-design-report.md), which requires
  at least three high nonspecial components when 3 is absent.
* f=4 contradicts [M7b.3a](m7b-3a-design-report.md), using the
  forced 11 and the reviewed finite search.
* f=6 makes 3 high. Thus at most two exceptional labels are 1 mod 3.
  M7b.3a excludes zero such labels. [M7b.3c](m7b-3c-design-report.md)
  excludes one and two, using the classical count for one.
* For f=2 let k count exceptional labels 1 mod 3. Nielsen's
  omega(N)>=10 gives at least seven ordinary labels. By
  [M7b.1](m7b-design-report.md), at most 2U plus the regular count
  are ordinary, with U<=2 and regular count at most two if k<=1.
  Hence k=2 or 3. [M7b.3b](m7b-3b-design-report.md) forces exactly
  one of 5,7 and reduces residue-two Euler to Case A (p=5).
  [M7b.3b.2](m7b-3b-2-design-report.md) excludes A.
  [M7b.3b.3](m7b-3b-3-design-report.md) reduces Case B (5 high)
  to the two labels treated by [M7b.3b.4](m7b-3b-4-design-report.md)
  and excludes Case C (7 present) for k=2. In Case C with k=3,
  [5a](m7b-3b-5a-design-report.md) excludes Euler 61 and other
  assignments, [5b](m7b-3b-5b-design-report.md) finishes Euler 97,
  and [5c](m7b-3b-5c-design-report.md) excludes Euler 13.
  Sections 2–6 below exclude the entire remaining disjunction.

The verifier requires acceptance of these earlier results. It replays
only the new arithmetic. It does not rerun the earlier verifiers.
Claude checked how the earlier statements fit together. Each
computer-assisted link has had one AI referee. Before any external
claim, a human reader should audit the chain, especially the
Nagell–Ljunggren inputs and the coefficient-three citation.

The classical inputs behind the small-support
count are the exclusions for prime t,q in F(t)=q^j (j>1) and
F(t)=3q^j (j>2), as used in M7b.1. See the
[M7a citation check](m7a-referee-response.md) for Bugeaud–Mihăilescu,
Nagell via secondary sources, Ribenboim and the Bennett–Walsh quartic
case. The original Nagell paper was not rechecked. Nielsen is the
2015 result. We use Euler form from computational discharging Draft 2,
odd closure and exact incoming balance from Draft 19, Lemma L1.
There is no new external theorem, S-unit count, LP inference, exponent
cap, Nazarov or Singh assumption. The assertion concerns H=2 alone.

## 2. Local arithmetic and initial assessment

Let r^a,s^b be the two high nonspecial components, a,b even >=4.
Here p=1 mod 12 outside {13,61,97}, r and s are 1 mod 3, and
every other component is ordinary (exponent two). Set F(t)=t²+t+1
and I(n)=sigma(n)/n. A prime divisor of F(t) other than 3 sees
t of order three, since t=1 modulo that prime would force it to
divide 3. Thus it is 1 mod 3. Substitution modulo 9 gives v3(F(t))=1
for t=1 mod 3 and zero otherwise. At each exceptional base q,
LTE gives v3(sigma(q^h))=v3(h+1). With U the number of ordinary
residue-one labels, exact balance in sigma(N)=2N gives

    2 = U + v3(e+1) + v3(a+1) + v3(b+1).

Follow F(3)=13, F(13)=3·61, F(61)=3·13·97 and, starting at the
mandatory 7, F(7)=3·19, F(19)=3·127. Stop each chain at its high.
The table counts incoming units only from 3 and the listed ordinary
labels O. Repetition denotes multiplicity. The column J bounds
unassigned ordinary residue-one labels. K bounds remaining incoming
units at all ordinary residue-one targets, including future targets.
M=J+K. The last column gives v3(e+1) after the index argument below.

| r,s | O | incoming multiset | J | K | M | Euler valuation |
|---|---|---|---:|---:|---:|---|
|13,7|empty|13|2|4|6|0 or 1|
|13,19|7|3,13,19|1|4|5|0 or 1|
|13,127|7,19|3,3,13,19,127|0|3|3|0|
|61,7|13|3,13,61|1|3|4|0 or 1|
|61,19|7,13|3,3,13,19,61|0|3|3|0|
|97,7|13,61|3,3,13,13,61,97|0|1|1|0|

By capacity alone (97,7) looks easiest, followed by the other two
saturated rows, then (61,7), (13,19) and (13,7). The actual tight
inequalities are in saturated rows, where the forced factors already
bring I close to two.

**Index refinement (optional).** Both high indices are prime to 3.
Indeed 3 dividing the index of 13 would force 61 and then 97 ordinary.
For high 61 it forces 97 beside ordinary 13. For high 7 it forces
19 and then 127 ordinary (both 3 mod 4), and for high 19 it forces
127 beside ordinary 7. Each would require two ordinary units plus
the index unit. High 97 or 127 already has two ordinary predecessors.

Even in the first row U cannot vanish. Otherwise 9 divides e+1,
so divisors 3,6,9,18 of e+1 give factors F(p), F(-p), F(p³),
F(-p³) of sigma(p^e) by cyclotomic factorization. Each exceeds
3 and has at most one factor 3. For a prime q other than 3 dividing
one of them, the corresponding argument has order three modulo q.
Since q is odd, p has order 3,6,9,18 respectively (cubing lowers
order by its gcd with 3). Thus four distinct residue-one targets
are needed, none equal to p, but only r,s are available.
For U=1 the first two orders still require two distinct targets
among r,s and the single ordinary residue-one label.

An ordinary residue-two prime t can receive its two units only from
the exceptional sums. For a supplier q^h with q=1 mod t the
contribution is v_t(h+1) by LTE. Otherwise its order must divide
h+1, hence must be odd at a high and have 2-part at most two at p.
These necessary tests and the index refinement are dispensable in
the replay. In particular we allow extra exponent choices.

## 3. One closure argument for all six pairs

If an odd prime divides a local divisor sum it divides N. Its incoming
multiplicity cannot exceed its exponent. Since e+1 is even,

    (p+1)/2 divides sigma(p^e)/2, hence divides N.

This integer is odd, 1 mod 3 and coprime to p. It cannot contain 5.
Every factor outside r,s must be ordinary with multiplicity at most
two, less any previously known incoming units. Residue-two factors
have even **total** multiplicity, but need not individually have even
multiplicity. For example 241 gives 11² while 373 gives 11·17.
Both ordinary labels in the latter example enter closure. We never
assume (p+1)/2 accounts for all Euler contributions.

**Seed lemma.** For a fixed pair take each prime t from 11 through
L=500 outside the pair and O as a separate ordinary hypothesis.
Temporarily suppose p is outside all ordinary labels encountered.
Start with O expanded, count F(3) and all F(q) for q in O, and
include t. Insert every incoming target except 3,r,s. Reject 5,
more than two ordinary residue-one labels, excess incoming at 3
or any ordinary label, or a strict lower product greater than two.
The lower product uses I(3²), I(r^4), I(s^4), and I(q²) for every
distinct seen ordinary q, including those still pending. Omitting
Euler only weakens the bound. Expand the least unexpanded label by
factoring F(q) completely and repeat. All new targets except 3
are residue one, so the budget ensures termination.

If closure stops in contradiction and t occurs, p must have been
seen. Up to its first encounter every expansion was mandatory.
Subsequent fictitious expansions can add surplus candidates without
losing that encounter. A completed closure without contradiction
leaves a **free** seed. Include all eligible primes <=L and every
eligible seen prime in every row, even above L, filtering only by
p=1 mod 12 and p outside {13,61,97}. The seed itself cannot be Euler
when ordinary. The list may contain it as a separate small candidate.

| pair | seeds | U | lower | capacity | free | candidates | above L | maximum |
|---|---:|---:|---:|---:|---|---:|---:|---:|
|13,7|90|89|1|0|none|70|52|7210204801|
|13,19|89|85|4|0|none|56|38|7210204801|
|13,127|88|83|4|0|107|32|14|147073|
|61,7|89|87|1|1|none|54|36|7210204801|
|61,19|88|83|5|0|none|32|14|147073|
|97,7|88|87|1|0|none|32|14|147073|

Outside each list p>=503 and only free seeds can occur as additional
small ordinary labels. F(107)=7·13·127. In that row 7 is ordinary,
so 107 would consume capacity, but we charge its full abundance
without deducting any slot.

## 4. Fixed Euler closure

For each listed p repeat closure without a seed, adding every factor
of (p+1)/2 with multiplicity to incoming, excluding p from ordinary
targets and including I(p) in the lower product. We do not cap
incoming at p by one. When two ordinary residue-one labels are
committed, remove all powers of 3,r,s,p and those two labels from
F(q), counting multiplicities. Any cofactor >1 has an outside
residue-one prime divisor, a contradiction regardless of whether
the cofactor is prime. Record the source and cofactor in the trace.
All other factorizations use complete integer trial division.
For example p=7210204801 forces 3605102401 and its sum introduces
20447827 and 211868695963. No label cutoff applies to closure.

Of 276 pair-candidate combinations, 63 force 5, 77 exceed U, five
overfill an ordinary target, 38 exceed two from below and 82 have
an outside cofactor. For the remaining 11, try each free seed and
each seed whose first-stage row saw p, excluding t=p. These 27
individual trials include all possible additional small ordinary
labels by the seed lemma. Use the same fixed closure with t added.
Charge every surviving seed together, whether compatible or not.
Only the seed itself needs charging, since any other small unassigned
ordinary label has its own trial and all large labels are covered below.

## 5. Uniform abundance estimate

Use the completed base closure before optional trials, with seen
ordinary labels S excluding 3, residue-one subset O and incoming c.
At most J=2-|O| further ordinary residue-one labels occur. Each
unassigned ordinary residue-two source with any ordinary target
in F(t) uses at least one unit of K=4-sum(c(q) for q in O).
This follows from total capacity 2U and includes unassigned targets.
An ordinary residue-two source has no target 3. Thus the remaining
large sources outside these two classes are regular, with

    F(t)=r^i s^j p^k,   i,j,k>=0,   i+j+k>0.

Set m=503, P=p for fixed Euler and P=m in the complement. For D0
the optional small labels (free seeds in the complement), put

    A = I(3²) r/(r-1) s/(s-1) P/(P-1)
        · product over S union D0 of I(q²) · I(m²)^(J+K).

This covers all except the remaining large regular sources. The
actual classes are disjoint. Optional labels are charged once by
set union, unused padding is safe, and replacing a finite exceptional
factor by its infinite geometric sum increases it. Large means
strictly above L. Even a large forced label already charged may be
overcounted by a regular upper bound.

For each actual regular t>=m, let z_t=I(t²)-1. Since sqrt(F(t))<t+1,
z_t sqrt(F(t)) < C=((m+1)/m)^2. Each vector allows at most one t
by monotonicity for the **single actual p**. For q=r,s,P form

    x_q = (isqrt(floor(B²/q))+1)/B,   B=10^6.

These lie strictly between zero and one and dominate the corresponding
inverse square roots, also for actual p>=P. Write x,y,z in that order.
For degree d=10 sum over all 286 vectors of total degree at most d,
including zero, to obtain the tail bound

    T_tail = C [ 1/((1-x)(1-y)(1-z)) - sum x^i y^j z^k ].

The same rounded weights occur on both sides of the subtraction.
For known prefix products n solve F(t)=n by integer square root
of 4n-3 and substitution. Keep t>=m, t=5 mod 6, 5 not dividing t.
Add z_t even for composites. The only hits are 581=7·83 for
(13,19,37), with F(581)=13·19·37², and 2819 for (61,19) in the
complement and at p=181, with F(2819)=19^4·61. For unknown p and
k>0 instead add min(z_m,C x^i y^j z^k) per vector. Thus T, the tail
plus both prefix contributions, bounds the sum of all remaining z_t.
For T<1 the product of (1+z_t) is at most 1/(1-T), since each
degree-h elementary symmetric sum is at most T^h. Require exactly
0<=T<1 and A<2(1-T). Equality in either abundance comparison stays open.

## 6. Results and sensitivity

Each entry below gives an upper bound A/(1-T) rounded for display.
The [record](m7b-3b-5d-arithmetic-record.json) gives all fractions
and exact margins. Fixed entries show p, padding count and optional
seed if any, followed by the bound.

| pair | complement | fixed |
|---|---:|---|
|13,7|1.90310225|181/6 +313 → 1.86407400, 337/6 → 1.85333360|
|13,19|1.98417563|37/5 → 1.99801308, 181/4 +313 → 1.95379444, 337/5 → 1.94642504|
|13,127|1.99930609|37/2 → 1.99812222, 181/2 +107 → 1.97335734, 337/3 +107 → 1.97221598|
|61,7|1.91197710|181/3 +313 → 1.88282030|
|61,19|1.99798856|181/1 → 1.96801469|
|97,7|1.91805153|193/1 → 1.88814855|

The closest complement and closest fixed bound both occur at (13,127).
For the former include 107 and three slots. For p=37 the factor
19 in (p+1)/2 fills 19 after F(7), leaving two slots. Adding 107
then exceeds two from below. The exact positive margins in that order are

    40719088962439190161962809265669508446341483075510627113948235207301932941448934005693553503614
    / 58680494565285973234764148702339899359829127772787755313556974117603650966470724467002846776751807

    897292274953615807624696831991851495145620480057425457629743933513848860598891775357618
    / 477848331566338422979072257087337966763197810240028712728814871966756924430299445887678809

At degree 6 only (13,19,37) remains unresolved. At L=400, or
separately with one extra slot, the unresolved cases are p=37
at (13,19) and (13,127), and the complements at (13,127) and
(61,19). These runs retain failed bounds and give no theorem.

At L=450 the next prime is 457. Three bounds still fail the strict
test. The values below are rounded after exact comparison.

| pair | Euler branch | A/(1-T) |
|---|---|---:|
|13,19|37|2.00001738|
|13,127|complement|2.00355203|
|61,19|complement|2.00223142|

The fourth failure at 400, (13,127) with Euler 37, now closes at
1.99892375. The regression test checks the entire unresolved list.
The production cutoff remains 500. No minimality claim is intended.

## 7. Replay

    python -m sigmagraph.restricted_h2_case_c_unknown
    python -m pytest -q tests/test_restricted_h2_case_c_unknown.py
    python -m pytest -q

Use replay(pair,500,10,10**6,trace=True) to recover both ordered
transcripts. The finite rows are (p, factors of (p+1)/2, base,
trials). Incoming pairs, seen and expanded labels are sorted.
Digests use SHA-256 on compact sorted-key JSON without the trailing
newline. The verifier pins the pair list, parameters, premise digest
and full record digest and regenerates the record. A matching digest
checks reproducibility only. The paper arguments and earlier results
require mathematical review. No earlier certificate or typed row changes.
