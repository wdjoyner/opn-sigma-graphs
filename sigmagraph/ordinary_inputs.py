"""M7b.15: ordinary inputs in the high-M103 branch. Standard library only."""
import json
from functools import lru_cache
from math import isqrt

M = (3**103-1)//2
R = 1336444318490432677206934734873305216517880270144
ROOTS = (R, M-1-R)
CUTOFF = 1647
P0 = 3217
A = 7301248100740147420096051
B = 868096827850725984689942076571219569227028453243419347
C = 12172651656536122227869226708961
ABSENT = (7,13,19,31,79,103,163,181,577,643)
CHAIN = {
    A: (3,[2,3,5,5,17,37,62347,2405867,515902967]),
    B: (3,[2,3,7,151,433,8551421,3036900431,C]),
    C: (13,[2,2,2,2,2,3,3,5,10771,8945953363,87728367184483]),
    87728367184483: (2,[2,3,14621394530747]),
    14621394530747: (2,[2,7310697265373]),
    7310697265373: (2,[2,2,1827674316343]),
    1827674316343: (3,[2,3,3,3,7,587,919,8963]),
}


def require(ok):
    if not ok:
        raise ValueError("certificate condition failed")


def F(t):
    return t*t+t+1


def log_floor(b, x):
    require(b >= 2 and x >= 1)
    lo, hi = 0, 1
    while b**hi <= x:
        lo, hi = hi, hi*2
    while hi-lo > 1:
        k = (lo+hi)//2
        if b**k <= x:
            lo = k
        else:
            hi = k
    return lo


def certify(n):
    from math import prod
    if n not in CHAIN:
        require(2 <= n <= 10**10 and all(n%i for i in range(2,isqrt(n)+1)))
        return
    base, factors = CHAIN[n]
    require(prod(factors)==n-1 and pow(base,n-1,n)==1)
    for l in set(factors):
        certify(l)
        require(pow(base,(n-1)//l,n)!=1)


def gap():
    require(ROOTS[0] < ROOTS[1] < M and M > (3*CUTOFF+1)**2)
    links = {4728931:7, A:13, B:103, 4159:31, 40177:7}
    for l in ABSENT:
        certify(l)
    for t, l in links.items():
        certify(t)
        require(t != M and l in ABSENT and F(t)%l == 0)
        require(t%4==3 or t==40177)
    certify(20089)
    require(40177+1==2*20089 and F(20089)%79==0 and 79 in ABSENT)
    period = 6*5*7*13*19
    classes = 4*4*10*16
    require((CUTOFF*M//period+1)*classes < 103*(M-2))
    hits, lifts, rejected = [], [], 0
    for ix, r in enumerate(ROOTS):
        require(0 < r and r % 2 == 0 and F(r) % M == 0)
        digit = (-(F(r)//M)*pow(2*r+1,-1,M)) % M
        require(digit >= 2*CUTOFF and digit*10 > M and F(r+digit*M) % M**2 == 0)
        lifts.append(digit)
        for j in range(1,CUTOFF,2):
            t = r + j*M
            if pow(2,t-1,t) != 1:
                rejected += 1
                continue
            divisor = next((d for d in ABSENT+tuple(links) if F(t)%d==0),None)
            require(divisor is not None)
            hits.append([ix,j,divisor])
    return dict(links=list(links.items()),period=period,classes=classes,cutoff=CUTOFF, roots=ROOTS, lift_digits=lifts,
                fermat_failures=rejected, hits=hits)


def packing(W, lower, even_roots=False):
    """Bound all inputs to one split target >= lower using W of its sources."""
    require(type(W) is int and W >= 0 and type(lower) is int and lower >= 7)
    layers = log_floor(lower,F(W))
    if layers == 0:
        return 0
    # k_i <= sqrt(2W/lower^i)+1. First layer saves one for even roots.
    power = lower
    total = 0
    for i in range(1,layers+1):
        total += isqrt(2*W//power) + int(i != 1 or not even_roots)
        power *= lower
    return total


TAIL = 20001


@lru_cache(None)
def prefix():
    """Costs for the first necessary candidates, with no primality inference."""
    sums = []
    total = 0
    for j in range(CUTOFF,TAIL,2):
        for r in ROOTS:
            t = r+j*M
            if (pow(2,t-1,t)==1 and
                    all(F(t)%l for l in ABSENT+(A,B,4728931,4159,40177))):
                total += t
                sums.append(total)
    return tuple(sums)


def shifted(W):
    # First-layer positions repeat in pairs every 2M after the gap.
    def cost(k):
        sums = prefix()
        if k <= len(sums):
            return sums[k-1] if k else 0
        pairs, extra = divmod(k-len(sums),2)
        return (sums[-1]+pairs*((2*TAIL+2*pairs-1)*M-1)
                + extra*((TAIL+2*pairs)*M+R))
    lo, hi = 0, isqrt(2*W//M)+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if cost(mid) <= W:
            lo = mid
        else:
            hi = mid
    first = min(lo,isqrt(2*W//M))
    if W < M*M//10:
        return first  # Both second-layer lifts exceed this threshold.
    return first + packing(W,M,True) - isqrt(2*W//M)


def bounds(W):
    """W is a certified upper bound for the sum of all ordinary primes."""
    require(type(W) is int and W >= 0)
    require(P0**13 < M and P0 > 56**2)
    h = min(max(0,W-1)//(CUTOFF*M),shifted(W))
    j = packing(W,P0)
    # J log_M p <= log_M F(W) + sqrt(2W)/776. The slack between 776 and 715
    # absorbs the two floors once sqrt(2W) >= 13*715. Below that add one.
    k = (log_floor(M,F(W)) + 1 + isqrt(2*W)//(13*55)
         + int(isqrt(2*W) < 13*715)) if j else 0
    # A second K bound uses a dyadic partition of possible p.
    if j:
        k2, low = 0,P0
        while low <= F(W):
            count = packing(W,low)
            # (2*low)^13 < M^r, for r computed exactly.
            r = 1+log_floor(M,(2*low)**13)
            k2 = max(k2,(count*r+12)//13)
            low *= 2
        k = min(k,k2)
    return dict(H_M=h,J=j,K=k)


def record():
    return dict(gap=gap(), prefix_count=len(prefix()), prefix_sum=prefix()[-1], samples=[
        dict(W=w, **bounds(w)) for w in
        (10**24, CUTOFF*M, CUTOFF*M+R, 10**6*M, M*M)],
        scope="conditional input bounds only; index 103 open")


if __name__ == "__main__":
    print(json.dumps(record(),indent=2,sort_keys=True))
