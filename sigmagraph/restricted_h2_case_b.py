"""M7b.3b.4: exact conditional Case B exclusion (no exponent cap)."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import hashlib
import json

LIMITS = (1000, 2000)
DEGREE = 16
GRID = 10**6
FULL = 10**13
TRIAL = 100000
EXTRA = {7668337: (801337,), 3605102401: (20447827, 211868695963)}
SCOPE = 'H=2; v3(N)=2; Case B; 5 high; 7 absent; r=13 or 61'
PREMISES = ('Nielsen 2015: omega(N) >= 10 imported',
            'M7a classical prime-power exclusions accepted',
            'M7b.3b exact f=2 branch exclusions accepted',
            'M7b.3b.2 exact Euler-5 exclusion accepted',
            'M7b.3b.3 Case B label reduction accepted')


def primes():
    return _primes(FULL)


@lru_cache(None)
def _primes(full):
    n = isqrt(full)
    a = bytearray(b'\x01')*(n+1)
    a[:2] = b'\x00\x00'
    for d in range(2, isqrt(n)+1):
        if a[d]:
            a[d*d:n+1:d] = b'\x00'*((n-d*d)//d+1)
    return tuple(i for i, b in enumerate(a) if b)


def factors(n):
    """Distinct proven prime divisors; large composite tails may be omitted."""
    return _factors(n,FULL,TRIAL)


@lru_cache(None)
def _factors(n,full,trial):
    if type(n) is not int or n < 1:
        raise ValueError('positive integer required')
    out = []
    for d in _primes(full):
        if d*d > n:
            if n > 1:
                out.append(n)
            break
        if d > trial and n > full:
            break
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
    else:
        if 1 < n <= full:
            out.append(n)
    return tuple(out)


def prime(n):
    return type(n) is int and 2 <= n <= FULL and factors(n) == (n,)


def phi3(q):
    return q*q+q+1


def targets(q):
    extra = EXTRA.get(q, ())
    if any(not prime(t) or phi3(q)%t for t in extra):
        raise ValueError('invalid extra witness')
    return tuple(sorted((set(factors(phi3(q))) | set(extra))-{3}))


def I(q, a=2):
    return F(sum(q**j for j in range(a+1)), q**a)


def base(r):
    return I(3)*I(5,4)*I(r,4)*(I(13) if r == 61 else 1)


def eligible(p):
    return p not in (13,61,97) and p%12 == 1 and p%5 in (1,4) and p%7 != 6


def closure(r, seeds, p=None):
    """If p is unknown, temporarily treat all seen nonfixed labels as ordinary.

    A contradiction then forces the actual Euler label into the seen set.
    An open result has no exclusionary force.
    """
    seen = set(seeds) | ({13} if r == 61 else set())
    done, edges = set(), []
    while True:
        ordinary = seen-{3,5,r,p}
        lower = base(r)*(I(p,1) if p else 1)*prod(
            I(q) for q in ordinary-({13} if r == 61 else set()))
        if 7 in seen:
            reason = '7'
        elif sum(q%3 == 1 for q in ordinary) > 2:
            reason = 'U'
        elif lower > 2:
            reason = 'I'
        elif not ordinary-done:
            reason = 'open'
        else:
            q = min(ordinary-done)
            done.add(q)
            t = targets(q)
            edges.append((q,t))
            seen.update(t)
            continue
        return dict(seen=sorted(seen), edges=edges, reason=reason,
                    lower=str(lower))


def envelope(r, limit, degree, grid):
    labels = [q for q in primes() if q > limit][:7]
    slots = 7 if r == 13 else 5
    if len(labels) < slots:
        raise ValueError('insufficient prime padding')
    p0 = labels[0]
    x,y = (F(isqrt(grid*grid//q)+1,grid) for q in (r,p0))
    if not (0 < x < 1 and 0 < y < 1):
        raise ValueError('invalid grid')
    C,z0 = F((p0+1)**2,p0*p0),F(p0+1,p0*p0)
    head, low = F(0), F(0)
    for i in range(degree+1):
        for j in range(degree-i+1):
            w = x**i*y**j
            head += w
            if j:
                low += min(z0,C*w)
            elif i:
                n = 4*r**i-3
                t = (isqrt(n)-1)//2
                if (2*t+1)**2 == n and t >= p0 and t%6 == 5:
                    low += F(t+1,t*t)
    T = low+C*(1/((1-x)*(1-y))-head)
    A = I(3)*F(5,4)*F(r,r-1)*(I(13) if r == 61 else 1)*prod(
        F(q,q-1) for q in labels[:slots])
    return dict(padding=labels[:slots], A=str(A), T=str(T),
                closed=0 <= T < 1 and A < 2*(1-T))


def preliminary():
    """Numerical premises of the index exclusions (see design report)."""
    if (sum(61**j for j in range(5)) != 5*131*21491 or
            sum(13**j for j in range(5)) != 30941):
        raise ValueError('invalid cyclotomic identity')
    edges = {131:(17293,),21491:(421,1097113),30941:(157,433,14083),
             14083:(4591,14401),13:(61,),61:(13,97)}
    for q, ts in edges.items():
        if not prime(q) or any(not prime(t) or phi3(q)%t for t in ts):
            raise ValueError('invalid preliminary witness')
    return {str(q):list(ts) for q,ts in edges.items()}


def last(p,r):
    # a>=6 since a=4 violates gcd(a+1,15)=1. In the r=61
    # branch, 5|c+1 has already been excluded by preliminary().
    if (p,r) != (1249,61):
        return None
    if (p+1 != 2*5**4 or not prime(11) or
            sum(pow(p,j,11) for j in range(10))%11 or phi3(11)%7):
        raise ValueError('invalid last witness')
    return '25 divides e+1; 10 divides e+1; 11 divides sigma(p^e); 7 divides F(11)'


def replay(r, limit, degree, grid, *, trace=False):
    if r not in (13,61) or type(limit) is not int or not 61 <= limit <= 10000:
        raise ValueError('invalid branch parameters')
    if type(degree) is not int or degree < 0 or type(grid) is not int or grid < 2:
        raise ValueError('invalid envelope parameters')
    env = envelope(r,limit,degree,grid)
    small = [q for q in primes() if 11 <= q <= limit]
    candidates = {q for q in small if eligible(q)}
    first, second, unresolved = [], [], []
    if not env['closed']:
        unresolved.append({'kind':'all-large'})
    for q in small:
        if q in (13,r):
            continue
        row = closure(r,[q])
        first.append((q,row))
        if row['reason'] == 'open':
            unresolved.append({'kind':'ordinary-seed','q':q,'closure':row})
        else:
            candidates.update(t for t in row['seen'] if t != q and eligible(t))
    for p in sorted(candidates):
        if not prime(p):
            raise ValueError('unverified Euler candidate')
        seeds = [q for q in factors(p+1) if q != 2]
        row = closure(r,seeds,p)
        final = last(p,r) if row['reason'] == 'open' else None
        second.append((p,seeds,row,final))
        if row['reason'] == 'open' and final is None:
            unresolved.append({'kind':'Euler','p':p,'closure':row})
    transcript = json.dumps([first,second],sort_keys=True,separators=(',',':'))
    result = dict(r=r,limit=limit,envelope=env,
                first_counts=dict(sorted(Counter(row['reason'] for _,row in first).items())),
                candidates=sorted(candidates),
                second_counts=dict(sorted(Counter(row['reason'] for _,_,row,_ in second).items())),
                last=[p for p,_,_,final in second if final],
                transcript_sha256=hashlib.sha256(transcript.encode()).hexdigest(),
                unresolved=unresolved)
    if trace:
        result.update(first=first,second=second)
    return result


def record():
    return dict(scope=SCOPE,premises=list(PREMISES),degree=DEGREE,grid=GRID,
                full_factor_limit=FULL,partial_trial_limit=TRIAL,
                extra={str(q):list(ts) for q,ts in sorted(EXTRA.items())},
                preliminary=preliminary(),
                cases=[replay(r,L,DEGREE,GRID) for r,L in zip((13,61),LIMITS)])


def verify_record(value, *, accepted_premises=()):
    """A replay, not an LP row or a theorem-authentication mechanism."""
    try:
        expected=record()
        return ((LIMITS,DEGREE,GRID,FULL,TRIAL)==((1000,2000),16,10**6,10**13,100000)
                and set(PREMISES)<=set(accepted_premises)
                and json.dumps(value,sort_keys=True,separators=(',',':')) ==
                json.dumps(expected,sort_keys=True,separators=(',',':'))
                and all(not c['unresolved'] for c in expected['cases']))
    except (ValueError,TypeError,ArithmeticError,AssertionError):
        return False


if __name__ == '__main__':
    print(json.dumps(record(),sort_keys=True,separators=(',',':')))
