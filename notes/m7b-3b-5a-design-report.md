# M7b.3b.5a — Case C, k=3: fixed-support exclusions

26 December 2026. Editor: David Joyner. Mathematical/programming
author: ChatGPT. Base: merged PR #20, 1d14ea4640a33d8ff98f776a427552c25f559b83.
Proposed for independent referee review. This is a partial research
increment of M7b.3b.5, not the complete f=2 exclusion.

## 1. Result and scope

Under the reviewed Case C reductions (H=2, v3(N)=2, 5 absent,
7 present, and all three nonordinary prime labels residue one modulo 3),
write p^e for the Euler component, r^a and s^b for the high
nonspecial components. Then:

* p=61 is impossible.
* p=97 is impossible if either high label is 19 or127.
* If p is outside {13,61,97}, the high pair cannot be any of
  {61,127}, {97,19}, {97,127}.

The first two assertions use eight fixed-support exact searches;
the third is an elementary paper deduction. No upper bound on the
exceptional exponents or on the possible ordinary labels is assumed.
The residual disjunction in Section 6 remains open.

The earlier reduction uses Nielsen's omega(N)>=10, the reviewed
classical prime-power exclusions (M7a/M7b.1), M7b.3b, M7b.3b.2
and the Case C label reduction in M7b.3b.3. The new reasoning
conditional on Case C uses only Euler form, closure, LTE, exact
valuation balance and rational arithmetic. The five recorded premises
are explicit; no new literature theorem is invoked, and no Nazarov
or Singh result is used. No new typed-model row or change to a
previous certificate API is proposed.

## 2. Paper reductions and exhaustive assignment list

Let A0={13,61,97}, B0={7,19,127}, Q={p,r,s}, and U be the
number of ordinary residue-one prime labels. Ordinary always means
exponent exactly two. F(t)=t^2+t+1 and I(n)=sigma(n)/n.
All primes in Q are 1 mod3, with p=1 mod4. The high exponents
a,b are even >=4 and e=1 mod4. Exact incoming balance at 3
and LTE give

    2 = U + v3(e+1) + v3(a+1) + v3(b+1).

In particular U<=2. Every prime divisor of F(t) other than 3
is 1 mod3, and v3(F(t)) is one for t=1 mod3, zero otherwise.
The following exact factorizations are used:

    F(3)=13, F(13)=3*61, F(61)=3*13*97;
    F(7)=3*19, F(19)=3*127;
    F(31)=3*331, F(331)=3*7*5233.

Both triples A0 and B0 meet Q: if all three members of either
were ordinary, the forced chain starting from 3^2 or the
mandatory 7 would give at least three ordinary residue-one
labels. Since B0 consists of primes 3 mod4, none is Euler.
Thus if p is outside A0 the high labels comprise one member
of each triple. If p is in A0, it is 13,61 or97.

### 2.1. Euler 61

Reconstruct the M7b.3b.3 Section 6 deduction. Since 62=2*31,
31 must divide N. If 31 and331 are both ordinary, they use
both slots. If 13 is ordinary this is already a contradiction.
If 13 is high, the other high must belong to B0, so 5233,
forced by F(331), is ordinary, again a third slot.
Thus one of 31 and331 is high and the other high lies in B0.
In particular 13 is ordinary.

If 31 is high, the other high cannot be 127 (ordinary 7 and19
would join ordinary13). If it is 19, 7 is ordinary and the
strict lower bound

    I(3^2) I(13^2) I(61) I(31^4) I(7^2) I(19^4)
      = 262550300210/130162330753 > 2

excludes it. If 331 is high, 31 is ordinary and together
with 13 fills the two slots; 7 must be high. Therefore the
only remaining assignments for p=61 are (r,s)=(7,31),(7,331).

### 2.2. Euler 97

Here p+1=98=2*7^2. If 19 is high and the other high is
outside {7,13,61}, then 7 and13 are ordinary, and F(13)
forces ordinary61, violating U<=2. Hence the other high
belongs to {7,13,61}.

If 127 is high and the other high is outside {7,13,19},
then 7 and13 are ordinary, and F(7) forces ordinary19,
again a contradiction. Hence the other high belongs to
{7,13,19}.

Taking the union gives five distinct unordered pairs requiring
search: {7,19}, {13,19}, {19,61}, {7,127}, {13,127}.
The pair {19,127} is already excluded on paper by the first
disjunction: 7 and13 would be ordinary and F(13) would force
ordinary61, a third ordinary residue-one label. We retain
(97,19,127) as a redundant one-node regression check. Thus
seven of the eight fixed-support searches are needed by the
stated reductions; the eighth is a redundant check.
The remaining p=97 case has 7 high (by the B0 intersection)
and neither 19 nor127 high. The second high label is not
bounded by this argument.

### 2.3. Euler outside A0

The nine pairs A0 x B0 include three immediate exclusions:

| High labels | Forced ordinary residue-one labels |
|---|---|
| 61,127 | 7,13,19 |
| 97,19 | 7,13,61 |
| 97,127 | 7,13,19 |

The seeds 7 and13 are forced and ordinary in each of the
three listed pairs; expanding F(7) or F(13) supplies
the third label. None can be Euler (p outside both triples).
The remaining six pairs are recorded in Section 6.

## 3. Fixed-support regular-source envelope

For any fixed ordered Q=(p,r,s), partition all unprocessed
ordinary residue-two labels into regular and irregular.
Regular means F(t) supported on Q. Since t=2 mod3,
3 is not a factor of F(t), so the regular sources obey

    F(t)=p^i r^j s^k, i,j,k>=0, i+j+k>=1.

Every vector gives at most one positive t by strict
monotonicity of F. For t>=11 put z_t=(t+1)/t^2,
so I(t^2)=1+z_t. Since sqrt(F(t))<t+1,

    z_t sqrt(F(t)) < ((t+1)/t)^2 <= 144/121.

Put B=10^6 and x_q=(isqrt(floor(B^2/q))+1)/B. Then
0<x_q<1 and x_q>1/sqrt(q). The finite prefix consists
of the 968 nonzero vectors of total degree <=16.
For each, solve the quadratic exactly via the discriminant.
Retain t>=11 with t=5 mod6 and t not divisible by5.
The threshold excludes the absent prime 5; the divisibility
filter excludes proper multiples of5 because they are composite,
not because 5 is absent. For example F(35)=13*97, and 35
would pass the threshold and residue filter but is composite.
No full primality test is required at this point: including
other composites weakens the upper bound.

The two admissible prefix solutions across the eight
assignments are F(11)=7*19 for Q=(97,7,19) and
F(2819)=19^4*61 for Q=(97,19,61).
The latter is beyond the label cutoff and is included.
The infinite remainder of the sum of z_t is bounded by

    T_tail = (144/121) *
      [ 1/prod_(q in Q)(1-x_q)
        - sum_(i+j+k<=16) x_p^i*x_r^j*x_s^k ].

All eight exact T_tail values are strictly between zero
and 10^-6. For a node, add z_t for each prefix solution
not already assigned a status. An assigned present source
is included in its own abundance; an assigned absent source
cannot occur. The infinite tail is never shortened by
the label cutoff. Write T for this node's upper bound
on the sum of z_t over the remaining regular sources.

For a finite actual collection the product of 1+z_t is
<=1/(1-T) whenever 0<=T<1: each elementary symmetric
sum of degree d is at most T^d. This is a rigorous infinite
envelope, not a claim that there are only two regular
sources in these configurations.

## 4. Fixed-support finite replay and coverage

For each assignment, mark 3 ordinary, 5 absent, 7 present,
p Euler and r,s high. The status of 7 is high if in Q,
ordinary otherwise. Initialize the incoming counter with
all factors of F(3), the odd factors of p+1 (including
multiplicities), and F(7) if 7 is ordinary. In these
assignments p+1 has odd factors only residue one.

Scan primes >=11 in increasing order up to 500, excluding
the fixed nonordinary labels. A not yet assigned label
is either absent or ordinary. On assigning an ordinary
source add all prime factors of F(t) with multiplicities.
At each node force all pending labels in the counter
not yet assigned, expanding their divisor sums immediately,
even beyond 500. These labels are residue one and outside
Q, hence ordinary. A contradiction is reached if:

* assigned plus pending ordinary residue-one labels exceed
  two, or known incoming valuation at 3 exceeds two;
* an absent label has positive incoming valuation, or an
  ordinary label's known incoming valuation exceeds two;
* once the two ordinary residue-one labels are known
  (including pending), a pending source's F(t), after
  stripping 3 and all allowed residue-one labels, has
  remainder >1; this is a forbidden prime factor;
* the product of minimum assigned abundancies exceeds two.

With fewer than two assigned/pending ordinary residue-one
labels, factor pending F(t) completely by exact trial
division. Closure terminates: each new pending label
is residue one and only two such ordinary labels are
allowed. There is no truncation of factorization.

Let O be the assigned ordinary residue-one labels,
and c(q) the known incoming valuation. The actual
unprocessed labels are partitioned disjointly into
ordinary residue-one (at most 2-|O|), irregular ordinary
residue-two (at most 4-sum_(q in O)c(q)), and regular
ordinary residue-two. Indeed, an irregular source consumes
at least one valuation unit at an ordinary residue-one
target; total capacity is 2U<=4, and known incoming
contributions do not include any unprocessed source.
Thus the first two classes together have at most

    M=2-|O|+4-sum_(q in O)c(q)

slots. Assign these slots the smallest distinct unprocessed
primes, using q/(q-1) for each. Multiply by the exact
assigned ordinary factors and upper factors q/(q-1) for
all nonordinary labels, giving A. This bounds the product
of those actual classes and the assigned labels, by
monotonicity of q/(q-1). Padding is artificial and can
overlap potential regular labels; the actual classes are
disjoint. All mandatory assigned labels are excluded
from padding. Insufficient padding raises an error rather
than reducing the bound.

Prune only if 0<=T<1 and A<2*(1-T), since I(N)<=A/(1-T).
The independent referee also verified that all eight searches
close with up to four additional artificial padding slots.
The pinned slot formula is unchanged; the sensitivity check
does not assert that the bound is optimal.
Equality is not pruned. Minimum assigned abundancies use
I(q^2), I(q^4), I(q) for ordinary, high and Euler labels,
respectively. The first prime beyond the cutoff triggers
the same tests; if no contradiction, the complete nonzero
status list and exact products are retained as an open leaf.
This proves exhaustive coverage for each fixed support,
including all labels beyond the cutoff and unbounded high
exponents. There is no assumed bound on N.

## 5. Exact replay results

| p | r | s | Nodes | Open leaves |
|---:|---:|---:|---:|---:|
| 61 | 7 | 31 | 51 | 0 |
| 61 | 7 | 331 | 19 | 0 |
| 97 | 7 | 19 | 35 | 0 |
| 97 | 13 | 19 | 69 | 0 |
| 97 | 19 | 61 | 29 | 0 |
| 97 | 7 | 127 | 5 | 0 |
| 97 | 13 | 127 | 17 | 0 |
| 97 | 19 | 127 | 1 | 0 |
| Total | | | 226 | 0 |

The canonical arithmetic record contains all terminal
reason counts, exact tails, prefix solutions, open leaves,
paper-reduction facts, residual disjunction, and a digest
of each deterministic terminal transcript (including
status, counter, and applicable arithmetic witness).
The digest is a reproducibility check, not an authentication
of the theorem. The verifier regenerates the record and
requires explicit acceptance of all prior premises. It
rejects a record claiming complete Case C exclusion. The
verifier independently pins the eight fixed-support tuples,
the three excluded outside-Euler high pairs, and both triples
A0 and B0, in addition to LIMIT, DEGREE and GRID. A self-consistent
record regenerated with a shortened or altered support list
is not accepted.

A diagnostic cutoff of 11 retains open leaves (seven of
the eight assignments); no mathematical implication is
drawn from failure of a weaker envelope. Production
parameters are pinned, not claimed minimal.

The module and 19 author-written tests passed together
in a standalone local Python 3.13.5 run before review. The tests include
a second enumeration of the prefix by total degree with
bisection rather than the discriminant, exact geometric
tails, paper arithmetic, terminal counts, canonical JSON,
scope and premise mutations and cutoff sensitivity.
A separate exploratory SymPy implementation also reproduced
all eight node counts. The production module and tests
do not use SymPy. A full local integrated suite was not
run; the repository clone was unavailable in the author
container. The independent referee reproduced all eight searches,
exact terminal witnesses, transcript digests, and canonical JSON,
and reported 1730 passed, 1 skipped, 0 failed on each of Python
3.10.20, 3.12.3 and 3.13.18 (including 87 independent tests).
GitHub Actions run 52020331202 completed successfully on Python
3.10 and 3.12 for reviewed head e6cd00a5fe02b1525262e554217ca55f5dedb067.
These results refer to the reviewed head and the referee's local
suite, not to the subsequent revised head. See the
[referee response](m7b-3b-5a-referee-response.md) for revisions.
The committed referee suite includes the strengthened structural
negative regression; the author test parametrization uses a list
rather than a bare zip.

Reproduction commands:

    python -m sigmagraph.restricted_h2_case_c_three
    python -m pytest tests/test_restricted_h2_case_c_three.py -q
    python -m pytest -q

## 6. Residual disjunction and next research increment

The following remain unresolved (not presumed realizable):

1. Euler p=13: at least one high label in {7,19,127};
   the other high label is unknown.
2. Euler p=97: one high label 7, the other distinct from
   7,19,97,127, residue one modulo 3.
3. Euler p outside {13,61,97}: high pair in
   {(13,7),(13,19),(13,127),(61,7),(61,19),(97,7)};
   the Euler label is unknown, residue one modulo 12.

These exhaust the remaining Case C k=3 support possibilities.
They are not finite lists of all possible nonordinary labels.
A suggested next increment (M7b.3b.5b) adapts the M7b.3b.4
unknown-support envelope and ordinary-seed closure to the
three-label support, taking care of first closures that
remain open (regular ordinary sources can have all their
targets in the known high/Euler support). No open seed may
be discarded. Finite candidate disjunctions must be backed
by an all-large envelope, forced closure, or other rigorous
coverage argument.

The broader objective H=2 implies v3(N)>=8 is not yet proved.
No M7b.4/M7c/M8 work is begun. No novelty or priority claim.
