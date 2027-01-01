"""M7c.4. Exact finite inputs for the two-path argument, independent of M7c.3."""
import json
from fractions import Fraction as R
from math import isqrt, prod

from .relaxation import ConstraintRow, Scope
from .restricted import RestrainedModel

CYCLES = ((7, 19, 127, 5419, 31, 331), (43, 631, 307))
FEEDERS = ((67, 7), (5, 31), (11, 7), (17, 307), (23, 7), (29, 67), (53, 7))


def prime(n):
    return type(n) is int and n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def F(p):
    return p*p+p+1


def exclusions(cycles, feeders):
    banned = set()
    composite = []
    for path in cycles:
        if len(set(path)) != len(path):
            raise ValueError("repeated vertex")
        witnesses = []
        for p, r in zip(path, path[1:]+path[:1]):
            if not prime(p) or p%12 != 7 or F(p)%(3*r):
                raise ValueError("bad forced arc")
            if F(p) > 3*r:
                witnesses.append(p)
        if len(witnesses) < 2:
            raise ValueError("two distinct composite images required")
        banned.update(path)
        composite.append(witnesses)
    for p, r in feeders:
        if not prime(p) or p <= 3 or p%12 == 1 or r not in banned or F(p)%r:
            raise ValueError("bad feeder")
        banned.add(p)
    return banned, composite


def record():
    banned, witnesses = exclusions(CYCLES, FEEDERS)
    possible = [p for p in range(5,84) if prime(p) and p not in banned]
    starts = [p for p in possible if p%3 == 1][:2]
    parents = [p for p in possible if p%3 == 2][:5]
    if starts != [13,37] or parents != [41,47,59,71,83]:
        raise ArithmeticError("unexpected lower bounds")
    second = [F(p)//3 for p in starts]
    head = R(3,2)*prod(R(p,p-1) for p in starts+parents)
    if min(second) < 60 or 13**3 <= 46**2:
        raise ArithmeticError("growth check")
    tail = 3*R(20,19)*sum(R(1,r) for r in second) + R(13,12*45)
    if not 0 < tail < 1 or head >= 2*(1-tail):
        raise ArithmeticError("insufficient bound")
    upper = head/(1-tail)
    return dict(cycles=CYCLES, feeders=FEEDERS, composite_sources=witnesses,
                starts=starts, parents=parents, second_lower_bounds=second,
                head=str(head), tail=str(tail), upper=str(upper), gap=str(2-upper),
                scope="only high nonspecial prime 3, U <= 1")


def cut(model):
    if not isinstance(model, RestrainedModel) or model.normalization != "affine":
        raise ValueError("requires affine M7a model")
    return ConstraintRow("m7c:two-paths", "M7c.4", Scope.RESTRICTED,
                         model.assumptions, "At least two composite reduced images",
                         len(model.variables),
                         tuple((model.index[k],1) for k in ("ch:C1","ch:D1")),
                         ">=",2)


if __name__ == "__main__":
    print(json.dumps(record(),sort_keys=True,indent=2))
