"""M7b.3b: exact f=2 branch checks, with no exceptional exponent cap."""
from collections import Counter
from dataclasses import dataclass, replace
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import json

from .certificates import (M7B_CASES, M7B_RESIDUES, M7B3_VALUATIONS,
    M7B3B_PROOF, M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION)
from .relaxation import ConstraintRow, Scope, mass, x
from .restricted_h2_small_v3 import (
    H2SmallV3Model, build_small_v3_model, factors, is_prime)

DEGREE = 10
SCALE = 10**6
# Cases are hypotheses of searches, not asserted possible configurations.
CASES = (("euler2-not5",2,True,1000), ("euler5-exp1",2,True,2000),
         ("euler1-k2-ordinary5",2,False,300),
         ("euler1-k3-ordinary5",3,False,300),
         ("euler1-k2-no5no7",2,False,300),
         ("euler1-k3-no5no7",3,False,300))


def I(p):
    """Abundancy of a prime square (also valid as a rational polynomial)."""
    return F(p*p+p+1,p*p)


@lru_cache(maxsize=None)
def _prime_labels(cutoff):
    result = [p for p in range(5,cutoff+1,2) if is_prime(p)]
    p, extra, one = cutoff+1, 0, 0
    while extra<12 or one<3:
        if is_prime(p):
            result.append(p)
            extra += 1
            one += int(p%3==1)
        p += 1
    return tuple(result)


@lru_cache(maxsize=None)
def _regular_sum(p, known, unknown_lower):
    """Upper sum for unprocessed regular residue-two ordinary sources.

    The sorted unknown eligible primes dominate the corresponding
    lower labels. At low degrees known-only vectors are evaluated
    exactly; composites may be included to weaken the upper bound.
    The high-degree tail sums a rational product of geometric series.
    """
    lower = known+unknown_lower
    if not lower:
        return F(0)
    r = tuple(F(isqrt(SCALE*SCALE//q)+1,SCALE) for q in lower)
    z, coeff = I(p)-1, F(p+1,p)**2
    sm, head = F(0), F(1)

    def visit(i,d,n,w,unknown):
        nonlocal sm,head
        if i==len(lower):
            if d==0:
                return
            head += w
            if unknown:
                sm += min(z,coeff*w)
            else:
                t = isqrt(4*n-3)
                if t*t==4*n-3 and t%2:
                    s = (t-1)//2
                    if s>=p and s%6==5:
                        sm += I(s)-1
            return
        for a in range(DEGREE-d+1):
            visit(i+1,d+a,n*lower[i]**a,w*r[i]**a,
                  unknown or (a>0 and i>=len(known)))

    visit(0,0,1,F(1),False)
    return sm+coeff*(prod(1/(1-v) for v in r)-head)


@lru_cache(maxsize=None)
def replay(case):
    """Return exact counts and any unresolved leaves for a pinned case.

    Status 0 absent, 1 ordinary, 2 high nonspecial, 3 Euler.
    Prime 3 is fixed ordinary and is not assigned a second time.
    See the design report for coverage of every larger label.
    """
    if case not in CASES:
        raise ValueError("unknown pinned case")
    name,k,e2,L = case
    primes = _prime_labels(L)
    stop = sum(p<=L for p in primes)
    U = 2-int(e2)
    stats, survivors = Counter(), []

    def visit(i,status,inc,lo,up):
        stats["nodes"] += 1
        p = primes[i]
        h = tuple(q for q,v in status.items() if v==2)
        e = tuple(q for q,v in status.items() if v==3)
        o1 = tuple(q for q,v in status.items() if v==1 and q%3==1)
        known = tuple(sorted(q for q in h+e if q%3==1))
        if (len(h)>2 or len(e)>1 or len(o1)>U or len(known)>k
                or len(h)+len(e)-len(known)>3-k or inc[3]>2):
            stats["budget"] += 1
            return
        if any(status.get(q)==0 for q in inc):
            stats["absent"] += 1
            return
        if any(inc[q]>2 for q,v in status.items() if v==1):
            stats["capacity"] += 1
            return
        pending = tuple(q for q in inc if q not in status and q!=3)
        forced = tuple(q for q in pending if q%3==1)
        if len(forced)+len(o1)+len(known)>U+k:
            stats["pending"] += 1
            return
        if lo*prod(1+F(1,q) if q%4==1 and not e else I(q)
                   for q in pending)>2:
            stats["lower"] += 1
            return

        # All unprocessed nonordinary labels, ordinary residue-one
        # labels and irregular residue-two sources share finite slots.
        # Already known incoming valuations at assigned ordinary
        # residue-one labels reduce the remaining irregular capacity.
        slots = (3-len(h)-len(e)+U-len(o1)
                 +2*U-sum(inc[q] for q in o1))
        if slots<len(forced):
            raise ArithmeticError("inconsistent slot bound")
        fill = tuple(q for q in primes[i:] if q not in forced)[:slots-len(forced)]
        if len(fill)!=slots-len(forced):
            raise ArithmeticError("insufficient prime padding")
        upper = up*prod(F(q,q-1) for q in forced+fill)
        if upper<2:
            unknown = tuple(q for q in primes[i:] if q%3==1)[:k-len(known)]
            if len(unknown)!=k-len(known):
                raise ArithmeticError("insufficient eligible padding")
            T = _regular_sum(p,known,unknown)
            if T<1 and upper<2*(1-T):
                stats["upper"] += 1
                return
        if i==stop:
            stats["survive"] += 1
            survivors.append((tuple((q,v) for q,v in status.items() if v),
                              tuple(sorted(pending))))
            return
        for v in ((1,2,3) if p in inc else (0,1,2,3)):
            if p==5:
                if name=="euler2-not5" and v==3:
                    continue
                if name=="euler5-exp1" and v!=3:
                    continue
                if name.endswith("ordinary5") and v!=1:
                    continue
                if name.endswith("no5no7") and v!=0:
                    continue
            if p==7 and name.endswith("no5no7") and v!=0:
                continue
            if v==2 and (len(h)==2 or ((e2 or k==3) and p%3==2)):
                continue
            if v==3 and (e or p%4!=1 or (p%3==2)!=e2):
                continue
            if v==1 and p%3==1 and len(o1)==U:
                continue
            new = inc.copy()
            if v==1:
                new.update(factors(p*p+p+1))
            elif v==3:
                new.update(q for q in factors(p+1) if q!=2)
            lowfactor = 1 if not v else 1+F(1,p) if v==3 else I(p)
            highfactor = (1 if not v else I(p) if v==1 else
                          F(6,5) if name=="euler5-exp1" and v==3 else F(p,p-1))
            visit(i+1,{**status,p:v},new,lo*lowfactor,up*highfactor)

    visit(0,{},Counter({13:1}),F(13,9),F(13,9))
    return tuple(sorted(stats.items())),tuple(survivors)


def elementary_products():
    """Ordinary 5 and simultaneous 5,7 exclusions."""
    return I(3)*I(5)*I(13)*I(31), I(3)*F(6,5)*I(7)


def two_record():
    return dict(schema_version=1,degree=DEGREE,scale=SCALE,
                elementary=[str(v) for v in elementary_products()],
                cases=[dict(name=c[0],k=c[1],euler_two=c[2],cutoff=c[3],
                            nodes=dict(replay(c)[0]),survivors=list(replay(c)[1]))
                       for c in CASES])


def verify_two_record(record):
    """Regenerate arithmetic; not a proof of coverage or authentication."""
    try:
        return (type(record) is dict and
                json.dumps(record,sort_keys=True)==json.dumps(two_record(),sort_keys=True)
                and all(not replay(c)[1] for c in CASES)
                and all(v>2 for v in elementary_products())
                and factors(3*3+3+1)==(13,)
                and factors(5*5+5+1)==(31,)
                and factors(13+1)==(2,7)
                and (5*5-5+1)%7==0)
    except (ValueError,TypeError):
        return False


@dataclass(frozen=True)
class H2OrdinaryThreeModel(H2SmallV3Model):
    @property
    def assumptions(self):
        return super().assumptions+(M7B3B_PROOF,)

    @property
    def two_prefix(self):
        tag = "all" if self.eligible_count is None else str(self.eligible_count)
        return f"m7b3b:2:{tag}:"


def build_ordinary_three_model(*,eligible_count=None,**kwargs):
    """Optional f=2 refinement; the previous models are unchanged."""
    base = build_small_v3_model(2,eligible_count=eligible_count,**kwargs)
    if not verify_two_record(two_record()):
        raise ArithmeticError("small-v3 branch checks did not verify")
    m = H2OrdinaryThreeModel(base.types,base.levels,base.three_free,
          base.normalization,base.variables,base.rows,base.min_omega,
          base.three_case,base.eligible_count,base.valuation)
    h = (M7B_CASES["ordinary"],M7B3_VALUATIONS[2])
    if eligible_count is not None:
        h += (M7B_RESIDUES[eligible_count],)
    imported = h+(M7B3B_PROOF,M7B_CLASSICAL_ASSUMPTION,M7B_NIELSEN_ASSUMPTION)
    ts = m.types
    e2 = tuple(t for t in ts if t.special and t.residue%3==2)
    rows = []

    def add(name,why,terms,rel,rhs,elementary=False):
        rows.append(ConstraintRow(m.two_prefix+name,"M7b.3b:"+name,
            Scope.RESTRICTED if elementary else Scope.IMPORTED,
            h if elementary else imported,why,len(m.variables),
            tuple((m.index[key],v) for key,v in terms.items() if v),rel,rhs))

    add("ordinary5-absent","Elementary closure and lower abundancy; "
        "only singleton types identify the excluded label.",
        {x(t):1 for t in ts if t.ordinary and t.singleton==5},"=",0,True)
    add("contains5or7","Independent arithmetic proof: the union of types "
        "admitting 5 or 7 must contain a prime.",
        {x(t):1 for t in ts if t.admits_label(5) or t.admits_label(7)},">=",1)
    add("euler2-five","Independent arithmetic proof: residue-two Euler "
        "prime must be 5 (coarse types only give a relaxation).",
        {x(t):-1 for t in e2 if not t.admits_label(5)},">=",0)
    terms = {mass(t):1 for t in e2}
    terms.update({x(t):-9 for t in e2})
    add("euler2-minexp","Independent arithmetic proof excludes e=1 at 5; "
        "7 absent excludes 3 dividing e+1, in particular e=5.",
        terms,">=",0)
    if eligible_count==3:
        add("contains7","k=3 excludes nonordinary 5; ordinary 5 is impossible.",
            {x(t):1 for t in ts if t.admits_label(7)},">=",1)
    return replace(m,rows=m.rows+tuple(rows))


def ordinary_three_problem(name,**kwargs):
    """Single-row exact certificate conditional on the arithmetic premises."""
    m = build_ordinary_three_model(**kwargs)
    key = m.two_prefix+name
    if key not in m.row_index:
        raise ValueError("unknown M7b.3b row")
    row = m.row_index[key]
    return m,row.dense(),row.rhs,{key:1}


if __name__=="__main__":
    print(json.dumps(two_record(),indent=2))
