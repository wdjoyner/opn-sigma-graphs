"""M7b.3b.2: Euler-5 exclusion by finite witnesses and an infinite tail.

All graph entries are partial divisibility witnesses. No missing edge
is an exclusion, no exceptional exponent is capped, and no factorization
oracle is needed for replay. See the design report for logical coverage.
"""
from collections import Counter
from dataclasses import dataclass, replace
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import json

LIMIT = 500
DEGREE = 10
GRID = 10**6

WITNESSES = {
    11:(7,19),41:(1723,),47:(37,61),53:(7,409),59:(3541,),
    61:(13,97),67:(7,31),71:(5113,),73:(1801,),79:(7,43),
    83:(19,367),89:(8011,),97:(3169,),101:(10303,),103:(3571,),
    107:(7,13,127),109:(7,571),113:(13,991),127:(5419,),
    131:(17293,),137:(7,37,73),139:(13,499),149:(7,31,103),
    151:(7,1093),157:(8269,),163:(7,19,67),167:(28057,),
    173:(30103,),179:(7,4603),181:(79,139),191:(7,13,31),
    193:(7,1783),197:(19,2053),199:(13267,),211:(13,31,37),
    223:(16651,),227:(73,709),229:(97,181),233:(7,7789),
    239:(19,3019),241:(19441,),251:(43,1471),257:(61,1087),
    263:(7,13,109),269:(13,37,151),271:(24571,),277:(7,19,193),
    281:(109,727),283:(73,367),293:(86143,),307:(43,733),
    311:(19,5107),313:(181,),317:(7,14401),331:(7,5233),
    337:(43,883),347:(7,13,1327),349:(19,2143),353:(19,6577),
    359:(7,37,499),367:(13,3463),373:(7,13,73),379:(61,787),
    383:(147073,),389:(7,21673),397:(31,1699),401:(7,23029),
    409:(55897,),419:(13,13537),421:(59221,),431:(7,67,397),
    433:(37,1693),439:(31,67),443:(7,28099),449:(97,2083),
    457:(7,9967),461:(373,571),463:(19,3769),467:(19,11503),
    479:(43,5347),487:(7,11317),491:(37,6529),499:(7,109),
    991:(7,13,277),1361:(13,142591),3541:(19,37,313),
    5113:(8715961,),8011:(13,1645747),10303:(5827,6073),
    13537:(523,116803),17293:(13,7668337),28057:(13,20185213),
    30103:(19,307,51787),86143:(31,337,236773),
    142591:(11551,586741),147073:(7210204801,),
    427001:(13,163,86045437),
    # The following three entries omit additional non-3 prime factors.
    104670301:(1549,),162433359941:(3433,6379),193091463181:(31,),
}

# (high source, j) -> selected primitive factors of Phi_(5**j).
CYCLOTOMIC_WITNESSES = {
    (31,1):(11,17351),(151,1):(104670301,),
    (181,1):(11,19622651),(211,1):(1361,292661),
    (241,1):(61,11106421),(271,1):(251,4313591),
    (331,1):(63601,37861),(421,1):(11,181,191,16561),
    (571,1):(1831,11631811),(991,1):(193091463181,),
    (1471,1):(461,691,2941691),(1801,1):(101,20845133501),
    (3541,1):(427001,73659281),(3571,1):(101,322099207841),
    (8011,1):(11,41,61,151,3121,63541),
    (14401,1):(41,93871,2235195191),
    (16651,1):(31,101,2131,2304362741),
    (19441,1):(11,31,131,58144464701),
    (24571,1):(71,1466741,700047031),
    # The following three entries omit additional non-5 prime factors.
    (59221,2):(151,), (8715961,1):(162433359941,),
    (7210204801,1):(54151,),
}


@lru_cache(None)
def prime(n):
    return n>=2 and (n==2 or (n%2==1 and
               all(n%d for d in range(3,isqrt(n)+1,2))))


def I(p,a=2):
    return F(p**(a+1)-1,(p-1)*p**a)


BASE = I(3)*I(5,9)*I(13,4)


def eligible(r):
    return r!=61 and r%15==1 and prime(r)


def verify_witnesses():
    # Recheck mutable witness tables on every call. Only primality is cached.
    return all(prime(s) and qs and len(set(qs))==len(qs) and
               all(prime(q) and q%3==1 and (s*s+s+1)%q==0 for q in qs)
               for s,qs in WITNESSES.items()) and all(
        eligible(r) and j in (1,2) and qs and len(set(qs))==len(qs) and
        all(prime(q) and q!=5 and pow(r,5**j,q)==1 and
            pow(r,5**(j-1),q)!=1 for q in qs)
        for (r,j),qs in CYCLOTOMIC_WITNESSES.items())


def closure(Q,seeds):
    """Return finite seen set and contradiction flag; Q is not expanded."""
    seen=set(seeds)
    done=set()
    while True:
        if 7 in seen or sum(s%3==1 for s in seen-Q)>1:
            return tuple(sorted(seen)),True
        available=(seen-Q-done)&WITNESSES.keys()
        if not available:
            return tuple(sorted(seen)),False
        s=min(available)
        done.add(s)
        seen.update(WITNESSES[s])


def check(r,seed=()):
    """Fixed support {13,r}, with known cyclotomic witnesses at r."""
    Q={13,r}
    targets={q for j in (1,2) for q in CYCLOTOMIC_WITNESSES.get((r,j),())}
    seen,dead=closure(Q,Q|set(seed)|targets)
    if dead:
        return 'chain',seen
    if BASE*I(r,4)*prod(I(q) for q in set(seen)-Q)>2:
        return 'lower',seen
    return 'survive',seen


def envelope(limit=LIMIT,degree=DEGREE,grid=GRID,slots=4):
    """Disjoint upper envelope if all remaining labels exceed limit.

    Diagnostic parameters are not alternative production certificates.
    One unknown high label is >= the first eligible prime above limit.
    """
    if limit<13 or degree<0 or grid<2 or slots<0:
        raise ValueError('invalid envelope parameters')
    p=limit+1
    while not prime(p):
        p+=1
    labels=[]
    q=p
    while len(labels)<slots:
        if prime(q):
            labels.append(q)
        q+=1
    r=p
    while not eligible(r):
        r+=1
    x,y=(F(isqrt(grid*grid//q)+1,grid) for q in (13,r))
    if not (0<x<1 and 0<y<1):
        raise ValueError('invalid grid')
    z=I(p)-1
    C=F(p+1,p)**2
    head=F(0)
    T=F(0)
    for i in range(degree+1):
        for j in range(degree-i+1):
            w=x**i*y**j
            head+=w
            if not i+j:
                continue
            if j:
                T+=min(z,C*w)
            else:
                n=13**i
                t=isqrt(4*n-3)
                s=(t-1)//2
                if t*t==4*n-3 and s>=p and s%6==5:
                    T+=I(s)-1
    T+=C*(1/((1-x)*(1-y))-head)
    A=F(13,9)*F(5,4)*F(13,12)*prod(F(q,q-1) for q in labels)
    return p,r,tuple(labels),A,T


def replay():
    """Recompute complete finite trace, including unresolved branches."""
    if not verify_witnesses():
        raise ArithmeticError('invalid witnesses')
    stats=Counter()
    survivors=[]
    first=[]
    assignments=[]
    for r in range(17,LIMIT+1):
        if eligible(r):
            reason,seen=check(r)
            stats['high-'+reason]+=1
            assignments.append((None,r,reason,seen))
            if reason=='survive':
                survivors.append((None,r))
    for s in range(11,LIMIT+1):
        if s==13 or not prime(s):
            continue
        if BASE*I(s)>2:
            stats['seed-lower']+=1
            continue
        seen,dead=closure({13},{13,s})
        first.append((s,seen,dead))
        if not dead:
            survivors.append((s,None))
            stats['first-unresolved']+=1
            continue
        stats['first-closure']+=1
        for r in seen:
            if r==s or not eligible(r):
                continue
            reason,forced=check(r,(s,))
            stats['second-'+reason]+=1
            assignments.append((s,r,reason,forced))
            if reason=='survive':
                survivors.append((s,r))
    return dict(stats=dict(sorted(stats.items())),survivors=survivors,
                first=first,assignments=assignments)


def preliminary_witnesses():
    """Facts for exclusion of 61 as a 5-adic contributor."""
    return (sum(61**i for i in range(5))==5*131*21491 and
            all(prime(q) for q in (131,21491,17293,421)) and
            all(q%3==2 for q in (131,21491)) and
            all(q%3==1 for q in (17293,421)) and
            (131**2+131+1)%17293==0 and (21491**2+21491+1)%421==0 and
            13**2+13+1==3*61 and 3**2+3+1==13)


def secondary_products():
    """Lower abundancy products for Case B if 3 divides a+1 at 5."""
    base=I(3)*I(5,4)*I(13)*I(61,1)
    return base*I(31,4),base*I(31)*I(331,4)


def secondary_witnesses():
    """Elementary B and C reductions; no complete exclusion asserted."""
    return (all(prime(q) for q in (5,7,11,13,19,31,61,71,97,127,331))
        and sum(5**i for i in range(5))==11*71
        and all((s*s+s+1)%q==0 for s,q in
                ((11,7),(5,31),(31,331),(331,7),(13,61),(61,97),
                 (7,19),(19,127)))
        and all((p+1)%q==0 for p,q in ((13,7),(61,31),(97,7)))
        and all(q%12==7 for q in (7,19,127,31,331))
        and all(q%12==1 for q in (13,61,97))
        and all(v>2 for v in secondary_products()))


def record():
    p,r,labels,A,T=envelope()
    trace=replay()
    return dict(schema_version=1,limit=LIMIT,degree=DEGREE,grid=GRID,
                stats=trace['stats'],survivors=trace['survivors'],
                envelope=dict(p=p,r=r,labels=labels,A=str(A),T=str(T)),
                secondary_products=[str(v) for v in secondary_products()])


def verify_record(value):
    """Replay the pinned arithmetic; not authentication of a theorem."""
    try:
        p,r,labels,A,T=envelope()
        return (type(value) is dict and preliminary_witnesses()
                and verify_witnesses() and secondary_witnesses()
                and not replay()['survivors'] and T<1 and A<2*(1-T)
                and json.dumps(value,sort_keys=True)==json.dumps(record(),sort_keys=True))
    except (ValueError,TypeError):
        return False


# Optional typed refinement, without changing previous models.
from .certificates import (M7B_CASES, M7B_RESIDUES, M7B3_VALUATIONS,
    M7B3B_PROOF, M7B3B2_PROOF, M7B_CLASSICAL_ASSUMPTION,
    M7B_NIELSEN_ASSUMPTION, verify_certificate_record)
from .relaxation import ConstraintRow, Scope, x
from .restricted_h2_ordinary_three import (H2OrdinaryThreeModel,
    build_ordinary_three_model)


@dataclass(frozen=True)
class H2OrdinaryThreeRefinedModel(H2OrdinaryThreeModel):
    @property
    def assumptions(self):
        return super().assumptions+(M7B3B2_PROOF,)

    @property
    def refined_prefix(self):
        tag='all' if self.eligible_count is None else str(self.eligible_count)
        return f'm7b3b2:2:{tag}:'


def build_ordinary_three_refined_model(*,eligible_count=None,**kwargs):
    base=build_ordinary_three_model(eligible_count=eligible_count,**kwargs)
    if not verify_record(record()):
        raise ArithmeticError('Euler-5 exclusion did not verify')
    m=H2OrdinaryThreeRefinedModel(base.types,base.levels,base.three_free,
        base.normalization,base.variables,base.rows,base.min_omega,
        base.three_case,base.eligible_count,base.valuation)
    h=(M7B_CASES['ordinary'],M7B3_VALUATIONS[2])
    if eligible_count is not None:
        h+=(M7B_RESIDUES[eligible_count],)
    h+=(M7B3B_PROOF,M7B3B2_PROOF,M7B_CLASSICAL_ASSUMPTION,
        M7B_NIELSEN_ASSUMPTION)
    terms=tuple((m.index[x(t)],-1) for t in m.types
                if t.special and t.residue%3==2)
    row=ConstraintRow(m.refined_prefix+'euler2-absent',
        'M7b.3b.2:euler2-absent',Scope.IMPORTED,h,
        'Prior M7b.3b reductions and exact Euler-5 arithmetic exclusion.',
        len(m.variables),terms,'>=',0)
    return replace(m,rows=m.rows+(row,))


def ordinary_three_refined_problem(**kwargs):
    m=build_ordinary_three_refined_model(**kwargs)
    key=m.refined_prefix+'euler2-absent'
    row=m.row_index[key]
    return m,row.dense(),row.rhs,{key:1}


def verify_canonical_certificate(value, *, accepted_assumptions=(), **kwargs):
    """Check this specific one-row certificate against a rebuilt model.

    Unlike the generic gate, this deliberately accepts only the exact
    canonical serialization for the supplied model configuration. It
    does not authenticate arbitrary certificates or prove the premises.
    Callers must explicitly accept the required assumptions.
    """
    try:
        model,c,b,w=ordinary_three_refined_problem(**kwargs)
        expected=model.certificate_record(c,b,w)
        return (type(value) is dict
                and json.dumps(value,sort_keys=True)==json.dumps(expected,sort_keys=True)
                and verify_certificate_record(value,
                    accepted_assumptions=accepted_assumptions))
    except (ValueError,TypeError,KeyError):
        return False


if __name__=='__main__':
    print(json.dumps(record(),indent=2))
