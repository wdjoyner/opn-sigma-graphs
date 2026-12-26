# M7b.3b.3 — Residue-one Euler configurations, Case C with k=2

26 December 2026. Editor: David Joyner. Mathematical/programming
author: ChatGPT. Base: merged PR #18, 7d439183e085f80b50add2fca7209bef4edb4c09.
Proposed for independent referee review. This is not a complete f=2
exclusion.

## 1. Statement and dependencies

**Proposition (computer-assisted).** Under H=2, v3(N)=2,
5 absent, 7 present, and k=2, there is no odd perfect number N,
conditional on the reviewed four-assignment reduction in M7b.3b.2.

Write p^e for the Euler component, r^a for the high residue-one
nonspecial component, and s^b for the high residue-two nonspecial
component. Here e=1 mod 4 and a,b are even and >=4. Put
Q={p,r}, F(t)=t^2+t+1, I(n)=sigma(n)/n. Ordinary means exponent
exactly 2; U counts ordinary residue-one primes.

The Euler residue p=1 mod 3 in Case C is supplied by M7b.3b
(not assumed independently); that reduction carries the Nielsen
and reviewed classical small-support imports. M7b.3b.2 gives
the complete ordered disjunction
(p,r)=(13,7),(13,19),(13,127),(97,7). The preceding reduction
from the original H=2 problem uses the reviewed M7b.1 classical
small-support exclusions and Nielsen's omega>=10, M7b.3b and
M7b.3b.2. Conditional on the four assignments and the stated
Case C hypotheses, the new exclusion uses only Euler form,
odd closure, exact valuation balance, elementary multiplicative
orders and LTE, rational inequalities, and finite exact arithmetic.
No extra literature theorem, assumed exponent cap, LP infeasibility,
uniform bound on the number of regular sources, or Nazarov result
is needed. The secondary paper deductions in Section 6 are not
exclusions of their whole branches.

## 2. Exact valuation and label reductions

Every prime divisor of F(t) other than 3 has order 3 and is
1 mod 3. Its valuation at 3 is 1 for t=1 mod 3 and 0 otherwise.
Thus the exact budget (reviewed in M7b.3a) is

    2 = U + v3(e+1) + v3(a+1).

The exact starting factorizations are

    F(3)=13, F(7)=3*19, F(19)=3*127,
    F(13)=3*61, F(61)=3*13*97.
    13+1=2*7, 97+1=2*7^2.

The odd factors of p+1 enter the incoming counter with their
multiplicities, since p+1 divides sigma(p^e).

For (13,7), if 3 divides e+1 then F(13) divides sigma(13^e)
and forces ordinary 61, which forces ordinary 97. This would
use at least two ordinary slots and one additional 3-adic unit.
If 3 divides a+1, the analogous chain from high 7 forces
ordinary 19 and 127. Both are impossible. For (13,19), 7 is
ordinary; the first chain still applies, and 3 dividing a+1
forces ordinary 127, again contradicting the budget. For
(13,127), 7 and19 are ordinary, and for (97,7), 13 and61
are ordinary. Thus all four assignments have

    U=2, 3 does not divide (e+1)(a+1).

For the finite search it is enough to use the weaker U<=2.
There is no assumption that both ordinary slots are already
occupied at any finite stage.

Because s is residue two, no ordinary source sends an incoming
factor s. Neither does s itself. Only p and r can supply its
exact exponent b. Let m_p=e+1, m_r=a+1, and d_q=ord_s(q).
Then the contribution from q in {p,r} is

    0                                if d_q does not divide m_q;
    v_s(m_q)                         if d_q=1;
    v_s(q^d_q-1)+v_s(m_q)            otherwise.

In the last case d_q|s-1, so v_s(d_q)=0; this is LTE applied
to q^d_q, and the geometric-sum denominator is prime to s.
The d_q=1 case follows by cancellation of v_s(q-1).
It is vacuous for these four assignments: the prime factors of
p-1 and r-1 are among 2, 3, 7, whereas an admissible s is at
least 11. Their sum is exactly b. Euler's index is 2 mod4, and the
high nonspecial index is odd. Therefore d_p divisible by 4
or d_r even rules out that source, respectively. If neither
source is possible, s cannot be high. Since s=2 mod3,
3 does not divide d_q. For all four assignments ord_5(p)=4
and ord_5(r) is even, so the index parities already avoid 5
in those two local divisor sums. If s=1 mod5, absence of 5
also requires 5 not dividing b+1. We do not need this latter
restriction in the search.

The root ordinary labels beyond 3 are respectively none, 7,
7 and19, and 13 and61. These are consequences of the fixed
support, 3^2 and 7 present, not additional assumptions.

## 3. Fixed-support analytic bound

For an ordinary residue-two regular source t (all its
non-3 targets lie in Q) the exact equality is

    F(t)=p^i r^j, i,j>=0, i+j>=1.

There is no factor 3. A vector determines at most one positive
integer t by strict monotonicity of F. Unlike the earlier
unknown-label bounds, both bases are fixed here, so every
low-degree vector is handled by an exact square test:

    4 p^i r^j - 3 = (2t+1)^2, t>=5, t=5 mod6.

No primality test is needed for t in this test: including
composites that pass the residue filter only weakens the upper
bound. Enumerate all 152 nonzero vectors of total degree <=16
for each Q. Before imposing t>=5 and t=5 mod6 there are six
distinct positive integer values (ten assignment/vector hits):

| (p,r) | Unfiltered t values |
|---|---|
| (13,7) | 2, 3, 9, 18 |
| (13,19) | 3, 68 |
| (13,127) | 3, 146 |
| (97,7) | 2, 18 |

For example F(9)=7*13 and F(68)=13*19^2.
None passes both t>=5 and t=5 mod6, even without primality.
This is a finite degree-prefix observation, not a theorem
that there are no regular sources.

Set z_t=(t+1)/t^2. Since sqrt(F(t))<t+1,

    z_t sqrt(F(t)) < ((t+1)/t)^2 <= 36/25.

Use B=10^6 and x=(isqrt(floor(B^2/p))+1)/B,
y=(isqrt(floor(B^2/r))+1)/B. These rationals strictly dominate
the respective inverse square roots and are less than one.
The remaining sum of z_t is bounded by

    T = (36/25) * [1/((1-x)(1-y))
                    - sum_(i+j<=16) x^i y^j].

For general diagnostic degrees the implementation also includes
the exact z_t of all prefix solutions. The production T covers
all regular residue-two labels >=5; it does not depend on the
search cutoff. Exact rational values are in the arithmetic
record. Approximate values (not used for any comparison) are

| (p,r) | T |
|---|---:|
| (13,7) | 5.68320e-7 |
| (13,19) | 3.79947e-9 |
| (13,127) | 9.96309e-10 |
| (97,7) | 2.07535e-7 |

Every T is strictly between 0 and 10^-6. For a finite actual
collection, expanding the product gives prod(1+z_t)<=1/(1-T)
by domination of each elementary symmetric sum by T^degree.
The sum over exponent vectors is infinite, with a closed
geometric tail. There is no bound on t or on exceptional
exponents. The independent-style test uses the equivalent
closed form for the tail,
(x^18/(1-x)-y^18/(1-y))/(x-y), before multiplication by 36/25.

## 4. Finite replay and coverage

Fix one ordered assignment. Scan prime labels <=300 in
increasing order, omitting the already assigned root labels.
Status 0 is absent, 1 ordinary, 2 high, 3 Euler. Each unassigned
label is absent or ordinary; a residue-two label can also be
high if the high residue-two slot is vacant and at least one
incoming supplier is possible by Section 2. No other
nonordinary label is allowed. The initial known lower/upper
products use I(q^2) for ordinary labels, I(q^4) and q/(q-1)
for high labels, I(p) and p/(p-1) for Euler. All arithmetic
uses integers and Fraction, no floating point.

Maintain a counter of incoming valuations from every assigned
ordinary source, and from the odd part of p+1. Each such
contribution is distinct and mandatory. For a forced label
not yet assigned, the label must be residue one (the only
possible residue-two high source is never forced by these
sums); it cannot belong to Q, whose statuses were fixed.
It is therefore ordinary. Expand it immediately, even if
it exceeds 300, and skip it later in the scan. This is the
main improvement over leaving pending labels unexpanded.

The following tests are necessary conditions.

* U<=2 and incoming at 3 <=2.
* No incoming to an absent label; no incoming multiplicity
  greater than two at any ordinary label.
* The total of assigned and pending ordinary residue-one
  labels is <=2.
* If the two ordinary residue-one slots are occupied by
  assigned or pending labels, strip 3, Q and those two labels
  from F(t) of a pending source. A remaining integer >1 has
  a prime factor outside the allowed support, a contradiction.
  This test does not claim a complete factorization of that
  remainder. If the slots are not full, factor F(t) by exact
  trial division. Closure terminates: at most two ordinary
  residue-one labels can be assigned before stopping.
* The product of lower abundancies must be <=2.

In the upper test, put h=number (0 or1) of assigned high
residue-two labels, u=number of assigned ordinary residue-one
labels, and c(q) the current incoming lower bound at each
such ordinary label. The unprocessed actual labels are
partitioned into disjoint classes:

    high residue-two (<=1-h);
    ordinary residue-one (<=2-u);
    irregular ordinary residue-two (<=4-sum c(q));
    regular ordinary residue-two (the analytic bound).

Each unprocessed irregular source consumes at least one unit
at an ordinary residue-one target; no previously counted
incoming unit comes from such an unprocessed source. The
total target capacity is 2U<=4. After forced closure no
pending labels remain, so the first three classes occupy
at most M=1-h+2-u+4-sum c(q) slots. Assign these M slots the
smallest distinct unprocessed prime labels (excluding any
already assigned), using q/(q-1). This is an upper bound
on the product of the three actual classes by monotonicity.
Artificial padding may overlap potential regular labels, but
the actual classes are disjoint; no actual factor is omitted
or counted twice in the proof. Already assigned regular
sources occur only in the assigned upper product. The
uniform T of Section 3 overbounds the unprocessed regular
class even when some regular labels are already assigned.

If A is the assigned upper product times the finite slot
product, then I(N)<=A/(1-T). Prune exactly when T<1 and
A<2(1-T). Equality is not a contradiction. At the first
unprocessed prime >300, the same upper test is applied; if
it fails, retain the complete nonzero status list and exact
lower and finite upper products. No leaf is eliminated just
for reaching the cutoff. Prime padding failure raises an
error rather than silently reducing the envelope.

The pinned replay yields:

| (p,r) | Nodes | Retained leaves | High residue-two s in retained leaves |
|---|---:|---:|---|
| (13,7) | 241 | 1 | 11 |
| (13,19) | 483 | 2 | 23,29 |
| (13,127) | 419 | 2 | 29,47 |
| (97,7) | 28 | 0 | none |

There are 1171 nodes, not an enumeration of hypothetical N.
All leaves already have a fixed high residue-two label.
For (13,127,47), 107 is additionally ordinary in the retained
leaf. No other ordinary small label beyond the root appears
in the other four leaves. The JSON records each status list
and both exact products, plus the terminal reason counts.
The smaller diagnostic cutoff 100 leaves additional high or
undetermined labels; it is not a certificate. We make no
claim that cutoff 300 or degree 16 is minimal.

## 5. Five high-label exclusions

The following argument excludes each listed high label in its
entire fixed-support branch, regardless of the ordinary labels
of the retained leaf.

For all five rows the high source r has even order modulo s,
and hence cannot contribute. Euler is the only possible
supplier, d=ord_s(p)>1, so d divides e+1 and the exact incoming
budget gives

    b = v_s(p^d-1)+v_s(e+1) = 1+v_s(e+1).

The arithmetic witness verifies both the order and base
valuation. In particular s^3 divides e+1 because b>=4.
The following contradictions need only d|e+1, not the stronger
s-adic condition. Each listed seed is a verified prime divisor
of sigma(p^(d-1)), hence of sigma(p^e). Seeds outside the three
nonordinary labels are ordinary. The arrows are exact ordinary
divisibility witnesses (not necessarily full factorizations).

| p | r | s | d | Seeds and ordinary arrows | Forced ordinary residue-one labels |
|---:|---:|---:|---:|---|---|
|13|7|11|10|30941 -> 157,433,14083|157,433,14083|
|13|19|23|11|419 -> 13537; seed 859|7,859,13537|
|13|19|29|14|22079 -> 6871,70951|7,6871,70951|
|13|127|29|14|22079 -> 6871,70951|7,19,6871,70951|
|13|127|47|46|seed 1381|7,19,1381|

Each row forces at least three distinct ordinary residue-one
labels, contradicting U<=2. All seed and target primality
checks are exact trial division; the largest is 70951. The
seed divisibility checks evaluate only the small fixed-index
geometric sums, never the unknown exceptional exponents.
For example 30941 divides Phi_5(13), 419 and859 divide
Phi_11(13), 22079 divides Phi_14(13), and 1381 divides
Phi_23(13); verifying divisibility of sigma(p^(d-1)) is enough.
The proof does not assume completeness of any cyclotomic
factorization. No primitive-divisor theorem is required.

The arithmetic verifier first regenerates all leaves and checks
every exclusion witness. It then matches the high label of
each retained leaf against the verified exclusions. Removing
a witness produces an explicit unresolved leaf rather than
a silently shortened search. There are zero unresolved leaves
after matching, proving the proposition of Section 1 subject
to the logical coverage argument. No new typed-model row is
installed: the existing certificate gate and prior APIs
remain unchanged. The arithmetic record is not a generic LP
certificate or an authenticated theorem.

## 6. Secondary paper deductions (not complete exclusions)

### Case C, k=3

Let A0={13,61,97} and B0={7,19,127}. Each must intersect
the nonordinary support, as in M7b.3b.2. B0 consists of
primes 3 mod4, so none can be Euler. If Euler is outside
A0, the two high primes must consist of one member of each
triple (nine unordered support pairs, without a bound on the
Euler label). Otherwise Euler is 13,61 or97.

If p=61, p+1 forces 31. If 31 and331 are both ordinary,
F(31)=3*331 and F(331)=3*7*5233 imply a contradiction:
if 13 is ordinary it is already a third ordinary residue-one
label; if 13 is high, the other high must lie in B0, so 5233
is ordinary, again a third label. Consequently one of 31 and
331 is high, with the other high in B0, and 13 is ordinary.
If 31 is high, the other high is 7 or19 (127 would force
ordinary 7 and19, in addition to ordinary13). If 331 is high,
31 is ordinary, using the two slots with 13, and 7 must be
high. The (31,19) pair forces ordinary 7 and gives

    I(3^2) I(13^2) I(61) I(31^4) I(7^2) I(19^4)
       = 262550300210/130162330753 > 2.

Thus p=61 leaves only high pairs {31,7} or {331,7}.
The other Euler assignments and an arbitrary third label
when p=13 or97 have not been closed. This is a partial
finite disjunction, not a complete bound on Q.

### Case B

Here 5^a is high, 7 is absent, and the other high r and
Euler p are residue one. The chain 13->61->97 implies
Q={p,r} meets A0. Euler cannot be 13 or97, since their
p+1 forces 7. Euler 61 forces 31; if 31 is ordinary it
forces 331, and if 331 is ordinary it forces 7. Thus r
would be 31 or331, and 13 would be ordinary. Exactly the
lower products already computed in M7b.3b.2 apply, now
without the assumption 3|a+1:

    I(3^2) I(5^4) I(13^2) I(61) I(31^4)
        = 298124882/145231125 > 2;
    I(3^2) I(5^4) I(13^2) I(61) I(31^2) I(331^4)
        = 3761292034082/1826833809125 > 2.

Hence p is outside A0 and r belongs to A0. If r=97,
13 and61 are ordinary, and even without the Euler factor,

    I(3^2) I(5^4) I(13^2) I(61^2) I(97^4)
        = 69861591041/34795658125 > 2.

Consequently r is 13 or61. Retain gcd(a+1,15)=1 and the
prior exact incoming 5-adic budget. For clarity, writing c
for the exponent at r,

    a = [r=1 mod5] v5(c+1) + V(p,e),

where V is v5(e+1) for p=1 mod5, v5(p+1)+v5(e+1)
for p=-1 mod5, and zero otherwise. In particular r=13
cannot contribute, so Euler must be 1 or -1 mod5, and
supplies the entire budget a. For r=61 the contribution
from that high source remains possible. No upper bound on
the exceptional exponent follows. Both residual cases are
open; no global Case B exclusion is claimed.

These deductions are paper proofs from exact small
factorizations and rational products. The author-written
test_secondary_paper_proof_arithmetic independently checks
their numerical premises. They are deliberately not new
branches of the production Case C k=2 record.

## 7. Verification and literature

Implementation:
sigmagraph/restricted_h2_residue_one.py. The JSON record is
notes/m7b-3b-3-arithmetic-record.json. Run

    python -m sigmagraph.restricted_h2_residue_one
    python -m pytest tests/test_restricted_h2_residue_one.py -q
    python -m pytest -q

All 18 new author-written tests passed in a standalone local
Python 3.13.5 run. They independently check the prefix by
total degree, exact closed-form tail, incoming order eligibility
by geometric sums over an index period, five witnesses by
direct evaluation, small factorizations, leaf products, pinned
counts, secondary products and negative record/witness tests.
They are not a second independent implementation of the whole
finite search; that is requested of the referee. Exploratory
SymPy factorizations were used only to discover witnesses.
Production and the new test file use exact standard-library
arithmetic. The local clone failed DNS, so the integrated suite
and Python 3.10/3.12 results must be checked in existing CI.
Do not infer a pass from the preceding PR or the standalone run.

Independent review subsequently reproduced all 1171 nodes,
the five retained leaves, exact products, geometric envelopes
and witness exclusions. The referee reported 1535 passed,
1 skipped on Python 3.10.20, 3.12.3 and 3.13.18 locally
(including 93 independent tests). GitHub Actions run
[52008339669](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/52008339669)
succeeded on Python 3.10 and 3.12 for the reviewed original
head 4bb157e5b47e3987cd79199a25afc6b453a56d45. These are
not results for the post-review revision. See
[m7b-3b-3-referee-response.md](m7b-3b-3-referee-response.md)
for the minor revisions, including runtime parameter consistency
and reproducible JSON key order.

The reviewed project foundations are Draft 19, companion
Draft 2, and M7b.1 through M7b.3b.2. The order/capacity
lemmas and disjoint geometric-tail technique are consistent
with M7b.3a/3b. The preceding literature review discusses
Ochem--Zelinsky (arXiv:2607.19746v1), Ochem--Rao (Math. Comp.
2012), Fletcher--Nielsen--Ochem (Math. Comp. 2012),
Clayton--Hansen (Integers 23, A79, 2023), and Petrosian
(DOI 10.5281/zenodo.24730894). No additional numerical
bounds or results from those works are imported here.

Nazarov, On the Number of Prime Divisors with High Even
Exponents in Odd Perfect Numbers (15 December 2026),
[DOI 10.5281/zenodo.25257677](https://doi.org/10.5281/zenodo.25257677),
[aiXiv listing](https://aixiv.online/abs/2612.05849),
reports h>=3 for v3(N)=2,4,6. The abstract remains accessible
but the DOI, Zenodo record, API and named PDF download were
not retrievable; no supplement was obtained. The public
listing reports outstanding consolidated replay and review.
No Nazarov claim or computation is used. No priority claim
is made, and this is not a reproduction of that manuscript.

Remaining work: Case B with r=13 or61 and Case C k=3
as described in Section 6. v3(N)>=8 remains open in the
project. No M7c or M8 work is begun.
