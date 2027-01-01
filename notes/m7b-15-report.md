# M7b.15 — Ordinary inputs at M and the Euler prime

Proposed for independent review. Index 103 remains open.

## 1. Conclusions and dependencies

Use the surviving case of [M7b.14](m7b-14-bounds.md):

    N = 3^f M^a p^e ∏_{q in O} q²,     M = (3^103−1)/2,

with N odd perfect, 103 dividing f+1, a even and at least four, p the
Euler prime, p≡e≡1 modulo 4. All labels are distinct primes. Write
F(q)=q²+q+1. We use the earlier proof of primality of M, p≥3217,
and the [M7b.8](m7b-8-design-report.md) absence of primes from 5
through 1500 except possibly 619 and 1093. These are inherited
premises. The nonsplit conclusion also uses M7b.14 §3.

Define V(l)=∑_{q in O} v_l(F(q)), H_M=V(M), J=V(p). Let W be an
integer upper bound on ∑_{q in O} q. Each target may alternatively
use just the weight of its own sources. The same source may contribute
to both targets, so do not assume the two weights add to at most W.

* Every ordinary q feeding M satisfies q > 1647 M v_M(F(q)).
* If p≡2 modulo 3 there is an ordinary prime above 1647 M even
  when no ordinary source feeds M.
* The bounds for H_M and J below are of order at most √W for
  growing W. A uniform integer K with p^J ≤ M^K is also obtained
  without knowing p. These can be substituted into M7b.14.
* No absolute upper bound on W is established. The results neither
  rule out the split Euler case nor finish the nonsplit case.

## 2. Counting repeated inputs

For an odd prime l≡1 modulo 3 consider y=l^i. There are exactly two
roots of F modulo y. The two nontrivial cube roots modulo l are
simple since the discriminant is −3, and each lifts uniquely (solve
the linear congruence for the next digit). Their representatives
r,s in [1,y−1] satisfy r+s=y−1, since s=y−1−r is the other root.
They have the same parity. The odd candidates form two progressions
of step 2y beginning at r,s if odd, or r+y,s+y if even.

Let k_i count ordinary sources hitting this layer, i.e. y divides F(q).
For k_i=2h the least possible sum is at least (2h²−h)y−h by taking
the first h pairs. For k_i=2h+1 add at least 2hy+1. In both cases
the sum is at least (k_i−1)² y/2 when k_i≥1, since y≥7. Even roots
allow an additional k_i y and hence the bound k_i² y/2.
Thus, using integer floors,

    k_i ≤ 1 + floor √(2W/l^i),

with the 1 dropped for even roots. Each source contributes once on
each layer through its exact valuation. With L=floor(log_l F(W)),

    V(l) = ∑_{i=1}^L k_i ≤ L + √(2W)/(√l−1).

For l≡2 modulo 3 there are no roots and V(l)=0. The program
sums the floored bounds before applying the refinements below.

## 3. The gap at M

Let r=1336444318490432677206934734873305216517880270144 and
s=M−1−r. Both roots are even. Up through 1647M the only odd
possibilities are r+jM and s+jM with j=1,3,…,1645. The replay
eliminates all 1646 positions.

| Reason | Count |
|---|---:|
| Fermat test to base 2 fails | 1616 |
| F(q) has a directly absent divisor | 25 |
| F(q) forces an impossible intermediate prime | 5 |

A pass never establishes primality. The directly absent list used
is 7,13,19,31,79,103,163,181,577,643. For the five indirect cases
write A=7301248100740147420096051 and
B=868096827850725984689942076571219569227028453243419347.

| Root | j | Forced t dividing F(q) | Absent divisor of F(t) |
|---|---:|---:|---:|
| r | 151 | 4728931 | 7 |
| s | 447 | A | 13 |
| s | 611 | B | 103 |
| s | 807 | 4159 | 31 |
| s | 921 | 40177 | 7 |

Each t must divide N. The first four are 3 modulo 4 and distinct
from 3,M, hence ordinary. For 40177 the ordinary role fails too.
If Euler, (40177+1)/2=20089 divides N. This prime is now ordinary
and 79 divides F(20089), impossible. Thus these five intermediates
are themselves absent and may also be used later. For large primes
the CHAIN table supplies complete factorizations of t−1 and a base
of exact order t−1 modulo t, recursively certified down to trial
division. This forces primality by the size of the unit group.

For either root x the lift x+jM to modulus M² has digit
j ≡ −(F(x)/M)/(2x+1) modulo M. Both least digits exceed M/10,
so any source with valuation two exceeds M²/10 > 3294M.
For valuation v≥3 use q+1>M^(v/2)>1647Mv+1, first at v=3
by √M>4942, then by induction. This proves the claimed gap with
multiplicity. In particular H_M < W/(1647M) for W>0.

## 4. Nonsplit Euler case without any upper bound on W

If H_M>0, §3 suffices. Otherwise put m=1+v_M((f+1)/103) and let
n count ordinary q≡1 modulo 3. By M7b.14 §3, 2a≤5m and
f−n≤103m−1. Thus m≥2 and

    n ≥ 103(M^(m−1)−m) ≥ 103(M−2).

The elementary spacing of split primes alone is insufficient here.
Each split ordinary label is 1 modulo 6 and avoids zero modulo 5,7,
13,19 since these primes are absent. It must also avoid both roots
of F at 7,13,19. The Chinese remainder theorem gives exactly
4·4·10·16=2560 permitted classes modulo 6·5·7·13·19=51870.
Through 1647M these contain at most

    2560 (floor(1647M/51870)+1) < 103(M−2)

positions. Therefore at least one split ordinary prime exceeds
1647M in this alternative. When H_M>0 the large ordinary prime
need not be split.

## 5. Sharper finite bounds

At M continue the §3 tests through j=19999. Among 20000 odd
positions 112 survive the necessary tests. Treat every survivor
as possible. Append every position from j=20001 onward. For h
complete pairs in this appended tail the cost is

    h ((2·20001+2h−1)M−1).

For an odd extra position add (20001+2h)M+r. Binary search on
the total cost, including the surviving prefix, bounds k₁. Add
§2 bounds for i≥2, or zero if W<M²/10 by the lift certificate.
Also apply the strict bound from §3.

For example, under the illustrative assumption W=10⁶M, the first
103 surviving labels cost between 989860M and 989861M and the
first 104 cost more than 1008338M. Thus H_M≤103, versus 6622
from the original 151M bound. This example imposes no cap on
the actual W.

For the Euler target use §2 with lower bound P=3217 in every layer.
For J>0, multiplying the geometric estimate by log_M p yields

    J log_M p ≤ log_M F(W) + √(2W) log_M p/(√p−1).

The ratio decreases for p>1 since log x/(x−1) decreases at x=√p.
As P^13<M and √P−1>55, a valid K is

    floor(log_M F(W)) + 1 + floor(√(2W)/715).

For a second bound cover P≤p≤F(W) by intervals [d,2d) with d
successively doubled from P. Use §2 at lower bound d for a count
C_d, and let r_d=1+floor(log_M((2d)^13)). Then K may also be
taken as the maximum of ceil(C_d r_d /13) across intervals.
Take the better of the two. When J=0 use K=0 if this is known.
No large powers p^J need be formed.

## 6. Reproduction and referee checklist

Python 3.12, standard library. From the project root run

    python -m sigmagraph.ordinary_inputs > /tmp/m7b15.json
    diff -u notes/m7b-15-record.json /tmp/m7b15.json
    python -m unittest discover -s tests -p test_ordinary_inputs.py -v

The record uses root indices 0 for r and 1 for s. The program
bounds(W) returns H_M,J,K for the corresponding M7b.14 functions.
Supply an independently justified W and ordinary split count bound.
For review check the two parity cases at each layer, the Euler
alternative at 40177, the m≥2 argument, and the direction of the
maximum over unknown Euler primes. The tests check arithmetic, not
the inherited OPN hypotheses.
