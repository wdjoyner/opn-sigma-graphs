"""M6.1: Petrosian's combined capacity, with exact duals and rays.

Source: Mark Petrosian, A capacity refinement of the Clayton and Hansen
bounds for odd perfect numbers, preprint dated 2026-12-02, Sections 3,6,15.
The conditional experiment is separate and requires explicit opt-in to
verify its certificates. No conditional row is used by the main model.
"""
from dataclasses import replace
from fractions import Fraction

from .clayton_hansen import clayton_hansen_problem, _terms
from .euler_capacity import euler_capacity_problem, count_witness
from .ochem_rao import _groups
from .relaxation import ConstraintRow, Scope, mass, x, edge, layer, residual
from .vertex_types import classify

COMBINED_ROW = "petrosian:K+"
RESIDUE_ROW = "petrosian:K+:residue-one"
CONDITIONAL_ROW = "petrosian:conditional-fresh-average"
_DEMAND = "AS:-2 AT:-4 AE:-1 B:-1 CSS:-1 CHH:-1 CSfresh:-1 CHfresh:-1"
_FRESH = "DSfresh:-1 DHfresh:-1"
_CAPACITY = "B1:2 C1:2 D1:2 g e"


def _row(model, identifier, expr, *, scope=Scope.OPN, extra=None,
         hypothesis=None, justification):
    terms = _terms(expr)
    if extra:
        terms.update(extra)
    hypotheses = model.assumptions + (
        "distinct prime labels", "Euler-form exponents", "odd closure")
    if hypothesis:
        hypotheses += (hypothesis,)
    index = model.index
    return ConstraintRow(identifier, "Petrosian2026:sec3" if scope == Scope.OPN
                         else "Petrosian2026:sec15", scope, hypotheses,
                         justification, len(model.variables),
                         tuple((index[k], v) for k, v in terms.items()), ">=", 0)


def _objective(model, typed, scale, slope, weights):
    if typed:
        weights.update({"ch:bridge:O": scale, "ch:bridge:w": -slope})
        return model.affine_objective(Fraction(slope)/scale, scale=scale)
    return model.vector({"ch:O": scale, "ch:w": -slope})


def _weights(coeff, slack):
    weights = {"ch:5." + str(i): v for i,v in enumerate(coeff,1) if v}
    weights.update({"nn:ch:" + k: v for k,v in slack.items() if v})
    return weights


def petrosian_problem(*, three_free=False, typed=True, retain_m6=True, **kwargs):
    """CH plus K+, optionally retaining M6 (default).

    The typed lift also restricts higher/Euler capacity to residue-one
    types. Compact retain_m6=False is exactly the published relaxation.
    """
    base = euler_capacity_problem if retain_m6 else clayton_hansen_problem
    model, _, _, _ = base(three_free=three_free, typed=typed, **kwargs)
    rows = [_row(model, COMBINED_ROW, " ".join((_CAPACITY,_DEMAND,_FRESH)),
        justification="Reserve distinct A-image target capacities, count one "
        "largest fresh factor from each B source and the disjoint fresh "
        "incidences of C1 and C2 (Petrosian K+).")]
    if typed:
        E, _, _, H, _, R = _groups(model)
        rows.append(_row(model, RESIDUE_ROW,
            " ".join(("B1:2 C1:2 D1:2", _DEMAND, _FRESH)),
            extra={mass(t): 1 for t in E + H if t in R},
            justification="Every selected or reserved non-3 target is 1 modulo 3."))
    model = replace(model, rows=model.rows + tuple(rows))
    if three_free:
        coeff = (29,78,21,21,20,12,20,20,8,0,0,2,6,34,6,6,0,2,0)
        slack = dict(B1=2,D1=6,D2=4,CSS=4,CHH=2,CSfresh=4,CHfresh=2,DSfresh=2)
        scale,slope,bound = 29,78,-69
    else:
        coeff = (28,75,21,21,19,15,19,19,4,1,1,1,3,28,6,3,6,1,0)
        slack = dict(D1=2,D2=5,CSS=1,CSfresh=1,DSfresh=1)
        scale,slope,bound = 28,75,-141
    weights = _weights(coeff, slack)
    weights[COMBINED_ROW] = 2 if three_free else 1
    if three_free:
        # CH's f=0 equality has the opposite sign to Petrosian's (5.21).
        weights["ch:5.21"] = -5
    return model, _objective(model,typed,scale,slope,weights), bound, weights


def certificate_record(*, commit_sha=None, typed=False, **kwargs):
    m,c,b,w = petrosian_problem(typed=typed, **kwargs)
    return m.certificate_record(c,b,w,commit_sha=commit_sha,solver="none")


def conditional_problem(lam, *, three_free=False, typed=False, retain_m6=True, **kwargs):
    """Section 15 sensitivity, on the physical interval 0 <= lam <= 2.

    The hypothesis is not proved for positive lam. The normal certificate
    verifier and exporter reject this row; use allow_conjectural=True
    only to check the conditional algebra, never for an OPN theorem.
    """
    if isinstance(lam, (float, bool)):
        raise ValueError("use an exact rational lambda")
    l = Fraction(lam)
    if not 0 <= l <= 2:
        raise ValueError("lambda must lie in the physical interval [0,2]")
    if not l:
        return petrosian_problem(three_free=three_free,typed=typed,
                                 retain_m6=retain_m6,**kwargs)
    m,_,_,_ = petrosian_problem(three_free=three_free,typed=typed,
                                 retain_m6=retain_m6,**kwargs)
    row = _row(m, CONDITIONAL_ROW, " ".join((_CAPACITY,_DEMAND)),
        extra={"ch:C2": -(1+l)}, scope=Scope.CONJECTURAL,
        hypothesis=f"unproved average fresh valuation units per C2 source >= {1+l}",
        justification="Conditional replacement of the C2 fresh counts by (1+lambda)*C2.")
    m = replace(m, rows=m.rows+(row,))
    if three_free:
        scale,slope,bound = 29+2*l,78+6*l,-69-6*l
        coeff = (scale,slope,21+2*l,21+2*l,20+2*l,12,20+2*l,24,8,
                 0,0,0,6,34+4*l,6,6+2*l,0,2,0)
        slack = dict(B1=2+2*l,CHH=2,CHfresh=2,CSS=4,CSfresh=4,
                     D=4-2*l,D1=2+2*l,DSfresh=2)
    else:
        scale,slope,bound = 28+10*l,75+27*l,-141-51*l
        coeff = (scale,slope,21+8*l,21+8*l,19+7*l,15+6*l,19+7*l,
                 19+7*l,4,1,1,0,3,28+10*l,6+2*l,3+l,6+4*l,1,0)
        slack = dict(B1=l,CSS=1,CSfresh=1,D1=2,D2=5+l,DSfresh=1)
    weights = _weights(coeff,slack)
    weights[CONDITIONAL_ROW] = 2 if three_free else 1
    if three_free:
        weights["ch:5.21"] = -5-2*l
    return m,_objective(m,typed,scale,slope,weights),bound,weights


def count_direction(*, three_free=False, lam=None):
    """Exact compact recession direction, normalized by delta omega=1.

    lam=None uses the published K+ dual. For lam in [0,2], use a
    direction also satisfying the conditional row at that parameter.
    """
    if lam is None and not three_free:
        d=dict(A=8,AS=3,AT=5,B=3,B1=3,C=9,C2=9,DHfresh=9,
               O=75,S=20,T=8,f=3,g=32,w=28)
    else:
        if isinstance(lam,(float,bool)):
            raise ValueError("use an exact rational lambda")
        l=Fraction(0 if lam is None else lam)
        if not 0 <= l <= 2:
            raise ValueError("lambda must lie in [0,2]")
        if three_free:
            d=dict(A=7-2*l,AT=7-2*l,B=3+3*l,B2=3+3*l,C=9,C2=9,
                   DHfresh=9,O=78+6*l,S=19+l,T=10+l,g=40+4*l,w=29+2*l)
        else:
            d=dict(A=8+2*l,AS=3+3*l,AT=5-l,B=3+3*l,B2=3+3*l,
                   C=9+3*l,C1=3+3*l,C2=6,CHH=3+3*l,DHfresh=6,
                   O=75+27*l,S=20+8*l,T=8+2*l,f=3+3*l,g=32+8*l,w=28+10*l)
    return {"ch:"+k: Fraction(v)/d["w"] for k,v in d.items() if v}


def typed_point(model, k=1):
    """Integral default typed extremal family, k>=1, not actual OPNs."""
    if type(k) is not int or k<1:
        raise ValueError("positive integer k required")
    free=model.three_free
    q=classify(model.types,11,2,False)
    h=classify(model.types,7,4,False)
    e=classify(model.types,13,1,True)
    d=count_direction(three_free=free)
    v=count_witness(three_free=free)
    for key,val in d.items():
        v[key]=v.get(key,0)+(29 if free else 56)*k*val
    nq=(19 if free else 34)*k+1
    nh=(10 if free else 16)*k
    v.update({x(q):nq,mass(q):2*nq,x(h):nh,mass(h):4*nh,x(e):1,mass(e):1})
    def flow(s,t,n,key):
        v[edge(s,t)]=n
        v[key]=n
    flow(q,e,1,layer(q,3,e,True))
    flow(e,q,1,layer(e,2,q,True))
    flow(q,h,(40 if free else 58)*k,layer(q,3,h,True))
    flow(h,q,38*k+1 if free else 68*k,residual(h,q))
    if not free:
        c=classify(model.types,7,2,False)
        t=classify(model.types,3,6,False)
        v.update({x(c):6*k,mass(c):12*k,x(t):1,mass(t):6*k})
        flow(q,c,12*k,layer(q,3,c,True))
        flow(c,h,6*k,layer(c,3,h,True))
        flow(c,t,6*k,layer(c,3,t,False))
        flow(t,q,1,residual(t,q))
    return v


if __name__ == "__main__":
    import argparse
    import json
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-free",action="store_true")
    parser.add_argument("--typed",action="store_true")
    parser.add_argument("--published-only",action="store_true")
    args=parser.parse_args()
    print(json.dumps(certificate_record(three_free=args.three_free,typed=args.typed,
                     retain_m6=not args.published_only),indent=2))
