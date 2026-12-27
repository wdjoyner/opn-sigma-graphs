# M7b.8 — Forcing a prime from the remaining cofactor

27 December 2026. Editor David Joyner. Mathematics and programming
by ChatGPT. Base 4614a8d (merged PR #28). Fable recommended acceptance
with minor revisions at 88760f2. See the [response](m7b-8-referee-response.md).

## 1. Results and assumptions

Use [M7b.7](m7b-7-design-report.md) throughout. N is odd perfect in Euler
form, H=2 counts nonspecial components of exponent at least four,
f=v₃(N), n=f+1. When f≥4 write N=3^f r^a p^e ∏s², with distinct primes,
a≥4 even, p≡e≡1 mod 4. The s are ordinary. Put F(s)=s²+s+1,
I(m)=σ(m)/m. Split means 1 mod 3. All odd inputs balance by σ(N)=2N.

* For x≥exp(24) and 3 high, the ordinary reciprocal sum above x
  is at most **59.1/log x**, improved to **35.35/log x** when any
  of 13,71,103 divides n. These include irregular sources.
* In those three families **f>350000000**. The previous bound was
  100000000. Also **3 does not divide a+1** in all five branches.
* **Only in the two fixed Euler branches** do we prove that every
  prime factor of a+1 and (e+1)/2 is ≥37. Hence a≥36 and either
  e=1 or e≥73 in those branches. When p is free, the tests leave
  17, 7 or 5 respectively as a possible divisor of a+1 among the ten
  tested primes. We do not test e in these three branches.
  All exponent exclusions in §2 hold without an upper bound on f.
* The general conditional bound remains f≥240, with index 241 open.
  None of the three families is completely eliminated. No H≥3 claim.

For the families assume the reviewed M7b.5–7 roles, finite support
and arithmetic. The hypothesis on n itself forces f≥12. The new
gate replays those records with the elementary sieve premises.
The general f≥240 statement separately requires the old bound gate
and its earlier premises, including Nielsen and the secondary Nagell
citation. No new external theorem is imported. See M7b.7 §8 for
the literature and scope of the underlying sieve.

## 2. A sieve for the exceptional exponents

Let M_d=(3^d−1)/2. For each row test the ten odd primes k≤31.
Entries list the **untreated** primes among those ten. A dash means
all ten are excluded. A star means no Euler test in a free role.

| d | r | p | k still possible in a+1 | k still possible in (e+1)/2 |
|---|---|---|---|---|
|13|797161|free|17|*|
|13|398581|797161|—|—|
|71|M₇₁|free|7|*|
|103|M₁₀₃|free|5|*|
|103|619|M₁₀₃|—|—|

For k dividing a+1 use the geometric sum of length k on r. For
k dividing (e+1)/2 use the sum of length k on p². Indeed the latter
multiplied by (p+1)/2 divides σ(p^e)/2. This keeps the Euler half
already supplied in the tree and the new input disjoint as factors
of a product, even when the factors share primes. The code uses
the equivalent product (p^k−1)/(p−1) times (p^k+1)/(p+1).
Each trial uses just one k. Forget all input from 3 and use I(3^8)
as a lower bound. Each row retains the fixed high and any fixed Euler.

Strip the M7b.7 witnesses and four additional trial primes and Q11.
For Q11=σ(619^10), the recorded complete predecessor factorization
and base 2 certify full order by the M7b.7 argument. Trial division
certifies each predecessor factor. The quotient left at the root
is recorded as a decimal string. Apply exactly the M7b.4 replay
with M7b.7 expansions, discarding unused parts. Every actual assignment
survives a child, since all forced labels are ordinary or fill an
available exceptional role. Each source expands once, with all known
multiplicities and returns counted. Only excess ordinary input or
strict lower abundancy above two closes a branch. The 70 trials use
883 nodes and close 67 hypotheses. The digest covers the ordered
events under the M7b.4 convention. Each open trial ends at the root.
For (d,k)=(13,17),(71,7),(103,5) with p free, the witness routine
returns no certified factors of the geometric sum on r. Its entire
value remains unused, so the trial forces no new label. A certified
factor could enable further pruning. Openness gives no existence claim.

In particular the high r contributes nothing at 3 by the geometric
sum modulo 3. In the fixed branches p is split and 3 does not divide
e+1 either. Thus f equals the number of split ordinary labels there.
This identity alone does not bound their number.

## 3. Conditional primality and the middle product

Take L=100000 and Y=10⁸. M7b.7 leaves 322 possible split targets
through L across the five branches. All primes from 5 through 1500
except 619 and 1093 are absent in every role. Write B for those absent
primes. For ordinary s in (L,Y], every prime factor other than 3
of F(s) is split by order three and divides N. The input at 3 is
exactly one for split s and zero otherwise.

Start with the 890748 primes from M7b.7, sieved by both root classes
at each absent split prime through L. Call this set S. Construct a
superset T of the split targets through Y as follows.

1. Use the 322 targets through L.
2. Above L retain split primes in S, possible high labels, and split
   primes q≡1 mod 4 with no u in B dividing q+1. This last test uses
   (q+1)/2 dividing N for an Euler label. An ordinary exclusion alone
   cannot remove either exceptional possibility.

For each s in S remove 3 if present and **all powers** of every
member of T from F(s). Denote the remaining integer by R.
If s actually occurs, every factor of R exceeds Y. But
R≤F(s)<(Y+1)². Hence R=1 or R is a prime above Y dividing N.
This implication is sufficient even though many computed remainders
for hypothetical candidates are composite.

Keep R=1. Otherwise require R>Y, 2^(R−1)≡1 mod R, and at least one
possible role. For ordinary require F(R) to avoid all split members
of B. For Euler require R≡1 mod 4 and R+1 to avoid B. For high allow
any of the five high labels. Fermat failure rejects a candidate.
Passing never certifies primality. No probable prime supplies an edge.
This avoids a tempting but invalid shortcut since when s is split,
F(s)/3−1=(s−1)(s+2)/3 need not be divisible by s.

Implementation uses odd positions 2i+1, so split indices are divisible
by three and Euler indices are even. The forbidden Euler progression
starts at i=u−1 with step u. Eratosthenes certifies the candidate
primes. As in M7b.7 generate both roots at each target by a nontrivial
cube root of unity. Divide repeatedly at each hit. The survivor digest
uses increasing JSON integers. Of 241702 survivors, 5605 have R=1.
Rounding up after each multiplication by s/(s−1) at scale 10¹⁸
gives **1.022702908006110815**, down from 1.073951257579503078.
The test through 120001 factors the values directly. Upper products
may include incompatible options, which only increases them.

### Additional diagnostic after review

Fable suggested replacing S in the target union by the surviving
ordinary labels. The author regression `test_target_feedback` starts
with the 241702 survivors. When a split label loses its ordinary
role, first retain it if it could be high or pass the Euler filter.
Otherwise it is absent, so delete all remaining sources in its two
root classes. This is equivalent to dropping that target from the
stripping step for surviving sources. Any source hitting it must be
rejected, and all other remainders stay unchanged. Iterate on newly
deleted labels. The counts after successive rounds are 229908, 229714,
229712 and 229712. The rounded product becomes 1.021870137533439276.
This author check was added after the review. The certificate and
both §5 bounds still use the original 241702 survivors.

## 4. Integrating different sampling levels

M7b.7 §§2–3 give count bounds C x/log² x with C=67 generally and
40 in the five branches for log x≥24. They also give G(D)≥c log² D
for log D≥10, with c the corresponding exact coefficient in the
M7b.7 analytic record. Use D=√x/k at each threshold L below.
Let h bound log k from above (checked by the degree-19 exponential
Taylor sum). Then log D≥(.5−h/L)log x≥10. The sampling inequality
and monotonicity of log² x/√x give the following upper constant

    (1+2/k²)/(c(.5−h/L)²) + 2L²/(k·2^(L/2)).

| L | k | h | general C | family C |
|---|---|---|---|---|
|32|6|1.80|62|37|
|48|8|2.08|57|34|
|80|10|2.31|53|32|
|160|12|2.49|50|30|

Integrate the count through v against dv/v². With z=log x, take
the current constant C and subtract from C/z each future decrease
divided by its threshold. This bounds the reciprocal tail, including
the cost of counting earlier primes. Multiplying by z gives a
continuous, piecewise nonincreasing bound, maximal at 24. The maxima
are 591/10 and 707/20. At z=32 the family integral is ≤169/160.

## 5. Two envelopes

For A=Y·2^j, let D* = 1600·√(2^j). The nine reviewed M7b.7 §6
blocks (j=0,…,8) use the nearest integer to D*. In particular,
4525.483… rounds down to 4525, while 2263, 9051 and 18102 round up.
For the eleven new blocks (j=9,…,19) use D=floor(D*) by integer
square root. The sampling estimate allows any of these integer
levels with 1≤D≤Y. Each block uses its actual D in both the sum
and the sampling error. Keeping the inherited values allows exact
replay of M7b.7. Compute the new squarefree sums by one
Eratosthenes sieve, zeroing repeated factors and flooring each local
multiplication at 10¹⁸. Apply the same (616/619)² omission factor.
Each block contributes at most

    (.694−Y/(2A))/G₀ + (2D+2D²/G₀)/(2A).

These are counts from Y up to the variable endpoint, integrated
over [A,2A]. Since 2²⁰Y>exp(32) (use e<2.72 by the factorial series),
add 169/160 for the integral of the full count thereafter. This
accounts for the boundary mass of earlier primes. Multiplication
by 1+1/Y gives a log abundancy above Y below 1.485, previously
1.893. Thus the ordinary product is bounded uniformly by

    1.031441850772983347 · 1.022702908006110815 · exp(1.485).

This remains much too large for complete exclusion.

For f≤350000000 take only the first eight blocks for irregulars.
Each hits a split ordinary target with capacity two and there are
at most f such targets. Integrating the count bound 2f thereafter
adds 2f/(256Y). Multiply this reciprocal estimate by 1+1/Y and
add the unchanged M7b.7 regular log bound to obtain u. The rational
upper bound for I(N) is

    (3/2)(619/618)(3217/3216) · 1.031441850772983347
    · 1.022702908006110815 · (1+u+u²/(2(1−u/3))) < 1.99444.

Here p≥3217 by M7b.7. The exponential bound follows from successive
term ratios for 0<u<1. This contradicts perfection. Changing only
the cap to 400 million makes this estimate exceed two.

## 6. Reproduction

    python -m sigmagraph.restricted_h2_residual > /tmp/m7b8.json
    diff -u notes/m7b-8-arithmetic-record.json /tmp/m7b8.json
    python -m pytest -q tests/test_restricted_h2_residual.py
    python -m pytest -q

The gate requires the M7b.8, .7, .6 and .5 records in descending order,
the elementary sieve premises, pin checks and a fresh replay. The
real-variable argument requires hand review. Retain all 57 previous
nondivisibilities and the five possible assignments if a family occurs.
Outside those families the new general reciprocal estimate applies
when 3 is high. The separate H=1 question remains open.
