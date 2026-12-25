# M6 design report: Euler-image capacity

Status: submitted for independent review. No M7 work. Base: merged PR #9,
5f0b91dceb3b577c993071500faf4b7e2430cb96. [Post-merge CI](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51837791850)
reports 838 passed, one skipped, zero failures on both Python 3.10 and 3.12.
The local git remote was not reachable (DNS resolution); GitHub connector
writes and GitHub Actions are used rather than claiming local execution.

## 1. Objective and scope

The M6 roadmap asks for a proved local exclusion from an extremal
configuration, a corresponding row, and an exact before/after comparison.
We choose the single-factor image at the Euler prime, motivated by the
M5 extremals, and keep both the M5 compact and typed models intact.
All statements below concern hypothetical odd perfect numbers (OPNs).
No new exponent bound, numerical proof, or claim of nonexistence is made.

Source: G. Clayton and C. Hansen, *On inequalities involving counts of
the prime factors of an odd perfect number*, Integers 23 (2023), A79,
[original paper](https://math.colgate.edu/~integers/x79/x79.pdf),
especially (5.13), (5.18), (5.19), Tables 2–3, and Section 6.
See the independent reconstruction and exact certificates in the M5
design report. CH Section 6 also records stronger constants suggested by
Ochem and Rao in certain Euler-prime cases; those conditional improvements
are not being reimplemented here. A limited literature search did not
establish priority for the precise constants below. We make no novelty
or record-bound claim.

## 2. Notation and the missing capacity

Use the notation of M5: E is the unique Euler prime, e its exponent,
S the exponent-two non-3 sources, T the higher even-exponent non-3 primes,
H=T union {E}, and g the exponent mass on T. Let A consist of p in S
with F(p)=p^2+p+1 prime, and I={F(p):p in A}. The map F is strictly
increasing on positive integers, so it is injective on A.
A_T and A_E count A sources whose images lie in T and {E}, respectively;
A_E is either zero or one. CHH, CHfresh, DHfresh are the disjoint source
counts defined in M5. Write J=CHH+CHfresh+DHfresh.

The existing CH (5.19) row is g+e >= 4 A_T+J. It reserves at least four
units of capacity for each image label in T, but reserves no capacity
for E even when E is an image label.

**Lemma (Euler-image capacity).** For an OPN,

    g+e >= 4 A_T + A_E + J.

**Proof.** Each target in I intersect T has exponent at least four,
and there are exactly A_T such distinct labels. If E belongs to I,
its exponent is at least one, and exactly one A source maps to it.
Reserve the full exponent mass at those labels (at least 4 A_T+A_E).
The sources counted by CHH, CHfresh, and DHfresh supply at least J
incoming valuation units to labels in H outside I, by the CH linking
and fresh-factor lemmas reconstructed in M5. The three source classes
are disjoint. Even when they share targets, valuation contributions
from distinct sources add, and repeated factors are counted with
multiplicity. Since sigma(N)=2N, the total incoming valuation at each
odd label is its exponent. The reserved labels are disjoint from all
these fresh labels; hence the entire demand is bounded by g+e.
This proves the inequality. QED.

More precisely every such target is 1 modulo 3 (a non-3 prime factor
of F(p) has multiplicative order three). Consequently the same lower
bound applies to the exponent mass on just the 1-mod-3 labels of H.
This gives the typed residue-one capacity row. It is stronger than
the aggregate capacity row, although both are retained for transparent
compact proofs. Neither implies that the A sources themselves supply
the entire reserved exponent mass.

## 3. Local arithmetic exclusion at the endpoints

**Lemma (Euler-image congruence).** If p belongs to A and F(p)=E,
then p=11 modulo 12 and E=1 modulo 12.

**Proof.** The source p>3 is prime. If p=1 modulo 3, F(p) is divisible
by 3 and exceeds 3, contradicting primality. Thus p=2 modulo 3 and
F(p)=1 modulo 3. Euler's theorem requires E=1 modulo 4. For odd p,
F(p)=p+2 modulo 4, so p=3 modulo 4. Combining gives the stated two
residues. QED.

In graph notation this excludes a single-factor edge to the Euler
label unless its source is in the exponent-two residue-11 type and
its target is in the Euler residue-1 type. We cannot universally
zero every edge between the other types (B, C, D sources can contribute
multiple factors). Instead we add the two necessary inequalities

    A_E <= sum x_t over S types with residue 11 modulo 12,
    A_E <= sum x_t over Euler types with residue 1 modulo 12.

These hold for every generated partition because its modulus is a
multiple of 12, and they constrain vertex counts, not phantom exponent
mass. The concrete prime pair p=59, E=3541 demonstrates that the
congruence is a necessary restriction, not a universal prohibition.

## 4. Exact certificates

In the unconditional scaled M5 dual, the weight on CH (5.19) is 1
and on CH (5.13), -A_E >= -1, is 4. The three-free dual has the same
two weights. Replace (5.19) by the strengthened capacity row (the old
left side minus A_E), and reduce the multiplier of (5.13) from 4 to 3.
The objective coefficients are unchanged: the new -A_E cancels the
+ A_E from reducing the multiplier. The combined RHS increases by 1,
and all inequality multipliers remain nonnegative. All other weights
are unchanged. Thus the exact consequences are

    37 Omega - 99 omega >= -186,
    19 Omega - 51 omega >= -45  (3 does not divide N).

The slopes are unchanged. The normalized constant improvements are
1/37 and 1/19, respectively. No integer rounding is required, and no
target row is inserted. The extra typed rows have zero multipliers in
this particular dual; they are useful for excluding unrealistic
configurations. The M4 and M5 certificates remain available unchanged.

## 5. Exact extremal comparison

The old M5 typed witnesses have A_E=1 and satisfy (5.19) at equality,
so they violate the new capacity row by exactly one unit. They also
use an incompatible ordinary residue-5 source type for every A source.
The tests retain and explicitly exclude those witnesses.

The compact M6 model has matching integral witnesses with A=A_E=S=e=1,
O=3, and w=3 (unconditional) or w=2 (3-free), all other coordinates
zero. As in M5, the unconditional compact projection permits a spurious
3 count with zero 3 exponent mass.

The default typed M6 model has the following exact candidate witnesses:

| statistic | unconditional | 3-free |
|---|---:|---:|
| S | 53 | 1 |
| T | 22 | 0 |
| e | 1 | 1 |
| f (exponent of 3) | 6 | 0 |
| g | 88 | 0 |
| A | 23 | 1 |
| AS | 6 | 0 |
| AT | 16 | 0 |
| AE | 1 | 1 |
| B=B1 | 6 | 0 |
| C=C2=DHfresh | 24 | 0 |
| Omega | 201 | 3 |
| omega | 77 | 2 |
| scaled objective | -186 | -45 |

All other pattern counts vanish. For the unconditional typed point, use
ordinary residue-11 count 47 with mass 94, ordinary residue-7 count 6
with mass 12, higher residue-7 count 22 with mass 88, singleton-3 count
1 with mass 6, and Euler residue-1 count/mass 1. Write these groups as
q,c,h,d,E. The nonzero edge valuations are q->E=1, q->h=82, q->c=12,
c->d=6, c->h=6, E->q=1, h->q=92, d->q=1. Ordinary edges are level
3 (nonprimitive only at 3), E->q is level 2, and h->q,d->q residual.
For the 3-free point, q->E=1 and E->q=2 suffice. All counts are integral
and there is no phantom exponent mass. The test checks every row, so
feasibility together with the exact dual proves optimality in the
default abstract relaxation, not for actual OPNs. The residue-11 type
does not establish that the underlying source is in A.

The remaining gaps are substantial. For instance the 3-free two-label
witness cannot be realized: if E=F(p), e=1 and its sole odd output
is p^2, then (E+1)/2=p^2 would force p^2-p-2=0, impossible for p>3.
The unconditional witness still permits residual flows at 3^6 that
the exact sigma value 1093 cannot realize. These are limitations, not
additional premises or M7 work. In particular the improved constants
do not change the asymptotic slopes; no stronger optimum is claimed.

The residue-restricted row also detects a limitation of the old
phantom-mass construction: an extra unit of exponent mass on a
zero-count residue-2 type repairs the coarse capacity inequality but
does not repair the residue-one deficit. Phantom mass itself is not
globally removed by M6. It remains a relaxation artifact, reported
by the existing diagnostic.

## 6. Implementation, reproducibility and review

sigmagraph/euler_capacity.py appends one row to the compact model and
four rows to the typed model. The column order, existing row metadata,
type partition and unbounded tails are unchanged. The diagnostic
projection inherited from M5 still computes actual pattern counts.
All added rows have OPN scope and explicit hypotheses. The compact
JSON records use the existing version-1 schema and pin source revision
576d27cee03647063d64caaf845b31cb316bb372. They can be regenerated
without a solver; pass --typed to export full typed certificates.

    python -m pytest -q
    python -m pytest tests/test_euler_capacity.py -q
    python -m sigmagraph.euler_capacity
    python -m sigmagraph.euler_capacity --three-free
    python -m sigmagraph.euler_capacity --typed

The regression tests compare the complete old row prefix, preserve
old CH and sharpened OR duals, independently check serialized exact
proofs, reject stronger unsupported targets and invalid weights, check
the old/new extremals, verify the residue lemma on actual prime pairs
and a nonperfect closed-S diagnostic, and isolate the residue capacity
from off-residue phantom mass. Finite prime sampling is not proof.
Referee review should independently confirm the disjoint-label
reservation, source multiplicity, congruence proof, exact multiplier
change, default witness feasibility, and tests. No M7 implementation.
