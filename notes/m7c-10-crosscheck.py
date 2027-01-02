"""Independent enumeration using the trace and the discriminant, with SymPy."""
from sympy import isprime
from math import isqrt
from fractions import Fraction as F
import json
from pathlib import Path
S=set(json.loads(Path(__file__).with_name('m7c-5.json').read_text())['alive'])
cap=4297**2
best=[cap,cap]
count=0
# For x=2a+b we have 4D=x^2+3b^2. Use a wider range.
for x in range(1,isqrt(12*cap)+1):
    for b in range(x//7+1,x*5//33+1):
        if (x-b)%2:continue
        d=(x*x+3*b*b)//4
        if d%9==0:continue
        j=int(d%3==0)
        r=d//3**j
        if r>=cap or (r<=100000 and r not in S) or not isprime(r):continue
        # Independent alternating expansion through h^13, outward error.
        h=F(b,x)
        t=2*h*sum((-3*h*h)**k/(2*k+1) for k in range(7))
        low=F(28768207,10**8)-t
        high=F(287682081,10**9)-t+2*h*(3*h*h)**7/15
        if high<0:continue
        def ok(e):
            return low<=F(1,e-1)+F(1,800000) and high>=F(1,e+1)
        if low<=F(9,800000) or ok(9277) or ok(70177):
            best[j]=min(best[j],r)
        if r%12==1 and ok(r) and isprime((r+1)//2):
            count+=1
print(best,count)
if best!=[2355883,1397719] or count:raise ArithmeticError
