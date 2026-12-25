"""M6: exact one-unit improvements, row exclusions and matching witnesses."""
from fractions import Fraction
import json
from pathlib import Path

import pytest
from sympy import factorint, isprime, primerange

from sigmagraph import CyclotomicBlowup
from sigmagraph.certificates import verify_sparse_certificate
from sigmagraph.clayton_hansen import (
    clayton_hansen_problem, count_witness as old_count_witness)
from sigmagraph.euler_capacity import (
    CAPACITY_ROW, RESIDUE_CAPACITY_ROW, SOURCE_ROW, TARGET_ROW,
    euler_capacity_problem, certificate_record, count_witness)
from sigmagraph.ochem_rao import sharpened_ochem_rao_problem
from sigmagraph.relaxation import Scope, edge, layer, mass, residual, x
from sigmagraph.vertex_types import classify

from test_clayton_hansen import typed_witness as old_typed_witness


@pytest.mark.parametrize("free,bound", [(False,-186),(True,-45)])
@pytest.mark.parametrize("options", [{}, {"levels": ()},
    {"nonspecial_fixed": 6, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6, 7)}])
def test_exact_typed_refinement(free, bound, options):
    old,c,old_bound,old_w = clayton_hansen_problem(three_free=free, **options)
    m,objective,b,w = euler_capacity_problem(three_free=free, **options)
    assert old_bound == b-1 and b == bound
    assert m.variables == old.variables and c == objective
    assert m.rows[:len(old.rows)] == old.rows
    assert set(m.row_index)-set(old.row_index) == {
        CAPACITY_ROW, RESIDUE_CAPACITY_ROW, SOURCE_ROW, TARGET_ROW}
    assert all(m.row_index[k].scope == Scope.OPN for k in
               (CAPACITY_ROW, RESIDUE_CAPACITY_ROW, SOURCE_ROW, TARGET_ROW))
    assert m.verify(c,b,w)
    assert m.verify(c,old_bound,old_w)
    assert not m.verify(c,b,old_w)
    assert not m.verify(c,b+1,w)
    assert not m.verify(c,b,{**w,CAPACITY_ROW:0})
    assert not m.verify(c,b,{**w,CAPACITY_ROW:-1})
    assert not any(row.rhs == b and row.dense() == c for row in m.rows)
    or_model,oc,ob,ow = sharpened_ochem_rao_problem(three_free=free, **options)
    assert m.verify(tuple(oc)+(0,)*(len(m.variables)-len(oc)),ob,ow)


@pytest.mark.parametrize("free", [False,True])
def test_compact_optima_and_json(free):
    old,c,old_bound,_ = clayton_hansen_problem(three_free=free,typed=False)
    m,c,b,w = euler_capacity_problem(three_free=free,typed=False)
    v = old_count_witness(three_free=free)
    assert old.is_feasible(v)
    assert m.violations(v) == (CAPACITY_ROW,)
    v = count_witness(three_free=free)
    assert m.verify(c,b,w) and m.is_feasible(v)
    assert sum(a*z for a,z in zip(c,m.vector(v))) == b == old_bound+1
    mode = "three-free" if free else "unconditional"
    path = Path(__file__).resolve().parents[1] / "notes" / f"m6-{mode}-certificate.json"
    j = json.loads(path.read_text(encoding="utf-8"))
    assert j == certificate_record(three_free=free,
        commit_sha="576d27cee03647063d64caaf845b31cb316bb372")
    rows = [(r["relation"],r["coefficients"],r["rhs"]) for r in j["rows"]]
    weights = [j["multipliers"].get(r["identifier"],"0") for r in j["rows"]]
    assert verify_sparse_certificate(rows,j["objective"],j["bound"],weights)
    assert not verify_sparse_certificate(rows,j["objective"],b+1,weights)


def typed_witness(m):
    """Integral, phantom-free witnesses in the default abstract M6 model."""
    # Residue 11, not residue 5: the unique A_E source must be 11 mod 12.
    q = classify(m.types,11,2,False)
    e = classify(m.types,13,1,True)
    if m.three_free:
        v = count_witness(three_free=True)
        v.update({x(q):1,mass(q):2,x(e):1,mass(e):1})
    else:
        c = classify(m.types,7,2,False)
        h = classify(m.types,7,4,False)
        d = classify(m.types,3,6,False)
        v = {"ch:A":23,"ch:AS":6,"ch:AT":16,"ch:AE":1,
             "ch:B":6,"ch:B1":6,"ch:C":24,"ch:C2":24,"ch:DHfresh":24,
             "ch:O":201,"ch:w":77,"ch:e":1,"ch:f":6,"ch:S":53,
             "ch:T":22,"ch:g":88,
             x(q):47,mass(q):94,x(c):6,mass(c):12,x(d):1,mass(d):6,
             x(h):22,mass(h):88,x(e):1,mass(e):1}

    def flow(s,t,n,key):
        v[edge(s,t)] = n
        v[key] = n

    flow(q,e,1,layer(q,3,e,True))
    flow(e,q,2 if m.three_free else 1,layer(e,2,q,True))
    if not m.three_free:
        flow(q,h,82,layer(q,3,h,True))
        flow(q,c,12,layer(q,3,c,True))
        flow(c,d,6,layer(c,3,d,False))
        flow(c,h,6,layer(c,3,h,True))
        flow(h,q,92,residual(h,q))
        flow(d,q,1,residual(d,q))
    return v


@pytest.mark.parametrize("free", [False,True])
def test_default_typed_optima_and_exclusions(free):
    old,c,old_bound,_ = clayton_hansen_problem(three_free=free)
    m,c,b,w = euler_capacity_problem(three_free=free)
    v = old_typed_witness(old)
    assert old.is_feasible(v)
    assert set(m.violations(v)) == {CAPACITY_ROW,RESIDUE_CAPACITY_ROW,SOURCE_ROW}
    assert sum(a*z for a,z in zip(c,old.vector(v))) == old_bound
    v = typed_witness(m)
    assert m.is_feasible(v), m.violations(v)
    assert not m.phantom_sinks(v)
    assert sum(a*z for a,z in zip(c,m.vector(v))) == b
    # This is an LP optimum, not a realizable prime-labeled OPN graph.


def test_residue_exclusion_arithmetic():
    # Sampling is only a regression. The proof is reduction modulo 3 and 4.
    examples = []
    for p in primerange(5,30000):
        r = p*p+p+1
        if isprime(r) and r % 4 == 1:
            assert p % 12 == 11 and r % 12 == 1
            examples.append((p,r))
    assert (59,3541) in examples
    assert isprime(3541)
    m,_,_,_ = euler_capacity_problem(three_free=True)
    # S={59}, unique Euler target 3541; S is closed but the integer is not perfect.
    p = m.aggregate_internal(CyclotomicBlowup(3541*59**2))
    assert p[m.index["ch:AE"]] == 1
    assert not ({CAPACITY_ROW,RESIDUE_CAPACITY_ROW,SOURCE_ROW,TARGET_ROW} &
                set(m.violations(p)))
    assert not m.is_feasible(p)


def test_mod12_target_row_excludes_inactive_euler_phantom():
    m,_,_,_ = euler_capacity_problem(three_free=True)
    v = typed_witness(m)
    e1 = classify(m.types,13,1,True)
    e2 = classify(m.types,5,1,True)
    # Move only the Euler vertex count (not mass or edge valuations).
    # M3 permits some phantom masses, but this particular count assignment
    # violates the new destination count row independently.
    v[x(e1)] = 0
    v[x(e2)] = 1
    assert TARGET_ROW in m.violations(v)
    assert e1.key in m.phantom_sinks(v)


def test_no_integer_rounding_or_target_row():
    m,c,b,w = euler_capacity_problem(typed=False)
    # Explicit row coefficient check, independent of the multiplier builder.
    actual = {m.variables[j]:a for j,a in m.row_index[CAPACITY_ROW].coefficients}
    assert actual == {"ch:g":1,"ch:e":1,"ch:AT":-4,"ch:AE":-1,
                      "ch:CHH":-1,"ch:CHfresh":-1,"ch:DHfresh":-1}
    assert m.row_index[CAPACITY_ROW].rhs == 0
    assert w["ch:5.13"] == 3 and w[CAPACITY_ROW] == 1
    assert "ch:5.19" not in w
    assert m.verify(c,b,w)


@pytest.mark.parametrize("free", [False,True])
def test_off_residue_phantom_cannot_supply_residue_one_capacity(free):
    old,_,_,_ = clayton_hansen_problem(three_free=free)
    m,_,_,_ = euler_capacity_problem(three_free=free)
    v = old_typed_witness(old)
    e = classify(m.types,13,1,True)
    h = classify(m.types,5,4,False)
    # M5's phantom construction repairs the coarse Euler-capacity deficit.
    # It cannot repair the deficit restricted to residue-one target labels.
    v.update({mass(h):1,edge(e,h):1,layer(e,2,h,True):1})
    v["ch:g"] += 1
    v["ch:O"] += 1
    assert old.is_feasible(v)
    assert h.key in m.phantom_sinks(v)
    failed = m.violations(v)
    assert CAPACITY_ROW not in failed
    assert RESIDUE_CAPACITY_ROW in failed
