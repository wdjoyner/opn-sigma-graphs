# M7b.12 — Abundancy forces many split primes and heavy initial support

Proposed for independent review, 1 January 2027.

## Claim and dependencies

Suppose N is odd perfect in Euler form with exactly two nonspecial
exponents at least four (H=2). Let f=v₃(N). Assume **at least one of
13, 71, 103 divides f+1**. Then f≥12 and we may write
N=3^f r^a p^e ∏ q² with p special. Write S for the ordinary q
congruent to 1 modulo 3 and T for the others. Put n=|S|, F(q)=q²+q+1,
I(m)=σ(m)/m and

    B = σ(3^f)σ(r^a)σ(p^e) ∏_{q in T} F(q) / 2,
    R = {t in S : t divides B}.

These initial targets include inputs from T. In particular they need
not all divide an exceptional divisor sum. Since each split ordinary
contributes exactly one factor of 3, f=n+v₃(B)≥n.

| Sampling assumption | Necessary split count n | Sum of t in R strictly above 10¹⁰ |
|---|---:|---:|
| M7b.7 elementary estimate | > 440,000,000 | > 6.33 × 10¹⁷ |
| Montgomery–Vaughan Theorem 1 | > 615,000,000 | > 1.54 × 10¹⁸ |

Both rows assume the reviewed M7b.5–8 family reductions and finite
estimates below. Only the last column additionally assumes the
[proposed M7b.11 weighted cut](m7b-11-weighted-cuts.md).
The lower bounds on n already improve the M7b.8 family bound
f>350,000,000. They do not change the general lower bound on f.
No family is completely excluded. No assumption about index 241 is used.

## 1. Prior inputs

See [M7b.7 §§1,2,6](m7b-7-design-report.md) and
[M7b.8 §§1,3,5](m7b-8-design-report.md). In the five assignments
(r,p) is one of (797161,free), (398581,797161), (M₇₁,free),
(M₁₀₃,free), (619,M₁₀₃), where M_d=(3^d−1)/2. In particular
r≥619 and p≥3217. In this note “irregular” means an ordinary
source whose F hits at least one ordinary target. All others are regular.

With Y=10⁸, the inherited upper product for the three exceptional
components and ordinary labels up to Y is

    P = (3/2)(619/618)(3217/3216)
        · 1.031441850772983347 · 1.022702908006110815.

The first decimal bounds the product through 100000 and the second
the middle interval through Y. We use the reviewed 241702-survivor
bound, without the later feedback diagnostic. The regular log
abundancy above Y is at most 457/10⁹ by M7b.7. The replay can pin
both prior JSON files and check these constants. It does not repeat
the earlier family sieves or establish the inputs independently.

## 2. Counting in an interval

Let k=2 for the elementary estimate or k=1 when importing H. L.
Montgomery and R. C. Vaughan, [The large sieve](https://doi.org/10.1112/S0025579300004708),
Mathematika 20 (1973), 119–134, Theorem 1, equation (1.4)
([author copy](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)).
For m consecutive integer positions and frequencies spaced by δ modulo
one, the sampling constant is at most m+k/δ. The elementary version
is proved in M7b.7 §2 for the δ=D⁻² used here.

Let G₀(D) be the squarefree sum through D, including 1, with local
weights ρ/(l−ρ) for primes l, where ρ=3 if l≡1 mod 3 and 1 otherwise.
Round down at scale 10¹⁸ at each multiplication and multiply the sum
by (616/619)². This is a lower bound for the sum used below.

Indeed remove sources ≤D and sources hitting ordinary targets ≤D.
At most 2D labels are lost, since only split targets are possible
and each takes two units (at most (D−1)/3 split candidates).
For each prime l≤D the remaining sources avoid zero. At split l
other than r,p they also avoid both roots of F modulo l, since a hit
would force an ordinary target. A split exceptional prime can be
omitted entirely. In the exact sum, deleting multiples of l retains
at least 1/(1+g(l))=1−3/l of the weight by division by l, with
g(l)=3/(l−3). Apply this successively, then use the rounded lower
sum. This proves the claimed correction even when D exceeds r or p.

For clarity, the sampling step uses the local function 1 on allowed
classes and −1/g(l) elsewhere. Its mean is zero and mean square
1/g(l). For squarefree d the product has Fourier support on reduced
fractions modulo d and squared norm 1/g(d). On the sifted set of
size M its sum is M. Cauchy therefore charges g(d)M² to the squared
exponential sums at denominator d. Include zero frequency for d=1.
The spacing across these denominators is at least D⁻². Summing and
applying sampling to the indicator gives M²G₀ ≤ (m+kD²)M.

Thus the cumulative count A(v) of irregulars in (Y,v] satisfies

    A(v) ≤ 2D + (v−Y+kD²)/G₀(D),    1≤D≤Y.
    A(v) ≤ 2n.

For the second bound each irregular uses at least one input to S.
This keeps the split count separate from f. Repeated hits can only
reduce the number of sources.

## 3. The reciprocal certificate

Assume n≤L. Integrate A(v)/v² from Y to infinity, which counts
exactly the sum of irregular reciprocals above Y. Use successive
blocks [a,b] with a initially Y and b=9a/8. On each block choose

    D = floor sqrt((17a/16−Y)/(13k)).

This is a convenient choice, with no optimality claim. Integer floors
inside the square root in the code give the same D. Integration costs

    log(9/8)/G₀ + (2D+(kD²−Y)/G₀)(1/a−1/b).

Use the same lower G₀ in both terms. The combined numerator
v−Y+kD² is positive throughout. Bound log(9/8) by twice the first
five terms of atanh(1/17) plus twice 17^(−11)/(11(1−17^(−2))).
Round each cost upward at scale 10¹⁸. After J blocks add 2L/b,
where b is the last endpoint. This accounts for all earlier mass
as well as later primes. Denote the result by V.

Since log I(q²) ≤ (1+1/Y)/q for q>Y, put
u=457/10⁹+(1+1/Y)V. For 0≤u<1 the factorial series yields

    I(N) ≤ P [1+u+u²/2+u³/6+u⁴/(24(1−u/5))].

| k | J | L | u at most | I(N) at most |
|---|---:|---:|---:|---:|
| 2 | 47 | 440000000 | 0.232244602 | 1.999793992 |
| 1 | 50 | 615000000 | 0.232219464 | 1.999743722 |

Both contradict perfectness. Raising either L by five million with
the same blocks gives an upper estimate above two. This tests
sensitivity and supplies no evidence of existence at the larger cap.

## 4. Weighted cut above ten billion

For v≥0 write H(v)=|S ∩ [1,v]|. Reapply §2 to q=3j+1. The j
interval has at most v/3+1 positions, and every local sieve except
at 3 transfers by an invertible affine map. Omit 3 at cost 2/3
since g(3)=1/2. Thus with one fixed D,

    H(v) ≤ c + b v,    g = (2/3)G₀(D),
    c = 2D + (kD²+1)/g,    b = 1/(3g).

Here the symbols b and D are independent of the preceding blocks.
For z=10¹⁰ and x>z, integrating the number of labels above v gives

    ∑_{t in S, t>z} t ≥ z(n−H(z)) + ∫_z^x (n−H(v)) dv
                     ≥ nx − cx − b(x²+z²)/2.

The first expression on the right counts each t>z up to min(t,x).
The M7b.11 cut at threshold z+1 bounds the left by six times the
corresponding R sum, after dropping the nonnegative rising term.
Use n≥L+1. The table reports the floor after division by six.

| k | D | x | Lower bound on the R sum |
|---|---:|---:|---:|
| 2 | 14000 | 23000000000 | 633903416569989985 |
| 1 | 22000 | 34000000000 | 1541886273102555876 |

Retaining the rising term adds half the sum of rising split sources
above z to each displayed lower bound. Large individual roots can
still supply the required weight. No upper bound on that supply
has been obtained.

## 5. Reproduction and referee checklist

Python 3.12, standard library. From the repository root run

    python -m sigmagraph.weighted_abundancy --check-prior > /tmp/m7b12.json
    diff -u notes/m7b-12-arithmetic-record.json /tmp/m7b12.json
    python -m unittest discover -s tests -p test_weighted_abundancy.py -v

For a standalone arithmetic replay omit --check-prior. That skips
the two prior byte checks. The JSON keys are k. Each row gives D,
the scaled cumulative weight before omission, and the scaled upper
block cost. The cut row gives D, scaled weight, x and z. The
log and product ceilings have scale 10¹⁸. The root floor is unscaled.

Please check independently the five-branch input coverage, whether
the sampling constant is appropriate for each row, the sign in the
integral, the factor 2/3 for split labels, and the endpoint term
z(n−H(z)). The independent tests of the sieve recurrence and decimal
integration check arithmetic only. The mathematical premises and
the M7b.11 theorem still require referee review.
