"""M7c.2. Independent diagnostics on the affine typed CH relaxation."""
import json
from math import isqrt

from sympy import isprime, sqrt_mod

from .ochem_rao import _groups
from .relaxation import ConstraintRow, Scope, edge, x
from .restricted import abstract_point, build_restrained_model
from .vertex_types import classify


def F(p):
    return p*p+p+1


def paths(labels):
    """Maximal paths of internal reduced images, including isolated vertices."""
    labels = list(labels)
    if any(type(p) is not int or not 3 < p < 2**64 or p%3 != 1
           or not isprime(p) for p in labels) or len(set(labels)) != len(labels):
        raise ValueError("distinct split primes below 2**64 required")
    vertices = set(labels)
    arcs = {p:F(p)//3 for p in vertices if F(p)//3 in vertices}
    starts = sorted(vertices.difference(arcs.values()))
    result = []
    for p in starts:
        chain = [p]
        while p in arcs:
            p = arcs[p]
            chain.append(p)
        result.append(chain)
    return result


def collisions(E, a):
    """Enumerate local (p,r,q) with F(p)=3r and F(q)=r E**a."""
    if (type(E) is not int or not 3 < E < 2**64 or E%4 != 1
            or not isprime(E) or type(a) is not int or a < 1):
        raise ValueError("Euler prime and positive exponent required")
    d = E**a
    if 4*d >= 2**64:
        raise ValueError("enumerator limited to deterministic primality range")
    result = []
    for root in sqrt_mod(-3,d,all_roots=True):
        u = ((int(root)-1)*pow(2,-1,d))%d
        for q in (u,u+d):
            if q%3 != 2 or not isprime(q):
                continue
            r = F(q)//d
            p = (isqrt(12*r-3)-1)//2
            if (F(p)==3*r and p%3==1 and isprime(p) and isprime(r)
                    and len({p,r,q,E})==4):
                result.append((p,r,q))
    return sorted(result)


def row(model, groups=("C2",)):
    """Charge one or both of the CH two- and three-factor classes."""
    if model.normalization != "affine" or groups not in (
            ("B2",), ("C2",), ("B2","C2")):
        raise ValueError("expected affine typed model and supported classes")
    _, _, ordinary, high, split, _ = _groups(model)
    terms = {"ch:C1":2, "ch:D1":2}
    for group in groups:
        terms["ch:"+group] = -2
    for t in high:
        if t.residue%3 == 1:
            terms[x(t)] = 2
    for s in ordinary:
        if s.residue%3 == 2:
            for t in split:
                terms[edge(s,t)] = 1
            for t in high:
                if t.residue%3 == 1:
                    terms[edge(s,t)] = 2
    cost = 2 + 2*len(groups) + 2*int("C2" in groups)
    return ConstraintRow("m7c:paths:"+"+".join(groups), "M7c.2",
                         Scope.OPN, model.assumptions,
                         "Second incoming units at reduced prime images",
                         len(model.variables),
                         tuple((model.index[k],v) for k,v in terms.items()),
                         ">=", -cost)


def slack(model, point, groups=("C2",)):
    cut = row(model, groups)
    v = model.vector(point)
    return sum(v[j]*a for j,a in cut.coefficients)-cut.rhs


def relabel(model,k):
    old = classify(model.types,7,2,False).key
    new = classify(model.types,13,2,False).key
    return {":".join(new if t==old else t for t in key.split(":")):v
            for key,v in abstract_point(model,k).items()}


def record():
    m = build_restrained_model()
    out = {}
    for k in (4,6,8,10**6):
        point = relabel(m,k)
        if not m.is_feasible(point) or m.phantom_sinks(point):
            raise ArithmeticError("invalid baseline")
        out[str(k)] = int(slack(m,point))
    return {"paths":paths([7,19,127,5419,13,61]), "moved_C2_slack":out,
            "scope":"affine diagnostics only"}


if __name__ == "__main__":
    print(json.dumps(record(),indent=2,sort_keys=True))


def energy(n):
    """Least Euler valuation for n exceptional units of missing charge.

    At odd a, one zero-target source can supply two units for a.
    At every a two collision sources can supply one each for a each.
    Relax the double unit to half-cost singles, sorted by cost.
    """
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative integer required")
    # Each interval (j,j+1] contains two half-integer and two integer slots.
    j,t = divmod(n,4)
    return 2*j*j+j + j*t + (min(t,2)+1)//2 + max(0,t-2)


def deficit(model, point):
    """All-exponent necessary condition. Positive value certifies a violation."""
    _, _, ordinary, high, split, _ = _groups(model)
    v = model.vector(point)
    def get(key):
        z = v[model.index[key]]
        if z < 0 or int(z) != z:
            raise ValueError("nonnegative integral counts required")
        return int(z)
    sources = [s for s in ordinary if s.residue%3 == 2]
    big = [t for t in high if t.residue%3 == 1]
    missing = 2*(sum(get(x(s)) for s in sources)-get("ch:C1")-get("ch:D1")
                 -sum(get(x(t)) for t in big)-1)
    missing -= sum(get(edge(s,t)) for s in sources for t in split)
    missing -= 2*sum(get(edge(s,t)) for s in sources for t in big)
    spent = sum(get(edge(s,t)) for s in sources for t in model.types if t.special)
    return energy(max(0,missing))-spent
