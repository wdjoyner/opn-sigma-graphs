"""Exact conditional sieve for the primitive Eisenstein norm. Python 3.9+."""
from fractions import Fraction as Q
from math import isqrt, gcd
from pathlib import Path
import json

alive = set(json.loads((Path(__file__).resolve().parents[1]/'notes'/'m7c-5.json').read_text())['alive'])
M = 4297
limit = M*M
def check(condition):
    if not condition:
        raise ArithmeticError("certificate failed")

def sieve(n):
    a = bytearray([1])*(n+1)
    a[0:2] = bytes(2)
    for i in range(2,isqrt(n)+1):
        if a[i]:
            a[i*i::i] = bytes((n-i*i)//i+1)
    return a

def premises():
    check(min(alive)==M)
    check({p for p in alive if p%12==1 and (p+1)//2 in alive}=={9277,70177})
    k=3000000
    scale=10**16
    total=sum(scale//(p*p)+1 for p in alive)
    total+=sum(scale//(p*p)+1 for p in range(100001,k,2) if prime[p])
    check(Q(total,scale)+Q(1,2*k)<Q(125,10**8))
    lo=2*sum(Q(1,(2*i+1)*7**(2*i+1)) for i in range(7))
    check(Q(28768207,10**8)<lo<lo+Q(3,7**15)<Q(28768208,10**8))
    check(Q(2,3**21)<Q(1,10**9))

def angle(a,b):
    h=Q(b,2*a+b)
    terms=[2*h*(-3*h*h)**i/(2*i+1) for i in range(9)]
    return sum(terms[:-1]),sum(terms)

def possible(lo,hi,e):
    return hi>=Q(1,e+1) and lo<=Q(1,e-1)+Q(125,10**8)

def run():
    bounds=[2355883,1397719]
    small=[[],[]]
    odd=[]
    for b in range(1,isqrt(3*limit//12)+2):
        # 2.89 < a/b < 2.92
        for a in range(289*b//100+1,(292*b+99)//100):
            d=a*a+a*b+b*b
            j=int(d%3==0)
            r=d//3**j
            if r>=limit or not prime[r] or (r<=100000 and r not in alive):continue
            if gcd(a,b)!=1:continue
            lower,upper=angle(a,b)
            lo=Q(28768207,10**8)-upper
            hi=Q(28768208,10**8)+Q(1,10**9)-lower
            if hi<0:continue
            if r%12==1 and prime[(r+1)//2] and possible(lo,hi,r):
                odd.append((a,b,r))
            if lo<=Q(1,100000)+Q(125,10**8) or any(possible(lo,hi,e) for e in (9277,70177)):
                small[j].append((r,a,b))
    print("First survivors by parity", [min(v) for v in small])
    print("Odd J candidates below",limit,odd)
    check(not odd and [min(v)[0] for v in small]==bounds)

def examples():
    # Multiplication in the basis 1, -omega. Norm cancellations at 7.
    for p,q,g in [(11,23,7),(11,53,1)]:
        check((p*p+p+1)%7==(q*q+q+1)%7==0)
        check(gcd(p*q-1,p+q+1)==g)
    check(angle(289,100)[0]>Q(28769,100000))
    check(angle(292,100)[1]<Q(28755,100000))
    check(Q(28768207,10**8)-Q(1,M-1)-Q(125,10**8)>Q(2874,10000))
    check(Q(28768207,10**8)-Q(1,9276)-Q(125,10**8)>Q(28755,100000))

if __name__=="__main__":
    prime=sieve(limit)
    premises()
    examples()
    run()
