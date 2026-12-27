"""M7b.3b.5b: conditional exclusion of the remaining Euler-97 branch."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import hashlib
import json

LIMIT, DEGREE, GRID, FIXED_LIMIT = 1000, 16, 10**6, 500
SPECIAL = (13, 61)
EXCLUDED = (7, 19, 97, 127)
PREMISES = ('M7b.3b.5a Case C k=3 residual disjunction accepted',)
SCOPE = 'H=2; v3(N)=2; Case C; k=3; Euler 97; high 7; residual M7b.3b.5a'


@lru_cache(None)
def factors(n):
    if type(n) is not int or n < 1:
        raise ValueError('positive integer required')
    a, d = [], 2
    while d*d <= n:
        while n%d == 0:
            a.append(d)
            n //= d
        d = 3 if d == 2 else d+2
    if n > 1:
        a.append(n)
    return tuple(a)


def prime(n):
    return n >= 2 and factors(n) == (n,)


def phi(q):
    return q*q+q+1


def I(q, a=2):
    return F(sum(q**i for i in range(a+1)),q**a)


def nextprime(n):
    n += 1
    while not prime(n):
        n += 1
    return n


def eligible(s):
    return s >= 11 and s%3 == 1 and s not in SPECIAL+EXCLUDED and prime(s)


def seed_data(limit):
    """All small nonfixed ordinary labels, not an assumed bound on s."""
    cand = {s for s in range(11,limit+1) if eligible(s)}
    seeds = []
    free = []
    for t in range(11,limit+1,2):
        if t%3 != 2 or not prime(t):
            continue
        f = Counter(factors(phi(t)))
        rest = set(f)-{7,97,61}
        if f[13] or f[61] > 1 or len(rest) > 1:
            continue
        if not rest:
            free.append((t,f[61]))
            continue
        s = min(rest)
        if eligible(s):
            cand.add(s)
            seeds.append((t,s,f[61]))
    return sorted(cand), seeds, free


def prefix(Q, degree, grid, minimum):
    """Exact prefix solutions and infinite geometric tail for fixed support."""
    x = tuple(F(isqrt(grid*grid//q)+1,grid) for q in Q)
    if not all(0 < v < 1 for v in x):
        raise ValueError('invalid grid')
    from itertools import product
    head, sol = F(0), []
    for v in product(range(degree+1),repeat=len(Q)):
        if sum(v) > degree:
            continue
        head += prod(z**a for z,a in zip(x,v))
        if not any(v):
            continue
        n = prod(q**a for q,a in zip(Q,v))
        u = isqrt(4*n-3)
        t = (u-1)//2
        if u*u == 4*n-3 and t >= minimum and t%6 == 5 and t%5:
            sol.append(t)
    tail = F(minimum+1,minimum)**2*(1/prod(1-z for z in x)-head)
    return sorted(sol), tail


def base():
    # Ordinary 13 and61 are forced if s is not 13 or61.
    return I(3)*I(13)*I(61)*F(7,6)*F(97,96)


def all_large(limit,degree,grid,free):
    q = nextprime(limit)
    # If a compatible small seed independent of s exists, do not claim
    # that all remaining ordinary labels exceed limit.
    if free:
        return dict(closed=False,reason='small seed independent of s')
    sol, tail = prefix((7,97),degree,grid,q)
    x,y,z = (F(isqrt(grid*grid//t)+1,grid) for t in (7,97,q))
    if not all(0 < t < 1 for t in (x,y,z)):
        raise ValueError('invalid grid')
    # Sum over ALL vectors with positive exponent at the unknown s.
    T = tail+sum(I(t)-1 for t in sol)+F(q+1,q)**2*z/((1-x)*(1-y)*(1-z))
    A = base()*F(q,q-1)*I(q)
    return dict(q=q,solutions=sol,A=str(A),T=str(T),closed=0<=T<1 and A<2*(1-T))


def finite_rows(candidates,seeds,free,limit,degree,grid):
    rows = []
    for s in candidates:
        # At most one irregular source, and its only ordinary target
        # can be 61, with multiplicity exactly one.
        q = min([nextprime(limit)]+[t for t,u,k in seeds if u==s and k]+[t for t,k in free if k])
        sol,T = prefix((7,97,s),degree,grid,11)
        A = base()*F(s,s-1)*I(q)*prod(I(t) for t in sol)
        rows.append(dict(s=s,irregular_floor=q,solutions=sol,A=str(A),T=str(T),closed=0<=T<1 and A<2*(1-T)))
    return rows


def special(s,limit,degree,grid):
    """Same fixed-support capacity search as M7b.3b.5a, for two new supports."""
    if s not in SPECIAL:
        raise ValueError('not a special support')
    Q = (7,97,s)
    sol, tail = prefix(Q,degree,grid,11)
    labels = [q for q in range(11,limit+1001,2) if q not in Q and prime(q)]
    stop = sum(q<=limit for q in labels)
    stats, trace, leaves = Counter(), [], []

    def end(reason,st,inc,**extra):
        stats[reason] += 1
        trace.append(dict(reason=reason,status=sorted(st.items()),incoming=sorted(inc.items()),**extra))

    def visit(i,st,inc):
        stats['nodes'] += 1
        st, inc = dict(st), inc.copy()
        while True:
            O = {q for q,a in st.items() if a==2 and q%3==1}
            W = set(inc)-set(st)
            if any(q%3!=1 for q in W):
                raise ArithmeticError('unexpected pending residue')
            if len(O|W)>2 or inc[3]>2:
                end('U',st,inc); return
            if any(st.get(q)==0 for q in inc):
                end('absent',st,inc); return
            if any(inc[q]>2 for q,a in st.items() if a==2):
                end('capacity',st,inc); return
            if not W:
                break
            q = min(W)
            st[q] = 2
            n = phi(q)
            if len(O|W)==2:
                for t in sorted({3,*Q,*O,*W}):
                    while n%t==0:
                        inc[t] += 1
                        n //= t
                if n!=1:
                    end('smooth',st,inc,cofactor=n); return
            else:
                inc.update(factors(n))
        lo = prod(I(q,a) for q,a in st.items() if a)
        if lo>2:
            end('lower',st,inc,lower=str(lo)); return
        while i<stop and labels[i] in st:
            i += 1
        slots = 2-len(O)+4-sum(inc[q] for q in O)
        pad = [q for q in labels[i:] if q not in st][:slots]
        if slots<0 or len(pad)!=slots:
            raise ArithmeticError('insufficient padding')
        A = prod(I(q) if a==2 else F(q,q-1) for q,a in st.items() if a)*prod(F(q,q-1) for q in pad)
        T = tail+sum(I(t)-1 for t in sol if t not in st)
        if 0<=T<1 and A<2*(1-T):
            end('upper',st,inc,A=str(A),T=str(T)); return
        if i==stop:
            leaf = dict(status=sorted(st.items()),A=str(A),T=str(T),lower=str(lo))
            leaves.append(leaf)
            end('open',st,inc,leaf=leaf); return
        q = labels[i]
        visit(i+1,{**st,q:0},inc)
        new = inc.copy()
        new.update(factors(phi(q)))
        visit(i+1,{**st,q:2},new)

    visit(0,{3:2,5:0,7:4,97:1,s:4},Counter({13:1,7:2}))
    return dict(s=s,solutions=sol,tail=str(tail),stats=dict(sorted(stats.items())),leaves=leaves,transcript_sha256=digest(trace))


def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def record(limit=LIMIT,degree=DEGREE,grid=GRID,fixed_limit=FIXED_LIMIT):
    if (any(type(v) is not int for v in (limit,degree,grid,fixed_limit)) or
            not 11<=limit<=10000 or not 0<=degree<=24 or grid<2 or not 11<=fixed_limit<=10000):
        raise ValueError('invalid parameters')
    candidates,seeds,free = seed_data(limit)
    large = all_large(limit,degree,grid,free)
    rows = finite_rows(candidates,seeds,free,limit,degree,grid)
    specials = [special(s,fixed_limit,degree,grid) for s in SPECIAL]
    unresolved = [dict(s=r['s']) for r in rows if not r['closed']]
    if not large['closed']:
        unresolved.append(dict(kind='all-large'))
    unresolved += [dict(s=r['s'],kind='fixed') for r in specials if r['leaves']]
    return dict(scope=SCOPE,premises=list(PREMISES),limit=limit,degree=degree,grid=grid,fixed_limit=fixed_limit,
                candidates=candidates,seeds=seeds,free=free,all_large=large,finite_count=len(rows),
                finite_sha256=digest(rows),special=specials,unresolved=unresolved,
                complete_euler97=not unresolved,complete_case_c=False)


def verify_record(value,*,accepted_premises=()):
    try:
        if ((LIMIT,DEGREE,GRID,FIXED_LIMIT)!=(1000,16,10**6,500) or SPECIAL!=(13,61) or EXCLUDED!=(7,19,97,127) or
                not set(PREMISES)<=set(accepted_premises)):
            return False
        r = record(1000,16,10**6,500)
        return not r['unresolved'] and json.dumps(value,sort_keys=True,separators=(',',':'))==json.dumps(r,sort_keys=True,separators=(',',':'))
    except (ValueError,TypeError,ArithmeticError):
        return False


if __name__=='__main__':
    print(json.dumps(record(),sort_keys=True,separators=(',',':')))
