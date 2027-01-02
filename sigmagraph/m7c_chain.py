"""M7c.11. Exact angular and cofactor sieves under the M7c.5 support premise."""
from math import isqrt
from pathlib import Path
import json

def primes(n):
    mask=bytearray([1])*(n+1)
    for i in range(2,isqrt(n)+1):
        if mask[i]:
            mask[i*i::i]=bytes((n-i*i)//i+1)
    return [i for i in range(2,n+1) if mask[i]]

def roots(p):
    for i in range(2,p):
        x=pow(i,(p-1)//3,p)
        if x!=1:
            return x,p-1-x
    raise ArithmeticError

D=22000
S=10**15
def sieve(b,d,pp,rr):
    weights=[S]*(D+1)
    for p in pp:
        if p==3:
            continue
        v=1 if b%p==0 else (2 if p%3==1 else 0)
        if p in rr:
            for x in rr[p]:
                disc=(4*d*x-3*b*b)%p
                v+=1 if not disc else 2 if pow(disc,(p-1)//2,p)==1 else 0
        if not v:
            weights[p::p]=[0]*(D//p)
            continue
        for j in range(p,D+1,p):
            weights[j]=weights[j]*v//(p-v)
        weights[p*p::p*p]=[0]*(D//(p*p))
    weights[3::3]=[0]*(D//3)
    return sum(weights[1:])

def angular(h=68*10**9):
    pp=primes(D)
    rr={p:roots(p) for p in pp if p%3==1 and p<=4000}
    rows=[(b,d,sieve(b,d,pp,rr)) for b,d in [(1,3),(1,1),(2,3)]]
    total=0
    for i in range(1,341):
        n=0
        for b,d,g in rows:
            if 30000*b*b>=i*i*d:
                continue
            hi=isqrt(d*h*h)
            lo=isqrt(30000*b*b*h*h//(i*i))-b
            length=(hi-lo)//3+1
            n+=2*(1 if d==3 else 2)*((length+2*D*D)*S//g)
        total+=max(0,16200000000-n)
    return rows,total

def support(top,block=10**7):
    if not 100000 <= top < 100000**2 or block < 1:
        raise ValueError("unsupported sieve range")
    alive=set(json.loads((Path(__file__).resolve().parents[1]/'notes'/'m7c-5.json').read_text())['alive'])
    pp=primes(100000)
    rules=[(p,0) for p in pp if p<=isqrt(top) and p>3]
    rules.extend((p,r) for p in pp if p%3==1 and p not in alive for r in roots(p))
    rules=[(p,(r-1)*pow(6,-1,p)%p) for p,r in rules]
    count=sum(p<=top and p%3==1 for p in alive)
    for lo in range(16667,(top-1)//6+1,block):
        n=min(block,(top-1)//6+1-lo)
        mask=bytearray([1])*n
        for p,r in rules:
            j=(r-lo)%p
            if j<n:
                mask[j::p]=bytes(1+(n-1-j)//p)
        count+=mask.count(1)
    return count


def check(ok):
    if not ok:
        raise ArithmeticError("M7c.11 comparison failed")


def record():
    h=68*10**9
    H=6*10**18
    T=2*h*h
    q=13*10**14
    X=275000000
    check(1098*650000000-1>44*16200000000)
    rows,total=angular(h)
    check(total>50*h and h*h>H)
    check(100*h>340*isqrt(D+1)+340)
    check(2*T+1>3*H and 2*T+1>3*D)
    check(3*(q*q+q+1)<2*T*X)
    count=support(X)
    check((T-1)>3*(q+1)*2*count)
    check(T-1>3*(H+1)*513)
    z=5100000000000
    check(3*(z*z+z+1)<2*T*4297)
    return dict(angular_weights=rows,angular_sum=total,split_max_strict=T,
                support_limit=X,support_count=count,capacity=2*count,
                chain_needed_if_capped=(T-1)//(3*(q+1))+1,
                q_strict=q,chain_min=514,chain_q_strict=z)


if __name__=="__main__":
    print(json.dumps(record(),indent=2,sort_keys=True))
