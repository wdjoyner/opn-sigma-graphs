# M7b.14 — Upper bounds for both high exponents from ordinary inputs

Proposed for independent review. The high-M case stays open.

Note (Draft 2): the 151M gap of §5 is superseded by the 1647M gap of
[M7b.15](m7b-15-report.md). In this note H means ordinary input at M.

## 1. Setup and results

Assume an odd perfect number in the surviving index-103 case

    N = 3^f M^a p^e ∏_{q in O} q²,       M = (3^103−1)/2,

where M is prime, 103 divides f+1, a≥4 is even, and p≡e≡1 modulo 4.
Use the [M7b.13 role reduction](m7b-13-report.md) and the earlier
[M7b.8 premises](m7b-8-design-report.md) that 3 does not divide a+1,
p≥3217, and 7,13,19 are absent. No numerical lower bound from the
extended sieve is needed. Write F(q)=q²+q+1. Define

    n = number of q in O congruent to 1 modulo 3,
    H = ∑ v_M(F(q)),      J = ∑ v_p(F(q)),     p^J ≤ M^K.

Here H denotes ordinary input to M only in this note. The project's
count of high nonspecial components is fixed at two. K can be any
nonnegative integer satisfying the inequality. Put

    u = v₃(σ(p^e)),    b = v_M(σ(p^e)),
    m = v_M(σ(3^f)) = 1 + v_M((f+1)/103).

The last equality follows by lifting from 3^103−1=2M. Since M≡1
modulo 3 and 3 does not divide a+1, σ(M^a) supplies no 3.
Each split ordinary contributes exactly one 3, the others none.
Balancing at 3 and M gives

    f = n+u,                     a = m+H+b.                 (1)

The main bounds are

* If p≡2 modulo 3, then u ≤ 103(m+H)−1 and 2a ≤ 5(m+H).
  **There must be an ordinary prime greater than 151M.**
* If p≡1 modulo 3, then 7·3^u ≤ n+u+103H+8+7J.
  Thus f ≤ n+floor(log₃((n+103H+8+7J)/6)).
  Section 4 bounds a as well.

These formulas remove the need to know a in order to bound f.
They still require control of ordinary inputs.

## 2. The Euler return to M

Let h=(e+1)/2. Since M is odd, at most one of p^h−1 and p^h+1
is divisible by M. Their product is (p−1)σ(p^e), hence

    M^b ≤ p^h+1 < 2p^h.                                  (2)

If e≥5 then h≤3e/5. If e=1 and p divides σ(M^a), a different
bound is useful. For b≥1, p≡−1 modulo M^b and b≤a by (1).
The positive integer C=σ(M^a)/p is congruent to
−(M^b−1)/(M−1) modulo M^b. Hence C>M^b/2 and p>M^b/2.
Now M^(2b)/4 < σ(M^a) < 2M^a implies 2b≤a since M>8.
The conclusion holds also for b=0. Thus b≤m+H in this case.

## 3. Nonsplit Euler prime

Here p≡5 modulo 12, so 3 is a quadratic nonresidue modulo p
by quadratic reciprocity. Its order is even and cannot divide
the odd f+1. No ordinary F(q) can supply p, since a prime divisor
other than 3 requires order three for q modulo that prime.
Consequently J=0 and p^e divides σ(M^a).

The even factor and the two distinct odd inputs to 3 and M give

    2·3^u M^b ≤ σ(p^e) < (p/(p−1)) (M/(M−1)) M^a < 2M^a.

Cancel M^b using (1). This gives 3^u < M^(m+H), hence
u ≤ 103(m+H)−1. If e≥5, (2) yields

    M^(5b) < 32 p^(3e) < 256 M^(3a).

Since M>256, 5b≤3a, or 2a≤5(m+H). Section 2 gives the
stronger a≤2(m+H) for e=1.

To remove the residual dependence on f in m, set D=103(H+1).
Then 3^u < 3^D (n+u+1)/103. If u=D+d with d positive,
103·3^d < n+D+1+d. This is impossible if 3^d > n+D+1,
since d≤3^d. Thus an explicit bound is

    f ≤ U = n+D+floor(log₃(n+D+1)).

Use m ≤ 1+floor(log_M((U+1)/103)) in both bounds and tighten f
once more. All these upper bounds are monotone in the supplied
input bounds.

## 4. Split Euler prime

Here u=v₃(e+1) by lifting, so 3^u divides h. Balancing at p gives

    p^e ≤ σ(3^f) σ(M^a) p^J / M^m
        < 2·3^f M^(H+b) p^J.                              (3)

The division is valid since p and M are distinct. Insert (2) to get

    p^(h−1−J) < 4·3^f M^H.

Since p>3^7 and M<3^103, this implies
7(h−1−J)< f+103H+2, trivially also for nonpositive h−1−J.
Use integrality, h≥3^u and (1) to get the bound of §1. The code
uses u≤3^u first, then checks the sharper inequality by decreasing
u until it holds. The function 7·3^u−u is strictly increasing.

To bound a, let U be the resulting upper bound on f (at least 102)
and m₀=1+floor(log_M((U+1)/103)). If e≥5 then (2) and (3) give

    M^(2b) < 256·3^(3f) M^(3(H+K)),

so 2b ≤ 3(H+K)+ceil(3U/102), using M>3^102 and M>256.
For e=1 either p divides σ(M^a) and §2 applies, or p divides
σ(3^f) or some F(q). In the latter alternatives p≤2·3^f M^K,
so M^b ≤ p+1 < 3·3^f M^K and b ≤ K+ceil(U/102).
Use the largest applicable bound on b and add m₀+H.

## 5. A gap in the sources at M

The two roots of F modulo M are r and M−1−r, where

    r = 1336444318490432677206934734873305216517880270144.

The record verifies them directly. Both are even. Every odd
candidate below 151M is one of these roots plus jM for odd
1≤j≤149. Of the 150 candidates, 147 fail Fermat's test to base
2. The other three come from r with j=121,141,145. Their F values
are divisible by 19,7,13 respectively, impossible for an ordinary
source. No Fermat pass is taken as proof of primality.

In fact q>151M·v for every ordinary q with v=v_M(F(q)) positive.
For v=2 the unique lift of either root x to x+jM modulo M² has

    j ≡ −(F(x)/M)·(2x+1)⁻¹ modulo M.

Both least nonnegative digits are at least 302. For v≥3,
q+1>M^(v/2)>151Mv+1, first at v=3 since √M>454, then by
induction. Consequently H ≤ floor(∑_{q in O} q / (151M)).

For p nonsplit, if H>0 this already forces an ordinary prime above
151M. If H=0 then 2a≤5m and a≥4 imply m≥2. Since
f+1≥103 M^(m−1), (1) and §3 give n≥103(M^(m−1)−m)≥103(M−2).
Distinct split primes have maximum at least 6n+1, again above 151M.
This proves the claimed alternative without assuming f+1<103M.
The split Euler case does not inherit this conclusion.

## 6. One weight parameter and the open problem

Let W be an upper bound for the sum of **all** ordinary labels.
For example, with the notation of [M7b.11](m7b-11-weighted-cuts.md)
one may use 6W₀(R)+W₀(T), retaining the nonsplit term. If c=|O|,
Cauchy gives c²≤W ∑ 1/q. For x=1/q ≤1/5,
log(1+x+x²)>x by differentiation. Perfectness gives

    ∑ 1/q < log(2/I(3^f)) ≤ log(2/I(3^8)) < 0.288.

The record checks the last inequality by the degree-four exponential
lower sum. Thus n≤c≤floor(√(0.288W)). Section 5 bounds H. Since
p^J ≤ ∏ F(q) ≤ (W+1)^(2c), we may take

    J ≤ 2c ceil(log₃₂₁₇(W+1)),    K = 2c ceil(log_M(W+1)).

Use c's upper bound in both expressions. This proves explicit upper
bounds for both exponents in terms of a single support weight. The
examples at 151M and 151M−1 test the rounding, not possible perfect
numbers. No uniform upper bound for W or the ordinary inputs is known
from this argument. In particular it does not contradict the proposed
178-billion lower bound and does not close index 103.

## 7. Reproduction and review

From the project root with standard Python 3.12 run

    python -m sigmagraph.index103_bounds > /tmp/m7b14.json
    diff -u notes/m7b-14-record.json /tmp/m7b14.json
    python -m unittest discover -s tests -p test_index103_bounds.py -v

The functions accept nonnegative integer upper bounds. The caller
must certify their coverage. Please check the p-input cancellation,
the distinction between exponent one and higher Euler exponents,
the two lifted roots, and the H=0 alternative separately. Arithmetic
tests do not establish the inherited premises or the proof itself.
