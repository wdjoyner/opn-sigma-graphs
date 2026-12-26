# M7b.3b — Ordinary 3: partial exclusions and a disjoint finite/analytic envelope

26 December 2026. Editor: David Joyner. Mathematical/programming
author: ChatGPT. Base: merged PR #15, 20cdc0ee85dfcbe06a592325f91973926b40cb46.
Proposed for independent mathematical and software review. M7b.3b is
not complete nonexistence, and no M7b.3c, M7c or M8 is begun.

## 1. Results

Let N be a hypothetical odd perfect number with exactly two nonspecial
prime exponents >=4 (H=2) and v3(N)=2. Let p^e be its Euler component.
Use X,U,k,E2 as in M7b.1 and M7b.3a. Thus U counts ordinary residue-one
primes, k counts nonordinary residue-one primes, and E2 indicates
p=2 mod 3.

The following necessary restrictions are proposed:

* 5 cannot be ordinary. This elementary argument actually requires
  only 3 ordinary, not H=2.
* At least one of 5 or 7 divides N; they cannot both divide N.
* If p=2 mod 3, then p=5 and e>=9, with 3 not dividing e+1.
  This is a substantial restriction, not a proof that p=2 mod 3
  is impossible.
* If p=1 mod 3 and 5 divides N, 5 must be one of the two high
  nonspecial primes and k=2. If k=3, 7 must divide N.
* If p=5, then both high nonspecial primes are residue one modulo 3.
  At least one of them is 1 modulo 5, with exponent plus one
  divisible by 5^ceil(e/2).

The computational results use Nielsen's omega>=10 and the previously
reviewed classical k<=1 smooth-value exclusions to reduce k to 2 or 3.
In particular, the necessity of exactly one of 5 and 7, the restriction
p=5 for residue-two Euler, its exponent lower bound, and the k=3
consequence use these imports. Only the ordinary-5 exclusion and
5/7 incompatibility are elementary without those imports.
The remaining configurations are not claimed feasible as actual OPNs.

## 2. Preliminary bounds and elementary reductions

Put F(s)=s^2+s+1 and I(m)=sigma(m)/m. By the exact 3-adic balance
proved in M7b.1,

    2 = U + sum_{high r=1 mod 3} v3(a_r+1)
          + v3(e+1) + E2*v3(p+1).

Here 3 is ordinary and contributes no 3 to sigma(3^2).
Thus U<=2-E2. By the M7b.1 capacity lemma, X<=2U+R, where R counts
regular ordinary sources (all non-3 factors of F(s) nonordinary).
When k<=1, the reviewed classical bounds give R<=2, so X<=6.
Nielsen gives X=omega-3>=7. Therefore k>=2. Since exactly three
primes are nonordinary (including Euler), k<=3. If E2=1, k=2
and both high nonspecial primes are 1 mod 3. If E2=0, either k=2
(one high residue two) or k=3 (both high residue one).

The initial factor is sigma(3^2)=13. Also F(5)=31. If 5 is ordinary
and 13 is not Euler, then 3,5,13,31 each occur to exponent >=2
(31 cannot be Euler), giving

    I(3^2) I(5^2) I(13^2) I(31^2) = 20191/10075 > 2.

If 13 is Euler then 13+1 forces 7. More generally 5 and 7 cannot
both divide N, because 7 cannot be Euler and

    I(3^2) I(5) I(7^2) = 494/245 > 2.

Hence 5 cannot be ordinary. These facts are not used to pre-prune
the main searches below; the two ordinary-5 searches are redundant
checks of this elementary exclusion.

## 3. A disjoint partition for the upper envelope

The key advance over the M7b.3a fixed-label approach is to separate
the infinitely many possible ordinary residue-two sources into
regular and irregular sources, and bound only the latter by slots.

At a node let p0 be the next unprocessed prime label. All small
labels below p0 have been assigned absent, ordinary, high
nonspecial, or Euler status. Prime 3 is fixed ordinary.
Let h,e0,o1 denote the sets of assigned high nonspecial, Euler
(empty or singleton), and ordinary residue-one labels. Let Q0 be
the assigned nonordinary residue-one labels; |Q0|<=k.
The incoming counter contains all factors of assigned ordinary
divisor sums and all odd factors of assigned Euler p+1, as well
as the initial contribution from 3. Unknown local sums are not
enumerated. Write c(q) for this known lower bound on incoming
valuation, and W for pending forced prime labels not assigned,
excluding 3. Pending labels may be arbitrarily large.

Set U0=2-E2, the upper bound on U. The usual closure, capacity,
count and lower-abundancy tests are necessary:

* no assigned absent label in the counter; no c(q)>2 at an assigned
  ordinary prime or at 3; at most two high and one Euler label;
  assigned counts respect k, 3-k and U0;
* |Q0|+|o1|+|W intersect (1 mod 3)| <= k+U0;
* multiply I(3^2), I(q^2) for ordinary or high assigned labels,
  I(q) for assigned Euler, and I(q^2) for pending labels except
  use I(q) at pending q=1 mod 4 if Euler is not assigned.
  This is a lower bound even when several pending labels are
  allowed the Euler minimum. Prune only if strictly >2.

For the upper bound, partition the unprocessed actual labels into
four mutually disjoint classes:

1. nonordinary labels (at most 3-|h|-|e0|);
2. ordinary residue-one labels (at most U0-|o1|);
3. irregular ordinary residue-two labels;
4. regular ordinary residue-two labels.

Every source in class 3 consumes at least one incoming valuation
at an ordinary residue-one target. The total capacity of such
targets is 2U<=2U0. Known incoming contributions at assigned
ordinary residue-one targets are disjoint from the unknown
class-3 sources. Therefore class 3 has at most
2U0-sum_{q in o1} c(q) elements. This also counts possible
unprocessed residue-two sources with a pending ordinary target;
no assumption that pending labels are already nonordinary.

Thus the first three classes together have at most

    M = 3-|h|-|e0| + U0-|o1| + 2U0-sum_{q in o1} c(q)

distinct labels. They include every pending residue-one label
in W1=W intersect (1 mod 3), regardless of its ultimate status.
Reserve each such actual label once. The count/valuation tests
imply M>=|W1|. Multiply q/(q-1) for each q in W1 and for the
smallest M-|W1| distinct unprocessed prime labels not in W1.
This is an upper bound on the product of the first three classes:
q/(q-1) decreases with q and all remaining actual labels are
>=p0. Padding may insert nonexistent factors but cannot decrease
the bound. All assigned labels have already been handled in a
separate exact upper product (ordinary local factors exact,
nonordinary factors q/(q-1), except known e=1 uses 6/5).
An assigned label cannot occur in the padding.

This handles the user-requested disjointness: actual regular
ordinary labels are not counted in the finite slot class, actual
ordinary residue-one labels and nonordinary labels are never
double-counted, and forced pending labels consume the same finite
slots rather than additional factors. There is still an explicit
relaxation: artificial padding labels used in independent upper
envelopes may coincide with possible regular sources. This is
safe since both bounds separately dominate the products of their
disjoint actual classes. No claim is made that the artificially
padded configurations are simultaneously realizable or sharp.
We do not use the M7b.2 finite support-compression lemma where
padding could remove an ordinary source; instead a monotone
lower-label substitution bounds exponent-vector weights directly.

## 4. Regular residue-two tail for unknown support

Let Q=Q0 union Q1 be the actual k nonordinary residue-one prime
labels. Order the unknown labels in Q1 increasingly, so each is
at least its corresponding smallest distinct unprocessed
residue-one prime label. Form a k-tuple b consisting of the actual
known primes Q0 and those lower labels for Q1. Known labels are
ordered first. All b_i>=7, and each actual corresponding prime
q_i>=b_i, equality for known labels. The lower labels need not
be possible given the rest of the branch.

For a regular residue-two ordinary source s>=p0, we have

    F(s)=product(q_i^a_i),  a_i>=0, d=sum a_i>=1.

There is no factor 3 (s=2 mod 3). With actual Q fixed, the vector
determines at most one s, since F is strictly increasing.
Set z_s=(s+1)/s^2. From sqrt(F(s))<s+1 we have

    z_s <= z0=(p0+1)/p0^2,
    z_s sqrt(F(s)) < ((s+1)/s)^2 <= C=((p0+1)/p0)^2.

Use the rational rounding grid B=10^6 and

    r_i = (isqrt(floor(B^2/b_i))+1)/B.

Then r_i>1/sqrt(b_i)>=1/sqrt(q_i) and r_i<1.
The last inequality follows since b_i>=7 and B=10^6.
Hence z_s < C product(r_i^a_i).

Pin D=10. For vectors with 1<=d<=D:
* if at least one unknown-label exponent is positive, use
  min(z0,C product(r_i^a_i));
* otherwise all labels are known: calculate n=product(q_i^a_i),
  solve 4n-3=(2s+1)^2 by exact integer square root, and include
  z_s only if s>=p0 and s=5 mod 6. No primality test is needed
  in this step; including composite s weakens the bound.

For all d>D, sum C product(r_i^a_i) over all vectors, including
non-solutions, by the rational product of geometric series:

    C [ product_i(1-r_i)^(-1)
        - sum_{a_i>=0, sum a_i<=D} product_i r_i^a_i ].

Adding the low-degree contributions gives T, a rigorously
computable upper bound on the sum of z_s over all unprocessed
actual regular residue-two sources. It does not bound their
number, the primes, or exceptional exponents. All known-only
vectors with degree<=D are handled exactly and never assumed
to be bounded in s. All larger vectors are covered analytically.
The regular product is <=1/(1-T) if T<1, by expanding the finite
product and bounding its degree-j elementary symmetric sum by
T^j. If T>=1, the test is simply not used.

Let A be the upper product of assigned factors and the finite
slot envelope from Section 3. If A<2 and T<1 and
A<2(1-T), then I(N)<=A/(1-T)<2, a contradiction. All comparisons
are exact Fractions. No float screening, LP, assumed uniform
small source-count bound for k>=2, or exponent cap is used.
The cutoff concerns branching on prime labels alone.

## 5. Finite searches and coverage

For each case, enumerate primes 5<=s<=L in ascending order.
At each prime branch on absent, ordinary, high nonspecial,
or Euler; disallow absent if already forced. Ordinary means
exponent exactly two, so add all factors of F(s). High
means exponent any even >=4 and no outgoing facts imposed.
Euler is allowed only once, 1 mod 4 and with the indicated
residue modulo 3; add all odd factors of s+1. The cases with
E2=1 or k=3 forbid high residue-two labels. Apply the exact
budget, closure and upper/lower tests of Sections 3–4.
If a node reaches the first prime >L without a contradiction
it is recorded as an unresolved leaf, never pruned merely
because the cutoff is reached.

The case-specific root restrictions concern 5 and 7:
for euler2-not5 forbid Euler status at 5; for euler5-exp1
fix Euler at 5 with known exponent 1 (I(5)=6/5); for
ordinary5 fix 5 ordinary; for no5no7 fix both absent.
All other status possibilities are covered. In particular,
the first two searches are conditional on E2=1,k=2; the
remaining four cover E2=0,k=2 or 3. The elementary k>=2
reduction justifies that this covers every relevant residue
slice. Missing high/Euler divisor-sum contributions can only
weaken these necessary tests.

The exact local standalone replay (trial division and rational
arithmetic) gave the following pinned record. The source module
uses the same algorithm; a separate regression uses an iterative
stack, SymPy, and independent exponent-vector enumeration.

| Case | L | Nodes | Unresolved leaves |
|---|---:|---:|---:|
| E2=1, p!=5 | 1000 | 776 | 0 |
| p=5, e=1 | 2000 | 4617 | 0 |
| E2=0, k=2, 5 ordinary | 300 | 11 | 0 |
| E2=0, k=3, 5 ordinary | 300 | 10 | 0 |
| E2=0, k=2, 5 and 7 absent | 300 | 4677 | 0 |
| E2=0, k=3, 5 and 7 absent | 300 | 6505 | 0 |

The record includes the counts by terminal reason (first applicable
test). It is replayed, not trusted as a supplied assertion. If
prime padding were insufficient the verifier would raise rather
than undercount. Equality is never pruned. There are 16,596 nodes
in the six separate searches, not a search of all possible N.

### Independent review and sensitivity

Claude independently reproduced all six node counts and terminal-reason
splits with zero unresolved leaves. Unlike M7b.3a, this computation is
sensitive to weaker upper envelopes. The referee reported the following
exact replay diagnostics on the four substantive searches (excluding the
redundant ordinary-5 tests):

| Alternate parameters | Referee-reported result |
|---|---|
| D=6, B=10^4 together | 2 of 4 searches have unresolved leaves |
| Two additional finite slots | p=5,e=1 has unresolved leaves |
| Multiply T by 3 | Both 5-and-7-absent searches have unresolved leaves |
| U cap increased from 2-E2 to 3-E2 | 3 of 4 searches have unresolved leaves |
| D=12 with original B and slot rule | All close |

These are weakened pruning tests, not possible OPN configurations or
counterexamples to the theorem. The combination (D,B)=(10,10^6), the
stated slot formula, and the precise T are pinned in the production
certificate. The diagnostics do not establish that D=10 or B=10^6 is
individually optimal, and D=12 is a working alternative.

For the p=5,e=1 search the referee found the following unresolved-leaf
counts at alternate cutoffs: L=1000: 3; L=1200: 3; L=1500: 2;
L=1800: 0; L=3000: 0 (identical complete tree to L=2000).
The referee reported that the other substantive searches close at
approximately L=500 (residue-two Euler other than 5) and L=200
(5 and 7 absent). We retain the already independently verified pinned
L=2000 instead of changing the production record: the L=3000 diagnostic
has the same tree and supplies an additional check without changing
any pruning premise. Test-only alternative replays pin these sensitivity
findings; they never authorize a production certificate.

Combining the first two searches with the elementary restrictions:
if E2=1, then p=5, e!=1. Because 5 and7 cannot coexist and
Phi_6(5)=21, 3 cannot divide e+1 (e+1 is even, so otherwise
6 divides e+1 and 7 divides sigma(5^e)). In particular e!=5.
Euler's e=1 mod4 gives e>=9.

If E2=0, the last two searches force 5 or7 to be present.
If 5 is present, it is neither ordinary nor Euler (Euler is
residue one), so it is high and k=2. In the k=3 case 5 is absent,
hence 7 divides N. No branch with p=5,e>=9 or p=1 mod3 with
5 or7 present is excluded merely by these checks.

## 6. Further exact 5-adic budget in the p=5 slice

Every ordinary divisor sum is supported on 3 and residue-one
primes, so it contributes no 5. The Euler component contributes
no 5 to itself. If r is one of the two high nonspecial primes
and 5 divides sigma(r^a), then the order of r mod5 divides
the odd a+1 and divides 4, so r=1 mod5. LTE gives
v5(sigma(r^a))=v5(a+1) when r=1 mod5. Thus

    e = sum_{high r=1 mod5} v5(a_r+1).

At least one of the two high primes is 1 mod5 and has
v5(a_r+1)>=ceil(e/2), in particular >=5 since e>=9.
No exponent upper bound follows. The exact 3-budget in this
slice simplifies to 1=U+sum_{high r} v3(a_r+1), since
v3(5+1)=1 and 3 does not divide e+1. These are label/exponent
conditions for subsequent research, not extra linear rows.

## 7. Typed model, exact certificates and remaining configurations

The optional module restricted_h2_ordinary_three builds on
build_small_v3_model(2), with every earlier row and variable
unchanged. It installs the following scoped rows:

* ordinary5-absent: count of ordinary singleton-5 types is zero.
  On coarse types this may be the zero equality; it never
  excludes other primes sharing the type.
* contains5or7: sum over the union of types admitting 5 or7 is
  >=1 (coarse types do not identify actual prime labels).
* euler2-five: counts of residue-two Euler types not admitting
  5 are zero, expressed by the negative sum >=0.
* euler2-minexp: Euler exponent mass on residue-two types
  is at least nine times their count.
* contains7: when k=3, the union of types admitting 7 has
  count >=1.

The elementary ordinary5 row requires the H=2, f=2 scope
but no imported theorem acceptance. The others conservatively
require Nielsen, the reviewed classical exclusions and explicit
acceptance of this arithmetic proof. On the default partition, ordinary5-absent is the vacuous equality
0=0 and euler2-five is the vacuous inequality 0>=0. The other rows
(contains5or7, euler2-minexp, and contains7 when k=3) are non-vacuous.
A partition that isolates 5 makes the two label restrictions informative.
The single-row exact certificates use the new arithmetic rows as
premises: a multiplier of one checks the row against itself. They are
not LP derivations from old rows and cannot independently certify the
mathematical premises or the finite-search coverage. Case/tag/name/assumption validation
is additive and not cryptographic authentication.

Surviving research cases under H=2,f=2:
(a) p=5, k=2, e>=9, e=1 mod4, 3 not dividing e+1, with
the exact 3- and 5-adic budgets above;
(b) p=1 mod3, k=2, 5 high and7 absent;
(c) p=1 mod3, k=2 or3, 5 absent and7 present, 7 ordinary
or high. The earlier 13/61/97 chain restrictions still apply.
These are necessary disjunctions, not a claim that any are
realizable. We have not completed the H=2,f=2 exclusion.
No M7b.3c (f=6) research or M7c/M8 started.

## 8. Literature, reproduction and limits

Ochem–Zelinsky, [arXiv:2607.19746v1](https://arxiv.org/html/2607.19746v1),
Sections 1–3, is the direct precedent for the residue analysis,
smooth-value product and ordinary-3 factor-tree pruning. Their
H=1 case cannot simply be applied when H=2. The present project
extends the capacity-plus-product method using distinct remaining
slots and per-node lower bounds for unknown smooth support labels.
See M7b.1/2/3a for the previously checked Nielsen and classical
inputs, Fletcher–Nielsen–Ochem factor-chain precedent, and the
Clayton–Hansen/Petrosian typed capacity framework. Their global
Omega bounds are not premises of these new exclusions.
No novelty or publication priority claim is made.

Nazarov, *On the Number of Prime Divisors with High Even Exponents
in Odd Perfect Numbers*, 15 Dec 2026, [DOI 10.5281/zenodo.25257677](https://doi.org/10.5281/zenodo.25257677)
and [aiXiv 2612.05849](https://aixiv.online/abs/2612.05849), reports
a complete exclusion of this valuation case. The abstract was
accessible; attempts to retrieve the Zenodo record and API failed.
The referee subsequently accessed the record page and abstract, but
not the full PDF; no computational supplement was linked on that page.
Neither the manuscript nor supplements were independently replayed.
No Nazarov theorem is an installed premise.

    python -m sigmagraph.restricted_h2_ordinary_three
    python -m pytest tests/test_restricted_h2_ordinary_three.py -q
    python -m pytest -q

The standalone arithmetic computations executed locally with
exact trial division and rational arithmetic and gave the
record above; exploratory floats used earlier were not promoted
to certificates. The local repository clone again failed DNS,
so the integrated suite is submitted to the unchanged Python
3.10/3.12 CI workflow. Do not infer CI results from the standalone
replay. Independent review is required before merging.

The reviewed head f6429b63f0e74cf98ccbde56aff2e87200812ac3 passed
1284 tests with one skipped on Python 3.10 and 3.12 in
[CI run 51971904227](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51971904227).
The independent referee also reported 1284 passed, one skipped on
Python 3.13.18 and 32 passing separately supplied tests. The revision adds author-written sensitivity diagnostics and direct
smoothness tests up to s=400000, including actual unknown support
labels larger than their lower labels. Both supported Python versions
then passed 1303 tests with one skipped. The editor subsequently
supplied the referee's original 32-test file; it is now included
verbatim, in addition to the author's regressions. See the author
response for exact CI references and final combined-suite status.
