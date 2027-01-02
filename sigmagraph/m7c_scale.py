"""M7c.9 exact constants. Imports the M7c.5 result; no new prime scan."""
from fractions import Fraction as R
from math import prod
import json

from .m7c_exclusive import ARCS, K, verify
from .m7c_external import check, exp_bounds, phi_floor
from .m7c_many import S, sums, primerange


def loss(primes):
    return prod(R(p-(3 if p%3==1 else 1),p) for p in primes)


def uniform():
    check(exp_bounds(27)[1]<K)
    check(200**5<K and R(199,200)*R(27,100)>R(1,5))
    # 10 L n^.4 times ab/n, decreasing for L>=27.
    error=10*27*R(13,6)*28*82/exp_bounds(R(81,5))[0]
    check(error<R(15,100))
    g=R(1,4)*R(1,2)*R(2,3)*R(3997,4000)*R(19,100)**2
    check(g>R(1,400))
    check(R(15,100)+R(1600,64000)<R(1,5))
    check(R(15,100)+20*R(1600,64000)<R(4,5))
    check(R(15,100)+R(1600,2000)<1)
    return dict(error_millionths=int(error*10**6)+1, weight_lower=str(g))


def numerical():
    X=6*10**18
    T=10**22
    V=600*10**9
    verify(ARCS)
    check(exp_bounds(44)[0]>X and exp_bounds(51)[0]>T)
    check(exp_bounds(R(109,100))[1]<3)
    check(2*(88*X+2)+1<T)
    check(phi_floor(13,T)>R(6,10))
    check(R(6,10)*K-52-R(88*X,K)>0)
    check(phi_floor(59,T)>R(85,100))
    check(R(85,100)*R(109,100)*K-52-R(88*X,K)>V)
    check(phi_floor(2,T)>R(13,100))
    check((R(13,100)*V-52)*7_000_000_000>88*X)
    check(phi_floor(2,7_000_000_000)>R(157,1000))
    check((R(157,1000)*V-52)*6_000_000_000>88*X)
    ps=list(primerange(2,101))
    check(prod(ps[:10])>6_000_000_000)
    worst=sorted(ps,key=lambda p:loss([p]))[:9]
    check(loss(worst)<1 and max(loss([p]) for p in worst)<R(97,100))
    D=6000
    g=R(sums(D)[-1],S)*loss(worst)*R(3997,4000)
    check(g>R(176,100))
    M=3_350_000_000
    cost=52+88*(2*D+(R(X,M)+2*D*D)/R(176,100))
    check(cost<R(157,1000)*V)
    check(V>179*M and exp_bounds(179,600)[0]>(X*X+X+2)**2)
    return dict(external_cap=X, m_ceiling=M, log_E_floor=179,
                lost_primes=worst, sieve_floor=str(g), layer_upper=int(cost)+1)


if __name__=="__main__":
    print(json.dumps(dict(uniform=uniform(),numerical=numerical()),
                     sort_keys=True,indent=2))
