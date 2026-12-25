# M3 design and implementation report

Status: implementation for independent review, 25 December 2026.
Mathematical and programming author: ChatGPT. Editor: David Joyner.
No new OPN bound is claimed.

## 1. Baseline and scope

PR #5 was merged at 254e4dbbbbde4f07a4c304106b7f58b9268ce3ad.
Its push CI failed on Python 3.12: 722 passed, one failed, one skipped.
The failing test (test_cuts.py::test_scope) expected the documented Euler
form failure status from opn_layer_capacity, while the implementation
returned not_applicable. The one-line correction was made in separate
PR #6, commit 24dcabfb092c5805a5cc829835ab5ac1b115885e.
Both baseline push and PR workflows succeeded (runs 51812564758 and
51812571179). M3 starts from that corrected commit rather than from the
red merge commit. Merge #6 before M3. No changes are required in the
M0 checker, M1 layers, or M2 arithmetic beyond that separate correction.

Direct git clone was unavailable in the execution environment (GitHub DNS
resolution failed). Repository reads/writes were through the authenticated
GitHub connector and execution through GitHub Actions. CI, not a claimed
local test run, is the test evidence.

The implementation follows companion Draft 2 sections 1--4 and Draft 19
sections sec:notation, sec:GN, sec:lp and sec:blowup, especially
Proposition prop:layers and the order/LTE classification prop:edgeweights.
It does not implement M4 or add the published benchmark inequalities.

## 2. The covering type partition

A VertexType describes Euler status, a positive exponent progression,
a prime residue modulo a multiple of 12, and a half-open prime interval.
The nonspecial fixed prefix starts at 2 and advances by 2; the mandatory
tail begins at the next even exponent. The Euler fixed prefix starts at
1 and advances by 4, with a mandatory tail beginning at the next admissible
exponent (or 1 if the prefix is empty). The default fixes exponent 2
and leaves both exceptional classes unbounded. Prime 3 gets a separate
singleton interval [3,4), unless the 3-free hypothesis is set. The
remaining primes are >=5, occupy unit residue classes modulo 6, and
Euler labels must additionally be 1 mod 4. We do NOT restrict to units
modulo the full chosen modulus: a prime dividing that modulus, e.g. 5
for modulus 60, must remain covered.

Each eligible prime and exponent lies in exactly one interval, one
residue class, one progression, and one Euler status. Optional interval
cut points must be increasing and >5; the last interval extends to
infinity. Empty classes can exist, which weakens rather than invalidates
the relaxation. The public builder generates its own partition: arbitrary
user-supplied types and arbitrary zero edges cannot silently remove cases.
The classify function assigns a supplied label, not a primality proof.
No prime-size bound or bound on the final exponent progression is assumed.

A singleton is recognized conservatively when the interval contains a
single integer; we do not infer that a large interval has one prime.
At most one actual vertex can use a given singleton label across all its
exponent/status classes. The count cap is sum of its x variables <= sum
of Euler x variables, which is one in the affine model and the common
scale in the normalized model.

## 3. Variables and row provenance

For types s,t and tracked levels d>1:

- x_t: vertex count.
- A_t: sum of exponents (not exponent excess).
- y_st: total internal odd valuation weight.
- p_sdt and n_sdt: primitive and nonprimitive tracked valuation mass.
- res_st: valuation through all levels not tracked.

The total tracked z_sdt is p_sdt+n_sdt; eliminating z as an independent
variable avoids a redundant linking equation, with no loss of information.
Every mass retains multiplicity. In particular, Phi_5(3)=11^2 consumes
two units of primitive valuation, not two distinct targets.

All rows are immutable sparse exact rational data with a unique row ID,
dimension, lemma, scope, explicit hypotheses, justification, relation and
RHS. The variable tuple fixes column order. Dense conversion is available for compatibility; the independent
checker also accepts sparse indexed rows without allocating a matrix. Integers, Fractions and exact rational
strings are accepted; floats and bools are rejected. The row scope enum
distinguishes general arithmetic identities/definition-based inequalities,
OPN necessary conditions, model normalization, and conjectural premises.
The builder emits no conjectural rows. Verification rejects nonzero
multipliers on conjectural rows by default; opting in only establishes
a conditional linear implication.

## 4. Mathematical justification of the generated rows

| Row ID prefix | Justification |
|---|---|
| nn: | Counts and valuations are nonnegative; all domains are explicit rows. |
| euler_count | Euler form, exactly one special prime (affine model). |
| normalize | Homogeneous model: divide all variables by positive omega. |
| mass: | Fixed exponent a implies A=a*x; a tail of minimum b implies A>=b*x. |
| in: | OPN odd closure and sigma(N)=2N give sum_s y_st=A_t. This is not a general-integer identity. |
| singleton: | Distinct prime labels and unique Euler prime; scaled cap across all types sharing the singleton. |
| agg: | Cyclotomic factorization and valuation additivity give y=sum_d(p+n)+res. This also holds for internal projections of arbitrary integers. |
| zero:y: | Universal edge exclusion only: both types Euler, same singleton prime, or ordinary source with target 2 mod 3. |
| zero:p:, zero:n: | Level cannot occur in source exponent progression, or universal arithmetic exclusion below. |
| zero:res: | Fixed exponent has no untracked levels. |
| primitive: | For every required tracked level, Zsigmondy and closure supply at least x_s primitive units. |
| res_obligation: | Each guaranteed untracked layer contributes at least one primitive valuation unit; summed over distinct layers. |
| out: | At least one layer per positive exponent and at least one odd primitive divisor per layer in Euler form; hence total odd internal outgoing mass >= x_s. |
| ordinary3: | v_3(Phi_3(q))=1 iff q=1 mod 3, otherwise zero; closure gives exact aggregate valuation at the singleton 3, or forces x_s=0 if 3 is absent. |

The edge exclusions follow because sigma(p^a)=1 mod p (no prime
loops), there is exactly one Euler vertex, and a divisor r of Phi_3(q)
other than 3 has order 3 and hence r=1 mod 3. A same-type edge may join
distinct prime labels, so it is NOT generally zero. The 3-free model does
not delete 1-mod-3 ordinary types without explanation: it retains their
count and sets it to zero by the modulo-3 row, and exponent mass then
vanishes by the fixed exponent equation.

A tracked level d can occur in the unbounded progression a=b+step*k
iff gcd(d,step) divides b+1; it occurs for every exponent iff d divides
both b+1 and step. For a fixed exponent simply test d | a+1. These
criteria are elementary linear congruences, not factorization heuristics.
When level d is not required, the model does not impose x_s primitive
obligations at d; an optional admitting-vertex count is deferred.

If r is a primitive divisor at level d, its order is d and d | r-1.
A target residue r0 modulo m is impossible when gcd(d,m) does not divide
r0-1; a finite target interval with exclusive upper endpoint <=d+1 is
also impossible. For a singleton, test d | r-1 directly. These tests
are necessary, not sufficient, conditions for possible primitive edges.
No coarse residue class is assumed to determine multiplicative order.

A nonprimitive prime divisor of Phi_d(s) divides d: if r does not divide
d, the polynomial X^d-1 is squarefree modulo r, and its cyclotomic
factors are pairwise coprime modulo r. A root of Phi_d then has exact
order d. We implement conservative consequences: r=3 for d=3, r<=d,
and divisibility of d by a singleton r. This is not a complete
nonprimitive classification. All edge exclusions use nonnegative mass,
so a zero total also forces every tracked and residual part to zero.

The Zsigmondy obligation applies to Euler-form odd primes and levels
d>1 dividing a+1. The exception (2,1,6) is impossible for odd base;
d=2 with p+1 a power of two is impossible for an Euler prime p>=5,
p=1 mod 4. Nonspecial exponents admit only odd levels. Primitive targets
are odd, and OPN closure puts them in the support. Distinct levels of a
source have distinct primitive orders; the obligations count valuation
units, not distinct primes across sources. Fixed classes have exact
untracked level counts. An unbounded Euler tail always admits 2;
if omitted, its residual obligation is retained. Unbounded nonspecial
tails may have no universally required fixed level; the total outgoing
obligation still holds. This avoids inventing an exact number of levels
for a tail.

## 5. The toy proof at the typed-row level

Write O for ordinary types and E for all exceptional types, including
Euler types. Let X=sum_O x_t and A=sum_E A_t. The model does NOT include
A-X>=0 as an input row.

1. For each ordinary s, use the level-3 primitive obligation
   sum_t p_s3t >= x_s. Add every outgoing aggregation equality and
   nonnegativity of its nonselected layer parts. This gives
   sum_t y_st >= x_s.
2. Sum incoming balances for t in E and add nonnegative E-to-E edge
   masses. Combine with step 1. The result is
   A-X+sum_(s,t in O) y_st >=0.
3. For ordinary t=2 mod 3 the ordinary-to-ordinary edges are zero by
   the cyclotomic order argument. For ordinary t=1 mod 3, 3-free gives
   x_t=0, hence A_t=0; incoming balance and nonnegative exceptional
   inflow imply -sum_(s in O)y_st >=0. Cancel the remaining
   ordinary-to-ordinary flow. This proves A-X>=0.
4. For exceptional nonspecial types use A_t>=4*x_t (or stronger minimum,
   weakening with the nonnegative count). Euler types use A_t>=x_t.
   The affine Euler count is one. The ordinary identities are A_t=2*x_t.
   Thus A>=4H+1 where H is the exceptional nonspecial count.
5. Multiply step 3 by 2 and the exceptional exponent bounds by 3,
   add the ordinary identities with weight 5, and add the Euler count
   equality with multiplier -9. The resulting objective is
   5*Omega-12*omega >= -9, exactly the companion Draft 2 bound.

The toy_multipliers function constructs this expansion directly using
row IDs, including signed equality multipliers. The M0 module checks the exact combination without a solver or
numerical tolerances. After review, LPModel.verify uses the new
verify_sparse_certificate entry point; verify_certificate remains
unchanged and independently checks exported records in the tests. The versioned JSON record
includes all rows, complete type metadata, tracked levels, ordered
variable names, assumptions, normalization,
objective, bound, row multipliers and optional caller-supplied commit
and solver metadata. Missing commit/solver fields are null rather than
invented. A certificate proves only the implication of the encoded
rows; it is not a substitute for referee checking of arithmetic premises.

## 6. Affine versus homogeneous, and phantom mass

Affine objectives minimize Omega-c*omega with exactly one Euler
vertex. For a ratio objective divide every variable by omega and impose
sum x=1; the Euler count becomes 1/omega, not 1. Its limit can be zero.
All other rows are homogeneous except the normalization and an optional
conditional Euler cap; the singleton cap remains relative to the Euler count. This is a relaxation of
the normalized arithmetic configurations, not a means of recovering an
affine additive constant without a separate argument.

For a tail A>=b*x is only a lower bound. A>0 at x=0 can be feasible,
even in an inactive Euler subtype. We detect but do not remove it:
there is no justified finite big-M. In particular, a phantom sink can
absorb incoming valuation without an outgoing obligation proportional
to its mass. A positive objective coefficient on A does not prove the
artifact harmless for a coupled relaxation.

Example with default 3-free types: take one ordinary q of residue
5 mod 12, one Euler p of residue 1 mod 12, and their masses 2 and 1.
Give one primitive level-3 unit q->p and two primitive level-2 units
p->q. All other variables zero. This is integral, phantom-free, feasible,
and gives 5*Omega-12*omega=-9. It is not realizable by odd primes:
the edge masses and closure would force q^2+q+1=p and (p+1)/2=q^2.
Eliminating p gives (q-2)(q+1)=0. Neither root is an odd prime.
Thus even eliminating phantom mass does not establish realizability.
The certificate is optimal for this particular abstract default LP,
not for actual OPNs. Adding one extra primitive unit q->an inactive
exceptional residue-1-mod-3 type and giving that type mass 1 yields a
feasible phantom sink; the tests also demonstrate inactive Euler
phantom mass using modulus 24.

Residual LP variables mean untracked levels, not unresolved composite
cofactors in M1. The diagnostic aggregate_internal method rejects
incomplete M1 factorizations. It explicitly projects a complete
Euler-form integer's layers to its internal odd support, rather than
assuming boundary closure. The resulting vector need not be feasible;
it is not an independent primality or perfectness test. SymPy
primality limitations remain as documented in M1.

## 7. Testing, boundaries and future work

Run python -m pytest -q (existing GitHub Actions workflow runs pytest -q
on Python 3.10 and 3.12). New tests cover exact scalar rejection,
dimensions, provenance, covering partition samples, invalid zero edges,
primitive and residual mass, Euler uniqueness, normalization, phantom
mass, diagnostic aggregation, the complete typed toy certificate,
corruption and conjectural scope, and nonrealizable feasible points. The saved JSON record is reconstructed
into dense rows and independently checked using M0 directly; general
arithmetic rows are also exercised on complete labeled projections.
Existing independent M2 referee tests remain in the test suite.
The first full M3 code/test commit (60d524e0f6dd9e1826d2c8f774164738a3867c68)
passed on Python 3.12 and 3.10: 736 passed, 1 skipped on each (run
51813404987). The final review commit includes additional record and
arithmetic tests; see its CI status for the final result.

No solver integration or optimization is needed for this milestone.
No M4 premises, factor-chain search, H=1 theorem, Eisenstein norm
classification, or certified SAT/ILP search is implemented. Refinements
can add richer partitions and proved row generators; new scope and
coverage must be reviewed. The current generator does not encode
all possible restrictions within residue or prime interval classes,
nor enforce integer realizability, exact multiplicative order for
unknown prime labels, or abundance. It is intentionally a necessary
relaxation.

## 8. Independent referee packet

Review these changed M3 files in full:

- sigmagraph/vertex_types.py
- sigmagraph/relaxation.py
- tests/test_relaxation.py
- README.md
- notes/m3-design-report.md (this report)

Review the unchanged checker and mathematical references alongside them:

- sigmagraph/certificates.py and tests/test_certificates.py
- notes/computational-discharging-draft2.tex
- notes/OPNs-and-sigma-graphs_AI-notes-draft19.tex (especially sec:lp)
- notes/computational-discharging-roadmap.md
- sigmagraph/arith.py, graph.py, layers.py, cuts.py
- tests/test_layers.py, tests/test_cuts.py, tests/test_cuts_referee.py,
  tests/test_notes.py

For the separate M2 status correction, inspect the one-line diff in #6
and tests/test_cuts.py::test_scope.

Please reconstruct the typed certificate independently from the generated
rows; check partition coverage including primes dividing the chosen
modulus; check all universal zero predicates against actual layer
arithmetic; test scaled singleton/Euler counts; verify the inactive
Euler phantom witness and the integral phantom-free nonrealizability
example; and rerun the full test suite before merging.


## 9. Revisions after Claude's independent referee report

Claude recommended acceptance with minor revisions and reported no
mathematical errors, 742 passing tests at 41f8220, and independent
arithmetic, sparse certificate and numerical LP checks.

### Conditional ratio cap

The uncapped 3-free ratio model is intentionally retained, but its
numerical optimum is 4/3, not 12/5. Its scaled Euler count can be much
too large for a plausible support size. With the explicit hypothesis
omega>=W, Euler uniqueness gives scaled Euler count <=1/W. The
ratio-only min_omega option adds this exact row; W is a positive
integer, not a built-in theorem, and is recorded in assumptions and
certificate metadata. The default None adds no cap.

The common homogeneous part of the affine toy certificate proves
5*scaled_Omega - 12*scaled_omega + 9*scaled_Euler >= 0. Add nine
times the cap and twelve times the normalization equality, then
divide by five. This gives the exact conditional bound
Omega/omega >= 12/5 - 9/(5W). The helper toy_ratio_problem verifies
this without SciPy. In particular W=10 and W=100 give 111/50 and
1191/500. No new OPN theorem or assumed universal W is claimed.

### Sparse checking and public type validation

The original dense M0 interface is unchanged. Its module now also
contains an independent sparse checker: each row has a relation,
indexed coefficients and RHS, and the checker validates all entries
and multiplier signs. It uses O(n + nnz) arithmetic operations, apart
from rational bit complexity, with O(n + m + max_row_nnz) working
space for supplied rows; n is objective dimension and m is row count.
LPModel.verify passes only nonzero-weight rows, and never calls
ConstraintRow.dense. Tests compare the new and original checkers,
corrupt indices/scalars/signs, and prohibit dense conversion on a
model of >10,000 variables.

The unmerged public module types.py was renamed vertex_types.py;
no types.py compatibility shim is left because that would preserve
standard-library shadowing. VertexType validates its fixed exponent
or infinite progression, interval, residue, Euler status and key.
Bounded multi-exponent ranges are rejected rather than silently
misinterpreted. Public level predicates also reject invalid levels.

### Stable provenance references

Generated lemma fields now use existing Draft 19 LaTeX labels
prefixed D19 (sec:lp, sec:notation, cor:defect, prop:layers,
lem:order, rem:sylvester, thm:zsigmondy, sec:blowup, sec:exceptional).
D2:sec2:mod3-capacity denotes the named modulo-3 capacity proposition
in companion Draft 2 section 2. M3:nonprimitive-divides-level denotes
the squarefree-polynomial proof in section 4 of this report: if a
prime r does not divide d, X^d-1 has no repeated roots modulo r;
hence a root of Phi_d has order exactly d. This is the precise
reason for the nonprimitive exclusions, not the LTE formula alone.

### Independent tests and remaining work

The supplied test_relaxation_referee.py is incorporated with
attribution and minimal adaptations: renamed module imports,
updated ratio test using the public API and exact independent checker,
and a corrected exclusion-harness guard (two non-singleton types
both have singleton=None, which must not skip an ordinary edge).
The repeated row index lookup is hoisted out of its inner loop.
SciPy is installed by the optional test extra so CI exercises numerical
LP cross-checks; it remains absent from the runtime dependency list.
The exact proofs remain solver-independent.

Minimal dual certificates, additional singleton detection, admitting-level
count variables and a solver adapter remain optional future enhancements.
None of M4 has been started.
