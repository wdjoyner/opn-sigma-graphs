"""M5: exact certificates, independent arithmetic samples and scope tests."""
from dataclasses import replace
from fractions import Fraction
import json
from pathlib import Path

import pytest
from sympy import factorint, primerange

from sigmagraph import CyclotomicBlowup
from sigmagraph.certificates import verify_sparse_certificate, verify_certificate
from sigmagraph.clayton_hansen import (clayton_hansen_problem, count_witness,
                                       certificate_record, pattern_counts,
                                       build_clayton_hansen_model)
from sigmagraph.ochem_rao import sharpened_ochem_rao_problem
from sigmagraph.relaxation import Scope, edge, layer, mass, residual, x
from sigmagraph.vertex_types import classify


@pytest.mark.parametrize("free,bound", [(False,-187),(True,-46)])
@pytest.mark.parametrize("options", [{}, {"levels": ()},
    {"nonspecial_fixed": 4, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6, 7)}])
def test_exact_typed(free, bound, options):
    m,c,b,w = clayton_hansen_problem(three_free=free, **options)
    assert b == bound and m.verify(c,b,w)
    assert not m.verify(c,b+1,w)
    assert not m.verify(c,b,{**w,"ch:5.12":0})
    assert not m.verify(c,b,{**w,"ch:5.12":-1})
    old,oc,ob,ow = sharpened_ochem_rao_problem(three_free=free, **options)
    assert m.variables[:len(old.variables)] == old.variables
    assert tuple(replace(row, dimension=len(m.variables)) for row in old.rows) == m.rows[:len(old.rows)]
    assert m.verify(tuple(oc)+(0,)*(len(m.variables)-len(oc)), ob, ow)
    assert all(row.scope != Scope.CONJECTURAL for row in m.rows)
    assert not any(row.rhs == b and row.dense() == c for row in m.rows)


@pytest.mark.parametrize("free", [False,True])
def test_compact_certificate_and_optimum(free):
    m,c,b,w = clayton_hansen_problem(three_free=free, typed=False)
    v = count_witness(three_free=free)
    assert m.verify(c,b,w) and m.is_feasible(v)
    assert sum(a*z for a,z in zip(c,m.vector(v))) == b
    mode = "three-free" if free else "unconditional"
    path = Path(__file__).resolve().parents[1] / "notes" / f"clayton-hansen-{mode}-certificate.json"
    stored = json.loads(path.read_text(encoding="utf-8"))
    expected = certificate_record(three_free=free, commit_sha="8bbc19119b1507a2b7154537b7b30f5ad9286050")
    assert expected == stored
    rows = [(r["relation"],r["coefficients"],r["rhs"]) for r in stored["rows"]]
    weights = [stored["multipliers"].get(r["identifier"],"0") for r in stored["rows"]]
    assert verify_sparse_certificate(rows,stored["objective"],stored["bound"],weights)
    ge,eq,u,v = [],[],[],[]
    for row, weight in zip(stored["rows"],weights):
        dense = ["0"]*len(c)
        for j,a in row["coefficients"]:
            dense[j] = a
        if row["relation"] == ">=":
            ge.append((dense,row["rhs"]))
            u.append(weight)
        else:
            eq.append((dense,row["rhs"]))
            v.append(weight)
    assert verify_certificate(ge,eq,stored["objective"],b,u,v)
    assert not verify_certificate(ge,eq,stored["objective"],b+1,u,v)
    assert not verify_sparse_certificate(rows,stored["objective"],b+1,weights)


def typed_witness(m):
    """Integral phantom-free relaxation points, not realizable prime graphs."""
    free = m.three_free
    q = classify(m.types,5,2,False)
    h = classify(m.types,7,4,False)
    e = classify(m.types,13,1,True)
    if free:
        v = count_witness(three_free=True)
        v.update({x(q):3,mass(q):6,x(h):1,mass(h):4,x(e):1,mass(e):1})
    else:
        c = classify(m.types,7,2,False)
        d = classify(m.types,3,6,False)
        v = {"ch:A":24,"ch:AS":6,"ch:AT":17,"ch:AE":1,
             "ch:B":6,"ch:B1":6,"ch:C":25,"ch:C2":25,"ch:DHfresh":25,
             "ch:O":209,"ch:w":80,"ch:e":1,"ch:f":6,"ch:S":55,
             "ch:T":23,"ch:g":92,
             x(q):49,mass(q):98,x(c):6,mass(c):12,x(d):1,mass(d):6,
             x(h):23,mass(h):92,x(e):1,mass(e):1}

    def flow(s,t,n,key):
        v[edge(s,t)] = n
        v[key] = n

    flow(q,e,1,layer(q,3,e,True))
    flow(e,q,1,layer(e,2,q,True))
    flow(q,h,4 if free else 86,layer(q,3,h,True))
    flow(h,q,5 if free else 96,residual(h,q))
    if not free:
        flow(q,c,12,layer(q,3,c,True))
        flow(c,d,6,layer(c,3,d,False))
        flow(c,h,6,layer(c,3,h,True))
        flow(d,q,1,residual(d,q))
    return v


@pytest.mark.parametrize("free", [False,True])
def test_typed_extremal_and_phantom(free):
    m,c,b,w = clayton_hansen_problem(three_free=free)
    v = typed_witness(m)
    assert not m.violations(v)
    assert not m.phantom_sinks(v)
    assert sum(a*z for a,z in zip(c,m.vector(v))) == b
    # Extra exponent mass without a vertex remains allowed on a tail.
    e = classify(m.types,13,1,True)
    h = classify(m.types,5,4,False)
    v.update({mass(h):1,edge(e,h):1,layer(e,2,h,True):1})
    v["ch:g"] += 1
    v["ch:O"] += 1
    assert m.is_feasible(v)
    assert m.phantom_sinks(v) == (h.key,)
    assert sum(a*z for a,z in zip(c,m.vector(v))) == b+(19 if free else 37)


def test_pattern_projection():
    # S={5}; 5^2 supplies 31, a member of T. Other sources may have boundary.
    b = CyclotomicBlowup(13*5**2*31**4)
    counts = pattern_counts(b)
    assert counts["ch:A"] == counts["ch:AT"] == 1
    assert counts["ch:O"] == 7 and counts["ch:w"] == 3
    m = build_clayton_hansen_model(three_free=True)
    v = m.aggregate_internal(b)
    assert all(v[m.index[k]] == val for k,val in counts.items())
    assert not m.is_feasible(v)  # Euler form alone is not perfectness
    with pytest.raises(ValueError, match="closure"):
        pattern_counts(CyclotomicBlowup(13*5**2))
    with pytest.raises(ValueError, match="Euler"):
        pattern_counts(CyclotomicBlowup(28))
    with pytest.raises(ValueError):
        build_clayton_hansen_model(normalization="ratio")


def test_pattern_overlapping_fresh_sets():
    # 37 contributes 3,7,67. 7 is in S and 67 in T.
    # 7 contributes 3 and 19 (in T). Both fresh subsets contain 37.
    b = CyclotomicBlowup(3**2*37**2*7**2*67**4*19**4*5)
    v = pattern_counts(b)
    assert v["ch:C1"] == v["ch:CSH"] == 1
    assert v["ch:CSfresh"] == v["ch:CHfresh"] == 1


def test_arithmetic_linking_sample():
    # Finite regression only; the proof does not use this prime cutoff.
    groups = {k:{} for k in ("A","B1","B2","C1","C2","D")}
    for p in primerange(5,30000):
        f = factorint(p*p+p+1)
        a = sorted(q for q,n in f.items() for _ in range(n))
        m = len(a)
        k = "A" if m == 1 else ("B" if m == 2 else "C")+str(p%3) if m <= 3 else "D"
        groups[k][p] = a
    a,b1,b2,c1,c2 = (groups[k] for k in ("A","B1","B2","C1","C2"))
    single = {v[-1] for v in a.values()}
    b1max = {v[-1] for v in b1.values()}
    links = {p:v[-1] for p,v in {**a,**b1}.items()}
    links.update({p:(v[0] if v[-1] in b1max else v[-1]) for p,v in b2.items()})
    assert len(links) == len(set(links.values()))
    assert links[7] == 19 and links[11] == 7
    from collections import Counter
    exclusive = {links[p] for p in (*a,*b1)}
    nonexclusive = Counter([links[p] for p in b2]+[v[-1] for v in c1.values()])
    assert not (exclusive & set(nonexclusive))
    assert max(nonexclusive.values()) <= 2
    assert all(v[-1] not in single for v in c1.values())
    assert all(any(q not in single for q in v) for v in c2.values())
    assert b2[11] == [7,19]
