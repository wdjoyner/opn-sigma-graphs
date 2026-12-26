"""M7b.3c: f=6, k=1 exclusion and k=2 exclusion of prime 5.

A finite table of *divisibility witnesses*, not an exponent search.
Full factorization of every divisor sum is unnecessary.
"""
from dataclasses import dataclass, replace
from fractions import Fraction as F
from functools import lru_cache
from math import prod
import json

from .certificates import (M7B_CASES, M7B_RESIDUES, M7B3_VALUATIONS,
    M7B_CLASSICAL_ASSUMPTION, M7B3C_ONE_PROOF, M7B3C_TWO_FIVE_PROOF)
from .relaxation import ConstraintRow, Scope, x
from .restricted_h2_small_v3 import (H2SmallV3Model, build_small_v3_model,
    abundancy, is_prime, forced_three_factors, chain_label_requirements,
    verify_six_zero_exclusion)

LABEL_LIMIT = 200
ONE_SUPPORTS = (1093,398581)
TWO_CHAIN = (1093,398581,1621,32668561)
SMALL_CHAIN = (31,331)
# Every listed q is a prime !=3 dividing F(s)=s^2+s+1.
# Entries may intentionally omit other factors.
WITNESSES = {
    5: (31,),
    7: (19,),
    11: (7,19),
    13: (61,),
    17: (307,),
    19: (127,),
    23: (7,79),
    29: (13,67),
    31: (331,),
    37: (7,67),
    41: (1723,),
    43: (631,),
    47: (37,61),
    53: (7,409),
    59: (3541,),
    61: (13,97),
    67: (7,31),
    71: (5113,),
    73: (1801,),
    79: (7,43),
    83: (19,367),
    89: (8011,),
    97: (3169,),
    101: (10303,),
    103: (3571,),
    107: (7,13,127),
    109: (7,571),
    113: (13,991),
    127: (5419,),
    131: (17293,),
    137: (7,37,73),
    139: (13,499),
    149: (7,31,103),
    151: (7,1093),
    157: (8269,),
    163: (7,19,67),
    167: (28057,),
    173: (30103,),
    179: (7,4603),
    181: (79,139),
    191: (7,13,31),
    193: (7,1783),
    197: (19,2053),
    199: (13267,),
    307: (43,733),
    331: (7,5233),
    367: (13,3463),
    409: (55897,),
    433: (37,1693),
    547: (163,613),
    631: (307,433),
    991: (7,13,277),
    1093: (398581,),
    1723: (990151,),
    1801: (7,154543),
    2053: (7,157,1279),
    3169: (3348577,),
    3541: (19,37,313),
    3571: (13,139,181),
    4603: (7,1009153),
    5113: (8715961,),
    5419: (31,313,1009),
    5827: (13,433,2011),
    8011: (13,1645747),
    8269: (7,3256411),
    10303: (5827,6073),
    13267: (7,1093,7669),
    17293: (13,7668337),
    28057: (13,20185213),
    30103: (19,307,51787),
    147739: (7,9721,106921),
    990151: (2212009,147739),
    3348577: (3737657091169,),
    8715961: (7,3617523089023),
    3737657091169: (181,),
    # Additional partial witnesses for k=2.
    398581: (1621,32668561),
    1621: (7,),
    32668561: (7,),
}


@lru_cache(maxsize=None)
def verify_witnesses():
    """Exact primality (trial division) and modular divisibility."""
    return all(is_prime(s) and qs and len(set(qs))==len(qs)
               and all(is_prime(q) and q%3==1 and (s*s+s+1)%q==0
                       for q in qs) for s,qs in WITNESSES.items())


def closure(q, seeds, budget):
    """Ordinary forced-label closure when q is the sole eligible prime.

    Return the sorted ordinary labels once >budget residue-one labels
    have been forced, or when no more witness edges are available.
    The witness table only forces present primes, never excludes primes
    for lack of an edge. Every seed must be known ordinary in the branch.
    """
    if q not in ONE_SUPPORTS or not verify_witnesses():
        raise ValueError("unverified support or witness table")
    if any(not is_prime(s) or s in (3,q) for s in seeds):
        raise ValueError("invalid ordinary seed")
    seen=set(seeds)
    expanded=set()
    while sum(s%3==1 for s in seen)<=budget:
        available=(seen-expanded)&WITNESSES.keys()
        if not available:
            break
        s=min(available)
        expanded.add(s)
        seen.update(t for t in WITNESSES[s] if t!=q)
    return tuple(sorted(seen))


def _one_seeds(q):
    # If 398581 is the unique eligible nonordinary prime, the initial
    # forced 1093 is ordinary. If q=1093, nothing further is assumed.
    return () if q==1093 else (1093,)


def small_prime_labels():
    return tuple(s for s in range(5,LABEL_LIMIT+1,2) if is_prime(s))


def padding():
    """The first twelve distinct primes strictly above LABEL_LIMIT."""
    out=[]
    p=LABEL_LIMIT+1
    while len(out)<12:
        if is_prime(p):
            out.append(p)
        p+=1
    return tuple(out)


def upper_one(q):
    """Upper abundance for k=1, eligible prime high; Euler residue two.

    X<=2U+R<=12 uses the imported classical R<=2 result.
    Actual ordinary labels are distinct and >200; Euler and high are
    counted separately, so artificial padding can only weaken the bound.
    """
    return abundancy(3,6)*F(q,q-1)*F(5,4)*prod(F(p,p-1) for p in padding())


def euler_closure(q):
    # A single odd residue-one divisor of q+1 suffices in each case.
    seed={1093:547,398581:19}[q]
    if (q+1)%seed or seed%3!=1 or not is_prime(seed):
        raise ArithmeticError("unverified Euler seed")
    return closure(q,_one_seeds(q)+(seed,),6)


def verify_one_exclusion():
    """Arithmetic part of k=1 exclusion; classical R<=2 is separate."""
    if (not verify_witnesses() or not verify_six_zero_exclusion()
            or forced_three_factors(6)!={1093:1}
            or chain_label_requirements()[1]!=TWO_CHAIN):
        return False
    for q in ONE_SUPPORTS:
        if sum(s%3==1 for s in euler_closure(q))<=6:
            return False
        if any(sum(t%3==1 for t in closure(q,_one_seeds(q)+(s,),5))<=5
               for s in small_prime_labels()):
            return False
        if upper_one(q)>=2:
            return False
    return True


def two_lower_products():
    return (abundancy(3,6)*F(6,5)*abundancy(7,2),
            abundancy(3,6)*abundancy(5,2)*abundancy(17,2)*abundancy(19,2))


def verify_two_five_absence():
    """Check arithmetic witnesses for the elementary k=2 exclusion of 5.

    Both nonordinary primes outside 3 must be residue one. If 5
    divides N it is ordinary; 7 is absent. Then 31 or 331 is high
    and the Euler label lies in TWO_CHAIN (M7b.3a).
    """
    if (not verify_witnesses() or forced_three_factors(6)!={1093:1}
            or chain_label_requirements()[1]!=TWO_CHAIN
            or not all(s%4==3 and s%3==1 for s in SMALL_CHAIN)
            or not all(s%12==1 for s in TWO_CHAIN)
            or set(SMALL_CHAIN)&set(TWO_CHAIN)):
        return False
    # 5 -> 31 -> 331 -> 7 if both 31 and 331 are ordinary.
    if not (31 in WITNESSES[5] and 331 in WITNESSES[31]
            and 7 in WITNESSES[331]):
        return False
    # q=1093 Euler: 547 and163 ordinary, then 7 forced.
    if not (1094%547==0 and 163 in WITNESSES[547]
            and 7 in WITNESSES[163]):
        return False
    # q=398581 Euler: 17 and19 ordinary; lower product >2.
    if 398582%(17*19):
        return False
    # q=1621 or32668561 Euler: other labels in the initial chain
    # ordinary until the other large target forces 7.
    if not (398581 in WITNESSES[1093]
            and {1621,32668561}<=set(WITNESSES[398581])
            and 7 in WITNESSES[1621] and 7 in WITNESSES[32668561]):
        return False
    return all(v>2 for v in two_lower_products())


def six_record():
    return dict(schema_version=1,label_limit=LABEL_LIMIT,
        witness_count=len(WITNESSES),small_labels=list(small_prime_labels()),
        padding=list(padding()),
        one=[dict(q=q,euler_closure=list(euler_closure(q)),
                  small_closures=[list(closure(q,_one_seeds(q)+(s,),5))
                                  for s in small_prime_labels()],
                  abundance_upper=str(upper_one(q))) for q in ONE_SUPPORTS],
        two=dict(chain=list(TWO_CHAIN),small_chain=list(SMALL_CHAIN),
                 lower_products=[str(v) for v in two_lower_products()]))


def verify_six_record(record):
    """Recompute arithmetic, not authenticate the mathematical premises."""
    try:
        return (type(record) is dict and
                json.dumps(record,sort_keys=True)==json.dumps(six_record(),sort_keys=True)
                and verify_one_exclusion() and verify_two_five_absence())
    except (ValueError,TypeError):
        return False


@dataclass(frozen=True)
class H2SixModel(H2SmallV3Model):
    @property
    def assumptions(self):
        a=super().assumptions
        if self.eligible_count==1:
            a+=(M7B3C_ONE_PROOF,M7B_CLASSICAL_ASSUMPTION)
        if self.eligible_count==2:
            a+=(M7B3C_TWO_FIVE_PROOF,)
        return a


def build_six_model(*,eligible_count=None,**kwargs):
    """Add only exact k=1 or k=2 rows; keep other slices unchanged."""
    base=build_small_v3_model(6,eligible_count=eligible_count,**kwargs)
    m=H2SixModel(base.types,base.levels,base.three_free,base.normalization,
                base.variables,base.rows,base.min_omega,base.three_case,
                base.eligible_count,base.valuation)
    k=m.eligible_count
    if k not in (1,2):
        return m
    h=(M7B_CASES["exceptional"],M7B3_VALUATIONS[6],M7B_RESIDUES[k])
    if k==1:
        if not verify_one_exclusion():
            raise ArithmeticError("k=1 arithmetic proof failed")
        name="one-exclusion"
        scope=Scope.IMPORTED
        h+=(M7B3C_ONE_PROOF,M7B_CLASSICAL_ASSUMPTION)
        coeffs=()
        rel,rhs=">=",1
        why="Independent arithmetic exclusion with classical R<=2."
    else:
        if not verify_two_five_absence():
            raise ArithmeticError("k=2 arithmetic proof failed")
        name="five-absent"
        scope=Scope.RESTRICTED
        h+=(M7B3C_TWO_FIVE_PROOF,)
        coeffs=tuple((m.index[x(t)],1) for t in m.types if t.singleton==5)
        rel,rhs="=",0
        why="Elementary forced-label and lower-abundancy exclusion of 5."
    row=ConstraintRow(f"m7b3c:6:{k}:{name}",f"M7b.3c:{name}",scope,
                      h,why,len(m.variables),coeffs,rel,rhs)
    return replace(m,rows=m.rows+(row,))


def six_problem(*,eligible_count,**kwargs):
    if type(eligible_count) is not int or eligible_count not in (1,2):
        raise ValueError("only k=1 or k=2 has a new row")
    m=build_six_model(eligible_count=eligible_count,**kwargs)
    row=m.rows[-1]
    return m,row.dense(),row.rhs,{row.identifier:1}


if __name__=="__main__":
    print(json.dumps(six_record(),indent=2))
