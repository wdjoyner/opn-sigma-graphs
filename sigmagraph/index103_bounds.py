"""M7b.14 conditional exponent bounds. All logarithms are integer floors."""
import json
from math import isqrt

M = (3**103-1)//2
ROOT = 1336444318490432677206934734873305216517880270144
GAP = 151*M


def require(ok):
    if not ok:
        raise ValueError("certificate failure")


def fl(b, x):
    require(b >= 2 and x >= 1)
    lo, hi = 0, 1
    while b**hi <= x:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if b**mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


def ceil_div(a,b):
    return -(-a//b)


def F(q):
    return q*q+q+1


def gap_certificate():
    roots = [ROOT, M-1-ROOT]
    require(0 < roots[0] < roots[1] < M)
    lifts, exceptions = [], []
    rejected = 0
    for r in roots:
        require(r%2 == 0 and F(r)%M == 0)
        j = (-(F(r)//M)*pow(2*r+1,-1,M))%M
        require(j >= 302 and F(r+j*M)%(M*M) == 0)
        lifts.append(j)
        for i in range(1,151,2):
            q = r+i*M
            if pow(2,q-1,q) != 1:
                rejected += 1
                continue
            absent = next((l for l in (7,13,19) if F(q)%l == 0),None)
            require(absent is not None)
            exceptions.append([r,i,absent])
    require(M > 454**2)
    return dict(roots=roots,lift_digits=lifts,fermat_failures=rejected,
                absent_hits=exceptions, lower_exclusive=GAP)


def nonsplit(n,H):
    """Upper bounds from certified upper bounds on n and H."""
    require(n >= 0 and H >= 0)
    b = 103*(H+1)
    f = n+b+fl(3,n+b+1)
    m = 1+fl(M,(f+1)//103)
    f = min(f,n+103*(H+m)-1)
    return dict(f=f,a=5*(m+H)//2,m=m)


def split(n,H,J,K):
    """J counts p-input from ordinary sources and p**J <= M**K."""
    require(min(n,H,J,K) >= 0)
    limit = n+103*H+8+7*J
    u = fl(3,limit//6)
    while 7*3**u > limit+u:
        u -= 1
    f = max(102,n+u)
    m = 1+fl(M,(f+1)//103)
    b = max(m+H,K+ceil_div(f,102),(3*(H+K)+ceil_div(3*f,102))//2)
    return dict(f=f,a=m+H+b,m=m)


def by_weight(W):
    """W must cover the sum of ALL ordinary labels, including nonsplit ones."""
    require(type(W) is int and W >= 0)
    count = isqrt(288*W//1000)
    H = W//GAP
    # For base b, log_b(W+1) <= ceil(log_b(W+1)).
    J = 2*count*(fl(3217,max(W,1))+1)
    K = 2*count*(fl(M,max(W,1))+1)
    return dict(count=count,H=H,J=J,K=K,nonsplit=nonsplit(count,H),
                split=split(count,H,J,K))


def record():
    x = 36
    # I(3^8) times the degree-four exponential lower approximation.
    require(9841*(24*125**4+24*x*125**3+12*x*x*125**2+4*x**3*125+x**4)
            > 2*6561*24*125**4)
    require(3**102 < M < 3**103 and 3**7 < 3217)
    demo = by_weight(GAP)
    require(demo["nonsplit"]["m"] == 1)
    below = by_weight(GAP-1)
    require(below["nonsplit"]["a"] < 4)
    return dict(gap=gap_certificate(),below_gap=below,at_gap=demo,
                status="conditional bounds only; index 103 open")


if __name__ == "__main__":
    print(json.dumps(record(),indent=2,sort_keys=True))
