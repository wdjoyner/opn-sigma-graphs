# sigmagraph — σ-graphs of integers and odd perfect numbers

**Research paper · Draft 1.** [Odd perfect numbers with two large even exponents](notes/two-large-exponents-draft1.pdf)
([LaTeX source](notes/two-large-exponents-draft1.tex)).
Run `python -m examples.two_large_exponents` from the repository root to
check the finite implication H = 2 and v₃(N) ≥ 8 ⇒ v₃(N) ≥ 240.
Section 5 lists the earlier exclusions needed to remove the hypothesis on v₃(N).


Companion code and notes for **"Odd Perfect Numbers as Edge-Weighted
Digraphs"** (David Joyner, working notes prepared with Claude, Gemini and
ChatGPT). The notes are in [`notes/`](notes/):
[PDF](notes/OPNs-and-sigma-graphs_AI-notes.pdf) and
[LaTeX source](notes/OPNs-and-sigma-graphs_AI-notes.tex).

The **σ-graph** of an integer `n > 1` is a weighted digraph on primes. Its
vertices are the primes dividing `n·σ(n)`. The edge `s → r` has weight
`v_r(σ(s^a))`, where `s^a` is the exact power of `s` in `n`. So an edge says
"the prime `r` occurs in the local divisor sum at `s`", and its weight says
how often.

This package computes these graphs exactly and reproduces every numerical
example in the notes as a test.

## Draft 19 and computational discharging

- [Draft 19 (LaTeX)](notes/OPNs-and-sigma-graphs_AI-notes-draft19.tex): adds the general defect-corrected cut proposition and proof used by M2.
- [Draft 18 (LaTeX)](notes/OPNs-and-sigma-graphs_AI-notes-draft18.tex): incorporates Neon's technical referee corrections to Draft 17, including the all-prime defect vector, smallest-prime obstruction, loopless quotient structure, sharper Hall count, notation, and explicit layer constraints.
- [Draft 17 (LaTeX)](notes/OPNs-and-sigma-graphs_AI-notes-draft17.tex): defines conventional graph blow-ups, cyclotomic fibers and their neighborhoods, and proves the adjacency-factorization and spectral identities. Draft 16 is retained below.
- [Draft 16 (LaTeX)](notes/OPNs-and-sigma-graphs_AI-notes-draft16.tex): incorporates Neon's review of Draft 15, corrects directed-Laplacian conventions and appendix cross-references, and clarifies the cyclotomic blow-up and LP model. [Draft 15](notes/OPNs-and-sigma-graphs_AI-notes-draft15.tex) is preserved. The PDF linked above is the earlier version, not a compiled Draft 16.
- [Companion paper, Draft 2](notes/computational-discharging-draft2.tex): revised after independent referee Neon’s report; precise LP and layer constraints, a worked discharging proof, and explicit limits of local capacity methods. [Draft 1](notes/computational-discharging-draft1.tex) is retained for comparison.
- [Research and programming roadmap](notes/computational-discharging-roadmap.md): milestones, model recommendations, and the next Codex task.

The starter verifier in `sigmagraph/certificates.py` checks rational linear
certificates independently of an LP solver. Try
`python -c "from sigmagraph.certificates import toy_certificate; print(toy_certificate())"`.
It does not validate the number-theoretic premises or establish a new OPN
bound. The M1 cyclotomic layer representation is described below. The M3 typed LP relaxation is described below.

## The earlier notes in brief

The notes examine an AI-generated research program that attacks the odd perfect number problem through the σ-graph of a hypothetical odd perfect number. The program builds on a 2026 preprint of Rodgers, whose basic order criterion for edges is false; the notes give the corrected criterion. Their assessment: the arithmetic is correct, the small lemmas are mostly classical facts in graph language, and the two "breakthrough lemmas" restate the conjecture rather than reduce it. Along the way the notes prove a few small results: the σ-graph of an odd perfect number is strongly connected, most of its logarithmic flow travels around cycles, and no odd perfect or multiperfect number has a symmetric σ-graph. The central observation is that being an odd perfect number is equivalent to a Poisson equation on the σ-graph, with the vector of log-primes as potential. A final section sketches a more realistic program (discharging, linear-programming duality, undirected reformulations) and asks what harmonic morphisms and equitable partitions can do with that equation.

## What it computes

For any integer `n > 1`:

* the **extended** and **internal** σ-graphs, with boundary vertices
  (primes dividing `σ(n)` but not `n`);
* the **defect vector** `d(n)`, with the check `σ(n)/n = ∏ r^{d_r}`
  (`n` is perfect exactly when `d(n) = e_2`);
* the **Poisson operator** `L = diag(a) − W`, with the checks
  `Lℓ = −η` and `1ᵀL = −d(n)ᵀ`, where `ℓ = (log p)` and `η` holds the local
  log-abundancies;
* the **order/LTE type** of each edge between odd primes (order-one,
  Wieferich-type, multiplier);
* strong connectivity and strongly connected components;
* the canonical **arithmetical structure** `(R, S)` with `S` = in-degrees
  (Lorenzini, extended to digraphs), and its **critical group** via the
  Smith normal form;
* the quadratic-form ("energy") identity;
* divisor graphs `D(n)`, Hasse graphs `H(n)`, their partition function, the
  edge-weighted form of the abundancy, and "deficient twins" with the same
  unlabeled divisor graph;
* LaTeX tables and TikZ pictures.

All arithmetic is exact (integers, rationals, Smith normal form). Floating
point is used only for logarithms in the Poisson and energy checks.

## Install

```bash
git clone https://github.com/wdjoyner/opn-sigma-graphs.git
cd opn-sigma-graphs
python -m pip install -e ".[test]"
```

The only runtime dependency is [SymPy](https://www.sympy.org).

## Use

```bash
$ python -m sigmagraph 120
n = 120 = 2^3 * 3 * 5
sigma(n) = 360,  h(n) = 3  (3-perfect)
vertices: [2, 3, 5]   boundary: []
edges (source -> target : weight):
  2 -> 3 : 1
  2 -> 5 : 1
  3 -> 2 : 2
  5 -> 2 : 1
  5 -> 3 : 1
defect d(n): {2: 0, 3: 1, 5: 0}
strongly connected: True
arithmetical structure R = {2: 1, 3: 1, 5: 2}
                       S = {2: 3, 3: 2, 5: 1}
critical group invariant factors: [2]
```

Other options:

```bash
python -m sigmagraph 945 --json       # everything, as JSON
python -m sigmagraph 945 --latex      # vertex table for LaTeX
python -m sigmagraph 15  --tikz       # TikZ picture (boundary vertices dashed)
python -m sigmagraph 945 --internal   # internal graph only
python examples/survey.py --count 20  # survey of small multiperfect numbers
```

From Python:

```python
from sigmagraph import SigmaGraph, edge_type

G = SigmaGraph(945)
G.edges()          # [(3, 2, 3), (3, 5, 1), (5, 2, 1), (5, 3, 1), (7, 2, 3)]
G.defect()         # {2: 7, 3: -2, 5: 0, 7: -1}
G.check_defect()   # True: 128/63 = 2^7 3^-2 7^-1

edge_type(7, 8, 3) # order-one edge of weight 2: sigma(7^8) = 3^2 * 19 * 37 * 1063
```

## Cyclotomic blow-up (M1)

```python
from sigmagraph import CyclotomicBlowup, SigmaGraph

b = CyclotomicBlowup(120)
assert b.complete
assert b.condense() == SigmaGraph(120).W
assert b.condense(extended=False) == SigmaGraph(120, extended=False).W
b.condense(extended=False, odd_only=True)
```

Prime vertices are integers; intermediate vertices are pairs (source, level).
Each source has a unit-weight edge to every layer for a divisor d > 1 of
a+1. Layer-to-prime weights are exact valuations. The layer's contributions
retain the source, exponent, level, target, multiplicity, and primitive
status (multiplicative order equals level). Prime 2 is retained in the
extended graph; its incoming contributions from odd sources are nonprimitive.
Boundary primes have exponent zero and no outgoing edges.
The internal projection includes 2 if it divides n; the internal odd
projection excludes it. Layers attached to retained sources remain even if
all of their outgoing edges are omitted by a projection.

Examples: Phi_3(13) = 3 * 61 (3 is nonprimitive, 61 primitive);
Phi_5(3) = 11^2 (one primitive target with weight two).
For 7^8, levels 3 and 9 both contribute to target 3, and condensation
adds their weights. For 3^11 the levels are 2, 3, 4, 6, 12.

By default the layer factorization is unrestricted. Optional
`limit=` is passed to SymPy factorint for each layer; it is not a time
or memory bound, and the input integer is still factored without a limit.
Each layer records its exact value, known contributions and unresolved
cofactor (1 when complete). The identity value = cofactor * product of
known prime powers holds even when incomplete. Composite cofactors are
not vertices. Condensation refuses incomplete inputs by default;
`allow_partial=True` explicitly requests known-edge lower bounds, not
a complete graph. A partial graph's vertex list and boundary list may
omit unknown primes. The implementation uses SymPy isprime, which is
deterministic below 2^64 but uses a BPSW probable-prime test above that
threshold; completeness is relative to that backend, not a primality
certificate for arbitrary large inputs. No OPN-specific assumptions are
used, and huge exponents are not a supported computational regime.

## Exact cuts and capacity checks (M2)

For a subset A of the extended prime vertices, let I and O be the
products of target prime powers on incoming and outgoing crossing edges,
and let D be the product of r**(incoming_degree(r)-a[r]) for r in A.
For every integer, h(M) = D * O/I, where M is the product of the input
prime powers indexed by A. Boundary vertices carry exponent zero.
This follows by cancelling internal edge products; it does not require
perfectness.

```python
from sigmagraph import (CyclotomicBlowup, extended_cut, opn_cut,
                        valuation_balance, opn_balance, opn_capacity,
                        opn_layer_capacity, formal_abundancy, DESCARTES_SPOOF)

b = CyclotomicBlowup(45)  # Euler form, but not perfect
c = extended_cut(b, {3})
assert c.abundancy == c.recovered_abundancy  # 13/9
c = opn_cut(b, {3})
assert c.equality.status == "fail"
assert c.predicted_abundancy * c.cut.incoming == c.cut.outgoing
assert all(x.status == "pass" for x in valuation_balance(CyclotomicBlowup(120), 3))
assert formal_abundancy(DESCARTES_SPOOF) == 2  # NOT genuine abundancy
```

The OPN predicates accept Euler-form inputs (one odd exponent, with
the special prime and its exponent 1 mod 4, and all bases odd).
For a nonempty proper subset of the internal odd support, the
conditional OPN formula is h(M) = 2**epsilon * O/I, with epsilon=1
when the Euler prime is inside the subset. Equality and two separate bounds are checked with Fraction arithmetic:
`abundancy_bounds` tests 1 < h(M) < 2 directly, and `ratio_bounds`
tests 1 < 2**epsilon * O/I < 2. The legacy `inequalities` property
combines them.
The extended graph's defect correction is NOT silently assumed zero
on a general input.

`valuation_balance(b,k)` checks incoming valuations against a+v(k)
on the union of the extended vertices and prime factors of k.
`opn_balance` checks Euler form, odd closure and k=2 balance.
`opn_capacity` checks the companion Draft 2 modulo-3 exceptional
supply equality, the ordinary 1-mod-3 demand on 3, and (when 3 does not
divide n) the toy inequality A >= X. `opn_layer_capacity` checks the
primitive-divisor obligation for each layer, retaining multiplicity in
the underlying valuation balances. A pass of an individual necessary
condition does not imply perfectness.

Checks use the string-compatible `Status` enum: pass, fail, unresolved,
not_applicable. `any_fail(checks)` detects a failed predicate. Non-Euler
inputs fail the Euler-form predicate in all three OPN check collections;
`opn_cut` raises ValueError for invalid cut requests (including non-Euler
inputs), since no Euler cut result exists.
Cut results identify their scope (`extended` or `internal_odd`) and
store crossing products as sorted tuples of prime/exponent pairs.
The `incoming` and `outgoing` properties materialize integers on demand;
`exact` marks whether the products are exact. Exact abundancy and ratios
can still require large integers. Condensation is cached per projection
and returns defensive copies; graph data must not be mutated after
construction.

For an incomplete M1 factorization, crossing products are lower
bounds individually, NOT bounds on their ratio. No recovered ratio
is returned. Known excess incoming weight, known odd boundary
primes, and violations of arithmetic inequalities independent of
factorization can still fail; otherwise incomplete balances and
cuts stay unresolved. A known internal primitive target suffices for
its individual layer obligation. Fixed labels and exponents are
required; this is not yet a factor-chain search over unknown support.
Primality limitations are inherited from M1.

The separate formal_abundancy API only multiplies formal local sums;
a composite base is not a prime-adic vertex. Bases need not be coprime;
the result in that case is still only a formal product. It is a diagnostic, not
an OPN certificate. The separate typed LP model is implemented in M3.

## Typed LP relaxation and exact provenance (M3)

M3 models necessary conditions for a hypothetical OPN, not for arbitrary
integers. A finite covering partition of its odd prime/exponent pairs is
generated from residue classes modulo a multiple of 12, a separate class
for 3 (unless explicitly excluded), Euler status, fixed exponent prefixes
and unbounded tails, and optional half-open prime-size intervals with an
unbounded final interval. A type is not a prime label.

```python
from sigmagraph.relaxation import build_model, toy_problem

model, objective, bound, weights = toy_problem()
assert model.verify(objective, bound, weights)
# The exact implication is 5*Omega - 12*omega >= -9 for a 3-free OPN.
# The target is not a premise. No LP optimizer is needed.
print(len(model.types), len(model.variables), len(model.rows))

import json
record = model.certificate_record(objective, bound, weights, solver="none")
print(json.dumps(record, indent=2))  # versioned sparse rational rows and proof
```

For a different affine slope or a homogeneous ratio objective:

```python
affine = build_model(three_free=True, levels=(2, 3, 5),
                     nonspecial_fixed=4, special_fixed=5,
                     prime_cuts=(100,))
c = affine.affine_objective("12/5")  # Omega - (12/5)*omega
ratio = build_model(normalization="ratio", min_omega=10)
c_ratio = ratio.ratio_objective()  # normalized Omega, i.e. Omega/omega
```

The affine Euler count is one; the ratio model instead normalizes the total
count to one and scales every other mass and count together. The scaled
Euler count can approach zero in the LP closure. These are different
models: a slope does not silently give an affine constant. Without a cap,
the default 3-free ratio relaxation has numerical optimum 4/3; that is
a weakness of the abstract model, not a sharp OPN bound. The optional
`min_omega=W` in ratio mode explicitly assumes omega(N)>=W and caps
the scaled Euler count at 1/W. No value of W is silently assumed.

```python
from fractions import Fraction
from sigmagraph.relaxation import toy_ratio_problem

m, c, b, w = toy_ratio_problem(10)
assert b == Fraction(111, 50)
assert m.verify(c, b, w)
```

This exact certificate derives Omega/omega >= 12/5 - 9/(5W) for
3-free OPNs under the additional hypothesis omega>=W. The cap and
hypothesis are recorded in the exported proof. The uncapped mode is
retained for experiments; it does not enforce an unscaled Euler count.

The variables have stable identifiers: `x:<type>`, `A:<type>`,
`y:<source>:<target>`, `p:<source>:<level>:<target>` (primitive),
`n:<source>:<level>:<target>` (nonprimitive), and
`res:<source>:<target>` (untracked layers). The tracked total is represented
by the sum of its two parts. All variables are nonnegative, and each edge
is the sum of its tracked and residual parts. Constraint rows have unique
IDs, rational coefficients and RHS, scope, hypotheses, and lemma citations.
The index maps names to column numbers; rows expose sparse coefficients
and a dense representation. All scalar input accepts integers,
Fraction objects, or exact rational strings, not floats or booleans.

An exact integer example of the difference between aggregation and OPN
feasibility:

```python
from sigmagraph import CyclotomicBlowup
from sigmagraph.relaxation import build_model, residual
from sigmagraph.vertex_types import classify

m = build_model(nonspecial_fixed=4)
b = CyclotomicBlowup(5 * 3**4 * 11**2)
point = m.aggregate_internal(b)
s = classify(m.types, 3, 4, False)
t = classify(m.types, 11, 2, False)
assert point[m.index[residual(s, t)]] == 2  # Phi_5(3) = 11**2
assert not m.is_feasible(point)  # not perfect
```

The diagnostic projection deliberately omits boundary primes; it rejects
unresolved factorizations rather than claiming their known valuation sums
are exact. LP residual layers mean *untracked levels*, not unresolved M1
factorization cofactors. Phantom mass (`A_t > 0` with `x_t = 0`) in unbounded
classes, including an inactive Euler subtype, is retained and reported by
`model.phantom_sinks(point)`. No arbitrary upper bounds or unjustified
edge exclusions are generated. A feasible abstract LP point, even an
integral phantom-free one, does not demonstrate arithmetic realizability.
The independent M0 verifier now has an exact sparse entry point,
while its original dense API is unchanged. Sparse verification does not
materialize a dense matrix. The type module is named
`sigmagraph.vertex_types` to avoid shadowing Python's standard-library
`types` when run from the package directory. The verifier certifies only
linear algebra; arithmetic
premises and exhaustive partition coverage still require review.

See [M3 design and implementation report](notes/m3-design-report.md)
for the derivations, certificate expansion, limitations, and referee
checklist. No optimizer is required by M3 or M4. SciPy is an
optional test dependency used only for numerical cross-checks in the
independent referee suite (skipped when unavailable).

## Tests

```bash
pytest -q
```

The tests in [`tests/test_notes.py`](tests/test_notes.py) reproduce the
numerical examples of the notes: divisor functions, the catalog of perfect,
abundant and deficient numbers, the Descartes spoof, the order/LTE
classification (including the counterexamples to Theorem 5.1 of Rodgers'
preprint), the σ-graphs of 6, 12, 15, 28, 120 and 945, the defect table, the
Poisson operators, the arithmetical structures and critical groups of small
multiperfect numbers, and the divisor-graph examples.

## Data

`sigmagraph.MULTIPERFECT` holds the first 26 multiperfect numbers after 1
(the start of OEIS A007691); the tests check each one. For the full list of
known multiperfect numbers, download a published table and read it with
`sigmagraph.data.load_multiperfect(path)`.

## Status and scope

This is exploratory research code. Nothing here proves or claims progress
toward proving that odd perfect numbers do not exist. The notes explain which
statements are classical, which are new but elementary, and which are open.

## License

Code: MIT (see [`LICENSE`](LICENSE)). The notes in [`notes/`](notes/) are
© David Joyner.


## Ochem--Rao benchmark (M4)

M4 reproduces Theorem 1 of [Ochem--Rao](https://www.lirmm.fr/~ochem/opn/opnf.pdf):
`7*Omega - 18*omega >= -31` for hypothetical odd perfect numbers.
The affine model adds exactly one OPN-specific counting row to M3:
injectivity of normalized Phi_3 values at distinct prime labels limits
the number of exponent-2 sources that can produce only one non-3 factor.
No target inequality is a premise; no optimizer or exponent cap is used.

```python
from sigmagraph.ochem_rao import ochem_rao_problem
model, objective, bound, weights = ochem_rao_problem()
assert bound == -31
assert model.verify(objective, bound, weights)
```

The [design report](notes/m4-design-report.md) contains the reconstructed
proof, premise inventory, row provenance, exact multiplier expansion,
and abstract extremal and phantom-mass analysis. The
[committed selected-row certificate](notes/ochem-rao-certificate.json)
uses the version-1 record format with nonzero-weight rows only, and the
full column order. To regenerate the full model record:

```sh
python -m sigmagraph.ochem_rao > ochem-rao-full.json
python -m pytest tests/test_ochem_rao.py
```

The default relaxation has an abstract feasible point of value -29
(and the report explains the matching LP lower bound). It is not an
arithmetically realizable OPN. The M4 benchmark itself remains unchanged.


After Claude's independent review, the matching lower bounds can also
be checked without a solver:

```python
from sigmagraph.ochem_rao import sharpened_ochem_rao_problem
for options, expected in [({}, -29), ({"three_free": True}, -15)]:
    model, objective, bound, weights = sharpened_ochem_rao_problem(**options)
    assert bound == expected and model.verify(objective, bound, weights)
```

Both constants are exact optima of their default abstract LPs. The
unconditional -29 and conditional -15 inequalities follow from the
combined M3/M4 premises, but are not claimed as new literature bounds.
The original -31 certificate and interface remain unchanged.
The independent referee suite tests the arithmetic, exact certificates
and row mutations, using SciPy only for exploratory LP solves followed
by exact dual checks.


## Clayton–Hansen benchmarks (M5)

M5 reconstructs the two inequalities of [Clayton and Hansen,
Integers 23 (2023), A79](https://math.colgate.edu/~integers/x79/x79.pdf):

- 37*Omega - 99*omega >= -187 for every hypothetical OPN;
- 19*Omega - 51*omega >= -46 under the additional hypothesis that 3 does not divide N.

The new module extends M4 by auxiliary source-pattern and target-incidence
counts and their justified inequalities. It leaves the typed partition,
unbounded residual classes and all M4 constraints unchanged (apart from
extending their column dimension). No target inequality is a premise,
and no LP solver or integer rounding is needed.

```python
from sigmagraph.clayton_hansen import clayton_hansen_problem

for free, expected in [(False, -187), (True, -46)]:
    model, objective, bound, weights = clayton_hansen_problem(three_free=free)
    assert bound == expected
    assert model.verify(objective, bound, weights)
```

Pass `typed=False` for the small published counting relaxation. The
[design report](notes/m5-design-report.md) gives the arithmetic
reconstruction, premise inventory, exact multipliers, and limitations
of the abstract extremal witnesses. The independent
[referee packet](notes/m5-referee-packet.md) describes the review scope.

Version-1 compact certificates:
[unconditional](notes/clayton-hansen-unconditional-certificate.json) and
[3-free](notes/clayton-hansen-three-free-certificate.json).
Generate full records (add `--typed` for the typed lift):

```sh
python -m sigmagraph.clayton_hansen
python -m sigmagraph.clayton_hansen --three-free
python -m pytest tests/test_clayton_hansen.py -q
```

The aggregate statistics admit abstract points that need not correspond
to actual distinct prime labels. The diagnostic projection requires
complete factorization and closure of exponent-two non-3 sources;
it does not establish perfectness. This milestone reproduces existing
literature bounds; it makes no novelty claim and does not begin M6.


## Euler-image capacity refinement (M6)

The M5 extremal configurations motivate reserving the incoming exponent
capacity of the Euler prime if it is the image of a single-factor
exponent-two source. The [M6 design report](notes/m6-design-report.md)
proves the strengthened capacity row and two endpoint residue restrictions,
and gives exact before/after comparisons.

```python
from sigmagraph.euler_capacity import euler_capacity_problem

for free, expected in [(False, -186), (True, -45)]:
    model, objective, bound, weights = euler_capacity_problem(three_free=free)
    assert bound == expected
    assert model.verify(objective, bound, weights)
```

These are one-unit improvements of the scaled M5 constants at the
same slopes. No novelty or record-bound claim is made. Claude's
referee report identified a superseding preprint by Mark Petrosian.
The manuscript has since been supplied and its main argument and
certificates reconstructed in M6.1 (see below). See the design
report for the conditional comparison and the relation to Clayton–Hansen
Section 6. Both M5 and M4 benchmarks remain unchanged. The default
abstract LP optima are attained by integral points, not actual OPNs;
the three typed-only rows do not change these optima.

The [author response](notes/m6-referee-response.md) records the
minor revisions. The independent suite is
`tests/test_euler_capacity_referee.py`; it uses exact Fraction
arithmetic for proof checking and optional SciPy for diagnostics only.

Exact version-1 compact certificates:
[unconditional](notes/m6-unconditional-certificate.json) and
[3-free](notes/m6-three-free-certificate.json). Use
`python -m sigmagraph.euler_capacity --typed --three-free` for a full
typed record. See the [referee packet](notes/m6-referee-packet.md).
M6 does not implement M7.


## Petrosian combined-capacity benchmark (M6.1)

The M6 referee's prior-work lead is confirmed by the supplied
manuscript: Mark Petrosian, *A capacity refinement of the Clayton
and Hansen bounds for odd perfect numbers*, 2 December 2026, 16 pp.,
[DOI 10.5281/zenodo.24730894](https://doi.org/10.5281/zenodo.24730894)
(confirmed by the independent referee). His combined row K+ improves both slopes. We reproduce it and its
exact duals in our compact and typed models, preserving M0–M6.

```python
from sigmagraph.petrosian import petrosian_problem
for free, expected in [(False, -141), (True, -69)]:
    m, c, b, w = petrosian_problem(three_free=free)
    assert b == expected and m.verify(c, b, w)
```

The objectives are 28 Omega - 75 omega and 29 Omega - 78 omega.
Use `typed=False, retain_m6=False` for the exact published compact
model. The default retains the M6 rows and includes a residue-one
capacity restriction. Exact recession directions and attaining
points compare these relaxations in the
[design report](notes/m6-1-design-report.md).

[General certificate](notes/petrosian-unconditional-certificate.json),
[3-free certificate](notes/petrosian-three-free-certificate.json),
[referee packet](notes/m6-1-referee-packet.md).

Section 15's conditional sensitivity is a separate experiment:
`conditional_problem(Fraction(1,2), three_free=True)` uses a
conjectural fresh-target average, not an established OPN condition.
The normal verifier rejects its certificate unless explicitly
called with `allow_conjectural=True`; the standard JSON exporter
rejects it. No positive parameter is used in the main model.
No novelty claim or M7 implementation.

For serialized version-1 certificates, use the scope-aware verifier:

```python
import json
from pathlib import Path
from sigmagraph.certificates import verify_certificate_record

record = json.loads(Path("notes/petrosian-unconditional-certificate.json").read_text())
assert verify_certificate_record(record)
```

It rejects nonzero multipliers on declared conjectural rows and validates
record dimensions and identifiers. It is not a provenance/authenticity
checker; verify the mathematical premises independently. The lower-level
`verify_sparse_certificate` checks only linear arithmetic.

See the [M6.1 author response](notes/m6-1-referee-response.md) for
independent review, the 85 referee tests, and future research directions.


## M7a — Restrained exponent configurations (proposed)

In the conditional slice H=1 with exceptional prime 3, the typed
M6.1 model now includes selected Ochem–Zelinsky restrictions and an exact
certificate for X <= 2*v_3(N)+2. The large literature lower bound on
v_3(N) is opt-in; no upper bound or huge-power enumeration is used.

```python
from sigmagraph.restricted import restrained_capacity_problem, abstract_point
m, c, b, w = restrained_capacity_problem()
assert m.verify(c, b, w)
from sigmagraph.certificates import verify_certificate_record, RESTRAINED_ASSUMPTION
record = m.certificate_record(c, b, w)
assert verify_certificate_record(record, accepted_assumptions=(RESTRAINED_ASSUMPTION,))
assert m.is_feasible(abstract_point(m, 10))  # abstract LP point only
```

See [the design report](notes/m7-design-report.md) and
[referee packet](notes/m7-referee-packet.md). The explicit unbounded
family shows that this relaxation alone cannot bound X by H. H=2 and
additional capacity refinements are deferred to M7b and M7c.

The M7a record verifier rejects nonzero restricted or imported multipliers
without explicit acceptance of the respective assumptions. See
[author response](notes/m7a-referee-response.md). The external Singh
formalization is not an installed premise.

## H=2 restricted slices and S-unit bound (M7b)

The [M7b design report](notes/m7b-design-report.md) establishes the
ordinary-source inequality X <= 2*v3(N)+R(H) using an explicit uniform
S-unit bound independent of all exceptional exponent sizes. With bounded
v3 this gives an effective, but astronomically large, upper bound on N
via Nielsen. The three H=2 slices preserve the general M6.1 typed rows,
columns and API. Optional residue-count slices make small-support
exclusions explicit. No H=2 nonexistence theorem is claimed.

```python
from sigmagraph.restricted_h2 import h2_capacity_problem, h2_finite_problem
from sigmagraph.certificates import M7B_CASES, M7B_BS_ASSUMPTION, verify_certificate_record
m, c, b, w = h2_capacity_problem("exceptional")
assert m.verify(c, b, w)
assert verify_certificate_record(m.certificate_record(c, b, w),
    accepted_assumptions=(M7B_CASES["exceptional"], M7B_BS_ASSUMPTION))
m, c, b, w = h2_finite_problem("ordinary")
assert m.verify(c, b, w)  # upper bound on X, not a finite enumeration
```

The exceptional-3 slice still admits integral phantom-free aggregate
families with unbounded X. See the design report and
[referee packet](notes/m7b-referee-packet.md). No unverified 2026
preprint exclusion is installed.

The [M7b.1 referee response](notes/m7b-1-referee-response.md) records the
independent review and revisions. The zero-eligible exceptional-3 branch
also has an exact phantom-free aggregate family, via
`h2_zero_eligible_point`. The whitelist and explicit Nielsen assumptions
harden the certificate gate; this is not record authentication.

## M7b.2: exact smooth-support abundancy exclusion

The [M7b.2 design report](notes/m7b-2-design-report.md) supplies an
independently reconstructed computer-assisted proof that a 3-free OPN
cannot have H<=2: compress the eligible prime supports of ordinary
sources up to 2000 into a finite set and bound the entire remaining
abundancy product analytically. The exact upper bound is below 19/10
in each of the three possible support sizes. No exceptional-exponent
cap, S-unit constant, or unverified external computation is a premise.
The result is proposed for independent review, not a priority claim.

```python
from sigmagraph.restricted_h2_refined import (
    three_free_abundancy_record, verify_three_free_abundancy_record,
    three_free_exclusion_problem,
)
assert verify_three_free_abundancy_record(three_free_abundancy_record())
m,c,b,w = three_free_exclusion_problem()
assert m.verify(c,b,w)  # 0 >= 1, conditional on the arithmetic proof
```

The optional M7b.2 model retains all M7b.1 rows and columns. Its
exceptional-3 k=0 and k=1 slices have an additional largest-source
size-order inequality but still admit exact phantom-free unbounded
families. Other slices are not excluded. See the
[referee packet](notes/m7b-2-referee-packet.md).

### M7b.2 independent review

Claude independently reproduced the exact smooth-support proof and
the rational bounds. Section 2 of [Ochem–Zelinsky (2026), arXiv:2607.19746](https://arxiv.org/html/2607.19746v1#S2)
is the precedent for the small exponent-pair enumeration and convergent
abundancy tail in the restrained H=1 case. The project extends that
method by support compression and an exact rational certificate for H<=2.
The proof pins (L,D)=(2000,9) and uses the Euler residue condition.

The [author response](notes/m7b-2-referee-response.md) records the
minor revisions and the referee's complementary smallest-source cut,
available with `smallest_source=True` in
`build_h2_refined_model("exceptional", eligible_count=0)` (also k=1).
The original benchmark remains the default. Exact modified phantom-free
families survive both cuts; these are LP witnesses, not OPNs.

## M7b.3a: small 3-adic valuations

The [M7b.3a design report](notes/m7b-3a-design-report.md) proposes an
independently reconstructed exact factor-chain/abundancy exclusion of
H=2 with v3(N)=4. First 11 is forced high, the Euler prime is forced
1 mod 12, and X<=10 by M7b.1. A disjoint finite-label search with a
rigorous upper envelope for arbitrarily large remaining labels closes
all branches. It never caps either exceptional exponent. The arithmetic
proof requires the prior Nielsen and classical prime-power results.

The same module excludes v3(N)=6,k=0 by an elementary forced chain,
and derives necessary nonordinary-label cuts for v3(N)=2 and 6.
The remaining f=2 (k=2,3) and f=6 (k=1,2) cases are open in the
project. A regular-source analytic tail valid in the presence of 3
is implemented but does not yet close these cases.

```python
from sigmagraph.restricted_h2_small_v3 import (
    small_v3_record, verify_small_v3_record,
    build_small_v3_model, small_v3_exclusion_problem,
)
from sigmagraph.certificates import verify_certificate_record
assert verify_small_v3_record(small_v3_record())
m,c,b,w = small_v3_exclusion_problem(4)
assert m.verify(c,b,w)
assert verify_certificate_record(m.certificate_record(c,b,w),
                                 accepted_assumptions=m.assumptions)
m = build_small_v3_model(6,eligible_count=1)  # necessary cuts only
```

See the [exact arithmetic record](notes/m7b-3a-arithmetic-record.json)
and [independent referee packet](notes/m7b-3a-referee-packet.md).
The new rows are explicitly valuation-scoped, retaining prior rows and
columns. Nazarov's reported results are not premises; the manuscript
and supplements were not accessible. No M7c/M8 work is started.

## M7b.3b: ordinary 3, disjoint finite/analytic abundance bounds

The [M7b.3b design report](notes/m7b-3b-design-report.md) gives partial
exclusions for H=2 and v3(N)=2. Prime 5 cannot be ordinary, and exactly
one of 5 and 7 must divide N. If the Euler prime is 2 mod 3, it must
be 5 and its exponent is at least nine, with 3 not dividing e+1.
The other Euler residue remains open. In particular, we do not claim
a complete f=2 exclusion.

The proof separates unprocessed labels into finite nonordinary,
ordinary residue-one and irregular residue-two slots and a regular
residue-two smooth-value tail. Unknown support labels are bounded
by monotone lower labels and exact rational geometric sums. Pending
forced labels share the finite slots, and the actual regular and
finite-slot classes are disjoint. No exceptional exponent cap is used.

```python
from sigmagraph.restricted_h2_ordinary_three import (
    two_record, verify_two_record, build_ordinary_three_model,
    ordinary_three_problem,
)
from sigmagraph.certificates import verify_certificate_record
assert verify_two_record(two_record())
m,c,b,w = ordinary_three_problem("euler2-minexp")
assert m.verify(c,b,w)
assert verify_certificate_record(m.certificate_record(c,b,w),
                                 accepted_assumptions=m.assumptions)
m = build_ordinary_three_model(eligible_count=3)  # 7 required
```

See the [arithmetic record](notes/m7b-3b-arithmetic-record.json)
and [referee packet](notes/m7b-3b-referee-packet.md). The optional
model retains all M7b.3a rows and columns. Nielsen and the reviewed
classical small-support exclusions are explicit assumptions for
the computed restrictions. The ordinary-5 exclusion is elementary.
Nazarov's reported full exclusions are not premises. No M7b.3c,
M7c or M8 work is included.

## M7b.3c: exceptional 3 with v3(N)=6

The [M7b.3c design report](notes/m7b-3c-design-report.md) proposes a
complete exclusion of H=2 and v3(N)=6. M7b.3a excludes k=0;
the new k=1 proof uses 88 finite ordinary-label closures and a
12-slot abundance bound, conditional on the reviewed classical
R<=2 lemma. The k=2 proof excludes 5 and7, then enumerates
1236 finite eligible-label assignments for a small ordinary
seed. Four relaxed assignments survive closure, and both final
abundancy envelopes are strictly below 2. Neither Nielsen nor
a classical source-count theorem is used for k=2. No exponent
cap or numerical LP bound is used. The independent referee reproduced
the computations and recommended acceptance with minor revisions.
The k=1 Euler cases are elementary; only the k=1 high case uses the
classical R<=2 bound. The witness tables are partial divisibility
witnesses, not full factorizations (the initial chain in Section 2
of the report uses separate exact factorizations).

```python
from sigmagraph.restricted_h2_six import (
    six_record, verify_six_record, build_six_model, six_problem,
)
from sigmagraph.certificates import verify_certificate_record
assert verify_six_record(six_record())
for k in (1,2):
    m,c,b,w = six_problem(eligible_count=k)
    assert m.verify(c,b,w)
    assert verify_certificate_record(m.certificate_record(c,b,w),
                                     accepted_assumptions=m.assumptions)
```

See the [arithmetic record](notes/m7b-3c-arithmetic-record.json),
[referee packet](notes/m7b-3c-referee-packet.md), and
[author response](notes/m7b-3c-referee-response.md).
Single-row certificates use the arithmetic theorems as premises.
The scope gate checks required assumption subsets, not authenticity
of all row fields: extra unaccepted hypotheses may pass, as may a
changed relation when the submitted linear combination still verifies.
Use canonical model rows and replay the arithmetic rather than treating
arbitrary serialized rows as authenticated theorems.
The f=2 branches remain partially reduced. No M7c or M8 work started.

## M7b.3b.2: ordinary 3, Euler-5 exclusion

The [design report](notes/m7b-3b-2-design-report.md) proposes
a complete exclusion of the surviving residue-two Euler branch
of M7b.3b, under H=2 and v3(N)=2. The preliminary cyclotomic
argument forces 13 high and the other high prime r=1 mod15
to supply the entire incoming 5-adic valuation, so 5^e divides
its exponent plus one. Finite partial divisibility witnesses
close eight small high-label branches and 25 fixed-support
assignments obtained from 81 ordinary seed closures (nine
additional seeds excluded directly). The remaining unbounded
labels are covered by a disjoint four-slot and regular smooth
tail upper envelope <2 (approximately 1.99110). No exponent
cap or assumed residue modulo 3 of a primitive target is used.

```python
from sigmagraph.restricted_h2_ordinary_three_refined import (
    record, verify_record, ordinary_three_refined_problem,
)
from sigmagraph.certificates import verify_certificate_record
assert verify_record(record())
m,c,b,w = ordinary_three_refined_problem()
assert m.verify(c,b,w)
assert verify_certificate_record(m.certificate_record(c,b,w),
                                 accepted_assumptions=m.assumptions)
```

The [arithmetic record](notes/m7b-3b-2-arithmetic-record.json)
and [referee packet](notes/m7b-3b-2-referee-packet.md) document
the proof. The optional residue-two Euler absence row requires
explicit acceptance of both M7b.3b and M7b.3b.2, Nielsen and
the classical small-support exclusions, and preserves earlier
rows and columns. The new proof conditional on Case A is
elementary apart from exact finite replay; the prior reduction
to that case uses the imports. Cases B and C receive further
necessary restrictions but remain open. Nazarov is not a
premise. Claude independently reproduced the mathematics and
arithmetic and recommended acceptance with minor revisions;
see the [author response](notes/m7b-3b-2-referee-response.md).
The new row is redundant in k=0,1,3, informative in k=2 and
the unsplit model. The optional verify_canonical_certificate
helper checks the canonical single-row certificate with explicit
assumption acceptance, without changing the generic scope gate.
No M7c or M8 work.

## M7b.3b.3: residue-one Euler, Case C k=2

The [design report](notes/m7b-3b-3-design-report.md) proposes
the complete exclusion of Case C k=2 (5 absent, 7 present)
under H=2 and v3(N)=2, conditional on the reviewed M7b.3b.2
four-assignment reduction. In all four assignments U=2 and
neither residue-one exceptional index is divisible by 3.
With fixed eligible support Q={p,r}, the 152 nonzero vectors
of total degree <=16 give no quadratic solutions satisfying
t>=5 and t=5 mod6 (six distinct integer values occur before
this filter). The exact infinite tail sum is <10^-6.
The finite label search at cutoff 300 immediately expands
forced ordinary residue-one labels, even outside the cutoff.
It visits 1171 nodes and retains five high-label branches;
each is contradicted by an elementary order and cyclotomic
divisibility witness. No exceptional exponent is capped.

```python
from sigmagraph.restricted_h2_residue_one import record, verify_record
assert verify_record(record())
```

See the [arithmetic record](notes/m7b-3b-3-arithmetic-record.json)
and [independent referee packet](notes/m7b-3b-3-referee-packet.md).
No new typed row is installed; earlier APIs and certificate
semantics are unchanged. The new result conditional on the
four assignments is elementary plus finite exact replay;
the earlier reductions use Nielsen and the reviewed classical
small-support exclusions. The partial Case B paper proof
forces the high residue-one prime to be 13 or61. In Case C
k=3, Euler 61 leaves high pairs {31,7} or {331,7}; the other
Euler assignments are not excluded. Case B and Case C k=3
remain open. Nazarov is not a premise. Independent review
reproduced the search and recommended acceptance with minor
revisions; see the [author response](notes/m7b-3b-3-referee-response.md).
No M7c or M8 work.


## M7b.3b.4: Case B (5 high, 7 absent)

The [design report](notes/m7b-3b-4-design-report.md) proposes the
complete Case B exclusion under the previously reviewed H=2,
v3(N)=2 reductions. Both high residue-one labels r=13 and r=61
are excluded. The latter cannot supply an incoming 5-adic unit:
5|c+1 forces ordinary 131 and21491, whose residue-one targets,
together with ordinary13, exceed the capacity even allowing for
the unknown Euler label.

An unknown-support geometric tail closes the all-large complements
at label thresholds 1000 and2000. The finite first closures from
163 and297 ordinary seeds produce 39 and70 distinct Euler candidates,
including labels beyond those thresholds. All but p=1249 in the
r=61 branch close via odd factors of p+1 and ordinary factor chains.
For p=1249 the exact 5-budget forces 10|e+1, then 11 and forbidden7.
No exceptional exponent cap is used.

```python
from sigmagraph.restricted_h2_case_b import record, verify_record, PREMISES
# Explicitly accept these reviewed premises before applying the result.
assert verify_record(record(), accepted_premises=PREMISES)
```

See the [arithmetic record](notes/m7b-3b-4-arithmetic-record.json)
and [independent referee packet](notes/m7b-3b-4-referee-packet.md).
The exact replay is standalone and does not change earlier LP rows or
certificate APIs. Pending independent review, Case C k=3 remains the
sole open f=2 branch; no conclusion H=2 implies v3(N)>=8 is yet proved.
No Nazarov or Singh premise is used.


## M7b.3b.5a: Case C k=3, fixed-support exclusions

After the independently reviewed Case B exclusion (merged PR #20),
the [design report](notes/m7b-3b-5a-design-report.md) proposes a
partial Case C k=3 exclusion. Euler 61 is impossible; Euler 97 is
impossible when 19 or127 is high; and for Euler outside {13,61,97},
three of the nine high pairs are excluded by ordinary residue-one
capacity. Eight fixed-support searches close with 226 nodes and
zero open leaves. The exact three-label regular-source envelope
covers the infinite tail; prefix solution 2819 beyond the cutoff
is retained. No exceptional exponent cap is assumed.

```python
from sigmagraph.restricted_h2_case_c_three import record, verify_record, PREMISES
assert verify_record(record(), accepted_premises=PREMISES)
```

See the [arithmetic record](notes/m7b-3b-5a-arithmetic-record.json)
and [independent referee packet](notes/m7b-3b-5a-referee-packet.md).
The verifier records the remaining unknown-label support disjunction
and does not certify complete Case C exclusion. The conclusion
H=2 implies v3(N)>=8 is still open. No new typed row or change to
earlier APIs; no Nazarov or Singh premise.


## M7b.3b.5b: Case C k=3, Euler-97 exclusion

After merged PR #21, the [design report](notes/m7b-3b-5b-design-report.md)
proposes exclusion of the remaining Euler-97 branch. For high7
and s other than13,61, the forced ordinary labels13 and61
leave only one unit of ordinary-target capacity. Exact seed
factorizations give 109 finite candidates (largest 830833);
all close by strict rational abundance bounds, the tightest
approximately 1.999758. A uniform all-large envelope closes
the unbounded complement below 1.994470. The two special
supports s=13,61 close in 29 and23 nodes. No exponent cap.

```python
from sigmagraph.restricted_h2_case_c_euler97 import record, verify_record, PREMISES
assert verify_record(record(), accepted_premises=PREMISES)
```

See the [arithmetic record](notes/m7b-3b-5b-arithmetic-record.json)
and [referee packet](notes/m7b-3b-5b-referee-packet.md).
Pending independent review, Euler13 and Euler outside {13,61,97}
remain open. No complete Case C exclusion, new typed-model row,
or new imported theorem is claimed.

## M7b.3b.5c — Case C with Euler prime 13

Under the reviewed reductions, the [proof](notes/m7b-3b-5c-design-report.md)
excludes Euler 13. The Euler index is prime to 105, so the exponent
is 1 or at least 21. Multiplicative orders rule out 191 on four
supports. The three first-high branches give 351 finite supports
and 702 searches with no open leaves. A separate rational bound
covers all other labels and includes the free ordinary seed 107.

```python
from sigmagraph.restricted_h2_case_c_euler13 import PREMISES, record, verify_record
assert verify_record(record(), accepted_premises=PREMISES)
```

See the [arithmetic record](notes/m7b-3b-5c-arithmetic-record.json)
and [referee packet](notes/m7b-3b-5c-referee-packet.md). Claude
recommended acceptance with minor revisions. See the
[response](notes/m7b-3b-5c-referee-response.md).
At the end of 5c the six unknown-Euler high pairs remained open.
The next section addresses the resulting conditional bound.

## M7b.3b.5d — Unknown Euler prime

**Conditional theorem.** Assume Euler form, exact odd valuation
balance, Nielsen (2015), the M7a/M7b.1 classical prime-power
exclusions and the reviewed reductions in M7b.2, M7b.3a, M7b.3b
through 5c and M7b.3c. If an
odd perfect number has exactly two nonspecial exponents at least four,
then it is divisible by 3^8. The [proof and dependency summary](notes/m7b-3b-5d-design-report.md)
combine the reviewed exclusions for valuations 0, 4 and 6 with the
completed valuation-2 case.

For the last six pairs, closure of small ordinary labels gives 276
pair-candidate combinations and six unbounded complements. Factoring
(p+1)/2 and closing its targets leaves 11 finite combinations for
exact abundance bounds. All 17 bounds are strictly below two.

```python
import json
from pathlib import Path
from sigmagraph.restricted_h2_case_c_unknown import PREMISES, verify_record

value = json.loads(Path("notes/m7b-3b-5d-arithmetic-record.json").read_text())
# After accepting the earlier results listed in the proof
assert verify_record(value, accepted_premises=PREMISES)
```

See the [record](notes/m7b-3b-5d-arithmetic-record.json) and
[review packet](notes/m7b-3b-5d-referee-packet.md). The replay checks
the new arithmetic and requires explicit premise acceptance. It does
not rerun earlier certificates. Claude recommended acceptance with
minor revisions. The [response](notes/m7b-3b-5d-referee-response.md)
explains the cutoff-450 failures and the recommendation for human
review of the chain, especially the Nagell–Ljunggren step, before
any external claim. Earlier certificates and APIs are unchanged.

## M7b.4 — Divisors of the exceptional index

[Design and proof](notes/m7b-4-design-report.md) ·
[Revised sieve record](notes/m7b-4-sieve.json) ·
[Detailed arithmetic](notes/m7b-4-arithmetic-record.json) ·
[Response to review](notes/m7b-4-referee-response.md)

For H=2, **18 divisors of f+1 are excluded uniformly**, where
f=v₃(N). If 13 divides f+1 then f>80. Each divisor under test
already forces f≥8. These claims use Euler form and exact odd
valuation balance with elementary arithmetic. Claude identified the
additional divisor 43 during independent review.

**Conditional corollary.** H=2 implies f≥58, assuming also Nielsen
(2015), the classical M7a/M7b.1 small-support exclusions (Nagell via
secondary sources) and the reviewed reductions through M7b.3b.5d
including M7b.3c. The first remaining index is f+1=59.
Neither a bound above on f nor H≥3 follows.

```python
import json
from pathlib import Path
from sigmagraph import restricted_h2_sieve as sieve
from sigmagraph.restricted_h2_layers import PREMISES

value = json.loads(Path("notes/m7b-4-sieve.json").read_text())
assert sieve.verify_sieve(value, accepted_premises=sieve.SIEVE_PREMISES)
assert not sieve.verify_bound(value, accepted_premises=sieve.SIEVE_PREMISES)
# Only after accepting the earlier dependencies
assert sieve.verify_bound(value, accepted_premises=PREMISES)
```

The verifier replays the new arithmetic only. The earlier two-gap
record and API remain available for reproducing the independent review.

## M7b.5 — An ordinary-prime tail bound and 21 more forbidden divisors

[Proof and dependencies](notes/m7b-5-design-report.md) ·
[Exact record](notes/m7b-5-arithmetic-record.json) ·
[Independent review packet](notes/m7b-5-referee-packet.md) ·
[Response to Claude](notes/m7b-5-referee-response.md)

For H=2 with 3 high, ordinary primes above x have reciprocal sum
at most 15000000/log x for x≥exp(24), uniformly in the exceptional
exponents. This theoretical estimate is separate from the computation.
The new sieve excludes 21 more divisors of f+1 and forces f>160
on multiples of 13, 71 or 103. Together with the earlier results
and their premises, **H=2 implies f≥162**. Index 163 remains open.
The H=1 question is separate. Nagell remains a secondary-source input
to the earlier chain.

```python
import json
from pathlib import Path
from sigmagraph import restricted_h2_extended as ext
from sigmagraph.restricted_h2_layers import PREMISES

new = json.loads(Path("notes/m7b-5-arithmetic-record.json").read_text())
old = json.loads(Path("notes/m7b-4-sieve.json").read_text())
assert ext.verify_sieve(new, accepted_premises=ext.prior.SIEVE_PREMISES)
# Requires acceptance of the full earlier chain
assert ext.verify_bound(new, old, accepted_premises=PREMISES)
```

These calls replay arithmetic. The analytic proof requires human review.

## M7b.6 — Uniform sieve and irregular ordinary sources

[Design report](notes/m7b-6-design-report.md) ·
[Arithmetic record](notes/m7b-6-arithmetic-record.json) ·
[Independent review packet](notes/m7b-6-referee-packet.md) ·
[Response to Claude](notes/m7b-6-referee-response.md)

For H=2 with 3 high, the reciprocal tail bound above x is
94/log x for x≥exp(24), including irregular sources. Claude checked
the analytic argument by hand. Seven more divisors of f+1 are excluded,
including 163. Divisibility by 13,71,103,197,199 or 211 forces
f>50000. With the preceding premises **H=2 implies f≥222**.
Index 223 and the general H=1 and H=2 questions remain open.

```python
import json
from pathlib import Path
from sigmagraph import restricted_h2_uniform as u
from sigmagraph.restricted_h2_layers import PREMISES

v, prev, old = [json.loads(Path(f"notes/m7b-{name}.json").read_text())
                for name in ("6-arithmetic-record", "5-arithmetic-record", "4-sieve")]
assert u.verify_sieve(v, prev, accepted_premises=u.ext.prior.SIEVE_PREMISES)
# Only after accepting the reviewed earlier reductions and classical inputs
assert u.verify_bound(v, prev, old, accepted_premises=PREMISES)
```

## M7b.7 — Recursive exclusions and interval sieves

[Design report](notes/m7b-7-design-report.md) ·
[Arithmetic record](notes/m7b-7-arithmetic-record.json) ·
[Independent review packet](notes/m7b-7-referee-packet.md) ·
[Response to Claude](notes/m7b-7-referee-response.md)

Eleven additional divisors of f+1 are excluded,
including 197, 199, 211 and 223. Divisibility by 13, 71 or 103 forces
f>100000000. With the earlier premises **H=2 implies f≥240**.
The first open index is 241. For H=2 with 3 high, the ordinary
reciprocal tail is ≤67/log x for x≥exp(24), improved to 40/log x
in the three remaining families. H=1 and H=2 remain open.

```python
import json
from pathlib import Path
from sigmagraph import restricted_h2_recursive as rec

v, u, prev, old = [json.loads(Path(f"notes/m7b-{name}.json").read_text())
                   for name in ("7-arithmetic-record", "6-arithmetic-record",
                                "5-arithmetic-record", "4-sieve")]
assert rec.verify_sieve(v, u, prev, accepted_premises=rec.prior.ext.prior.SIEVE_PREMISES)
# Only after accepting the earlier reductions and imported results
assert rec.verify_bound(v, u, prev, old, accepted_premises=rec.t.PREMISES)
```

## M7b.8 — Remaining cofactors and exceptional exponents

[Design report](notes/m7b-8-design-report.md) ·
[Arithmetic record](notes/m7b-8-arithmetic-record.json) ·
[Independent review packet](notes/m7b-8-referee-packet.md) ·
[Response to Fable](notes/m7b-8-referee-response.md)

If 13, 71 or 103 divides f+1 then f>350000000
and 3 does not divide a+1. In both fixed Euler branches all prime
factors of a+1 and (e+1)/2 are at least 37. For H=2 with 3 high,
the ordinary reciprocal tail above x≥exp(24) is ≤59.1/log x,
improved to 35.35/log x on the three families. The uniform product
bound remains insufficient. The earlier conditional f≥240 stands,
with index 241 open.

## M7b.9–16 — Two high exponents (under review)

See the [review packet](notes/m7b-9-15.md) and the paper
[Two high exponents in an odd perfect number, Draft 2](notes/two-high-exponents-draft2.pdf).
Under H=2 no prime from 241 through 373 divides f+1 (M7b.9 for 241 by ChatGPT,
refereed; [M7b.16](notes/m7b-16-index-frontier.md) for 251–373 by Claude, not yet
refereed). With the earlier premises this raises f≥240 to **f≥378**. The first
index not examined is 379. At index 103 the fixed Euler case is excluded and the
remaining case (M₁₀₃ high) forces more than 178 billion split ordinary primes,
conditional on M7b.5–8. Index 103 with M₁₀₃ high, and the indices 13 and 71,
remain open. H=1 and H=2 remain open.
