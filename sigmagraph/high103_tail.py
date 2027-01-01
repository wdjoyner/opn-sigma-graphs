"""Conditional high-M103 tail. Run --replay to recompute the finite sieve."""
import json
import subprocess
import sys
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEEDS = ROOT / "notes/index103-retained.txt"
M = (3**103-1)//2
SCALE = 10**18
Y = 4_000_000_000
LIMIT = 1_300_000


def seeds():
    data = SEEDS.read_bytes()
    if sha256(data).hexdigest() != "970d5aad7441083abc16e2a294c63c71562d147951dfea2f6408b8de28203eb8":
        raise ValueError("changed input")
    return data


def run(executable, end):
    output = subprocess.check_output([executable, str(end)], input=seeds())
    return list(map(int,output.split()))


def weights():
    w = [SCALE]*(LIMIT+1)
    w[0] = 0
    flags = bytearray([1])*(LIMIT+1)
    for p in range(2,LIMIT+1):
        if not flags[p]:
            continue
        rho = 3 if p % 3 == 1 else 1
        for i in range(p,LIMIT+1,p):
            flags[i] = 0
            w[i] = 0 if i % (p*p) == 0 else w[i]*rho//(p-rho)
    for i in range(1,LIMIT+1):
        w[i] += w[i-1]
    return w


def envelope(w,middle,k,blocks,cap):
    if k not in (1,2) or not 1 <= blocks <= 73 or cap < 0:
        raise ValueError("invalid arguments")
    log = 2*sum(F(1,(2*i+1)*17**(2*i+1)) for i in range(5))+F(2*289,288*11*17**11)
    a = F(Y)
    volume = 0
    rows = []
    for _ in range(blocks):
        b = a*9/8
        d = isqrt((17*a//16-Y)//(13*k))
        if not 1 <= d <= LIMIT:
            raise ValueError("level")
        g = F(w[d],SCALE)*F(3214,3217)
        cost = (log+(2*d*g+k*d*d-Y)*(1/a-1/b))/g
        rounded = -((-cost*SCALE)//1)
        rows.append([d,w[d],rounded])
        volume += rounded
        a = b
    u = F(457,10**9)+F(Y+1,Y)*(F(volume,SCALE)+2*cap/a)
    base = F(3,2)*F(M,M-1)*F(3217,3216)*F(1031441850772983347*middle,SCALE**2)
    if not 0 < u < 1:
        raise ValueError("range")
    upper = base*(1+u+u**2/2+u**3/6+u**4/(24*(1-u/5)))
    return dict(cap=cap,rows=rows,upper_ceiling=-((-upper*SCALE)//1))


FINITE = [Y,29328751,6916683,158556,1029534399049267753]


def record(finite):
    seeds()
    if finite != FINITE:
        raise ArithmeticError("finite sieve mismatch")
    w = weights()
    bounds = {"elementary": envelope(w,finite[-1],2,66,115*10**9),
              "large_sieve": envelope(w,finite[-1],1,71,178*10**9)}
    if any(b["upper_ceiling"] >= 2*SCALE for b in bounds.values()):
        raise ArithmeticError("open bound")
    return dict(branch="M103 high, unresolved", finite=finite, bounds=bounds)


if __name__ == "__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--replay":
        data = run(sys.argv[2],Y)
    elif sys.argv[1:]==["--tail-only"]:
        data = FINITE
    else:
        raise SystemExit("--replay /path/to/executable or --tail-only")
    print(json.dumps(record(data),sort_keys=True,indent=2))
