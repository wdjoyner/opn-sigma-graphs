"""M7b.12 conditional arithmetic. Python standard library."""
from fractions import Fraction as F
from math import isqrt
import json

Y = 10**8
SCALE = 10**18
BASE = (F(3, 2)*F(619, 618)*F(3217, 3216)
        * F(1031441850772983347, SCALE)*F(1022702908006110815, SCALE))
REGULAR = F(457, 10**9)
OMIT = F(616, 619)**2
STEP = F(9, 8)
# log(9/8) = 2 atanh(1/17), with a geometric remainder
LOG = 2*(sum(F(1, (2*j+1)*17**(2*j+1)) for j in range(5))
         + F(1, 11*17**11)*F(289,288))


def sums(limit):
    w = [SCALE]*(limit+1)
    prime = bytearray([1])*(limit+1)
    for p in range(2, limit+1):
        if not prime[p]:
            continue
        rho = 3 if p % 3 == 1 else 1
        for i in range(p, limit+1, p):
            if i != p:
                prime[i] = 0
            w[i] = 0 if i % (p*p) == 0 else w[i]*rho//(p-rho)
    w[0] = 0
    for i in range(1, limit+1):
        w[i] += w[i-1]
    return w


def ceil_scaled(x):
    return -((-x.numerator*SCALE)//x.denominator)


def exp_upper(u):
    if not 0 <= u < 1:
        raise ValueError("series range")
    return 1+u+u**2/2+u**3/6+u**4/(24*(1-u/5))


def envelope(w, k, blocks, cap):
    if k not in (1, 2) or cap < 0 or not 1 <= blocks <= 60:
        raise ValueError("invalid parameters")
    rows = []
    a = F(Y)
    for j in range(blocks):
        d = isqrt((17*a//16-Y)//(13*k))
        if not 1 <= d <= Y:
            raise ValueError("level")
        g = F(w[d],SCALE)*OMIT
        b = a*STEP
        cost = LOG/g+(2*d+(k*d*d-Y)/g)*(1/a-1/b)
        rows.append([d, w[d], ceil_scaled(cost)])
        a = b
    tail = F(sum(r[2] for r in rows),SCALE) + 2*cap/a
    u = REGULAR+F(Y+1,Y)*tail
    return rows, u, BASE*exp_upper(u)


def cut(w, k, n, d, x, z):
    """Lower bound for 6 times the root sum strictly above z."""
    if not (0 <= z < x and 1 <= d <= Y and k in (1, 2) and n >= 0):
        raise ValueError("cut parameters")
    g = F(w[d],SCALE)*OMIT*F(2,3)
    c = 2*d + F(k*d*d+1,1)/g
    slope = 1/(3*g)
    return n*x-c*x-slope*(x*x+z*z)/2


def record():
    w = sums(100000)
    result = {}
    for k, blocks, cap, d, x in [(2,47,440000000,14000,23000000000),
                                  (1,50,615000000,22000,34000000000)]:
        rows, u, upper = envelope(w,k,blocks,cap)
        z = 10**10
        lower = cut(w,k,cap+1,d,x,z)/6
        if upper >= 2 or lower <= 0:
            raise ArithmeticError("failed bound")
        result[str(k)] = dict(cap=cap, rows=rows, log_ceiling=ceil_scaled(u),
                              upper_ceiling=ceil_scaled(upper),
                              cut=[d,w[d],x,z], root_floor=int(lower))
    return result


def check_inputs(seven, eight):
    """Pin reviewed arithmetic inputs. Does not reprove the earlier results."""
    from hashlib import sha256
    if (sha256(seven).hexdigest() !=
            "b68887523be05f61f2f1be00c632b1674d4f17551ec497275231c9a48507b70f"
            or sha256(eight).hexdigest() !=
            "6c9c1910c8cc9b51d9f4ed0ef3fe7cf0721db473f181a09c232c3ba2d3ff4172"):
        raise ValueError("expected reviewed M7b.7 and M7b.8 JSON bytes")
    v, u = json.loads(seven), json.loads(eight)
    small = max(b["rounded"] for b in v["branches"])
    base = F(3,2)*F(619,618)*F(3217,3216)*F(small*u["middle"]["rounded"], SCALE**2)
    if base != BASE or F(v["upper"]["regular"]) > REGULAR:
        raise ValueError("envelope constants")


def canonical():
    return json.dumps(record(), indent=2, sort_keys=True)+"\n"


if __name__ == "__main__":
    from pathlib import Path
    import sys
    if sys.argv[1:] == ["--check-prior"]:
        path = Path(__file__).resolve().parents[1]/"notes"
        check_inputs(*((path/f"m7b-{i}-arithmetic-record.json").read_bytes()
                       for i in (7, 8)))
    elif sys.argv[1:]:
        raise SystemExit("optional flag: --check-prior")
    print(canonical(), end="")
