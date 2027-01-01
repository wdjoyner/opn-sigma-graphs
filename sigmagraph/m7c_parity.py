"""M7c.1 opt-in diagnostics on M6.1 and M7a typed models.

Return a separate list of rows. No changes to committed model builders,
column order, assumption registry or published certificates.
"""
import json

from .petrosian import petrosian_problem, typed_point
from .relaxation import ConstraintRow, Scope, edge, mass, x
from .restricted import abstract_point, build_restrained_model
from .vertex_types import classify

NL = "Bugeaud-Mihailescu Theorem NL(ii), n=3"
FOUR = "m7c:quartic"
SEVEN = "m7c:odd-seven"
ELEVEN = "m7c:even-seven"


def rows(model, *, accept_nl=False):
    if type(accept_nl) is not bool:
        raise ValueError("explicit bool required")
    if not model.types or "ch:AE" not in model.index:
        raise ValueError("expected typed Clayton-Hansen columns")
    idx = model.index
    ordinary = lambda s: s.ordinary and s.singleton != 3
    formulas = []
    for s in model.types:
        r = s.residue % 12
        if not s.special and s.exponent_min >= 4 and r % 3 == 1:
            # For exponent four this requires one outgoing 5 or 7.
            # Each higher exponent pays at least two in excess mass.
            terms = {mass(s): 1, x(s): -6}
            terms.update({edge(s,t):2 for t in model.types
                          if t.residue % 12 in (5,7)})
            formulas.append((FOUR+":"+s.key,terms,"Phi5 residue product"))
        if ordinary(s) and r in (5,7):
            terms = {x(s):-1}
            terms.update({edge(s,t):1 for t in model.types if t.residue%12 == 7})
            formulas.append((SEVEN+":"+s.key,terms,"Odd number of 7 targets"))
    if accept_nl:
        terms = {"ch:AE":2}
        for s in model.types:
            if not ordinary(s) or s.residue%12 != 11:
                continue
            terms[x(s)] = -2
            for t in model.types:
                if not t.special and t.residue%12 in (1,7):
                    terms[edge(s,t)] = 2 if t.residue%12 == 1 else 1
        formulas.append((ELEVEN,terms,"Euler-only Phi3 uses one AE"))
    return tuple(ConstraintRow(name, "M7c.1", Scope.OPN,
                model.assumptions + ((NL,) if name==ELEVEN else ()),
                why,len(idx),tuple((idx[k],v) for k,v in terms.items()),">=",0)
                for name,terms,why in formulas)


def slacks(model, point, *, accept_nl=False):
    v = model.vector(point)
    return {row.identifier:sum(v[i]*a for i,a in row.coefficients)
            for row in rows(model,accept_nl=accept_nl)}


def moved(model,k):
    """Relabel the ordinary 7 mod 12 type by the 1 mod 12 type."""
    old = classify(model.types,7,2,False).key
    new = classify(model.types,13,2,False).key
    return {":".join(new if w==old else w for w in key.split(":")):v
            for key,v in abstract_point(model,k).items()}


def check_direction(model,p,q):
    """All original rows, exact direction q-p. Return new negative slacks."""
    if not all(model.is_feasible(u) and not model.phantom_sinks(u) for u in (p,q)):
        raise ArithmeticError("base witness")
    d = [v-u for u,v in zip(model.vector(p),model.vector(q))]
    for row in model.rows:
        delta = sum(d[i]*a for i,a in row.coefficients)
        if delta < 0 or (row.relation=="=" and delta):
            raise ArithmeticError(row.identifier)
    return {k:int(v) for k,v in slacks(model,d,accept_nl=True).items() if v<0}


def record():
    out = {}
    for free in (False,True):
        m = petrosian_problem(typed=True,three_free=free)[0]
        out["M6.1-free" if free else "M6.1"] = check_direction(
            m,typed_point(m,1),typed_point(m,2))
    m = build_restrained_model()
    for key,func in (("M7a",abstract_point),("M7a-moved",moved)):
        out[key] = check_direction(m,func(m,4),func(m,6))
    return {"negative_direction_slacks":out,"premise":NL,
            "scope":"selected directions only; modified M7a ray survives"}


if __name__ == "__main__":
    print(json.dumps(record(),indent=2,sort_keys=True))
