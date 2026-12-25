# M4 design report: Ochem--Rao's affine bound

Status: implementation submitted for independent review; no OPN existence or
nonexistence claim. M0--M3 are preserved. Base: merge commit
c9753f556bd3be35286f90c215421962d1512640 (PR #7). Post-merge GitHub Actions
run 51826022604 reported 763 passed, 1 skipped in each of Python 3.10 and 3.12.
Local git checkout was unavailable (DNS), so new integration testing is via CI.

## Source and reconstructed proof

P. Ochem and M. Rao, *On the number of prime factors of an odd perfect
number*, Math. Comp. **83** (2014), no. 289, 2435--2439,
DOI [10.1090/S0025-5718-2013-02776-7](https://doi.org/10.1090/S0025-5718-2013-02776-7).
Theorem 1, Section 3, equations (1)--(8), Lemma 3,
[authors' manuscript](https://www.lirmm.fr/~ochem/opn/opnf.pdf), pp. 2--4.
Only Theorem 1 is used; no factor-chain computations from Section 4,
no later improvements, no assumed lower bound on omega.

Let N be an OPN, with unique Euler prime P of exponent e congruent to
1 modulo 4, and all other exponents positive even. Write D for the set
of support primes equal to 3, E for {P}, B for primes other than 3 with
exponent 2, H for nonspecial primes other than 3 with exponent at least 4.
Write C for those in B congruent to 1 modulo 3, R for all support primes
congruent to 1 modulo 3. Set b=|B|, h=|H|, c=|C|, d=|D|,
f3=v_3(N), f4=sum of exponents on H, w=omega(N), F=Omega(N).

The disjoint union E,D,B,H exhausts the support, with no exponent cap.
In particular w=1+d+b+h and F=e+f3+2b+f4.

For an odd prime q>3 define a(q)=(q^2+q+1)/3 if q=1 modulo 3
and q^2+q+1 otherwise. If q=1 modulo 3, substituting q=3s+1
gives q^2+q+1=3(3s^2+3s+1), so the valuation at 3 is exactly one.
Otherwise it is zero. Every prime r dividing a(q) is 1 modulo 3:
r is odd, r != 3, q is a unit modulo r, and its order is exactly 3
since q^3=1 modulo r and q=1 modulo r would force r=3.
Also a(q)>1.

**Injectivity (OR Lemma 3).** Within each residue class the normalized
quadratic is strictly increasing on positive integers. In a cross-class
collision write u^2+u+1=(v^2+v+1)/3 with u,v distinct primes >3.
Putting v=3s+1 yields u(u+1)=3s(s+1), s>=1. Since u is prime
and u!=3, u divides s or s+1. Hence s>=u-1, implying
u(u+1)>=3u(u-1) and u<=2, a contradiction. This is a proof about
actual prime labels, not about arbitrary real LP counts. The original
lemma also allows u=3; then s(s+1)=4 is impossible for integral s>=1.
No primality of a(q) is assumed.

Let K=sum_{q in B} Omega(a(q)). In a sigma graph this is precisely the
valuation mass on edges B->R by odd closure. If L of the a(q) are
prime, their values are L distinct support labels in R by injectivity.
They belong to E, H or C. Thus L<=1+h+c, and each of the remaining
b-L normalized values contributes at least two factors with multiplicity,
even if it is a prime power. Consequently K>=2b-L>=2b-1-h-c.
Incoming valuation balance at each odd prime bounds K by e+2c+f4,
since R is contained in E union H union C. Combining gives
2b<=1+e+3c+h+f4, the published (8).

The other premises are e>=1, F=e+f3+2b+f4, f4>=4h, f3>=c,
w<=f3/2+1+b+h and w<=2+b+h. The last two follow because
d is 0 or 1 and f3>=2d; there is no need to split into LP branches.
The f3>=c bound is incoming balance at 3 and the exact valuations
of the ordinary sources in C.

A direct nonnegative combination, rather than the paper's integral
contradiction, gives the result:
    
    7F - 18w + 31 =
      5(e-1) + 5(f4-4h) + 6(f3-c)
      + 2(f3/2+1+b+h-w) + 16(2+b+h-w)
      + 2(1+e+3c+h+f4-2b).

All terms on the right are nonnegative. This is an exact identity after
substituting BOTH partition equalities F=e+f3+2b+f4 and w=1+d+b+h
(or equivalently imposing them as equality premises). It establishes the target on
the real relaxation as well, without rounding or an integer-only step.
The original contradiction assumption (7) is NOT an LP row.

## Premise inventory and graph translation

| Reference | Hypotheses and mathematical premise | M3 / M4 |
|---|---|---|
| OR (1) | Euler theorem; unique special prime; exponent >=1 | euler_count, mass:E, nn counts |
| OR (2) | Exhaustive disjoint partition, exponent sums | Definitions of affine objective, B fixed at 2; no separate row |
| OR (3) | Nonspecial exponents even; higher ones >=4 | mass:H, nn counts for refinements |
| OR (4) | Euler-form source in C; exact v3(Phi3)=1; OPN incoming balance | ordinary3, in:D, nn edges |
| OR (5) | Euler form; prime 3 absent or even exponent >=2 | mass:D, euler_count, count identity |
| OR (6) | Distinct prime labels; at most one 3 | singleton:3, euler_count |
| OR Lemma 3 | Actual distinct prime labels >3; congruence, order and elementary divisibility | New proof, see above |
| OR (8), lower | Odd closure, injectivity, prime vs composite dichotomy | New row or:normalized-phi3-injectivity |
| OR (8), upper | Incoming odd valuations equal exponents; order criterion at ordinary targets | in:R, nn other incoming edges, nn unused E/H mass |

The new row is

    sum_{s in B,t in R} y[s,t] - 2 sum_B x + sum_{E,H,C} x >= 0.

It uses total edge valuations, independent of which cyclotomic levels
are tracked. Its proof relies on odd closure: an arbitrary Euler-form
integer's *internal* projection can omit boundary factors and need not
satisfy the row. It is classified as OPN, not a general identity or
normalization. All coefficients and right-hand sides are integers.
The row does not assert one prime target for each source: only prime
normalized values are counted injectively. Composite values include
repeated factors. The count of distinct prime targets is bounded by
actual vertex counts, not exponent mass. This is the missing M3 premise.

The existing partition identifies all groups by special flag, ordinary
flag, singleton 3 and residue modulo 3. It is exhaustive, including
unbounded tails and refined residue/cut classes. No new variables,
arbitrary exclusions, exponent caps, conjectural assumptions or solver
are needed. In a 3-free model D is empty and ordinary3 forces every
C count to zero; the same certificate works. Only affine normalization
is exposed by the M4 constructor. M3 remains unchanged.

## Typed dual

The new row receives multiplier 2. Add twice the incoming balance at
each R target and twice the nonnegativity of all its non-B inflows.
For E/H targets outside R add twice nonnegative mass. This implements
2(e+2c+f4-K). Add six times incoming balance at 3 and six times
nonnegative non-C inflows to 3, minus six times each C ordinary3
equality, giving 6(f3-c).

Add mass rows with multipliers 5 on E/H/C, 7 on B minus C, and 1
on D. For refined minima add count nonnegativity with multiplier
equal to the mass-row multiplier times the excess over the group
minimum (1, 4, 2 or 2 respectively). Add 16 times singleton:3
(or 16 times Euler count in the 3-free case), and -31 times
euler_count. Coefficient collection gives 7 sum A - 18 sum x,
right-hand side -31. Negative weights occur only on equalities.
This is the lifted dual, not an asserted target inequality.

The committed proof's commit_sha identifies 77a22a7fed97cb37c6b6232a8e59aaec2a39b1c6,
the source revision at which its coefficients were independently reproduced
and verified. The full exporter accepts an explicit commit_sha parameter;
it does not infer a git revision for an arbitrary model.
The default full version-1 JSON proof is generated with
`python -m sigmagraph.ochem_rao > ochem-rao-full.json`.
The record includes all model rows, rational strings, types, assumptions,
objective and multipliers. Solver is "none". The sparse verifier checks
the named proof; tests also independently reconstruct dense selected
rows and pass them to the M0 verifier. The committed compact record
retains the exact nonzero-weight rows and full column order; the full
export is canonical for auditing the relaxation.

## Extremal configurations and phantom mass

The default model (levels 2 and 3, no refinement) has an exact feasible
abstract point of value -29, with counts and masses:

| group/type | count | mass |
|---|---:|---:|
| E, residue 1 | 1 | 1 |
| 3, exponent tail 4+ | 1 | 4 |
| C, residue 7 | 4 | 8 |
| B minus C, residue 5 | 3 | 6 |

All other counts and masses zero. Nonzero flows: C->3 (4,
nonprimitive level 3); C->C (6, primitive level 3); B minus C->C
(2, primitive level 3); B minus C->E (1, primitive level 3);
E->B minus C (1, primitive level 2); 3->B minus C (5, residual).
This has F=19 and w=9. It is not arithmetic: the single 3^4
component has sigma(3^4)=121=11^2, not five outgoing valuations.
The same abstract point with an extra unit of E->H flow and unit
of H mass at zero H count illustrates a phantom sink.

Why -29 is optimal for the default relaxation, not just a numerical
candidate: write U=e+2c+f4-K. The -31 certificate slack contains
2U, f3-2d, and 16(1-d), besides other nonnegative terms.
Let d2 and dh be the fixed exponent-2 and unbounded exponent-4+
counts for 3. The mass rows give f3-2d>=2dh. The level-3 primitive
obligation at the fixed 3^2 source sends at least d2 units to R:
primitive level 3 targets have residue 1 modulo 3, all other
primitive edges are excluded, and all layer parts are nonnegative.
Thus U>=d2 from incoming balance. The total slack is at least
2d2+2dh+16(1-d)=16-14d>=2 by singleton:3. This explains
the gap to the published certificate without adding another premise.
The exact witness attains -29, subject to the tests. The milestone certificate remains -31; the sharpened consequence is
recorded explicitly below, without claiming novelty.

## Referee checklist

Review the original manuscript before this report. Reconstruct the
injectivity proof and check exclusion of 3, order criterion, singleton
counting, closure, treatment of repeated factors, and partition coverage.
Check the dual both algebraically and from generated rows, including
3-free and refined models. Verify the full JSON via M0 sparse and dense
interfaces without the author multiplier generator. Check the extremal
point, slack argument and phantom witness; attempt to falsify the new
row on genuine arithmetic satisfying its hypotheses. Confirm scope
metadata, absence of target rows, preservation of M3 and no M5 work.
Run the full test suite. Finite sampling is not a proof of the lemma.


## Revisions after Claude's independent review

Claude recommended acceptance with minor revisions and found no mathematical
or implementation errors. At 77a22a7 the independent full suite reported
774 passed, 1 skipped; his additional 42 tests independently reconstruct
the row and dual, test the arithmetic, compare exact and numerical bounds,
and challenge the model by mutating the new row. They are incorporated
as tests/test_ochem_rao_referee.py; the author tests now also cover primes
below 3000 and the referee tests extend injectivity sampling to two million.
Finite sampling is a regression, not an arithmetic proof. The collision
a(35)=a(61)=1261 illustrates why actual primality of labels matters.
The independent report found the M3 objective unbounded without the new row.

### Solver-free sharper certificates

The preceding slack proof has an equivalent implementation requiring
no tracked levels. For each fixed exponent-2 type s at 3, the existing
M3 outflow row supplies sum_t y[s,t] >= x[s]. The zero-edge rows eliminate
every target outside R: the prime 3 cannot divide its own divisor sum,
and residue-2 targets are impossible for Phi_3. Therefore
sum_{t in R} y[s,t] >= x[s]. Replace the corresponding nonnegative
flow terms in the -31 combination by twice this inequality. For each
higher-exponent type at 3, remove 2*x[s] from the excess-minimum count
correction in its mass row. These changes consume 2*d of slack.
Reducing the singleton multiplier from 16 to 14 and increasing the
Euler equality multiplier from -31 to -29 restores every objective
coefficient. The right-hand side is -29. In the three-free partition,
the original multipliers already sum to -15 on the right-hand side.

The public constructor sharpened_ochem_rao_problem returns the same
M4 model and objective with these exact weights and bound; the original
ochem_rao_problem continues to return the published -31 benchmark.
The author tests check the stronger duals with the exact verifier even
without SciPy, including refined types and empty tracked-level sets.
The default 3-free model also has a matching abstract point: one ordinary
residue-5 vertex of mass 2, one Euler residue-1 vertex of mass 1,
one unit of ordinary-to-Euler flow at level 3 and two units in reverse
at level 2, all primitive. This yields 7*3-18*2=-15.

Corollary (within the hypotheses of M4): every OPN satisfies
7*Omega-18*omega >= -29, and if 3 does not divide N it satisfies
7*Omega-18*omega >= -15. These are consequences of the combined
published Ochem--Rao premises and existing M3 rows, not new record
bounds. Later, stronger inequalities already appear in J. Zelinsky,
*On the total number of prime factors of an odd perfect number*,
Integers 21 (2021), A76, https://math.colgate.edu/~integers/v76/v76.pdf .
We make no priority claim for the precise constants. M5 and later work
remain out of scope. In particular, neither the optional ratio extension
nor any new arithmetic constraint is introduced here.
