# Index 103 — fixed Euler exclusion and the surviving high prime

Proposed M7b.13, for independent review. No complete index exclusion.

Let N be odd perfect in Euler form with H=2. Suppose 103 divides f+1,
where f=v₃(N). Then 3 is high. Write N=3^f r^a p^e ∏s² with p special,
a even and at least four. Set M=(3^103−1)/2 and F(s)=s²+s+1.

By geometric divisibility M divides σ(3^f), hence N. For a primality
certificate, the code factors M−1 as

    4·3·7·13·103·307·613·1021·1871·34511·12853·30091·129159847·99810171997.

All factors are checked by trial division. The order of 2 modulo M
is M−1 by the recorded algorithm testing every distinct prime divisor
of M−1. Thus φ(M)≥M−1 and M is prime.

The reviewed two-role reduction in [M7b.8 §2](m7b-8-design-report.md)
uses M7b.5–7. It leaves r=M with p free, or r=619 with p=M.
We inherit that reduction. We also inherit the absence of all primes
from 5 to 1500 except possibly 619 and 1093, and p≥3217, in these
families. No index-241 assumption is used.

## 1. The case p=M, r=619 is impossible

This lemma needs only the stated roles, Euler form and perfectness.
Since e is odd, (M+1)/2 divides σ(M^e). Write Q=3661040653. Exact division gives

    (M+1)/2 = Q · 950221151488829557254335308774825448719,
    F(Q) = 7² · 1129 · 242280845729103,
    F(1129) = 7 · 182253.

Both Q and 1129 are prime by trial division. Thus Q divides N.
It is ordinary since the only exceptional labels are 3,619,M.
Consequently 1129 and 7 divide N and are likewise ordinary.
The two distinct components Q² and 1129² therefore contribute at
least three factors of 7 to σ(N)=2N, whereas v₇(N)=2. This contradiction
uses no upper bound on f,a,e and no primality assumption on the displayed
quotients. It does not use the small-prime absence list or an analytic sieve.

## 2. The remaining case r=M

Now M is nonspecial. Its exponent a is even, so the preceding use of
M+1 fails. In fact σ(M^a) is 1 modulo M+1. The role reduction and §1
give the necessary implication

    H=2 and 103 | f+1  ⇒  r=M.

Also M ≡ 1 modulo 103 by Fermat's theorem. If 103 divides a+1 then
σ(M^a) ≡ a+1 ≡ 0 modulo 103, forcing the absent prime 103 into N.
Thus 103 cannot divide a+1. This restriction concerns a, not f.

For each absent prime q in the indicated range, compute the least
positive k with 1+b+⋯+b^(k−1) ≡ 0 modulo q, for b=3 or M.
It exists by k=q for b≡1 and otherwise by k=q−1 since q does not
divide b. Omit even k and multiples of earlier divisors. For each
remaining pair [k,q] in the record, k cannot divide the corresponding
exponent plus one. Indeed the geometric sum of length k would divide
the component divisor sum. The lists contain 43 and 33 restrictions,
respectively, minimal under divisibility within this small-prime test.
They overlap earlier work. In particular 125 cannot divide a+1
(witness 251), but this test leaves 5 itself open.

## 3. Conditional abundancy improvement in the surviving role

Use [M7b.12 §§1–3](m7b-12-design-report.md), including its reviewed
M7b.7–8 input products and regular bound. The arithmetic implementation
is standalone. Neither the weighted cut nor the 241 argument is needed.
Let n be the number of ordinary primes congruent to 1 modulo 3. Each
contributes one unit at 3, so n≤f.

Two changes are justified by r=M. Replace 619/618 by M/(M−1) in
the upper product. In the squarefree sum every level D is ≤100000<M,
so r cannot remove any term. The only possible exceptional split
omission is p≥3217. The retained fraction is at least 3214/3217.
Keep the previous regular log allowance 457/10⁹ and both finite
ordinary products unchanged.

For clarity let Y=10⁸, A the left endpoint of a block, C=9A/8,
and D=floor sqrt((17A/16−Y)/(13k)). With the corrected lower
squarefree sum G just described, integrate

    2D+(v−Y+kD²)/G

against dv/v² on [A,C]. The cost is log(9/8)/G plus
(2D+(kD²−Y)/G)(1/A−1/C). Round up as in M7b.12. After J blocks
starting at Y, add 2L/C at the last endpoint assuming n≤L, since
every irregular source consumes at least one of 2n ordinary target
units. Denote this reciprocal bound by V and put
u=457/10⁹+(1+1/Y)V. Multiply the corrected base product by
1+u+u²/2+u³/6+u⁴/(24(1−u/5)) as in M7b.12.

| Sampling estimate | k | J | L | I(N) upper bound |
|---|---:|---:|---:|---:|
| M7b.7 elementary | 2 | 48 | 485000000 | 1.999850341 |
| Montgomery–Vaughan | 1 | 51 | 685000000 | 1.999923230 |

The second row imports [Montgomery and Vaughan, The large sieve,
Theorem 1 (1973)](https://doi.org/10.1112/S0025579300004708).
Both bounds contradict perfectness under their respective caps.
Thus n and f exceed the indicated L, conditional on the stated inputs.
Increasing either cap by five million with the same blocks makes
the corresponding estimate exceed two. This is a limit of the estimate.

## 4. Referee checks and remaining obstruction

Run from the project root with standard Python 3.12.

    python -m sigmagraph.index103 > /tmp/index103.json
    diff -u notes/m7b-13-record.json /tmp/index103.json
    python -m unittest discover -s tests -p test_index103.py -v

The JSON rows give D, the cumulative squarefree sum scaled by 10¹⁸
before omission, and the rounded cost at the same scale. Product
ceilings use the same scale. Please check the original role reduction
separately, the primality and multiplicity checks, and both substitutions
in §3. The code checks the new arithmetic only. Earlier numerical
premises require separate acceptance.

The surviving high M may have a+1 with no small prime factors. No
argument here forces one of the prohibited divisors or bounds f from
above. In particular neither 103 ∤ f+1 nor a general H=2 exclusion
has been established.
