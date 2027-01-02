from .restricted import build_restrained_model
from .relaxation import x, mass, edge, layer, residual
from .vertex_types import classify


def point(m,k):
    if type(k)!=int or k<8 or k%2:
        raise ValueError("even k >= 8")
    p=classify(m.types,13,2,False)
    e=classify(m.types,13,1,True)
    d=classify(m.types,3,k,False)
    v={}
    for t,c,a in [(p,k,2*k),(e,1,1),(d,1,k)]:
        v[x(t)]=c
        v[mass(t)]=a
    for s,t,w,l,pr in [(p,p,2*k-2,3,True),(p,d,k,3,False),
                       (p,e,1,3,True),(d,p,1,None,False),(e,p,1,2,True)]:
        v[edge(s,t)]=w
        v[residual(s,t) if l is None else layer(s,l,t,pr)]=w
    v.update({"ch:"+name:value for name,value in
              dict(B=1,B1=1,C=k-1,C1=k-1,CSS=k-1,S=k,T=0,f=k,e=1,g=0,
                   O=3*k+1,w=k+2).items()})
    return v


from fractions import Fraction as R
import json

D = 500000
OFFSET = 17_000_000_000
K = 650_000_000_000


def bound(moment):
    """Conditional upper bound on U given a certified integer root moment cap."""
    if type(moment) is not int or moment < 0:
        raise ValueError("nonnegative integer cap required")
    left, right = 0, 1
    def fits(n):
        return 27**3*89**2*n**5 <= (2500*moment)**3
    while fits(right):
        right *= 2
    while left+1<right:
        mid = (left+right)//2
        if fits(mid):
            left = mid
        else:
            right = mid
    return OFFSET+left


def upper(x):
    """Upper bound for x^(2/3) with exact cubing."""
    lo,hi = 0,2_000_000
    if not 0<=x<=2:
        raise ValueError("range")
    while hi-lo>1:
        mid = (lo+hi)//2
        if mid**3 < x*x*10**18:
            lo = mid
        else:
            hi = mid
    return R(hi,10**6)


def constants():
    from .m7c_many import sums, S
    w = sums(D)[-1]
    g = R(w,S)*R(2,3)*R(3997,4000)
    if 3*g<=89 or D+(2*D**2+1)/g>=OFFSET:
        raise ArithmeticError("sieve")
    h = R(334,1000)
    if (1+R(1,4000)+R(1,4000**2))/3 >= h:
        raise ArithmeticError("image")
    z = R(7,20)
    credit = R(33,1000)
    if (4*credit)**3 >= (3*z-1-R(1,4000))**2:
        raise ArithmeticError("credit")
    def cost(t):
        return upper(t)+upper(h/t)/2
    checks = [cost(R(1,3)),cost(z),cost(R(1,2))-credit,
              upper(R(1,2))+R(1,20)/(1-R(1,15)),
              upper(R(1,3))+R(1,4)]
    if (R(1,20)**3<=h/4000 or R(1,15)**3<=R(1,4000)
            or max(checks)>=R(982,1000) or bound(10**19)>=K):
        raise ArithmeticError("moment")
    return dict(weight_sum=w, g_lower=str(g), costs=list(map(str,checks)),
                moment_cap=10**19, conditional_upper=bound(10**19))


def direction():
    from . import m7c_parity, m7c_paths, m7c_many
    m = build_restrained_model(published_bound=True)
    k = K+2
    a,b = point(m,k),point(m,k+2)
    if m7c_parity.check_direction(m,a,b):
        raise ArithmeticError("direction")
    if min(m7c_parity.slacks(m,a,accept_nl=True).values())<0:
        raise ArithmeticError("parity")
    rows = [m7c_many.cut(m)]
    rows.extend(m7c_paths.row(m,t) for t in (("B2",),("C2",),("B2","C2")))
    for row in rows:
        def value(v):
            vector = m.vector(v)
            return sum(vector[i]*c for i,c in row.coefficients)
        if value(a)<row.rhs or value(b)<value(a):
            raise ArithmeticError(row.identifier)
    return dict(base_k=k, step=2, U_at_base=k-1, original_rows=len(m.rows))


if __name__ == "__main__":
    print(json.dumps(dict(constants=constants(),ray=direction()),indent=2,sort_keys=True))
