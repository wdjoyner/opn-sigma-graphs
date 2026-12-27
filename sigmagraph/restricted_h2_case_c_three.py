"""M7b.3b.5a: conditional partial exclusion of Case C, k=3.

Fixed-support searches only; the unknown-label branches remain explicit.
No exponent cutoff or new imported theorem.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import hashlib
import json

A0 = (13, 61, 97)
B0 = (7, 19, 127)
FIXED = ((61, 7, 31), (61, 7, 331), (97, 7, 19), (97, 13, 19),
         (97, 19, 61), (97, 7, 127), (97, 13, 127), (97, 19, 127))
OUTSIDE_EXCLUDED = ((61, 127), (97, 19), (97, 127))
LIMIT = 500
DEGREE = 16
GRID = 10**6
SCOPE = 'H=2; v3(N)=2; Case C; k=3; partial M7b.3b.5a'
PREMISES = ('Nielsen 2015: omega(N) >= 10 imported',
            'M7a classical prime-power exclusions accepted',
            'M7b.3b exact f=2 branch exclusions accepted',
            'M7b.3b.2 exact Euler-5 exclusion accepted',
            'M7b.3b.3 Case C label reduction accepted')
ABSENT, ORDINARY, HIGH, EULER = range(4)


@lru_cache(None)
def factors(n):
    """Complete exact factorization with multiplicities."""
    if type(n) is not int or n < 1:
        raise ValueError('positive integer required')
    ans = []
    d = 2
    while d*d <= n:
        while n%d == 0:
            ans.append(d)
            n //= d
        d = 3 if d == 2 else d+2
    if n > 1:
        ans.append(n)
    return tuple(ans)


def prime(n):
    return type(n) is int and n >= 2 and factors(n) == (n,)


def phi3(q):
    return q*q+q+1


def I(q, a=2):
    return F(sum(q**j for j in range(a+1)), q**a)


def regular_bound(Q, degree, grid):
    """Exact finite prefix and bound for *all* larger degree vectors.

    The lower threshold excludes the absent prime 5; the divisibility
    filter excludes proper multiples of 5 because they are composite.
    Other composites are allowed conservatively. No bound on t is assumed.
    """
    if (tuple(Q) not in FIXED or type(degree) is not int or degree < 0
            or type(grid) is not int or grid < 2):
        raise ValueError('invalid regular-bound parameters')
    x = tuple(F(isqrt(grid*grid//q)+1,grid) for q in Q)
    if not all(0 < z < 1 for z in x):
        raise ValueError('invalid rounding grid')
    head = F(0)
    solutions = []
    for i in range(degree+1):
        for j in range(degree+1-i):
            for k in range(degree+1-i-j):
                v = (i,j,k)
                head += prod(z**a for z,a in zip(x,v))
                if i+j+k:
                    n = prod(q**a for q,a in zip(Q,v))
                    u = isqrt(4*n-3)
                    t = (u-1)//2
                    if u*u == 4*n-3 and t >= 11 and t%6 == 5 and t%5:
                        solutions.append((v,t))
    tail = F(12,11)**2*(1/prod(1-z for z in x)-head)
    return tuple(solutions), tail


def replay(Q, limit, degree, grid):
    if (Q not in FIXED or type(limit) is not int or not 11 <= limit <= 10000):
        raise ValueError('invalid fixed-support search')
    p,r,s = Q
    labels = tuple(q for q in range(11,limit+1001,2) if q not in Q and prime(q))
    stop = sum(q <= limit for q in labels)
    solutions, tail = regular_bound(Q,degree,grid)
    initial = {3:ORDINARY,5:ABSENT,7:ORDINARY,p:EULER,r:HIGH,s:HIGH}
    incoming = Counter(factors(phi3(3)))
    incoming.update(q for q in factors(p+1) if q != 2)
    if initial[7] == ORDINARY:
        incoming.update(factors(phi3(7)))
    stats, leaves = Counter(), []
    trace = []

    def terminal(reason, status, inc, **extra):
        stats[reason] += 1
        trace.append(dict(reason=reason,status=sorted(status.items()),
                          incoming=sorted(inc.items()),**extra))

    def visit(i,status,inc):
        stats['nodes'] += 1
        # Pending factors outside the fixed nonordinary support are
        # ordinary. In these assignments p+1 has only residue-one odd
        # factors, so all pending labels are residue one.
        while True:
            O = {q for q,v in status.items() if v == ORDINARY and q%3 == 1}
            W = set(inc)-set(status)
            if any(q%3 != 1 for q in W):
                raise ArithmeticError('unexpected pending residue')
            if len(O|W) > 2 or inc[3] > 2:
                terminal('U',status,inc); return
            if any(status.get(q) == ABSENT for q in inc):
                terminal('absent',status,inc); return
            if any(inc[q] > 2 for q,v in status.items() if v == ORDINARY):
                terminal('capacity',status,inc); return
            if not W:
                break
            q = min(W)
            status = {**status,q:ORDINARY}
            inc = inc.copy()
            n = phi3(q)
            if len(O|W) == 2:
                # Full ordinary residue-one support is now known. Any
                # residual prime divisor is outside the permitted set.
                for t in sorted({3,*Q,*O,*W}):
                    while n%t == 0:
                        inc[t] += 1
                        n //= t
                if n != 1:
                    terminal('smooth',status,inc,cofactor=n); return
            else:
                inc.update(factors(n))
        lo = prod(I(q,{ORDINARY:2,HIGH:4,EULER:1}[v])
                  for q,v in status.items() if v)
        if lo > 2:
            terminal('lower',status,inc,lower=str(lo)); return
        up = prod(I(q) if v == ORDINARY else F(q,q-1)
                  for q,v in status.items() if v)
        while i < stop and labels[i] in status:
            i += 1
        slots = 2-len(O)+4-sum(inc[q] for q in O)
        if slots < 0:
            raise ArithmeticError('negative slot count')
        pad = tuple(q for q in labels[i:] if q not in status)[:slots]
        if len(pad) != slots:
            raise ArithmeticError('insufficient prime padding')
        A = up*prod(F(q,q-1) for q in pad)
        # Already assigned regular prefix solutions cannot be in the
        # unprocessed actual class; the infinite tail remains uniform.
        T = tail+sum(I(t)-1 for _,t in solutions if t not in status)
        if 0 <= T < 1 and A < 2*(1-T):
            terminal('upper',status,inc,A=str(A),T=str(T)); return
        if i == stop:
            leaf = dict(status=sorted((q,v) for q,v in status.items() if v),
                        lower=str(lo),finite_upper=str(A),regular_bound=str(T))
            leaves.append(leaf)
            terminal('open',status,inc,leaf=leaf); return
        q = labels[i]
        visit(i+1,{**status,q:ABSENT},inc)
        new = inc.copy()
        new.update(factors(phi3(q)))
        visit(i+1,{**status,q:ORDINARY},new)

    visit(0,initial,incoming)
    digest = hashlib.sha256(json.dumps(trace,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return dict(Q=list(Q),solutions=solutions,tail=str(tail),
                stats=dict(sorted(stats.items())),leaves=leaves,transcript_sha256=digest)


def paper_facts():
    """Replay numerical premises for the finite disjunctions (see report)."""
    facts = {str(q):list(factors(phi3(q))) for q in (3,7,13,19,31,61,331)}
    if facts != {'3':[13],'7':[3,19],'13':[3,61],'19':[3,127],
                 '31':[3,331],'61':[3,13,97],'331':[3,7,5233]}:
        raise ArithmeticError('unexpected factor-chain facts')
    lower = I(3)*I(13)*I(61,1)*I(31,4)*I(7)*I(19,4)
    if not lower > 2:
        raise ArithmeticError('lower product does not contradict perfection')
    # Actual ordinary labels forced when p lies outside both triples.
    outside = {(61,127):(7,13,19), (97,19):(7,13,61), (97,127):(7,13,19)}
    return dict(factors=facts, p61_lower=str(lower),
                outside=[dict(high=list(h),ordinary=list(o)) for h,o in outside.items()],
                p97_disjunction=[dict(high=19,other=[7,13,61]),
                                  dict(high=127,other=[7,13,19])])


def remaining():
    """Exhaustive residual disjunction after the proposed exclusions."""
    return dict(euler13=dict(high_meets=list(B0)),
                euler97=dict(high_contains=7,other_excludes=[7,19,97,127]),
                euler_outside_A0=dict(high_pairs=[(a,b) for a in A0 for b in B0
                                                if (a,b) not in OUTSIDE_EXCLUDED]))


def record():
    return dict(scope=SCOPE,premises=list(PREMISES),limit=LIMIT,degree=DEGREE,grid=GRID,
                paper_facts=paper_facts(),cases=[replay(Q,LIMIT,DEGREE,GRID) for Q in FIXED],
                remaining=remaining(),complete_case_c=False)


def verify_record(value,*,accepted_premises=()):
    """Verify the partial result only, with explicit prior-premise acceptance."""
    try:
        # Check the reviewed support lists independently of record(),
        # so a self-consistent replay of a shortened search cannot pass.
        if (FIXED != ((61, 7, 31), (61, 7, 331), (97, 7, 19), (97, 13, 19),
                      (97, 19, 61), (97, 7, 127), (97, 13, 127), (97, 19, 127))
                or OUTSIDE_EXCLUDED != ((61, 127), (97, 19), (97, 127))
                or A0 != (13, 61, 97) or B0 != (7, 19, 127)):
            return False
        expected = record()
        return ((LIMIT,DEGREE,GRID) == (500,16,10**6)
                and set(PREMISES) <= set(accepted_premises)
                and json.dumps(value,sort_keys=True,separators=(',',':')) ==
                    json.dumps(expected,sort_keys=True,separators=(',',':'))
                and all(not c['leaves'] for c in expected['cases']))
    except (ValueError,TypeError,ArithmeticError):
        return False


if __name__ == '__main__':
    print(json.dumps(record(),sort_keys=True,separators=(',',':')))
