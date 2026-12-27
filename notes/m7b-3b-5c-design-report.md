# M7b.3b.5c — Case C with Euler prime 13

27 December 2026. Editor David Joyner. Mathematics and programming by
ChatGPT. Based on merged PR #22, 1304ceff5a3f556deedbbd0b2763840cc9676427.
Claude recommended acceptance with minor revisions at 7bb7898.
See the [response to review](m7b-3b-5c-referee-response.md).

## 1. Conditional result

Under the [M7b.3b.5a reduction](m7b-3b-5a-design-report.md), Euler 13
is impossible in Case C with H=2, v3(N)=2 and k=3. Combining this with
[M7b.3b.5b](m7b-3b-5b-design-report.md) leaves only the six pairs in
Section 7. The verifier requires both premises because it records that
remaining list. Only the first is needed to investigate 13.

The inherited premises of 5a are Nielsen (2015), omega(N)>=10, the
reviewed M7a classical prime-power exclusions, the M7b.3b f=2
branch reductions, M7b.3b.2 Euler-5 exclusion and M7b.3b.3 Case C
label reduction. We take these as reviewed, including the earlier
secondary-source qualification for Nagell. The separate Case B
exclusion is relevant to the broader program only. No new literature
theorem, Nazarov or Singh result, exponent cap or LP assumption enters
this proof. We use Euler form as in computational discharging Draft 2
and exact valuation balance and odd closure as in Draft 19, Lemma L1.

## 2. Local arithmetic and the choice of branches

Write 13^e for the Euler component and r^a,s^b for the two high
nonspecial components. All three labels are distinct primes 1 modulo 3,
e is 1 modulo 4 and a,b are even and at least four. Every other
component is ordinary (exponent two). Prime 5 is absent. Write
F(t)=t^2+t+1, I(n)=sigma(n)/n and U for the number of ordinary
residue-one labels modulo 3.

A prime dividing F(t) other than 3 sees t of order three, so is 1
modulo 3. Direct reduction modulo 9 gives v3(F(t))=1 for t=1 modulo 3,
zero otherwise. Applying LTE to the three exceptional sums gives

    2 = U + v3(e+1) + v3(a+1) + v3(b+1).

Also F(3)=13. Since e+1 is even, 14 divides sigma(13^e), forcing 7.
Now F(7)=3*19 and F(19)=3*127. If none of 7,19,127 were high,
all three would be ordinary, contradicting U<=2. Choose r as the
first high in this order. The second high s can be a later member
of the triple. Thus {7,19} and {7,127} belong to r=7, and {19,127}
belongs to r=19. No ordering by size is imposed on s.

### The Euler index

If d divides e+1, every cyclotomic factor Phi_d(13) with d>1 divides
sigma(13^e), by factoring 13^(e+1)-1 before cancellation. The three
following contradictions use at most one high outside the triple.

* If 3 divides e+1 then 6 also divides it. Phi_3(13)=3*61 and
  Phi_6(13)=157 force 61 and 157. At most one is high and U<=1.
  An ordinary 61 forces 97 by F(61)=3*13*97, and an ordinary 157
  forces 8269 by F(157)=3*8269. In either viable choice the other
  of 61 and 157 already occupies s, so this extra label is ordinary.
* If 5 divides e+1 then Phi_5(13)=30941 is prime and 2 modulo 3,
  hence ordinary. F(30941)=157*433*14083 forces three labels
  outside the triple. Exactly one must be s. At least one of 157
  and 433 is ordinary, forcing 8269 or, by F(433)=3*37*1693,
  the primes 37 and 1693. This exceeds U=2.
* If 7 divides e+1 then 14 also divides it. Phi_7(13)=5229043 is
  prime and Phi_14(13)=7*29*22079. Both 29 and 22079 are 2 modulo
  3 and ordinary. F(29)=13*67 and F(22079)=6871*70951 give,
  together with 5229043, four distinct residue-one labels outside
  the triple and different from 13. At least three are ordinary.

All displayed factorizations are replayed by trial division in paper().
Thus gcd(e+1,105)=1. Testing e=5,9,13,17 leaves **e=1 or e>=21**.
In the first branch F(3) saturates 13. In both branches LTE at 7
gives v7(sigma(13^e))=v7(14)+v7((e+1)/2)=1 exactly.

### Capacity and a supplier obstruction

Let O be the already assigned ordinary residue-one labels after
closure, and c(q) the known incoming multiplicity at q. For a given
actual U the remaining ordinary targets have exactly
2U-sum(c(q) for q in O) units unaccounted for, including any due
from exceptional components. An ordinary residue-two source is
irregular if F(t) has an ordinary residue-one factor. Each such
unprocessed source consumes at least one of these units. For
U unknown, substitute its maximum 2. The initial bounds are

| r | forced O | known units | further ordinary residue-one | irregular | combined |
|---:|---|---|---:|---:|---:|
| 7 | empty | 0 | 2 | 4 | 6 |
| 19 | 7 | one at 7 | 1 | 3 | 4 |
| 127 | 7,19 | one at each | 0 | 2 | 2 |

For r=127 each target has just one unit left and both high indices
are prime to 3. For r=19 at most one high-index unit is possible.
If 3 divides a+1, F(19) then forces 127 high since ordinary 7
already uses one unit. For r=7 the same divisibility forces 19,
and if 19 is ordinary, 127 must be high. These refinements illustrate
the exact budget. The search allows the larger table bounds and
subtracts every additional known ordinary contribution at closure.
In particular it never requires exceptional contributions to vanish.

For r in {7,19} and s in {31,331}, **191 cannot occur**. It is
2 modulo 3, so no ordinary sum can supply it. The orders modulo 191
of 13,7,19,31,331 respectively are 95,10,190,38,190, checked by first
return to 1. The even orders cannot divide an odd high index.
Order 95 would imply 5 divides e+1. This rules out every possible
supplier. The test is specific to these supports and uses a necessary
condition only.

## 3. Finding the finite disjunction

Use L=500. Include every eligible s<=L, meaning a prime 1 modulo 3
other than 13, r or the forced ordinary labels. For each prime t in
[11,L] other than those fixed labels, try t ordinary. Start with
the forced O and t in a seen set. While treating s as outside that
set, expand the smallest unexpanded seen label q by inserting all
prime factors of F(q) except 3,13,r. Stop when the seen set has
more than two residue-one labels, or when

    I(3^2) I(13) I(r^4) product_seen I(q^2) > 2,

or when all seen labels have been expanded. In the last case record
a free seed. No new residue-two label arises, so the process terminates.
Every expansion uses complete trial division. Add every eligible
seen label except t to the candidate set, even for a free seed.

If the actual s never enters the set, all expansions are mandatory
ordinary expansions. A contradiction therefore implies s was seen
if t really occurs. If s enters, no later expansion is needed for
coverage and additional candidates are harmless. Consequently outside
the finite list s>L and every nonfixed ordinary prime <=L is free.
The seeds are individual hypotheses, with no assumption that they
are mutually compatible.

| r | seeds | U stops | lower stops | free | candidates | above L | maximum |
|---:|---:|---:|---:|---|---:|---:|---:|
| 7 | 90 | 89 | 1 | none | 155 | 112 | 336056717948299 |
| 19 | 89 | 85 | 4 | none | 123 | 81 | 7210204801 |
| 127 | 88 | 84 | 3 | 107 | 73 | 32 | 147073 |

In particular F(107)=7*13*127. This seed does not identify s.
It would use the last unit at 7 and would require e>1. We include
its entire abundance in the complement even when absent and take
no credit for the consumed slot. For finite supports the ordinary
scan treats it like every other source.

The prime 653 illustrates why the free-seed list is local to the
cutoff. It is 2 modulo 3 and F(653)=7*13^2*19^2. For r=19 or
127 this factorization does not identify s. In the r=19 branch
7 is ordinary, so 653 consumes an irregular slot at 7. In the
r=127 branch 19 is ordinary and has already received one unit
from F(7). Two more from 653 would exceed its capacity of two.
Thus 653 is covered in the complement even though it exceeds
500. The fixed-support scan reaches 653 unless the path already
closed. In either branch e=1 would independently forbid the two
additional units at 13.

## 4. A uniform bound for regular sources

A regular ordinary residue-two prime t has F(t)=13^i r^j s^k with
nonnegative indices, not all zero. Each vector gives at most one t
by monotonicity. For t>=m put z_t=I(t^2)-1 and C=((m+1)/m)^2.
Since sqrt(F(t))<t+1, z_t sqrt(F(t))<C. Use grid B=10^6 and

    x_q = (isqrt(floor(B^2/q))+1)/B > 1/sqrt(q).

For fixed support take m=11. In the unbounded complement take
m=503, the first prime above L, and replace s by m in the weight
only. This gives an upper bound for every actual s>=m. Denote the
three rounded values by x,y,z, all strictly between zero and one.
With D=10 the bound on the sum beyond the prefix is

    T_tail = C (1/((1-x)(1-y)(1-z)) - sum_(i+j+k<=D) x^i y^j z^k).

The subtraction includes the zero vector. For each of the 285
nonzero prefix vectors with known product n, solve F(t)=n by
integer square root of 4n-3 and direct substitution. Keep t>=m,
t=5 modulo 6 and 5 not dividing t. This may include composites,
which is safe. Add z_t for each such solution still unassigned.
In the variable case only k=0 has known product. For every k>0
prefix vector use min(z_m,C x^i y^j z^k). This is uniform for a
single actual s and requires no enumeration of possible s.
Never shorten the infinite tail after assignments.

Write T for the resulting sum bound. The product over the actual
remaining regular sources is at most 1/(1-T) for 0<=T<1, since
each degree-d elementary symmetric sum is at most T^d. For a
finite factor A covering all other components, close only if
A<2(1-T). All comparisons use exact fractions.

## 5. The unbounded complement

Take the forced O from the table, free seed set D0 and combined
slot count M. Use

    A = I(3^2) (13/12) r/(r-1) product_(q in O union D0) I(q^2)
        * (503/502)^(1+M).

The extra slot is s. Every remaining finite-slot label exceeds L
and each local factor is bounded by 503/502. The remaining regular
sources exceed L as well. Their k=0 prefixes are empty in all
three cases. Section 4 gives strict upper bounds A/(1-T) of
approximately 1.90310234, 1.98023102 and 1.99533137 respectively
in branch order. The record gives exact A, T, unknown prefix
contribution and tail. At L=400 the r=127 bound with 107 retained
fails, and at D=0 the r=7 bound fails. These are limitations of
the estimates. Neither cutoff is a bound on a component of N.

## 6. The finite-support replay

For each candidate run both exponent branches. Mark 3 ordinary,
5 absent, 13 Euler, r,s high, and every forced member of O ordinary.
Initialize c with one each at 13 and 7 and all factors of F(q)
for q in O. Status zero denotes absence, otherwise the minimum
exponent. Scan unassigned primes from 11 through 800 in increasing
order, branching absent first and ordinary second. On presence
insert the complete factorization of F(q).

Before branching, close every pending target W outside the assigned
set, including those above 800. All are residue one and ordinary.
Reject excess |O union W| or c(3), incoming to absence, excess
c(13) when e=1, excess incoming at ordinary labels, or the 191
obstruction. Expand the least pending label. If two ordinary
residue-one slots are already committed, divide its sum by all
powers of 3,13,r,s and O union W. A remaining cofactor >1 certifies
a forbidden prime divisor regardless of its factorization. Otherwise
factor completely. This loop terminates by the two-slot budget.

Reject a minimum abundance product >2. For an upper bound take exact
ordinary factors, exact I(13) when e=1 and q/(q-1) for all remaining
exceptional components. Multiply by I(q^2) for the smallest

    2-|O| + 4-sum_(q in O)c(q)

distinct unassigned primes. Every finite-slot label here is ordinary
because both high primes and the Euler prime are already assigned.
Thus I(q^2)=1+1/q+1/q^2 is the appropriate decreasing factor, and
extra padding factors exceed one when fewer labels occur. Padding may overlap possible
regular labels, but the actual classes are disjoint. Apply Section 4
to the remaining regular sources. Equality never closes an abundance
test. After the last scan decision repeat all tests and retain any
surviving leaf with status, incoming counts and rational bounds.

| r | searches | nodes | order-191 stops | open |
|---:|---:|---:|---:|---:|
| 7 | 310 | 8850 | 3 | 0 |
| 19 | 246 | 10866 | 2 | 0 |
| 127 | 146 | 4218 | 0 | 0 |
| total | 702 | 23934 | 5 | 0 |

At scan limit 600 the r=19,s=331,e>=21 search leaves one leaf
with ordinary 3,7,31 assigned present. Its finite upper factor
1777393960666197758114113/888122003028556503733680 already
exceeds two. At 800 all 285 nodes of this search resolve. No
minimality of the successful parameters is asserted.

### Closest upper bounds and sensitivity

For each r the following terminal maximizes A/(1-T) over the
fixed-support upper stops in that branch. The ordinary column
omits the common 3. All three regular prefixes are empty, so T
is exactly the degree-10 tail bound from Section 4. The displayed
decimals are rounded for comparison only.

| r | s | e | ordinary | padding | T | A/(1-T) |
|---:|---:|---|---|---|---:|---:|
| 7 | 43 | 1 | 23,79 | 239,241,251,257 | 0.000263420625 | 1.9999561100 |
| 19 | 331 | >=21 | 7,31 | 691,701,709 | 0.000007976587 | 1.9999913062 |
| 127 | 1327 | >=21 | 7,19 | 61,67 | 0.000002007682 | 1.9999863867 |

To recover A, multiply I(3^2), the two high upper factors,
I(13) for the first row or 13/12 otherwise, and I(q^2) for
every ordinary and padding entry shown. In the first row 79
has received one unit, leaving one residue-one and three
irregular slots. In the second, 7 has received one unit and 31
none. Both residue-one labels are assigned, leaving three
irregular slots. In the third, 7 and 19 have each received
one unit, leaving two irregular slots.

In particular the second row gives the exact finite factor

    A = 12567701409775314537672067/6283928144456789045844240.

The margin 2-A/(1-T) is about 0.000008694, comparable to T.
The replay uses the strict fraction comparison A<2(1-T).
Changing one parameter at a time in this e>=21 tree gives one
open leaf at scan limit 700, two at degree 6 and two with an
extra padding slot at every node. A failed upper bound does
not imply realizability. Independently, omitting the order-191
test leaves open trees for (r,s)=(7,31),(7,331),(19,31), all
with e>=21.

## 7. Replay and scope

    python -m sigmagraph.restricted_h2_case_c_euler13
    python -m pytest -q tests/test_restricted_h2_case_c_euler13.py
    python -m pytest -q

The [record](m7b-3b-5c-arithmetic-record.json) stores candidate
lists, free seeds, complement fractions, counts, unresolved data
and SHA-256 digests of deterministic seed rows and finite rows.
Each finite row includes a digest of its terminal transcript.
Use seed_data(r,500) and list(finite_rows(r,candidates,800,10,10**6))
to recover rows. Digests use compact sorted-key JSON without the
final newline. The verifier pins the canonical digest independently,
requires explicit premises, regenerates the record and checks exact
agreement and absence of open cases. A digest checks reproducibility,
not the truth of an imported theorem. Synthetic tests replace F(11)
or add a hypothetical free seed only in test code.

After independent review, the remaining Case C k=3 alternative is Euler outside
{13,61,97} with unordered high pair in
{(13,7),(13,19),(13,127),(61,7),(61,19),(97,7)}. None is asserted
realizable. This does not establish H=2 implies v3(N)>=8. No new
typed-model row, prior API change or investigation of those pairs
or later milestones is included.
