"""M7c.5. Exact lower bound for the number of composite reduced images."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as R
from math import isqrt
import json

from pathlib import Path
import subprocess
import tempfile

NOTES = Path(__file__).resolve().parents[1]/"notes"

L = 100000
Y = 10**11
S = 10**15


def primerange(lo,hi):
    mask = bytearray([1])*hi
    for i in range(2,isqrt(hi-1)+1):
        if mask[i]:
            mask[i*i::i] = bytes(1+(hi-1-i*i)//i)
    return (p for p in range(max(lo,2),hi) if mask[p])


def validate(data):
    certified = set(primerange(2,L+1))
    for key in sorted(data["proof"],key=int):
        p = int(key)
        g,fs = data["proof"][key]
        if p<=L or type(g)!=int or pow(g,p-1,p)!=1:
            raise ValueError("power")
        n = p-1
        for q in fs:
            if type(q)!=int or q not in certified or n%q or pow(g,(p-1)//q,p)==1:
                raise ValueError("order")
            while n%q==0:
                n //= q
        if n!=1:
            raise ValueError("incomplete")
        certified.add(p)
    table = {}
    for key,row in data["edges"].items():
        n = int(key)
        if n<=1:
            raise ValueError("argument")
        out = {}
        for q in row:
            if type(q)!=int or q<=3 or q not in certified or n%q:
                raise ValueError("invalid divisor")
            a = 0
            while n%q==0:
                n //= q
                a += 1
            out[q] = a
        table[int(key)] = out
    return table


@lru_cache(None)
def hints():
    return validate(json.loads((NOTES/"m7c-5-hints.json").read_text()))


def factors(n):
    return hints().get(n,{})


def possible(seed, euler=0):
    pending, seen, count = {seed}, set(), Counter()
    while pending:
        t = min(pending)
        pending.remove(t)
        if t in seen:
            continue
        if t%12 == 1 and not euler and possible(seed,t):
            return True
        seen.add(t)
        hits = factors(t+1 if t == euler else t*t+t+1)
        count.update(hits)
        for p in hits:
            if count[p] > 2 and p != euler and (euler or p%12 != 1):
                return False
        pending.update(hits)
    return True


def roots(p):
    for g in range(2,p):
        a = pow(g,(p-1)//3,p)
        if a != 1:
            return a,p-1-a
    raise ArithmeticError(p)


def middle(absent, limit=10**9, block=10**7):
    if not L < limit < L*L:
        raise ValueError("reference range")
    # Sieve all integer positions in (L,limit].
    rows = [(p,0) for p in primerange(2,isqrt(limit)+1)]
    rows.extend((p,a) for p in absent if p%3==1 for a in roots(p))
    total = count = 0
    for lo in range(L+1,limit+1,block):
        n = min(block,limit-lo+1)
        mask = bytearray([1])*n
        for p,a in rows:
            j = (a-lo)%p
            if j<n:
                mask[j::p] = bytes(1+(n-1-j)//p)
        i = mask.find(1)
        while i != -1:
            count += 1
            total += (S+lo+i-1)//(lo+i)
            i = mask.find(1,i+1)
    return count,total


def interval(alive,limit=Y):
    with tempfile.TemporaryDirectory() as d:
        exe = str(Path(d)/"interval")
        src = Path(__file__).with_name("m7c_interval.cpp")
        subprocess.run(["g++","-std=c++17","-O3",str(src),"-o",exe],check=True)
        text = " ".join(map(str,[limit]+alive))
        return tuple(map(int,subprocess.check_output([exe],input=text,text=True).split()))


def finite():
    primes = list(primerange(5,L+1))
    alive = [p for p in primes if possible(p)]
    if min(alive)<4000:
        raise ArithmeticError("small label")
    count,total = interval(alive)
    return dict(alive=alive, middle_count=count, middle_units=total,
                small_units=sum((S+p-1)//p for p in alive))


def sums(D):
    weights = [S]*(D+1)
    for p in primerange(2,D+1):
        rho = 3 if p%3==1 else 1
        for i in range(p,D+1,p):
            weights[i] = weights[i]*rho//(p-rho)
        for i in range(p*p,D+1,p*p):
            weights[i] = 0
    weights[0] = 0
    for i in range(1,D+1):
        weights[i] += weights[i-1]
    return weights


def ceil(x):
    return -(-x.numerator//x.denominator)


def integral(blocks):
    weights = sums(isqrt((Y << (blocks-1))//32))
    rows = []
    for i in range(blocks):
        a = Y << i
        d = isqrt(a//32)
        g = R(weights[d],S)*R(3997,4000)
        cost = R(694,1000)/g + (d+(2*d*d-Y)/g)/(2*a)
        rows.append([d,weights[d],ceil(S*cost)])
    return rows


def conclusion(data,cap,blocks=10):
    rows = integral(blocks)
    # Thresholded internal positions and their assigned sources.
    internal = R(2*300000,Y)+R(9,300000)
    # Euler-only sources with exponent at least three.
    powers = R(1,240000)*R(4000,3999)
    finite_sum = R(data['small_units']+data['middle_units'],S)
    layer = R(sum(row[2] for row in rows),S)
    head_tail = R(3*(cap+1)+1,Y<<blocks)
    log_upper = R(1,3999)+R(4000,3999)*(finite_sum+layer+head_tail+internal+powers)
    log_lower = R(2,7)+R(2,3*7**3)
    return dict(data, Y=Y, L=L, scale=S, cap=cap, blocks=rows,
                log_upper_units=ceil(S*log_upper),
                log_lower_units=int(S*log_lower),
                contradiction=log_upper<log_lower)


CAP = 650_000_000_000


def cut(model):
    from .restricted import RestrainedModel
    from .relaxation import ConstraintRow, Scope
    if not isinstance(model, RestrainedModel) or model.normalization != "affine":
        raise ValueError("requires affine M7a model")
    return ConstraintRow("m7c:many-paths", "M7c.5", Scope.RESTRICTED,
                         model.assumptions, "Computer-assisted path count",
                         len(model.variables),
                         tuple((model.index[k],1) for k in ("ch:C1","ch:D1")),
                         ">=",CAP+1)


if __name__ == "__main__":
    result = conclusion(finite(),CAP)
    if not result["contradiction"]:
        raise ArithmeticError("inconclusive comparison")
    print(json.dumps(result,sort_keys=True,indent=2))
