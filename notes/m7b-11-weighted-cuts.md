# M7b.11 — A weighted cut for the ordinary split primes

Proposed for independent review, 1 January 2027. This note restates
the necessary M7b.10 facts. It uses neither an index exclusion nor a
lower bound on the exponent of 3 beyond the assumption that 3 is high.

## Statement

Suppose N is odd perfect with exactly two nonspecial exponents at
least four, one at 3. Write N = 3^f r^a p^e ∏ q² in Euler form,
where p is special. Partition the ordinary primes q into S (1 modulo 3)
and T (2 modulo 3). Put

    F(q) = q²+q+1,       G(q) = F(q)/3 for q in S,
    B = σ(3^f) σ(r^a) σ(p^e) ∏_{q in T} F(q) / 2,
    b(t) = v_t(B),       R = {t in S : b(t)>0}.

Call q in S rising if G(q) has a prime divisor greater than q,
even if that divisor is exceptional. Let U be the rising sources.
For a set A put W_x(A) = ∑_{t in A, t ≥ x} t.

**Proposed theorem.** For every real x,

    W_x(S) + 3 W_x(U) ≤ 6 W_x(R).

In particular, for n = f − v₃(B),

    3n² + 4n + 3 W_0(U) ≤ 6 W_0(R).

More generally one may replace each t in the first inequality by
t times any nonnegative nondecreasing function of t, by summing
threshold inequalities with nonnegative coefficients.

## 1. Why the second input is expensive

Since σ(N)=2N, each t in S receives two units. A smaller member
s of S supplies at most one since F(s)<t². Two distinct smaller
roots of F modulo t sum to t−1, impossible since their sum would
be 2 modulo 3. This uses S only. For instance 7 and 11 both feed
19, but 11 belongs to T and its input is included in B.

Let d(t) equal two minus the input from smaller members of S.
It is either one or two. There is no self-loop. Thus

    d(t) = b(t) + ∑_{q in S, q>t} v_t(G(q)).

**Spacing lemma.** If d(t)=1 and q in S feeds t from above, then
q>2t. Indeed a smaller split source s exists. The roots modulo t
are s and t−1−s, both odd. If t<q<2t then q−t is even and
cannot be either root. Equality q=2t is impossible for odd q.

Give each of those d(t) units weight t/d(t). A downward edge from
q to t therefore costs at most

    c_q(t) = t if 2t<q, and t/2 if 2t>q.

## 2. Local estimate

Count the prime factors t<q of G(q) with multiplicity, including
exceptional labels for a safe upper bound. All are at least 7 and
1 modulo 6. Indeed F(q) has exactly one factor 3 for q in S, and
any other prime divisor gives q order three. Write k for their count.

**Claim.** The sum of c_q(t) is at most 5q/6, improved to q/3
for rising q.

For rising q the product of the downward factors is at most
G(q)/(q+6) < q/3, since the larger factor is also 1 modulo 6.
The sum of integers at least two never exceeds their product for
a nonempty list. The empty sum is zero.

Otherwise k=0 or 1 is immediate since each cost is at most q/2.
For q below 31 the only possibilities are 7,13,19, whose G values
are 19,61,127. We can take q ≥ 31.

For k=2 at least one factor exceeds q/2, since their product
is G(q)>q²/3 and q does not divide G(q). The two costs u,v
satisfy uv ≤ G(q)/2. Both are at most h=(q−3)/2. Indeed a smaller
factor below q/2 is at most (q−5)/2 by its residue modulo 6,
and a factor above q/2 is at most q−6 before halving.
Expanding (h−u)(h−v) ≥ 0 gives

    u+v ≤ h + G(q)/(q−3)
        = 5q/6 − 1/6 + 13/[3(q−3)] ≤ 5q/6.

For k≥3 let h=q/2 and P be the product of the k costs. The costs
lie in [7,h] since q≥31. We have P ≤ G(q) < 7^(k−2) h².
At fixed product their sum is at most

    h + 7(k−2) + P/[7^(k−2) h].

To see this, push any two interior entries apart at fixed product
until one hits an endpoint. The sum cannot decrease, since x+c/x
is convex. At termination at most one entry is interior and at most
one is h. With one h the displayed estimate is equality. With none,
the entries are k−1 sevens and some y in [7,h]. The slack is
(h−y)(1−7/h).

Now q ≥ 31(k−2). For k=3 this follows from q≥31. For k≥4 use
q+1 > √(3·7^k) ≥ 31(k−2)+1, with the second inequality starting at
k=4 and the left side of that comparison growing by √7 per step.
Hence the sum divided by q is at most

    1/2 + 7/31 + (2/21)(1 + 1/31 + 1/31²) < 5/6.

This completes the local estimate without a bound on q.

## 3. The cut

Sum the weighted d(t) identity over t ≥ x in S. The external
contribution is ∑ b(t)t/d(t) over those targets, at most W_x(R)
since b(t)≤d(t). Every contributing downward source is itself
above the threshold. The local estimate therefore gives

    W_x(S) ≤ W_x(R) + (5/6) W_x(S) − (1/2) W_x(U).

Rearrangement proves the theorem. More precisely 6 W_x(R) can be
replaced by 6 ∑ b(t)t/d(t) over the same targets. The valuation at
3 gives |S| = f − v₃(B), since v₃(F(q))=1 for q in S. The ith
smallest prime in S is at least 6i+1. Summation gives the second
inequality.

## 4. Use with incomplete information

A certified superset of R suffices on the right. A certified subset
of S and of U suffices on the left. A lower bound on |S| can replace
n in the quadratic term if nonnegative. Missing roots on the right
invalidate an exclusion. In particular a partially factored B alone
does not generally provide an upper bound on the root weight.
The screen routine trusts the caller's prime, role, and coverage
certificates. It checks the global count bound and thresholds at known
labels. It never interprets a passing cut as existence.

For a synthetic example, suppose R is contained in {601}. Then
3n²+4n ≤ 3606 forces n≤34, since n=34 gives 3604 and n=35 gives
3815. The largest-label bound alone allows 51 split primes through
601. This example compares two necessary tests. It does not assert
that such an exceptional tuple exists or that the cut outperforms
complete descending reconstruction when that is feasible.

The cut also gives a uniform conditional consequence. Whenever a
family has W_0(R) ≤ L and v₃(B) ≤ h, it satisfies

    f ≤ h + (√(4+18L)−2)/3.

No such uniform bounds on L and h are supplied for the entire H=2
problem. The result gives no new global lower bound on f and no
elimination of high 3.

## 5. Reproduction and referee checks

From the project root with Python 3.12 and the standard library run

    python -m sigmagraph.split_weight > /tmp/m7b-11.json
    diff -u notes/m7b-11-scan.json /tmp/m7b-11.json
    python -m unittest discover -s tests -p test_split_weight.py -v

The finite check covers 1,124 split prime sources through 20,000.
The largest local envelope ratio in that range occurs at q=631,
where G(q)=307·433 and the ratio is (307+433/2)/631=1047/1262.
This is an upper estimate only. In fact the smaller roots at 307
are 17 and 289, neither a split prime. Its actual d would be two.
No optimality of 5/6 is claimed.

Please independently check the parity argument, the compression
inequality including the no-upper-endpoint case, the direction of
the threshold cut, and the distinction between root supersets and
forced subsets. The proof is uniform. The scan and synthetic tests
are arithmetic cross-checks and do not certify any previously open
index. The module has no dependency on the proposed M7b.10 code.
