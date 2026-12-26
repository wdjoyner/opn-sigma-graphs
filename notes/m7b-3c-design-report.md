# M7b.3c — The exceptional-3 branch with v3(N)=6

Date: 26 December 2026. Editor: David Joyner. Author: ChatGPT.
Base: merged PR #16, 0e83d6c774b95059c1d4fc37d952a49fc5fe57c1.
Proposed for independent mathematical and computational review.

## 1. Result and dependencies

Assume an odd perfect number N with exactly two nonspecial exponents
at least four (H=2) and f=v3(N)=6. Let p^e be the Euler component,
r^a the high nonspecial component other than 3^6, and Q the set
of nonordinary residue-one primes, k=|Q|. Thus Q is a subset of
{p,r}, and k is 0,1,2. Use F(s)=s^2+s+1 and I(n)=sigma(n)/n.

We propose a complete exclusion of this f=6 configuration:

* k=0: already excluded in independently reviewed M7b.3a.
* k=1: elementary forced-label closure plus the reviewed classical
  M7b.1 bound R<=2 on regular ordinary sources; exact finite
  divisibility witnesses and a rational abundancy envelope.
* k=2: finite support disjunction, forced-label closure, and the
  M7b.3b regular residue-two geometric tail. No Nielsen, Nagell,
  Beukers–Schlickewei or other imported source-count theorem.

The k=1 result is explicitly conditional on acceptance of the
classical small-support result. Nielsen is unnecessary throughout.
We reuse the exact valuation and chain lemmas of M7b.3a and the
reviewed tail lemma of M7b.3b; those are not new external imports.
There is no bound on N or on high/Euler exponents, and no numerical
LP inference. The f=2 remaining branches are unchanged. No M7c
or M8 work is started. No publication-priority claim is made.

## 2. Common ingredients

The exact 3-adic budget is

    6 = U + [r=1 mod 3] v3(a+1) + v3(e+1)
          + [p=2 mod 3] v3(p+1).

Here U counts ordinary primes congruent to 1 modulo 3 (not 3).
Therefore U<=6, or U<=5 when Euler is residue two. Every ordinary
source s has only residue-one non-3 prime factors in F(s).
The identity sigma(3^6)=1093 forces 1093 into the support.

For reference, M7b.3a proved by closure:

    B = {1093,398581,1621,32668561},
    Q intersects {1093,398581} when k=1,
    Q intersects B when k=2.

Indeed, if the initial 1093 and 398581 are ordinary, they force
the two remaining labels of B. The two expansions at 1621 and
32668561 force respectively the distinct sets {7,13,9631} and
{7,13,1693,2309087647}. All are residue one. When all four of B
are ordinary, the nine distinct labels in the union imply
U>=7 if k<=2. These two full factor sets are the exact
factorizations from M7b.3a (checked by chain_label_requirements),
not the partial witness table of Section 3, which records only 7
at 1621 and 32668561. For k=1, if both initial labels are ordinary,
the second expansion forces eight labels unless 32668561 is
nonordinary. If it is the sole eligible prime, the first
expansion forces seven labels; 7 must be ordinary and forces
the new label 19, again U>=7. Thus the two stated disjunctions
require only exact prime divisibility and the 3-adic budget.

The M7b.1 capacity lemma counts regular ordinary sources R
(those with every non-3 target in Q); X<=2U+R, where X counts
all ordinary primes. For k=1 the previously reviewed classical
prime-power exclusions give R<=2. For k=2 no such bound is
used: every irregular residue-two source consumes at least one
unit of incoming capacity of ordinary residue-one targets;
there are at most 2U<=12 such sources. Thus ordinary residue-one
and irregular residue-two labels together occupy at most 3U<=18
distinct slots. Regular residue-two sources are handled by the
analytic product estimate, not a count bound.

## 3. A finite divisibility-witness graph

The module contains 90 ordinary-source entries, each recording a
nonempty subset of distinct prime factors of F(s) other than 3,
and 38 Euler-source entries recording selected odd non-3 prime
divisors of p+1. They are PARTIAL factorizations, not claims of
complete factorization; omission only weakens the closure.
All sources and targets are checked prime by exact trial division
and all edges by modular arithmetic. In the Euler table every
source is 1 mod 12. All ordinary targets are 1 mod 3. The largest
label used is 3737657091169. In particular, the difficult
chain from 97 can use the single witness

    97 -> 3169 -> 3348577 -> 3737657091169 -> 181,

where the last arrow is merely a congruence (not a factorization
of the enormous divisor sum). From 181, 79 and 139 are forced.
No large integer factoring is needed to verify any of these edges.

For fixed eligible Q, any present non-3 label outside Q with
residue one is ordinary; a residue-two present label is also
ordinary when k=2. A finite closure starts with known present
labels, expands only sources known ordinary using those edges,
and never expands an eligible nonordinary source by F(s).
A contradiction occurs if a forbidden label is forced or the
number of distinct ordinary residue-one labels exceeds U's cap.
If the witness graph is exhausted without contradiction, the
branch is unresolved, never excluded on that account. This
algorithm is monotone in the actual forced support. The fixed
witness graph and complete replay summary are in the module and
JSON record, so no oracle factorization is a hidden premise.

## 4. Complete k=1 exclusion

The unique q in Q is 1093 or 398581. If q=398581 the initial
1093 must be ordinary.

### 4.1. If q is Euler

If q=1093, its p+1 forces 547 ordinary. The witness graph
forces the seven ordinary residue-one labels

    {7,19,67,127,163,547,613}.

If q=398581, its p+1 forces 19 ordinary. Together with 1093
ordinary, the witness graph forces the seven ordinary labels

    {19,31,127,313,1009,1093,5419}.

In each case U>=7 contradicts U<=6. This proof needs no
classical source-count result.

### 4.2. If q is high nonspecial

Then p=2 mod 3, U<=5 and X<=2U+R<=12. Suppose some ordinary
prime s<=200 is present. There are exactly 44 prime labels
5<=s<=200. For each q in {1093,398581} and each such s the
partial witness closure from s (also 1093 if q=398581) forces
at least six DISTINCT ordinary residue-one labels other than q.
The record stores all 88 resulting closures. This is a finite
proof by witnesses, not a search over exponents. Consequently
all ordinary primes are >200.

Let t_1,...,t_12 be the first twelve primes >200:

    211,223,227,229,233,239,241,251,257,263,269,271.

By monotonicity of q/(q-1), the actual ordinary component has
abundancy at most product_i t_i/(t_i-1). If fewer than twelve
ordinary labels occur, padding by additional factors >1 remains
an upper bound. The high and Euler components are bounded by
q/(q-1) and 5/4 respectively. The actual components are disjoint;
artificial padding may overlap a nonordinary label and merely
weakens the product bound. Thus

    I(N) <= (1093/729) * q/(q-1) * (5/4)
                  * product_i t_i/(t_i-1) < 2

for each possible q. Exact fractions in the record are
approximately 1.97166 and 1.96986. The comparison uses exact
rational arithmetic; the displayed decimals are explanatory.
This excludes the remaining k=1 branches conditional on R<=2.

### Referee margin and sensitivity

The installed proof retains the reviewed R<=2 premise, so X<=12.
The referee observed that the same closure up to 200 and product
argument would also work with any established bound R<=6, giving
X<=16. Independently recomputing the exact rational products gives
the following values (rounded solely for display):

| Ordinary-label cutoff | Slots | q=1093 | q=398581 |
|---:|---:|---:|---:|
| 200 | 12 | 1.971661 | 1.969862 |
| 200 | 16 | 1.999739 | 1.997915 |
| 200 | 17 | 2.006274 | 2.004444 |
| 150 | 12 | 2.006761 | 2.004930 |

Thus 16 slots suffice but 17 do not with this envelope, and the
weaker cutoff 150 does not close even with 12 slots. This does not
establish that 200 is the least successful cutoff. The original
12-slot proof has a margin from 2 of about 0.02834 or 0.03014.
The referee also reports finding only 1093 among regular sources
with sole support 398581 when checking powers through j<40.
That bounded observation is not an exhaustive source-count proof
and is not used to remove the classical import. No production
premise, witness, or record is changed by these diagnostics.

## 5. k=2: excluding 5

Here both Euler and high r are residue one. Consequently
5, if present, is ordinary; 7, if present, is not Euler.
The lower product

    I(3^6) I(5) I(7^2) = 41534/19845 > 2

excludes simultaneous presence of 5 and 7. Suppose 5 is
ordinary. Then 31 is forced; if 31 and 331 are both ordinary,
31 forces 331 and 331 forces 7. At least one of 31 or331
is nonordinary. Both are 3 mod 4, hence that label is high.
The other eligible nonordinary prime is Euler and belongs to
the disjoint B (Section 2).

* Euler 1093: its p+1 forces 547 ordinary; F(547) forces 163
  ordinary, and F(163) forces 7.
* Euler 398581: p+1 forces 17 and 19. Both are ordinary
  (neither is one of the two eligible labels), and
  I(3^6)I(5^2)I(17^2)I(19^2)=1321064287/633798675>2.
* Euler 1621: 1093 and398581 ordinary force 32668561 ordinary,
  whose F forces 7.
* Euler 32668561: 1093 and398581 ordinary force 1621 ordinary,
  whose F forces 7.

This covers both high-label choices in each case. Therefore
5 is absent. This elementary argument uses no imported theorem.

## 6. k=2: excluding 7

Suppose 7 is present. Set C={7,19,127,5419,31,313,1009}.
If Q is disjoint from C then all seven labels are ordinary:
7 forces 19, then 127, then 5419, then 31,313,1009.
This violates U<=6. Since B and C are disjoint and Q has
two elements meeting both, Q consists of one from each.
Every label in B is 1 mod 12; in C only 313 and1009 are
1 mod 4. Euler cannot be 1009 since 5 divides 1010=p+1.
Thus there are 4*7+4=32 ordered (Euler,high) assignments.
For each, start the witness closure from {1093,7} and the
recorded odd divisors of the Euler label plus one. All
32 close, by exceeding U<=6 or forcing 5. The replay does
not require all of p+1 or F(s) to be factored. Therefore 7
is absent too.

## 7. k=2: ordinary small-label disjunction

After Sections 5–6, both 5 and 7 are absent. There are 42
remaining candidate ordinary prime labels s in [11,200].
For every s, pick each possible q in B (one actual eligible
prime lies there). Run the closure from {1093,s} treating
only q as nonordinary, stopping if 5/7 is forced or more
than six residue-one labels outside q are seen.

All 42*4=168 first closures contradict these relaxed
assumptions. This is NOT yet an exclusion for k=2: a second
eligible prime t might interrupt the closure. But if t were
outside the final seen set, every expansion used in the
first proof would be genuinely ordinary and its contradiction
would apply. Therefore t must be in that finite seen set.
It is residue one, distinct from q, not s (assumed ordinary),
and not 5 or 7 (absent). This gives a finite, exhaustive
candidate list for t, including labels larger than 200.
There is no claim that the actual support is bounded by 200.

For each t, enumerate both possible assignments of p and r
to {q,t}, discarding Euler choices not 1 mod 4. Start the
fixed-support closure from {1093,s,p,r} and the Euler witnesses.
A branch closes only by forcing 5 or 7 or by >6 distinct
ordinary residue-one labels. Exactly 1236 ordered assignments
are checked (repeated assignments across different s or q are
allowed). There are no unresolved first closures, and exactly
four relaxed assignments remain after the second closure:

| Ordinary seed s | Euler p | High r |
|---:|---:|---:|
| 13 | 3348577 | 1093 |
| 61 | 3348577 | 1093 |
| 97 | 3348577 | 1093 |
| 97 | 3348577 | 398581 |

The graph is a fixed finite set of modular witnesses; no
primality or factoring heuristic is used in replay. These
are necessary disjunctions, not feasible OPN examples.
In particular, if any ordinary prime <=200 exists, every
such prime is one of 13,61,97, p=3348577 and r>=1093.

## 8. k=2: final disjoint abundancy envelopes

Divide ordinary labels >200 into (i) ordinary residue-one
or irregular residue-two, at most 18 distinct labels by
Section 2, and (ii) regular residue-two. Treat any small
ordinary factors separately. The first 18 primes >200 are

    211,223,227,229,233,239,241,251,257,263,269,271,
    277,281,283,293,307,311.

Write P for the product of t/(t-1) over these 18 labels.
By monotonicity it dominates the class (i) product. Using
all 18 slots even if small ordinary labels are present
weakens the bound and avoids needing a sharper count.
Actual ordinary and nonordinary labels are disjoint.

For class (ii), every regular residue-two source u>=211
has F(u)=q1^i q2^j, i+j>=1. For fixed actual Q at most one
u occurs per vector, and the M7b.3b lemma bounds the sum
of z_u=(u+1)/u^2 by T(211; b1,b2) where sorted lower labels
b_i<=q_i. Both labels are treated as unknown even when
the case specifies one exactly. Explicitly put
Bgrid=10^6, D=10, rho_i=(isqrt(floor(Bgrid^2/b_i))+1)/Bgrid,
C0=(212/211)^2, z0=212/211^2. Then

    T = sum_{1<=i+j<=D} min(z0,C0*rho1^i*rho2^j)
        + C0*[1/((1-rho1)(1-rho2))
                - sum_{0<=i+j<=D} rho1^i*rho2^j].

All rho_i strictly dominate 1/sqrt(q_i), and the second
term covers arbitrarily high degrees and prime labels.
The regular product is <=1/(1-T) if T<1.

Case (a): no ordinary prime <=200. Sorted eligible labels
are bounded below by (13,1093), since 5,7 absent and
Q intersects B. Hence

    A0 = I(3^6)*(13/12)*(1093/1092)*P,
    T0 = T(211;13,1093).

Case (b): some ordinary prime <=200. Section 7 gives
p=3348577, r>=1093, and only 13,61,97 can be small ordinary
labels. Including all three possible small factors yields

    A1 = I(3^6)*(1093/1092)*(3348577/3348576)*P
                * I(13^2)*I(61^2)*I(97^2),
    T1 = T(211;1093,3348577).

The actual regular and finite-slot classes are disjoint;
the two upper bounds may independently use artificial
padding which does not purport to be realizable. No actual
factor is omitted. Exact arithmetic yields T_i<1 and
A_i<2(1-T_i) in both cases. For orientation only:

| Case | A | T | A/(1-T) |
|---|---:|---:|---:|
| No small ordinary | 1.744380 | 0.035432 | 1.808457 |
| Some small ordinary | 1.791102 | 0.006284 | 1.802428 |

The two bounds are approximately 9.58% and 9.88% below 2,
respectively. This is slack in these particular upper envelopes,
not a bound on the proximity of any actual odd perfect number.

Hence I(N)<2 in every k=2 configuration, a contradiction.
This completes the proposed f=6 result when combined with
the k=0 and k=1 exclusions.

## 9. Implementation, scope and verification

The optional build_six_model retains all M7b.3a rows and
columns. For k=1 it installs 0>=1 only after arithmetic
verification, requiring acceptance of the k=1 proof and
the classical R<=2 import. For k=2 it adds the singleton-5
absence equality and the final 0>=1 row, with distinct
arithmetic-proof identifiers; neither needs Nielsen or
classical acceptance. The absence equality is vacuous on
the default coarse partition. No new row is added for
k=0 or unspecified k; M7b.3a k=0 already records the
elementary contradiction. Thus a complete mathematical
case split is not represented as a single unconditional
LP row. Single-row certificates take the verified
arithmetic theorems as premises, not LP derivations from
earlier rows. The metadata gate is not authentication: it checks the
required assumption subset, row identifiers and scope and the stated
linear combination. It does not authenticate every field against
the canonical model. In particular, extra hypotheses outside the
accepted set (even a contradictory slice) need not be rejected;
a modified relation can also pass if the resulting submitted linear
combination still verifies. Such records must not be treated as
certificates of the canonical arithmetic theorem. The referee
confirmed these limitations; the gate semantics are unchanged.

The source module stores only partial divisibility witnesses.
The JSON contains the exact 88 small-label closures, two
Euler closures, the count of 32 seven branches and 1236
small-label assignments, four relaxed survivors, and rational
envelopes. The verifier regenerates all rather than trusting
recorded counts. Independent tests use SymPy primality and
factorization, alternative graph traversal, full closure
with p+1 factored independently, and rational tail
reconstruction.

Local standalone Python calculations checked the modular
witnesses, replayed the finite graph and evaluated exact
Fractions; an additional frozen-table JavaScript replay
matched the recorded finite counts. The reviewed head d81e13d4bdd2e35ba00df010f72024dff9b75d8c
passed 1364 tests with one skipped and zero failures on both
Python 3.10 and 3.12 in [CI run 51993164079](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51993164079).
Claude independently reported the same counts on Python 3.13.18,
confirmed both exact envelopes and all finite closure results,
and recommended acceptance with minor revisions. The revised
suite adds margin diagnostics and a lower bound on the number of
un-truncated ordered assignments; its CI status is separate. The editor supplied the referee's original
39-test file, now included verbatim as test_restricted_h2_six_referee.py.
The final combined suite is submitted to CI; see the author response
for verification details.
Reproduction:

    python -m sigmagraph.restricted_h2_six
    python -m pytest tests/test_restricted_h2_six.py -q
    python -m pytest -q

## 10. Literature and limits

The method builds on the reviewed M7b.1 classical
small-support lemma, M7b.3a chain disjunctions and
M7b.3b finite/analytic disjoint product method. The
factor-chain and abundancy precedent is Ochem–Zelinsky,
arXiv:2607.19746v1, Sections 2–3. Their H=1 result is not
transferred to H=2. Nazarov, DOI 10.5281/zenodo.25257677,
reports the f=2,4,6 exclusions in a preliminary preprint.
His full manuscript and computational details have not
been independently audited in this project; no premise
from that result is used and no priority claim is made.
Further f=2 research remains outstanding. M7c/M8 unstarted.
