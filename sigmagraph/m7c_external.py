"""M7c.7 exact comparisons. Assumes the M7c.5 finite record and theorem."""
from fractions import Fraction as R
from math import factorial
import json


def exp_bounds(x, n=160):
    x = R(x)
    if not 0 < x < n:
        raise ValueError("series range")
    lower = sum(x**j/factorial(j) for j in range(n))
    return lower, lower + x**n/factorial(n)/(1-x/(n+1))


def phi_floor(start,limit):
    from .m7c_many import primerange
    factor, ratio = 1, R(1)
    for p in primerange(start,200):
        factor *= p
        if factor >= limit:
            return ratio
        ratio *= R(p-1,p)
    raise ArithmeticError("insufficient primes")


def check(ok):
    if not ok:
        raise ArithmeticError("comparison failed")


def record():
    from .m7c_many import L, Y, S, NOTES, possible, primerange, sums
    data = json.loads((NOTES/"m7c-5.json").read_text())
    k = 650_000_000_000
    check((L,Y,S)==(100000,10**11,10**15))
    check(data["contradiction"] and data["cap"]==k)
    alive = [p for p in primerange(5,L+1) if possible(p)]
    check(alive==data["alive"] and min(alive)>4000)
    witnesses = {3:13,5:11,7:1093,11:23}
    for d,p in witnesses.items():
        check(p in primerange(5,4000) and pow(3,d,p)==1)
    D = 111803
    g = R(sums(D)[-1],S)*R(3997,4000)
    check(g>37)
    h = 530_000_000_000
    count = len(alive)+data["middle_count"]+D+(h-Y+2*D*D)//37
    Umax = (54*count+1)*100//109
    check(exp_bounds(R(109,100))[1]<3 and exp_bounds(27)[0]>h)
    check(Umax<k)
    X = 10**18
    check(exp_bounds(42)[0]>X and exp_bounds(49)[0]>10**21)
    check(exp_bounds(1)[0]>2 and exp_bounds(2)[0]>6)
    check(2*(84*X+1)+1<10**21 and 84*X+2<10**21)
    fn = phi_floor(13,10**21)
    fm = phi_floor(2,10**21)
    check(fn>R(62,100) and fm>R(1,8))
    V = 400_000_000_000
    check(R(62,100)*k-1-49-R(84*X,k)>V)
    # m/8 * log(E) <= 50 + 84 X/m. Use m log E > V first.
    limit = 1_700_000_000
    check((V//8-50)*limit>84*X)
    check(109*k-100 > 100*84*8_000_000_000)
    check(V>235*limit and exp_bounds(235,800)[0]>(X**2+X+2)**2)
    return dict(sieve_lower=str(g), assumed_external_cap=h,
                ordinary_count_cap=count, U_cap=Umax,
                index_witnesses={str(d):p for d,p in witnesses.items()},
                phi_n_floor=str(fn),phi_m_floor=str(fm),
                second_cap=X, e_log_E_floor=V, m_ceiling=limit)


def external_moment_bound(split, nonsplit):
    """Upper bound for W, given complete ordinary factors of the two sums."""
    def ceil_power(x):
        lo,hi = 0,x
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**3 < x*x:
                lo=mid
            else:
                hi=mid
        return hi
    split,nonsplit = set(split),set(nonsplit)
    for labels,residue in ((split,1),(nonsplit,2)):
        if any(type(p)!=int or p<=3 or p%3!=residue for p in labels):
            raise ValueError("wrong class")
    return (sum(ceil_power(p) for p in split)
            +sum(ceil_power(q*q+q+1) for q in nonsplit))


if __name__=="__main__":
    print(json.dumps(record(),indent=2,sort_keys=True))
