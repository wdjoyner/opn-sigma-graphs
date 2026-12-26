# M7b.3b.2 — Euler-5 exclusion and residual ordinary-3 cases

26 December 2026. Editor: David Joyner. Author: ChatGPT.
Base: merged PR #17, baeb27197a5a49695ae5c31d90dd5b9373b68e70.
Independently reviewed by Claude at head 1febee6: accept with minor revisions.
See the [author response](m7b-3b-2-referee-response.md).

## 1. Result and dependencies

Under H=2, f=v3(N)=2, the Euler prime must be 1 mod 3.
This is a computer-assisted exclusion of Case A from M7b.3b,
not a full exclusion of f=2. Cases B and C receive the additional
necessary restrictions in Section 6. Neither M7c nor M8 is begun.

The implication from residue-two Euler to Case A uses the reviewed
M7b.3b branch exclusions, Nielsen's omega>=10, and the reviewed
classical small-support exclusions from M7b.1 (including the
prime-power results cited in M7a). The argument conditional on the
Case A hypotheses below uses only Euler form, odd closure, exact
valuation balance, elementary modular arithmetic, rational
abundancy, and finite exact arithmetic. In particular, no classical
count bound for k=2, no global Omega lower bound, no Zsigmondy import,
no S-unit bound, no assumed exceptional exponent cap, and no
Nazarov result is needed for the new argument.

Write F(s)=s^2+s+1, I(m)=sigma(m)/m. In Case A, p=5, e>=9,
e=1 mod4, 3 does not divide e+1, 7 is absent, and both high
nonspecial primes are 1 mod3. The exact budgets from M7b.3b are

    e = sum_{high t=1 mod5} v5(a_t+1),
    1 = U + sum_{high t} v3(a_t+1).

The first follows because ordinary divisor sums have no factor 5,
the Euler component does not feed itself, and a high exponent plus
one is odd, so order modulo 5 can only be 1 for a contributing
source. The second follows from LTE and v3(5+1)=1. In particular
U<=1, and at most three distinct primes in N are 1 mod3.

## 2. The high-label and stronger valuation reduction

**Lemma 1.** Prime 61 cannot supply any incoming 5-adic valuation
in Case A.

If 61 is high and 5 divides its exponent plus one, then
Phi_5(61)=5*131*21491 divides its divisor sum. Both 131 and
21491 are primes 2 mod3, different from 5, hence ordinary.
Their ordinary sums force the distinct residue-one primes 17293
and 421, respectively. Together with 13 (forced by 3^2) and 61,
there would be at least four residue-one labels, contradicting
k+U<=3. The exact factorization and the two partial ordinary
divisibility witnesses are replayed.

**Lemma 2.** Prime 13 is high nonspecial. The other high prime r
satisfies r=1 mod15, r!=61, and v5(b+1)=e for its exponent b.
In particular 5^e divides b+1, hence b>=1953124.

Suppose 13 is ordinary. Its F(13)=3*61 forces 61, which must
be high since U<=1 and 13 already uses the ordinary residue-one
slot. By Lemma 1 the other high prime r supplies all e copies
of 5, hence r=1 mod5 and 5^e divides b+1.

For j=1,...,e, Phi_(5^j)(r) divides sigma(r^b). We give a
direct proof of a primitive prime divisor at every such level,
rather than importing Zsigmondy's theorem and its exceptions.
Put y=r^(5^(j-1)). The cyclotomic value is 1+y+y^2+y^3+y^4;
since r=1 mod5, LTE (or expansion y=1 mod5) gives valuation
at 5 exactly one. The value is >5, so it has a prime divisor
q!=5. Such q is different from r; its order of r is exactly
5^j, since r^(5^j)=1 mod q, and r^(5^(j-1))=1 mod q would
make the cyclotomic value 5 mod q. Thus 5^j divides q-1.
These targets are distinct at distinct levels. This argument
does not impose a residue modulo 3 on a primitive target.

In particular choose one target at each of j=2,3. Neither
can be 61 (25 does not divide 60), 13, r, or 5. They are
ordinary; because 13 already occupies the only ordinary
residue-one slot, both are residue two mod3. For each such q,
F(q)=3 mod5 since q=1 mod5. Its factors are all 1 mod3 and
must lie in {13,61,r}; there is no factor 3 because q=2 mod3.
Since both 61 and r are 1 mod5, F(q) must be divisible by 13.
These two distinct sources and the source 3 each contribute
at least one incoming valuation at 13, contradicting its
ordinary capacity of two. (Using all levels j>=2 would give
at least e-1 such sources, but two suffice.)

Therefore 13 is high (not Euler), and 13=3 mod5 cannot
contribute to 5. The other high r supplies the entire 5-adic
budget, and r!=61 by Lemma 1. This proves the lemma. In the
rest of the proof the only possible nonordinary residue-one
labels are Q={13,r}; all other labels besides Euler 5 are
ordinary. Prime 7 remains absent.

Lemma 2 is a paper proof: the arithmetic module replays
Lemma 1's numerical witnesses, not the deduction of Lemma 2.
The capacity contradiction uses only the two levels j=2,3,
although e>=9 is used in the subsequent abundancy proof. All levels supply distinct primitive targets; in the
reduced case neither 13 nor r nor 5 can be such a target,
so all e targets are ordinary. At most one is residue one
by the 3-budget. We do not treat their mere number as an
abundancy contradiction.

## 3. Finite divisibility-witness graph and coverage

The new module contains 100 ordinary-source entries and 22
(high source, layer index) entries. These are partial
divisibility witnesses, not claims of complete factorizations.
The ordinary edges record selected non-3 prime divisors of
F(s). The high-source entries record selected prime factors
of Phi_5(r) or Phi_25(r). The referee confirmed that the only ordinary entries omitting
non-3 prime factors are 104670301, 162433359941, 193091463181,
and the only cyclotomic entries omitting non-5 prime factors
are (59221,2), (8715961,1), (7210204801,1). The source marks
these six entries; all remain witnesses, not required full
factorizations. Every source and target is tested
prime by exact trial division (the largest target is
322099207841); every ordinary edge is checked by integer
modular arithmetic, and every cyclotomic edge by the two
modular powers proving order exactly 5^j. No factoring
heuristic or assumed factorization of a composite remainder
enters replay. The fact that there is no table entry for a
source has no exclusionary force.

For fixed Q, begin with a set of known present labels other
than 3 and 5 (these two are handled separately). If 7 is
forced or more than one residue-one label outside Q is seen,
the branch is impossible. Otherwise expand only labels outside
Q that have ordinary witness entries. The closure is finite
because the table is finite. All its labels are genuinely
present in that branch, whether or not the graph lists every
target of every source.

Use L=500. Split the proof into three exhaustive possibilities:

1. r<=L. Enumerate every prime r=1 mod15 except 61 in this
   interval. Initialize closure with Q plus the cyclotomic
   witnesses at r (valid since 5^e divides b+1, e>=9).
   All eight candidates contradict closure.
2. Some ordinary prime s in [11,L] is present. The remaining
   possible small ordinary labels 3,5,7,13 are already
   handled (3 is ordinary, 5 Euler, 7 absent, 13 high).
   If I(3^2) I(5^9) I(13^4) I(s^2)>2, exclude directly.
   This excludes nine seeds. For every other s, run the
   ordinary closure from {13,s} pretending the only
   nonordinary residue-one label is 13. All 81 such first
   closures contradict U<=1 or force 7.

   This is not itself a contradiction for the actual Q.
   If r were outside the seen set at the first contradiction,
   every expanded source in this proof would be genuinely
   ordinary, so the contradiction would still apply.
   Consequently r belongs to this finite seen set, even if
   r>L. Enumerate each eligible r in that set distinct from
   s, with r=1 mod15 and r!=61. For each, rerun with fixed Q,
   adding r and its verified cyclotomic witnesses. Exactly
   25 assignments (counting repetitions across distinct
   ordinary seeds) are checked; all close. Some seed closures
   have no eligible candidate. This is a finite disjunction
   covering all actual possibilities, not a bounded search
   over possible exponents or all prime divisors.

   For fixed Q the implementation also allows a strict lower
   abundance test, multiplying BASE by I(r^4) and I(q^2)
   for the distinct seen labels outside Q, though every
   pinned fixed-support branch closes by the chain test.
3. Neither r nor any remaining ordinary label is <=L.
   This is the infinite complementary case treated below.

The four troublesome assignments during discovery were
r=151, (s,r)=(71,8715961), (113,991), and (421,59221).
They are now closed by the added ordinary witnesses
104670301->1549, 162433359941->{3433,6379},
193091463181->31, and the layer-25 witness
59221->151 (then 151->7), respectively. For example,
the 162433359941 target of Phi_5(8715961) is residue two,
so its two distinct residue-one targets force more ordinary
residue-one primes than the available slot. The final replay
uses these witnesses from the start. They are not claims
that any of the discovery assignments represented OPNs.

The committed JSON records the exact summary and rational
envelope, and replay() regenerates the full 81 first closures
and 33 total fixed-support checks (8 small high-prime checks
plus 25 second-stage assignments), including their seen sets
and reasons. No unresolved leaf is discarded.

## 4. The infinite complementary branch

Only fixed components 3^2, 5^e, 13^a have labels <=500.
Every other actual prime is at least p0=503; r is at least
541, the first eligible prime >500. Separate the remaining
actual components into three disjoint classes:

* the one high nonspecial r;
* at most one ordinary residue-one prime, and at most two
  irregular ordinary residue-two sources;
* regular ordinary residue-two sources.

An ordinary residue-two source is irregular if F(s) has
a target outside Q. It must then consume at least one
incoming valuation at an ordinary residue-one prime.
The capacity of all such targets is 2U<=2, so there are at
most two irregular ordinary residue-two sources. No bound
on the count of regular sources is assumed. The first two
classes contain at most four distinct labels. Their product
is bounded by the product of q/(q-1) for the first four
primes above 500: 503,509,521,523. Together with the three
fixed factors this yields

    A = (13/9)*(5/4)*(13/12)*prod(q/(q-1))
      = 906919065533/460057024512.

For a regular residue-two source s>=p0, F(s)=13^i*r^j,
i+j>=1. For each actual r, each exponent pair determines
at most one s, since F is strictly increasing. Define
z_s=(s+1)/s^2 and C=((p0+1)/p0)^2. Since sqrt(F(s))<s+1,
z_s<C/sqrt(F(s)), and z_s<=(p0+1)/p0^2=z0.
With grid B=10^6 put

    x=(isqrt(floor(B^2/13))+1)/B,
    y=(isqrt(floor(B^2/541))+1)/B.

Both rational numbers lie in (0,1), and dominate the
corresponding inverse square roots (including every r>=541).
Thus z_s<C*x^i*y^j. Enumerate all 1<=i+j<=D=10.
When j>0 use min(z0,C*x^i*y^j). When j=0 solve
4*13^i-3=(2s+1)^2 exactly; include z_s only for integer
s>=p0 and s=5 mod6. Primality is unnecessary here: including
composites weakens the bound. All larger degrees contribute
at most

    C*(1/((1-x)*(1-y)) - sum_{0<=i+j<=D} x^i*y^j).

Let T be the resulting sum. It bounds the sum of z_s over
the actual regular class for all possible r and all degrees.
Expanding the finite actual product shows prod(1+z_s)<=
1/(1-T) when T<1. The elementary symmetric sum of degree n
is at most T^n. The finite-slot class and the actual
regular class are disjoint; artificial padding can overlap
potential regular sources without invalidating either
separate upper bound. There is no omitted actual factor.

The exact record verifies T<1 and A<2*(1-T).
For orientation only, A=1.9713188088..., T=0.00993495986...,
A/(1-T)=1.99110031045... < 2, a margin of about 0.00890
(0.445% of 2). This contradiction closes the final branch.
Together with Sections 2-3 this proves the proposed Case A
exclusion. In particular the large cutoff does not assume
that all prime labels are bounded.

## 5. Sensitivity and scope of replay

The following exact diagnostic comparisons change only the
analytic envelope, not the finite witness replay. Decimals
are explanatory; all comparisons use rational arithmetic.

| Label cutoff | Degree | Grid | Slots | Upper product |
|---:|---:|---:|---:|---:|
| 500 | 10 | 10^6 | 4 | 1.99110031045 |
| 500 | 8 | 10^6 | 4 | 1.99112535642 |
| 500 | 10 | 10^4 | 4 | 1.99110411127 |
| 500 | 10 | 10^6 | 5 | 1.99478753324 |
| 400 | 10 | 10^6 | 4 | 1.99994781306 |
| 500 | 12 | 10^6 | 4 | 1.99109838385 |

These six alternatives all have a positive exact margin, but
are not installed as alternative production certificates.
The referee additionally verified that six slots still close
(approximately 1.99844), whereas seven slots (2.00204),
D=2 (2.055) and cutoff 380 (2.0017) do not. These rounded
values are referee diagnostics; the regression checks the
exact comparisons. Failed upper envelopes are not counterexamples.
Four traversal orders give the same 25 assignments; retaining
the full table closure gives a superset of 43 pairs, all closed.
A separate closure using SymPy factorizations reproduced the
pinned counts. These are independent referee checks.
The cutoff-400 result alone does not assert a new finite
replay at 400. No minimal parameter claim is made.
Test-only sensitivity also cross-checks the tail against
the prior M7b.3b helper.

## 6. Secondary residue-one Euler cases

### Case B: 5 high, 7 absent

Let 5^a be high nonspecial, the other high component be r^b,
and p^e Euler. By k=2, r and p are residue one mod3.
The exact incoming 5-adic budget is

    a = 1_{r=1 mod5} v5(b+1) + V(p,e),

where V(p,e)=v5(e+1) if p=1 mod5,
V(p,e)=v5(p+1)+v5(e+1) if p=-1 mod5,
and V(p,e)=0 otherwise. The ordinary sources cannot feed 5.
The high source r has odd b+1, and for Euler e+1=2 mod4
so the order-four cases p=2,3 mod5 give no 5.
The two contributing cases follow from LTE. This does not
give an upper bound on the high exponents.

We obtain two additional elementary restrictions on a:
neither 3 nor 5 divides a+1. If 5 divides a+1,
Phi_5(5)=11*71 forces 11 ordinary (both other nonordinary
primes are residue one), and F(11) forces forbidden 7.

If 3 divides a+1, F(5)=31 is forced. If 31 is ordinary it
forces 331, and if 331 is ordinary it forces forbidden 7.
Both 31 and 331 are 3 mod4, so r is one of them. The
chain 13->61->97 needs a nonordinary label since U<=2;
it is disjoint from {31,331}, so p is one of 13,61,97.
The choices p=13 or 97 force 7 via p+1. Thus p=61 and
13 is ordinary. For r=31 or r=331, respectively, the
following necessary lower products exceed two:

    I(3^2) I(5^4) I(13^2) I(61) I(31^4)
        = 298124882/145231125;
    I(3^2) I(5^4) I(13^2) I(61) I(31^2) I(331^4)
        = 3761292034082/1826833809125.

In the second case 31 is indeed ordinary. Consequently
gcd(a+1,15)=1. All identities, divisibility and inequalities
are checked by secondary_witnesses(). Case B remains open.

### Case C: 5 absent, 7 present

The disjoint triples {13,61,97} and {7,19,127} must each
meet Q, the nonordinary residue-one set, because if all
three labels of either triple are ordinary the corresponding
chain is forced and violates U<=2. The second triple is
entirely 3 mod4 and has no Euler candidate.

For k=2, Q consists of exactly one member of each triple;
Euler p is in the first and the high residue-one r in the
second. Euler p=61 is impossible: 13 is ordinary, p+1
forces 31 ordinary, which forces 331 ordinary, giving
three ordinary residue-one labels. If p=97, 13 and61
are ordinary, exhaust U=2, and 7 must be high, so r=7.
The residual ordered pairs (p,r) for k=2 are therefore
(13,7), (13,19), (13,127), (97,7). The other high prime
is residue two. These are necessary assignments only.
For k=3 both disjoint triple intersections still hold,
but neither exhausts the possible third eligible label.
Case C remains open.

The new B/C arguments conditional on their stated slices
use Euler form, closure, the 3-budget, and exact lower
products, not any additional imported theorem. The prior
reduction to these slices still uses the earlier imports.
No typed rows are installed for B/C because their conditional
label and exponent information is not faithfully represented
in the coarse model.

## 7. Implementation, certificates, verification and literature

The optional H2OrdinaryThreeRefinedModel extends the existing
ordinary-three model without changing earlier rows or columns.
The single new row is the negative sum of residue-two Euler
type counts >=0; it has imported scope, explicit acceptance
of M7b.3b and M7b.3b.2 arithmetic, Nielsen and the classical
small-support assumptions, together with the H=2,f=2 scope
and the exact k slice if specified. It is a necessary
condition, not an LP derivation from older constraints.
The one-row certificate takes the verified arithmetic theorem
as a premise. The gate preserves the earlier trust boundary:
it verifies the required assumption subsets and submitted
linear combination, not canonical provenance of all fields.
The new row has nonzero coefficients, but is redundant (vacuous
as a further restriction) in slices k=0,1,3: k=0,1 are already
infeasible under the prior imported eligible-min bound, and
k=3 already forces all three nonordinary primes to be residue
one. It is informative in k=2 and the unsplit model. The
optional verify_canonical_certificate helper checks the exact
canonical single-row certificate serialization against a rebuilt
model and then applies the unchanged gate with explicit assent.
It is intentionally not a generic certificate authenticator.
Reconstruct the canonical row and replay the arithmetic.

Standalone Python exact trial-division and rational arithmetic
replayed the finite witnesses, all counts and the tail.
Exploratory SymPy factorization was used only to discover
witnesses, never for production acceptance. The local
repository clone failed DNS, so the integrated suite is
submitted to the existing Python 3.10/3.12 CI workflow.
The reviewed head 1febee627ac5bf9dc75da947280101ad07a81de6
passed 1424 tests with one skipped and zero failures in both
Python 3.10 (195.49 s) and 3.12 (117.89 s), in
[CI run 51997742553](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51997742553).
Claude independently reported the same counts on Python 3.12.3
and 3.13.18; the supplied 82-test file is now committed unchanged.
The revised combined suite has separate CI. The earlier ad hoc
JavaScript cross-check is not a retained reproducibility artifact
and is not relied on as verification evidence; use the committed
Python replay and independent referee file instead.
The witness verifier now rechecks both mutable tables each time;
only primality results (functions of integer inputs) are cached.

    python -m sigmagraph.restricted_h2_ordinary_three_refined
    python -m pytest tests/test_restricted_h2_ordinary_three_refined.py -q
    python -m pytest tests/test_restricted_h2_ordinary_three_refined_referee.py -q
    python -m pytest -q

Literature: Ochem--Zelinsky, [arXiv:2607.19746v1](https://arxiv.org/html/2607.19746v1),
Sections 1--3, supplies the immediate context for the ordinary
3 case, prime-power exclusions, smooth products and factor
trees. Their H=1 theorem is not transferred to H=2.
Ochem--Rao, Odd perfect numbers are greater than 10^1500
(Math. Comp. 2012), and Fletcher--Nielsen--Ochem, Sieve
methods for odd perfect numbers (Math. Comp. 2012), are
precedents for recursive factor chains and exact abundancy
pruning. We use their method, not their numerical bounds.
Clayton--Hansen, [Integers 23 (2023), A79](https://arxiv.org/abs/2303.11974),
and Petrosian, [capacity refinement](https://doi.org/10.5281/zenodo.24730894),
are the capacity precedents reviewed in M6/M6.1 and M7b;
their global inequalities are not used here.

Nazarov, On the Number of Prime Divisors with High Even
Exponents in Odd Perfect Numbers, 15 December 2026,
[DOI 10.5281/zenodo.25257677](https://doi.org/10.5281/zenodo.25257677),
[aiXiv listing](https://aixiv.online/abs/2612.05849), reports
the full f=2 exclusion. The listing and machine-readable
record were checked again: no repository is linked, full
text is not indexed, and the abstract reports incomplete
consolidated replay and independent review. Attempts to
retrieve the Zenodo record, API, and linked
Nazarov_Odd_Perfect_Numbers_2026.pdf failed. No full
manuscript or supplement was obtained; no Nazarov result
is used. This is an independently developed project
increment, not a reproduction of Nazarov's proof or a
publication priority claim.

Remaining work is the residue-one Euler configurations in
Section 6. This PR neither completes f=2 nor starts M7c/M8.
