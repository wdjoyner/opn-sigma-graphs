# M7b.3b.4 — Case B: high residue-one prime 13 or 61

26 December 2026. Editor: David Joyner. Mathematical/programming
author: ChatGPT. Base: merged PR #19, 398a5fcda9edd34e3e3f35de7aea46712d019f83.
Proposed for independent referee review.

## 1. Result and precise scope

**Proposition (computer-assisted).** There is no odd perfect number
in Case B of the reviewed M7b.3b reductions: H=2, v3(N)=2,
5 present and high nonspecial, 7 absent, Euler residue one.
Conditional on the prior Case B reductions, both high residue-one
labels r=13 and r=61 are excluded. There is no exponent cap.
The new proof uses Euler form, odd closure, exact valuation balance,
elementary divisibility, rational abundancy inequalities and finite
exact arithmetic with a separate infinite tail. It introduces no
new literature theorem. The reduction from H=2,f=2 to Case B
uses Nielsen's omega>=10, the classical small-support prime-power
exclusions reviewed in M7a/M7b.1, M7b.3b and M7b.3b.2;
the label restriction is the secondary deduction in M7b.3b.3.
These are explicitly listed premises in the arithmetic record.
Nielsen is the 2015 Math. Comp. result; the classical coefficient-three
Nagell exclusion was checked through a secondary source in M7a,
not newly verified from the original here. No Nazarov or Singh
premise is imported.

The current milestone does not address Case C k=3 or prove f>=8
for H=2. No new typed relaxation row is justified or installed.

## 2. Reconstruction and valuation budgets

Write N=3^2 5^a r^c p^e prod(t_i^2), with distinct prime labels,
a,c even >=4, p=e=1 mod4, and U the number of ordinary residue-one
labels. Here t_i exclude the four displayed components.
F(t)=t^2+t+1 and I(n)=sigma(n)/n.

Every prime divisor of F(t) except 3 is 1 mod3 (order three);
v3(F(t))=1 for t=1 mod3, zero otherwise. By LTE at the
residue-one high r and Euler p, the exact 3-budget is

    2 = U + v3(c+1) + v3(e+1).

The high 5 has odd index a+1 and order two modulo 3, so it
contributes no 3. The reviewed k>=2 reduction follows from
X<=2U+R, R<=2 for k<=1 by the classical exclusions, U<=2,
and X>=7 by Nielsen. In Case B high 5 is residue two; hence
r,p are residue one and p=1 mod12. Prime 5 cannot be ordinary
by the M7b.3b lower-product argument, and 5 and7 cannot coexist
since I(3^2)I(5)I(7^2)>2.

The ordinary sources cannot supply 5 because 5 is residue two.
At r the odd index c+1 permits a contribution only for r=1 mod5,
when LTE gives v5(c+1). The Euler index e+1 is 2 mod4; the order
four cases p=2,3 mod5 cannot contribute. When p=1 mod5 LTE gives
v5(e+1), and for p=-1 mod5, LTE at p^2 gives
v5(p+1)+v5(e+1) (v5(2)=0 and p-1 is prime to 5).
Thus

    a = [r=1 mod5] v5(c+1) + V(p,e),

with V as in the preceding report. No contribution comes from
5 itself. In particular this equation does not initially require
a positive contribution from Euler if r=61.

For completeness, reconstruct the prior small-index/label reductions.
F(3)=13, F(13)=3*61, F(61)=3*13*97.
The three labels {13,61,97} cannot all be ordinary since U<=2.
Euler 13 or97 forces 7 through p+1. Euler 61 forces 31;
F(31)=3*331, F(331)=3*7*5233. Both 31 and331 are 3 mod4.
Hence r is 31 or331, and 13 is ordinary. The two necessary
lower products (include 31^2 in the second) exceed 2:
298124882/145231125 and 3761292034082/1826833809125.
Thus p is outside {13,61,97}, and r is in that set. If r=97,
13 and61 are ordinary, and I(3^2)I(5^4)I(13^2)I(61^2)I(97^4)
=69861591041/34795658125>2. Therefore r=13 or61.
If 3|a+1 then F(5)=31 forces the 31->331->7 chain, impossible
now that neither p nor r can be 31 or331 (both 3 mod4, neither
in {13,61}). If 5|a+1 then Phi_5(5)=11*71 forces ordinary
11, and F(11)=7*19. Consequently gcd(a+1,15)=1, so a>=6.
The preceding small factorizations and lower products were
replayed and reviewed in M7b.3b.2/3, not duplicated as new
production certificates in this module.

## 3. High index restrictions; resolve the shared budget

For r=13, 3|c+1 forces ordinary 61 and97, since p is outside
the triple. Together with the extra 3-adic unit this contradicts
the 3-budget. For r=61, 13 is ordinary and 3|c+1 forces
ordinary 97, again exhausting two ordinary slots in addition
to the extra unit. Thus 3 does not divide c+1 in either case.

For r=13, 5|c+1 would force Phi_5(13)=30941, a prime
2 mod3, hence ordinary. Its divisor sum forces 157,433,14083.
Since 14083=3 mod4 it is ordinary and forces 4591,14401.
All five distinct residue-one targets are outside {13,5};
at most one is Euler, contradicting U<=2. This optional
restriction is not needed by the finite replay.

For r=61, 5|c+1 would force Phi_5(61)=5*131*21491.
Both 131 and21491 are ordinary (residue two, distinct from5).
F(131) has prime divisor 17293; F(21491) has prime divisors
421 and1097113. These three distinct residue-one labels,
together with the mandatory ordinary 13, are outside the
high support. Even if one is Euler, at least three are
ordinary, impossible. Thus v5(c+1)=0. This closes *all*
positive contributions from 61; it does not assume them away.

In both branches we now have a=V(p,e)>=6 and p=1 or -1 mod5.
For p=1 mod5, 5^a divides e+1. For p=-1 mod5, writing
b=v5(p+1), we have v5(e+1)=a-b>=0; b may supply all of a.
We do not impose any positive 5-adic index valuation in that
case unless the fixed candidate has b<6. No need for a
primitive-divisor theorem or an exponent upper bound.

At 7 the high r=13 has order two and r=61 order six; c+1
is odd, so neither contributes. The high 5 likewise has
order six and odd index. For Euler, p=-1 mod7 is forbidden
because p+1 divides sigma(p^e). If p=1 mod7 then 7 must
not divide e+1 (LTE); for p=2,4 or3,5 mod7 the orders
are three or six, so 3 must not divide e+1. We use only
the p=-1 exclusion in candidate enumeration. Together with
the 3-budget, 3 not dividing c+1 leaves U+v3(e+1)=2.
The weaker U<=2 is sufficient for the search.

The numerical premises in this section are replayed by
preliminary(), including primality of every listed source
and target and the two exact cyclotomic identities. Only
partial ordinary divisibility witnesses are required.

## 4. A rigorous all-large complement (unknown Euler label)

Fix r. Let L=1000 if r=13 and 2000 if r=61. Suppose p and all
ordinary labels other than fixed 3 and (when r=61) fixed13
exceed L. Let p0 be the first prime above L. Write Q={r,p}.
Every unprocessed ordinary residue-two source is either
regular (F(t) supported on Q) or irregular (F(t) has an
ordinary residue-one target). There is no factor 3 in F(t)
in this residue class. The disjoint finite-slot classes
are Euler, unprocessed ordinary residue-one, and irregular
ordinary residue-two. For r=13 they occupy at most 1+2+4=7
slots, because every irregular consumes at least one of the
2U<=4 incoming units at ordinary residue-one targets.
For r=61, 13 is already ordinary and the incoming unit from
3 is already used at 13. Thus at most 1+1+3=5 slots. This
subtracts only an incontrovertible known unit, not a
speculative further contribution.

Use the smallest distinct primes above L as padding for those
slots; q/(q-1) is decreasing. Multiply their upper factors
by I(3^2)*(5/4)*r/(r-1) and, for r=61, I(13^2).
Call this rational product A. No actual label is assumed to
be <=L; padding is an upper bound.

For any actual fixed p>=p0, each regular residue-two source
t>=p0 gives one nonzero exponent vector (i,j) with
F(t)=r^i*p^j. A vector determines at most one positive t.
Let z=(t+1)/t^2, z0=(p0+1)/p0^2, C=((p0+1)/p0)^2.
Since sqrt(F(t))<t+1, z<=z0 and z sqrt(F(t))<C.
With B=10^6 set x=(isqrt(floor(B^2/r))+1)/B and
y=(isqrt(floor(B^2/p0))+1)/B. Both are <1 and strictly
dominate the respective inverse square roots, including
all actual p>=p0. Thus z<C*x^i*y^j. For 1<=i+j<=16
and j>0 sum min(z0,C*x^i*y^j); for j=0 solve
4*r^i-3=(2t+1)^2 exactly, retaining only integer t>=p0,
t=5 mod6 (composites included conservatively).
The infinite remaining contribution is bounded by

    C * [1/((1-x)(1-y)) - sum_(i+j<=16) x^i*y^j].

The total T bounds the sum of z over all actual regular
sources, with no bound on the number of them. For T<1 the
product of their abundancies <=1/(1-T) by bounding each
elementary symmetric sum of degree d by T^d. The actual
regular and finite-slot classes are disjoint; artificial
padding need not be realizable and can overlap possible
regular labels without invalidating the separate bounds.
Therefore I(N)<=A/(1-T).

The exact record verifies 0<=T<1 and A<2(1-T). The padding
and explanatory decimal upper bounds are

| r | L | padding | T approx | A/(1-T) approx |
|---|---:|---|---:|---:|
|13|1000|1009,1013,1019,1021,1031,1033,1039|0.00532535|1.97999328|
|61|2000|2003,2011,2017,2027,2029|0.00200548|1.99665180|

Only exact Fraction comparisons are used. This excludes the
all-large complement, uniformly in p and all exponents.
Neither the degree nor the label cutoff is a mathematical
cutoff on possible values of N. The independent referee also
verified that the r=61 envelope closes with seven finite slots
(in place of five), so that exclusion is not sensitive to the
7-to-5 slot reduction. The five-slot bound remains pinned.

## 5. Finite disjunction for p, including labels beyond L

The complementary possibilities are p<=L or at least one
nonfixed ordinary prime q<=L. Include every eligible Euler
prime <=L (p=1 mod12, p=+/-1 mod5, p!=-1 mod7, p outside
{13,61,97}). For each prime q in [11,L], excluding fixed
13 and r, temporarily assume q ordinary and the unknown
Euler label outside the entire closure. Start with q and,
for r=61, fixed ordinary 13. Expand each seen nonfixed label
as ordinary by adding proven non-3 divisors of F(t), choosing
the smallest not yet expanded. Never expand 3,5,r (or an
assigned Euler). Stop at forbidden 7, >2 seen ordinary
residue-one labels, or an exact lower product >2.
The product uses I(3^2)I(5^4)I(r^4), I(13^2) if fixed,
and I(t^2) for distinct other seen ordinary labels.
The minimum 5 exponent 4 deliberately weakens the bound.
If no further expansion is possible, retain an open leaf.

If the first closure contradicts a necessary condition and
actual p is outside its seen set, every expanded label
really is ordinary, so the contradiction is valid. Thus
actual p belongs to that finite seen set. Add every eligible
member except the seed q (assumed ordinary). If the first
closure is open, keep the seed unresolved, regardless of
any candidates. This proves coverage without limiting p by L.
Expansion terminates: all new non-3 targets are residue one,
and the temporary ordinary-label test bounds their count,
apart from fixed labels, until a contradiction.

For each resulting distinct candidate p, start anew with
all discovered odd prime divisors of p+1 and with fixed
ordinary 13 if applicable. Include I(p) in the lower product
and never expand p as ordinary. Repeat closure. A closed
branch excludes p regardless of its ordinary seed or any
unknown exponent. This is valid because e is odd and p+1
divides sigma(p^e). No premise about the supply of 5 from
p+1 versus e+1 is made here.

Primality and divisibility are exact: a sieve supplies primes
through floor(sqrt(10^13)); trial division is complete for
integers <=10^13. If the remaining integer is larger, stop
after prime trials <=100000 unless it has become small
enough for complete factoring. Only proven prime divisors
are returned. An unprocessed cofactor gives no exclusionary
information. Additional partial witnesses (each independently
trial-prime-tested and modularly verified) are

    7668337 -> 801337
    3605102401 -> 20447827, 211868695963.

The first extra witness is partial: F(7668337) =
3 * 801337 * 24460537. The second lists every non-3 prime
factor, with F(3605102401) = 3 * 20447827 * 211868695963.
The referee verified both complete factorizations independently.
These close otherwise open branches; the largest Euler
candidate is 4639357996981. Neither factor threshold limits
possible labels in the mathematical argument. If missing
divisors prevent a contradiction, the replay retains the
open leaf. No probabilistic primality or SymPy is used in
production. Exploratory SymPy factorizations were only
used to discover these witnesses.

| r | ordinary seeds | 7 | lower | U | open | Euler candidates |
|---|---:|---:|---:|---:|---:|---:|
|13|163|68|25|70|0|39|
|61|297|91|30|176|0|70|

| r | Euler candidates | 7 | lower | U | open before final witness |
|---|---:|---:|---:|---:|---:|
|13|39|11|14|14|0|
|61|70|11|30|28|1|

The arithmetic record pins all candidate labels, exact A,T,
terminal counts and a SHA-256 digest of the deterministic
full trace (seen sets, edges, lower products, final witness).
Use replay(r,L,16,10**6,trace=True) to obtain that trace.
The digest is for reproducibility, not cryptographic
authentication of the mathematics. There are 460 first
closures and 109 second closures, not an enumeration of N.

## 6. Last candidate p=1249, r=61

Here p+1=1250=2*5^4 and p=-1 mod5. By Section 3,
a=4+v5(e+1)>=6, so 5^2 divides e+1. In particular
10 divides e+1 since e is odd. Direct modular evaluation
gives 11|sigma(1249^9), hence 11|sigma(p^e).
Prime 11 is ordinary and F(11)=7*19, contradiction.
Only divisibility by 10 is required. No bound on e is used.
The record marks p=1249 as the sole final-witness exclusion
and zero unresolved branches in both cases. This completes
the conditional proposition.

## 7. Verification, literature and limitations

The module sigmagraph/restricted_h2_case_b.py and six
author-written pytest cases use only the standard library
for certified arithmetic. Run

    python -m sigmagraph.restricted_h2_case_b
    python -m pytest tests/test_restricted_h2_case_b.py -q
    python -m pytest -q

The one-line canonical JSON is regenerated byte for byte.
verify_record(data, accepted_premises=PREMISES) replays the
arithmetic, checks pinned parameters, exact JSON equality
(including types), explicit premise acceptance and no
unresolved leaves. It is not an LP certificate or a generic
theorem gate. Prior APIs, certificates.py and pinned records
are untouched. Negative tests change scope, metadata,
witnesses, and remove a witness; a smaller label cutoff
retains an unresolved branch. The full trace is available
for independent reimplementation, not required as a trusted
input. The local standalone module and author tests passed
(6 passed on Python 3.13). The independent referee reproduced
the full trace, candidate lists and exact arithmetic at reviewed
head 4cccc86a2048fed25c63973d8f3daee2c4509c4b. The referee
reported 1637 passed, 1 skipped on each of Python 3.10.20,
3.12.3 and 3.13.18 (including 74 independent tests). GitHub
Actions run 52016152317 for that reviewed head completed
successfully on Python 3.10 and 3.12. Following the minor
revisions, both author and referee tests passed together
locally (80 passed on Python 3.13.5). The integrated CI for
the revised head is separate from that for the reviewed head.
See [referee response](m7b-3b-4-referee-response.md).
PR #19 was confirmed merged, and Actions run 52013255966
reported success for final head e0f8e9a24503a6b82e74eacf3d44e290ca01ecad.
The manuscript and preceding reports were consulted in relevant
sections, not reread line by line in full.

Relevant precedent: Ochem--Zelinsky arXiv:2607.19746
(restrained H=1, not an H=2 premise); Ochem--Rao,
Math. Comp. 2012, DOI 10.1090/S0025-5718-2012-02563-4
(factor chains and abundancy); Fletcher--Nielsen--Ochem,
Sieve Methods for Odd Perfect Numbers, Math. Comp. 2012
(factor chains and sieve); Clayton--Hansen, Integers 23,
A79 (2023), arXiv:2303.11974 (incoming prime counts).
Their relevant methods were consulted through the accessible
abstracts/excerpts and earlier project reviews, not a fresh
full audit. No new bound from these papers is used.

Nazarov's 15 December 2026 listing
https://aixiv.online/abs/2612.05849 reports h>=3 when
v3(N)=2,4,6 and notes outstanding clean replay, supplement
integration and independent review. On 26 December the DOI
10.5281/zenodo.25257677, Zenodo record and linked PDF were
not retrievable here; the supporting computations were not
obtained. No reliance on Nazarov or Singh and no claim of
priority or novelty. Case C k=3 remains the sole open f=2
branch of the reviewed reduction. Do not begin it or merge
this PR until the independent review.
