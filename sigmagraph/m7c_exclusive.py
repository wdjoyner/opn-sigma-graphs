"""M7c.8. Exact comparisons conditional on the M7c.5 and M7c.7 inputs."""
import json
from fractions import Fraction as R
from math import gcd, isqrt

from .m7c_external import check, phi_floor, record as previous
from .m7c_many import primerange, sums, S

K = 650_000_000_000
X = 10**18
# (index, forced prime, optional ordinary successor)
ARCS = [(3,13,0),(5,11,0),(7,1093,0),(11,23,0),(13,797161,61),
        (17,1871,0),(19,1597,0),(23,47,0),(29,59,0),(31,683,0),
        (37,13097927,19),(41,83,0),(43,431,0),(47,1223,0),(53,107,0)]


def prime(n):
    return type(n) is int and n>=2 and all(n%j for j in range(2,isqrt(n)+1))


def verify(arcs):
    check([d for d,_,_ in arcs]==list(primerange(3,59)))
    for d,p,r in arcs:
        check(prime(p) and p>3 and pow(3,d,p)==1)
        if r:
            check(prime(r) and 3<r<4000 and (p*p+p+1)%r==0)
        else:
            check(p<4000)


def split(n,ell):
    """Return exponents d and ell for the two symbolic blocks."""
    if type(n)!=int or n<9 or n%2==0 or not prime(ell) or n%ell:
        raise ValueError("odd composite with smallest prime factor required")
    if n//ell<ell or any(n%j==0 for j in range(3,ell,2)):
        raise ValueError("not the smallest prime factor")
    return n//ell,ell


def record():
    prior=previous()
    check(prior['second_cap']==X and prior['m_ceiling']==1_700_000_000)
    verify(ARCS)
    fn=phi_floor(59,10**21)
    fm=phi_floor(2,1_700_000_000)
    check(fn>R(86,100) and fm>R(16,100))
    d=53
    weights=sums(d)
    g=R(sum(weights[i]-weights[i-1] for i in range(1,d+1)
            if gcd(i,6)==1),S)
    check(g>R(325,100))
    loss=49+84*2*(R(X,12*K)+1+2*d*d)/g
    check(loss<7_000_000)
    V=600_000_000_000
    check(R(86,100)*K*R(109,100)-1-loss>V)
    check((R(16,100)*V-50)*880_000_000>84*X)
    check(V>680*880_000_000)
    check(R(86,100)*K-1-50>R(84*X,2*K))
    # C contains only ordinary primes up to X.
    G=R(sums(1_000_000)[-1],S)*R(3997,4000)
    check(G>48)
    count=2_000_000+(X+2*10**12)//48
    Nmax=(1+84*count)*100//109+21
    check(Nmax<1_610_000_000_000_000_000)
    check(3**7>12*8**2+1)
    return dict(prime_indices=[d for d,_,_ in ARCS],phi_n=str(fn),phi_m=str(fm),
                order_sieve=str(g),log_residual_ceiling=7_000_000,
                support_sieve=str(G),n_upper=Nmax,m_upper=880_000_000,
                log_E_floor=680,ordinary_cofactor_floor=12*K+1)


if __name__=="__main__":
    print(json.dumps(record(),sort_keys=True,indent=2))
