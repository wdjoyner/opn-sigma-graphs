"""Proposed M7b.13. Only the fixed Euler branch closes."""
from fractions import Fraction as F
from math import isqrt, prod
import json

M = (3**103-1)//2
Q = 3661040653
FACTORS = (2,3,7,13,103,307,613,1021,1871,34511,12853,30091,129159847,99810171997)


def prime(n):
    return n >= 2 and all(n % j for j in range(2,isqrt(n)+1))


def fixed(q=Q):
    # The order of 2 is M-1, hence M is prime.
    if not (4*prod(FACTORS[1:]) == M-1 and all(map(prime,FACTORS))
            and pow(2,M-1,M) == 1
            and all(pow(2,(M-1)//l,M) != 1 for l in FACTORS)):
        raise ArithmeticError("order certificate")
    if not (prime(q) and prime(1129) and prime(619) and prime(7)
            and len({3,619,M,q,1129,7}) == 6
            and (M+1) % (2*q) == 0 and (q*q+q+1) % (49*1129) == 0
            and (1129**2+1130) % 7 == 0):
        raise ArithmeticError("fixed branch")
    return dict(q=q, half_quotient=(M+1)//(2*q),
                first=(q*q+q+1)//(49*1129), second=(1129**2+1130)//7)


def primes(n):
    table = bytearray([1])*(n+1)
    for q in range(2,n+1):
        if table[q]:
            yield q
            table[q*q::q] = bytes(len(range(q*q,n+1,q)))


def restrictions(base):
    # Independent of factorization of the large geometric sums.
    wit = {}
    for q in primes(1500):
        if q < 5 or q in (619,1093):
            continue
        value = 0
        for k in range(1,q+1):
            value = (value*base+1) % q
            if not value:
                if k % 2:
                    wit.setdefault(k,q)
                break
    return [[k,wit[k]] for k in sorted(wit)
            if all(k == d or k % d for d in wit)]


def envelope(k, blocks, cap):
    if k not in (1,2) or not 1 <= blocks <= 55 or cap < 0:
        raise ValueError("bad parameters")
    # Independent implementation of M7b.12 using largest prime factors.
    y = 10**8
    scale = 10**18
    largest = [0]*100001
    for p in primes(100000):
        for j in range(p,len(largest),p):
            largest[j] = p
    w = [0,scale]
    for j in range(2,len(largest)):
        p = largest[j]
        rho = 3 if p % 3 == 1 else 1
        w.append(0 if j % (p*p) == 0 else w[j//p]*rho//(p-rho))
    for j in range(1,len(w)):
        w[j] += w[j-1]
    log = 2*sum(F(1,(2*i+1)*17**(2*i+1)) for i in range(5))+F(2*289,288*11*17**11)
    a = F(y)
    volume = 0
    rows = []
    for _ in range(blocks):
        b = a*9/8
        d = isqrt((17*a//16-y)//(13*k))
        if not 1 <= d <= min(y,100000):
            raise ValueError("level")
        g = F(w[d],scale)*F(3214,3217)
        cost = (log+(2*d*g+k*d*d-y)*(1/a-1/b))/g
        rounded = -((-cost*scale)//1)
        rows.append([d,w[d],rounded])
        volume += rounded
        a = b
    u = F(457,10**9)+F(y+1,y)*(F(volume,scale)+2*cap/a)
    base = (F(3,2)*F(M,M-1)*F(3217,3216)
            *F(1031441850772983347*1022702908006110815,scale**2))
    if not 0 < u < 1:
        raise ValueError("range")
    upper = base*(1+u+u**2/2+u**3/6+u**4/(24*(1-u/5)))
    return dict(cap=cap,rows=rows,upper_ceiling=-((-upper*scale)//1))


def record():
    bounds = {"elementary": envelope(2,48,485000000),
              "large_sieve": envelope(1,51,685000000)}
    if any(row["upper_ceiling"] >= 2*10**18 for row in bounds.values()):
        raise ArithmeticError("open estimate")
    return dict(fixed=fixed(), high_status="open", bounds=bounds,
                f_plus_one=restrictions(3), a_plus_one=restrictions(M))


if __name__ == "__main__":
    print(json.dumps(record(),sort_keys=True,indent=2))
