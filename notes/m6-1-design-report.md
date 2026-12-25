# M6.1 design report: reproduce Petrosian's combined capacity

Base: merged PR #10, e63dd0d6de60948f86e04702c0c4214630b6a99d.
[Post-merge CI](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51858254248):
895 passed, one skipped, zero failures on Python 3.10 and 3.12.
M6.1 is a reproduction and typed-model comparison, not a new OPN
bound or the start of M7.

## 1. Source and provenance

Mark Petrosian, *A capacity refinement of the Clayton and Hansen bounds
for odd perfect numbers*, preprint dated 2 December 2026, 16 pp.
The editor supplied the manuscript (Petrosian_capacity.pdf) after
the M6 review. The title, author, date, theorem and proof are now
confirmed from that manuscript. The DOI 10.5281/zenodo.24730894 was
reported by the M6 referee, but the DOI landing page was not
independently accessible; the citation does not depend on it.
The companion program opn_capacity_check.py was not supplied.
Our calculations are reconstructed from the paper, not from that code.
The manuscript is not redistributed in this repository.

Relevant sections: 2–4 (notation and K+), 6–7 (exact duals and rays),
10 and 16 (arithmetic obstructions), 15 (conditional sensitivity).
See also Clayton and Hansen (CH), Integers 23 (2023), A79, and the M5
and M6 design reports. Petrosian's work supersedes the M6 affine
bounds (the differences were computed in the M6 author response).

## 2. Translation and proof

Our M5 names A,B,C,D are Petrosian's s1,s2,s3,s4, with residue
subscripts 1,2. AS,AT,AE are xS,xT,x0. The notation A,B,C,D,E,F,G
for the seven subset counts *in Petrosian's paper* translates to
CSS,CHH,CSH,CSfresh,CHfresh,DSfresh,DHfresh respectively. Let I
be the prime image of A, S the ordinary exponent-two non-3 primes,
T the higher even exponent non-3 primes, H=T union {Euler prime}.
Use g for the mass on T and e for the Euler exponent.

Let L18,L19 denote the nonnegative left sides of CH (5.18),(5.19)
in our normalization. Petrosian's K+ is exactly

    L18 + L19 - AE - B >= 0.

To reconstruct the proof, first reserve the full exponent capacity
of the distinct image targets I. The minimum total reservation is
2 AS+4 AT+AE (the true Euler reservation is e AE). Every reserved
target is 1 modulo 3.

For each B source p select the largest factor of F(p)=p^2+p+1.
Its two factors are distinct since F(p) is strictly between successive
squares; its largest factor q is not 3. It is outside I. Here is
the elementary argument from the M5 linking proof. If F(b)=q for
an A source b, then b<q. If F(p)=q r, r<=q, and p is 2 modulo 3,
also p<q. The common factor divides (p-b)(p+b+1). The difference
cannot be a nonzero multiple of q; p=b is impossible. The sum
would have to equal q, but it is 2 modulo 3 whereas q is 1.
If F(p)=3q, then p is 1 modulo 3 and p<2q. The difference is even
with magnitude <2q, so cannot be a nonzero multiple of the odd q.
The odd sum is <3q and is divisible by q, hence equals q. Then
p=q-b-1=b^2, contrary to primality. Thus no B selected target
belongs to I. No injectivity of this map across B sources is needed.

The existing M5 lemmas supply at least one fresh unit from CSS
and CHH sources, the defining fresh units from CSfresh,CHfresh,
DSfresh,DHfresh sources. A source counted in both fresh subsets
supplies separate units to S and H. B, C1, C2 are disjoint source
classes, and CSS, CHH, CSH partition C1. Distinct source contributions
to a common prime add in its valuation; repetition within a divisor
sum is counted with multiplicity. All chosen units lie outside I.
By exact odd incoming balance, the total reservation plus all chosen
units is bounded by the available capacity

    2(B1+C1+D1) + g + e.

Subtract the demand to obtain K+. Since all selected and reserved
targets are 1 modulo 3, replacing g+e by the mass on residue-one
types in H is also necessary. The typed model adds this stronger
row without changing columns. It is not a complete incidence
polytope; neither selected labels nor their distribution is inferred
from aggregate feasibility.

## 3. Dual reproduction and exact optima

Use Petrosian's Table 3, with signs reversed to match our >= convention.
The coefficient of the equality f=0 in the three-free model is -5.
The general weighted sum is

    28 O - 75 w - 2 D1 - 5 D2 - CSS - CSfresh - DSfresh >= -141.

The three-free sum is

    29 O - 78 w - 2 B1 - 6 D1 - 4 D2 - 4 CSS - 2 CHH
        - 4 CSfresh - 2 CHfresh - 2 DSfresh >= -69.

Add nonnegativity for all displayed slack terms. Typed proofs use
the O and w bridge equalities with coefficients (28,-75) and
(29,-78). The residue-one row and M6 rows have zero weight. The
version-1 JSON records use the retained-M6 compact model; the option
retain_m6=False gives the original CH+K+ model in compact mode.
No target bound is a premise.

The M6 compact point A=AE=S=e=1, O=3, w=3 (or 2 if 3-free)
attains the new constants. With all unlisted coordinates zero,
the following unnormalized directions give exact recession rays:

| coordinate | general | 3-free |
|---|---:|---:|
| A | 8 | 7 |
| AS | 3 | 0 |
| AT | 5 | 7 |
| B | 3 | 3 |
| B1 | 3 | 0 |
| B2 | 0 | 3 |
| C=C2=DHfresh | 9 | 9 |
| S | 20 | 19 |
| T | 8 | 10 |
| f | 3 | 0 |
| g | 32 | 40 |
| O | 75 | 78 |
| w | 28 | 29 |

All homogeneous rows including M6 hold. Adding any nonnegative
multiple of these directions to the base point preserves feasibility
and the affine objective. This independently proves maximum slope
and best intercept at that slope in both compact models.

The default typed model also has explicit candidate integral
families, constructed by multiplying the general direction by
2k or the 3-free direction by k and adding the corresponding compact
point, k>=1. For the general model the ordinary residue-11 count is
34k+1, ordinary residue-7 count 6k, higher residue-7 count 16k, singleton
3 count 1 (mass 6k), Euler residue-1 count/mass 1. The nonzero edges
(q,c,h,d,E denote those groups in order) are q->E=1, q->h=58k,
q->c=12k, c->h=6k, c->d=6k, E->q=1, h->q=68k, d->q=1.
For 3-free use q count 19k+1, h count 10k, E count/mass 1,
q->E=1, q->h=40k, E->q=1, h->q=38k+1. Ordinary edges use level 3,
nonprimitive at 3; E->q uses level 2; higher and 3 outputs use residual.
The tests check two successive points, their homogeneous difference,
phantom diagnostics and the scaled objective. These exact checks pass in CI and establish
optimality of the default typed relaxation, not of arbitrary
alternative partitions or real OPNs.
The general points have (w,O)=(3+56k,3+150k), the 3-free points
(2+29k,3+78k). Thus retaining the separate M6 rows and restricting
capacity to residue one does not improve the default benchmark.

## 4. Conditional sensitivity (physical interval)

For exact rational lambda in [0,2], Section 15 adds a row with
the same reservation and B,C1 fresh terms as K+, but replaces
DSfresh+DHfresh by (1+lambda) C2. This is valid under the unproved
hypothesis that the total number of C2 valuation occurrences outside
I is at least (1+lambda) times the number of C2 sources. The
conditional row has Scope.CONJECTURAL for positive lambda. Ordinary
verification and the unconditional certificate exporter reject it.
Lambda=0 returns the unconditional model, since the corresponding
row follows from K+ and CH (5.12).

The exact conditional duals in code give scaled objectives and RHS

    general: (28+10 lambda) O - (75+27 lambda) w >= -141-51 lambda,
    3-free:  (29+2 lambda) O - (78+6 lambda) w >= -69-6 lambda.

The multipliers are affine in lambda; the only lambda-dependent
premise has a constant multiplier (1 general, 2 three-free).
Expanding the weighted sum yields the exact target after adding
the indicated nonnegative slacks. All inequality multipliers are
nonnegative throughout [0,2] (notably the 3-free D slack is 4-2 lambda).
The explicit compact directions below establish matching slope
and intercept at every parameter, with the same base points as
Section 3. Entries not shown vanish.

| coordinate | general direction | 3-free direction |
|---|---:|---:|
| A | 8+2 lambda | 7-2 lambda |
| AS | 3+3 lambda | 0 |
| AT | 5-lambda | 7-2 lambda |
| B=B2 | 3+3 lambda | 3+3 lambda |
| C | 9+3 lambda | 9 |
| C1=CHH | 3+3 lambda | 0 |
| C2=DHfresh | 6 | 9 |
| S | 20+8 lambda | 19+lambda |
| T | 8+2 lambda | 10+lambda |
| f | 3+3 lambda | 0 |
| g | 32+8 lambda | 40+4 lambda |
| O | 75+27 lambda | 78+6 lambda |
| w | 28+10 lambda | 29+2 lambda |

Direct homogeneous substitution gives zero on every CH row except
(5.19) in general (slack 3+9 lambda), and (5.17),(5.19) in 3-free
(slacks (3+3 lambda)/2 and 3+12 lambda). K+ has slack 6 lambda
or 9 lambda, and the conditional row is tight. M6 capacity has
the same slack as (5.19) since AE=0 in a direction. All coordinates
are nonnegative and the objective has zero directional derivative.
The base points satisfy the conditional row with equality and
attain the constants. The rational test grid is regression evidence;
these affine formulas and substitutions cover the entire interval.
The typed conditional dual establishes the implication, but we
do not claim typed conditional optimality.

At lambda=2 the 3-free slope/intercept are 30/11 and -27/11.
The manuscript's formal plateau beyond 2 follows by using its
direction w=11,O=30,S=7,T=A=AT=4,g=16,D=D2=3 with other
coordinates zero. C2=0, so it survives arbitrary increases of the
conditional coefficient; the base point also has C2=0. The row at
lambda>=2 implies the row at 2 by C2>=0. This is a formal LP
observation, not a physically meaningful assumption for lambda>2.
The public conditional function deliberately restricts the interval
to [0,2]; general formal intervals beyond 2 are not reproduced.

## 5. Obstructions and possible later work

The tests verify, using exact primality/factorization arithmetic,
the repeated and distinct potential-image examples of Section 10:
F(521)=31^2*283 and F(119747)=31*307*1506721, with F(5)=31 and
F(17)=307. These show why a per-source claim of two fresh units
does not follow just from polynomial arithmetic. Potential image
membership is not actual membership in an OPN. Five distinct C2
sources listed by CH share largest prime 16963; the tests verify
each factorization. The two fourth-power sources 24979 and 44491
share largest Phi5 factor 363731, ruling out naive largest-target
injectivity for fourth powers. We verify these explicit examples,
not the manuscript's full bounded scans, smallest-prime transport
calculations or all twelve regression formulations.

A future arithmetic milestone could constrain joint image use,
shared targets and the tail class D2, rather than assume a positive
fresh-average parameter. This is not an M7 implementation.

## 6. Reproducibility and limitations

    python -m pytest tests/test_petrosian.py -q
    python -m pytest -q
    python -m sigmagraph.petrosian
    python -m sigmagraph.petrosian --three-free --typed
    python -m sigmagraph.petrosian --published-only

Compact certificate records pin 7a108182a291a06d398f9a4cccb5535a55b1092e.
No numerical optimizer is used for the proofs or ray tests. Floating
LP exploration helped identify parametric weights and directions;
the committed checks use exact rationals. GitHub Actions supplies
full-suite execution: [implementation CI](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51858958093)
reports 954 passed, one skipped, zero failures on both Python 3.10
and 3.12 (59 additional tests). The exact typed point and recession
checks pass in both modes, with and without retained M6 rows.
Independent referee review is requested.
