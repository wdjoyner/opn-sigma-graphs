# The index 241 branch under H = 2

Proposed M7b.9 for review, 1 January 2027. The label is provisional.
The [roadmap](computational-discharging-roadmap.md) ends its M7b updates
at M7b.8. PRs 22 and 23 merged the Euler 97 and 13 arguments, respectively.
The [review response](m7b-3b-5b-referee-response.md) records minor revisions
to the former. Neither argument is an input here. M7b.7 §7 mentions an
exploratory survivor at 241. This note certifies a reduction of that branch.

## Proposed conditional theorem

Let N be odd perfect in Euler form. Suppose exactly two nonspecial
primes have exponent at least four (H = 2). Write f = v₃(N), n = f+1.
If 241 divides n, then the two high nonspecial primes are 3 and 7.
Writing a = v₇(N), every prime divisor of a+1 is at least 43, so a ≥ 42.
For n = 241 the Euler component p^e also satisfies

    (3^241 − 1)/2 | σ(p^e).

The argument uses Euler form, unique factorization, multiplicativity
and σ(N) = 2N. It does not require the earlier conditional f ≥ 240
bound. Here f ≥ 240 follows directly from the divisor hypothesis.
Since 3 cannot be Euler, f is even. An ordinary prime has exponent two.

## Two inputs to 7

Put F(x) = x²+x+1. The [Cunningham 3− table, row 241](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt)
suggests A = 553788718707122198751861425724478919. Set B = (3^241−1)/(2A).
The [record](index241.json) and [replay](../sigmagraph/index241.py)
prove that A and B are distinct primes, both 11 modulo 12, and
2AB = 3^241−1. Thus AB divides σ(3^f) and both divide N.
Neither can be Euler. Direct reduction gives v₇(F(A)) = 3 and
v₇(F(B)) = 1.

Suppose A is high. Then B is ordinary, forcing 7. The only high
positions are already taken and 7 is 3 modulo 4, so 7 is ordinary.
Tree 0 below excludes this possibility using just one input at 7.
Consequently A is ordinary. Its three inputs force 7 high. B is
then ordinary too, supplying the fourth input.

For each odd prime k ≤ 41 dividing a+1, the geometric sum
(7^k−1)/6 divides σ(7^a). Tree k excludes that hypothesis.
As a is even, this proves the claimed minimum.

Finally let n = 241. Each of A,B receives exactly one unit from 3
and needs another. Neither divides any ordinary F(t), since a prime
other than 3 dividing F(t) admits an element of order three and
A,B are 2 modulo 3. For q in {A,B}, the replay checks
7^((q−1)/2) = −1 modulo q. Thus the order of 7 modulo q is even
and cannot divide a+1. This leaves only the Euler component.
For general multiples of 241 the input from 3 could be larger.

## Why the finite trees suffice

Ignore 3 as a target. Tree 0 retains a single input at 7 with A high
outside the tree. Every generated label is smaller than A. In tree k
reserve 7 as high, mark it expanded and insert only the known factors
of the geometric sum. No other high role remains. The trial pool uses
all primes from 5 through 99999 and 24 extra labels certified by trial
division. Omitted cofactors contribute no claimed input.

At the smallest unexpanded label q, branch over ordinary and, if free
and q ≡ 1 modulo 4, Euler. The ordinary branch requires at most two
known inputs and adds factors of F(q). The Euler branch adds factors
of (q+1)/2 since e is odd. An Euler prime outside the tree is allowed
by leaving that role unused. Each source expands once. Repeated inputs
to an expanded ordinary prime still count. Reject excess ordinary
input, including a forced ordinary label whose Euler alternative is
unavailable. Every actual assignment therefore has a child until a
contradiction or an explicitly open leaf.

Independently reject when the product of lower abundancy bounds
exceeds two. Use (3^241−1)/(2·3^240) at 3, and 1+1/q at every
distinct tracked label, adding 1/q² where exponent ≥ 2 is known.
These are exact fractions. Monotonicity and multiplicativity justify
dropping every untracked component. The 13 trees visit 243 nodes,
with 36 abundance and 10 capacity leaves and no open leaves. A branch
ineligible at creation contributes no node. These counts cover only
the stated hypotheses.

## Primality audit

Each witness row gives m, sign, prime q dividing m+sign, and d.
Recursively prove q prime, terminating with trial division. For each
odd m the product of the distinct listed q exceeds floor(√m)+1.
If m were composite, let ℓ ≤ √m be a prime divisor.

For sign −1, d^(m−1) = 1 modulo m and the shorter power with
exponent (m−1)/q differs from 1 modulo every ℓ by a gcd check.
Thus q divides ℓ−1 by the order of d.

For sign +1 use z = (1+t)/(1−t), t² = d. The gcd check makes d
and 1−d units. The code powers the coefficient pair of
(1+d+2t)/(1−d). It checks z^(m+1) = 1 and that the two coefficients
of z^((m+1)/q)−1 have no common prime divisor with m. Modulo ℓ,
z has norm one. For square d the algebra is a product of two fields
with inverse coordinates, so its order divides ℓ−1. Otherwise
Frobenius sends t to −t and its order divides ℓ+1. Each plus row
here has only one q, so q ≤ ℓ+1 already contradicts its size.
For minus rows the product divides ℓ−1. No probable-prime test or
table primality assertion is needed.

## Reproduction and review

From the project root with Python 3.12 and the standard library run

    python -m sigmagraph.index241 > /tmp/index241.json
    diff -u notes/index241.json /tmp/index241.json
    python -m unittest discover -s tests -p test_index241.py -v

Please independently check the two quadratic-ring witnesses, rebuild
the role trees with a different expansion order, and verify that an
unfilled Euler role is retained. Counts may depend on order. Removing
all trial factors must break the proof. With the current pool k = 43
leaves an open root. This is a sensitivity check, not a viability
claim. Larger prime divisors remain untreated by these trials.
The [subsequent high-7 lemma](index241-seven.md) bypasses all the
remaining exponent trials and completes the proposed index exclusion.
