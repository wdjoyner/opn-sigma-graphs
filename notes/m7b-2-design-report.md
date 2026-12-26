# M7b.2 — Smooth-support abundancy and a largest-source cut

Date: 26 December 2026. Editor: David Joyner. Author: ChatGPT.
Base: merged PR #13, `ff799860b68ae5b35e1f56b42f941fb48e924170`. Proposed first research
increment of M7b.2, subject to independent mathematical/computational
review. Neither M7c nor M8 is begun.

## 1. Main result and precise scope

**Proposition (computer-assisted).** If an odd perfect number N is
coprime to 3, at least three nonspecial prime exponents are at least
four (H>=3 in the companion-paper notation).

The proof below is elementary except for the classical Euler form,
uses a small exact finite check with an explicitly bounded infinite
tail, and never bounds exceptional exponents or enumerates N.
It proves a restricted nonexistence result, not the OPN conjecture.
The stronger preliminary Nazarov claims are not used. The conjectural
uniform count R<=6 proposed by the M7b.1 referee remains unproved:
we control a weighted product rather than the number of solutions.

## 2. All ordinary sources in a 3-free OPN are smooth

Use F(s)=s^2+s+1 and abundancy I(m)=sigma(m)/m. If 3 does not divide
N, every ordinary source s is 2 mod 3; otherwise 3 divides F(s).
The Euler prime is 1 mod 3, since p+1 divides sigma(p^e) and e is odd.
By Euler form it is also 1 mod 4, hence 1 mod 12.

Every prime divisor of F(s) is 3 or 1 mod 3 (the non-3 factors have
multiplicative order 3); here 3 is absent. Odd closure forces every
factor into N. None can be ordinary, since ordinary residue-one
primes are absent. Thus F(s) is supported on Q, the set of eligible
nonordinary residue-one primes, and 1<=k=|Q|<=H+1.

Assume H<=2. There are at most three nonordinary primes in all,
and at most 3-k are outside Q. They are odd primes 2 mod 3 and are
distinct; their smallest possibilities are 5 and 11. For each prime
q and any exponent a, I(q^a)<q/(q-1). The product from nonordinary
primes is therefore at most

    C_k * product(q/(q-1) for q in Q),

where C_1= (5/4)(11/10)=11/8, C_2=5/4, C_3=1. Extra factors >1
can be inserted if there are fewer than 3-k primes. These bounds
relax disjointness constraints between the ordinary and nonordinary
prime sets; overcounting is in the safe direction.

For an ordinary source, I(s^2)=1+1/s+1/s^2=F(s)/s^2.
It remains to bound the product over all possible such s supported
on a fixed but arbitrary Q, uniformly as the labels in Q grow.

## 3. Analytic tail: no upper bound on source primes

Split the ordinary sources at L=2000. For each s>L set
z_s=1/s+1/s^2. Write F(s)=product(q_i^a_i), with a_i>=0 and
d=sum a_i>=1. The map s -> (a_1,...,a_k) is injective, because
F is strictly increasing and factorization is unique.

There are binom(d+k-1,k-1) exponent vectors of degree d. For
d<=D=9 use z_s <= (L+1)/L^2. The count of nonzero vectors of
degree <=D is binom(D+k,k)-1.

For d>D, sqrt(F(s))<s+1, so

    z_s * sqrt(F(s)) < (s+1)^2/s^2 < 2     (s>=5).
    F(s)>=7^d,   1/sqrt(7)<2/5.

Consequently z_s < 2*(2/5)^d. Summing over ALL exponent vectors,
including those that do not represent any prime source, proves

    T_k = (binom(D+k,k)-1)*(L+1)/L^2
          + 2*((1-r)^(-k) - sum_{d=0}^D binom(d+k-1,k-1)*r^d),
    r = 2/5,

is an upper bound on the sum of z_s over the actual tail. The
infinite series is the usual binomial expansion (or the product
of k geometric series). All displayed constants are rational.

For any finite collection z_s>=0 with sum <=T<1, expand the
product: each elementary symmetric sum of degree j is at most
(sum z_s)^j (the latter includes all ordered monomials). Hence

    product(1+z_s) <= 1/(1-T).

This avoids approximate logarithms or exponentials. We never
need to determine which large exponent vectors are represented
by F(s), or how many large ordinary sources there are. There
is no truncated unbounded exponent search.

## 4. Exact finite prefix and compression of unknown labels

For s<=L there are 153 prime sources s=5 mod 6. Factor F(s) by
exact trial division. Discard those with more than three distinct
prime factors: no Q of size <=3 can contain their support. Let P
be the union of all remaining prime factors, together with the
first three primes of each eligible residue class mod 12:

    {7,19,31} (7 mod 12), {13,37,61} (1 mod 12).

P has 163 elements; the grouped table has 146 distinct supports.
All factors are eligible residue-one primes. Each positive
abundancy factor F(s)/s^2 is grouped by its exact distinct
support S (multiplicities are retained in the numeric product).

**Compression lemma.** For any eligible set Q of size k<=3
containing at least one 1 mod 12 prime, replace each q outside P
by a distinct unused one of the first three primes of its
residue class. Such a replacement is always available (at most
two already used, and each original outside P is larger than all
three). Preserve all q already in P. This produces Q' subset P
with the same size and residues. Every small source supported on
Q was already supported entirely on Q intersect P and is still
supported on Q'. Each q/(q-1) is nondecreasing under replacement
by a smaller prime. Thus the combined small-source and nonordinary
upper product for Q is at most

    B(Q') = C_k * product(q/(q-1) for q in Q')
                  * product(F(s)/s^2 for s<=L, prime s=5 mod 6,
                            supp F(s) subset Q').

This is an upper envelope, not an attempted realization of all
its factors in N. In particular a padded prime may add extra small
sources and may coincide with an ordinary source; this only increases
the envelope. The infinite tail is uniform and does not change.

The exhaustive finite check iterates every k-element subset Q' of
P containing at least one 1 mod 12 prime, computes B with integer
products, and compares ratios by cross multiplication. There is no
solver, float comparison, or unverified primality test. The verifier
regenerates the entire table from the cutoff, rather than trusting
a supplied list of favorable supports.

## 5. Exact certificate

| k | support tuples checked | maximizing Q' | max B(Q') | T_k | max B/(1-T_k) |
|---:|---:|---|---|---|---|
| 1 | 72 | 13 | 143/96 | 7277663/1500000000 | 2234375000/1492722337 |
| 2 | 9108 | 13,31 | 12493/7200 | 13991083/450000000 | 780812500/436008917 |
| 3 | 587076 | 7,13,31 | 3207090523/1969974000 | 366052417/2700000000 | 160354526150000/85144741775423 |

The three exact final ratios are all less than 19/10, hence less
than two. Approximate values only for intuition: 1.49685, 1.79082,
1.88332. At the maximizing k=2 set, the only small ordinary
source included is 5. At the maximizing k=3 set the small sources
are 5 and 191, with F(191)=7*13^2*31. The k=1 maximizing set has
no small source. The exact comparisons, including the strict
19/10 inequality, are checked in the tests.

Therefore the assumed OPN has I(N)<2, contradicting I(N)=2.
This proves the proposition. It needs neither Nielsen's minimum
omega nor the Nagell exclusions, S-unit theory, or an exponent cap.
The case k=0 is impossible because the Euler prime must be eligible.
The proof includes H=0,1 as well as H=2, since the C_k envelope pads
up to three nonordinary primes. It does not establish H>=3 when 3
divides N, and does not establish the stronger reported H>=6.

The JSON summary `m7b-2-three-free-arithmetic-record.json` can be regenerated:

    python -m sigmagraph.restricted_h2_refined

It is not a cryptographic attestation. The computation is reproducible
without optimization and the proof of coverage is Sections 2–4. An
independent regression uses SymPy factorization, independently generated
padding, bit-mask support enumeration, exact integer cross multiplication
and an alternate geometric convolution calculation. All result numbers
are exact; no claim is made that the envelope is sharp for OPNs.

### 5.1. Load-bearing parameters and Euler residue

The proof certificate pins (L,D)=(2000,9). This is not a
parameter-free estimate. At the maximizing support {7,13,31},
even keeping its prefix product fixed, the bounds for
(L,D)=(2000,6), (2000,12), and (1000,9) exceed two. All its
small ordinary sources (5 and 191) already occur below 1000.
For a different L the prefix and the finite pool must be
regenerated, not just the tail. The referee reported a better
bound at L=4000, but no alternate proof certificate is installed.

The Euler condition Q contains a prime 1 mod 12 is essential
for this particular envelope at k=3. Without it Q={7,19,31}
would be allowed; its prefix product is 16999129/9801000 and
the resulting bound with T_3 is greater than two (about
2.0066). The referee's independent diagnostics found the
unrestricted envelope still below two at k=1,2. The actual
proof uses the Euler condition throughout and the code
enforces it. This is a limitation of the estimate, not a
counterexample to the theorem.

## 6. Size ordering in the exceptional-3 slice

The M7b.1 referee observed that the old five-type family cannot
realize a finite collection of pure B1 sources: F(c)=3c' with
c'>c. We turn this into a valid inequality.

Let U count ordinary residue-one primes, B1=ch:B1 be the CH count
of such sources with exactly two factors of F(s) counted with
multiplicity (one 3 and one prime r), and Z be total valuation
mass from ordinary residue-one sources to eligible nonordinary
targets. Then, whenever U>0,

    U - B1 + Z >= 1.

Proof: If any ordinary residue-one source is not B1, U-B1>=1
and Z>=0. Otherwise let s be the largest of the U primes. Its
single non-3 factor is the prime r=F(s)/3>s (difference numerator
is (s-1)^2). The prime r is 1 mod 3 and cannot be ordinary by
maximality, so it contributes a unit to Z. This argument does
not require injectivity or presume every multifactor source has
a larger target.

For H=2, exceptional 3, k=0 or 1, U>0 follows from X>=7 (Nielsen)
and the M7b.1 inequality X<=2U+R, with R<=0 or R<=2 respectively.
The latter uses the classical M7a exclusions. For k>=2 we do not
assert U>0; the general conditional ordering lemma is valid but
is not installed in those unsplit slices. The 3-ordinary slice
is unchanged. The size-order row is conservatively imported
because it uses Nielsen (and for k=1 the classical result).
It is not an unproved premise.

## 7. Exact typed-model effects and surviving unbounded families

M7b.1 constructors, certificates, rows, columns, witnesses and
APIs are retained. An optional H2RefinedModel adds the following:

* In the absent branch, after regenerating the exact finite
  abundance check, append the scoped contradiction 0>=1. This
  row represents the independent arithmetic proof, not a new
  LP derivation from the old feasible relaxation. The rational
  certificate is the single row with weight 1. It requires
  case acceptance and explicit acceptance of the M7b.2 arithmetic
  proof; no Beukers–Schlickewei assumption is needed. The optional
  exact-k hypothesis is mathematically redundant for this row
  alone (the proof covers every k), but retained for uniform
  slice metadata. The row's justification explicitly identifies
  it as an independently proved arithmetic theorem, not an LP
  consequence. It retains the established restricted scope rather
  than introducing a new schema value. Relabeling only this row
  from an exact-k tag to all is logically harmless if the remaining
  record is consistent; the scope gate is not authentication.
  For k=0
  the branch is vacuous by Euler residue. The old model remains
  useful as an LP benchmark.
* In exceptional k=0,1 add U-B1+Z>=1. Its named exact row
  certificate requires the correct case, k, Nielsen and, for
  k=1, the classical assumptions. The scoped row-name whitelist
  admits only the specified cases. Legacy records remain unchanged.
  As always scope validation is not full provenance authentication.

The four-type k=0 phantom-free family from M7b.1 survives since
B1=0 and U=n>=7. For k=1, the old five-type family is cut: U=B1=n
and Z=0. However it can be modified by swapping two valuations:

    c->c decreases by 1, q->E decreases by 1,
    c->E increases by 1, q->c increases by 1.

All are primitive level 3. Counts, masses, all outgoing and
incoming totals and CH coordinates remain unchanged. Thus Z=1,
and the new row holds with equality. The tests verify exact
base points, homogeneous increments, and huge parameters in
both k=0 and k=1. The rays themselves have phantom mass; their
points do not. The refined LP remains unbounded in X. This
does not show arithmetic realizability of the modified points.

### 7.1. Referee's complementary smallest-source inequality

The M7b.2 referee proved another conditional necessity:

    B1 + Z >= 1     whenever U>0.

Let c be the smallest ordinary residue-one prime. If it has
a nonordinary non-3 factor, Z>=1. Otherwise all non-3 prime
factors of F(c) are ordinary residue-one primes strictly larger
than c (c itself does not divide F(c)). If there were at least
two counted with multiplicity, their product would exceed c^2.
But F(c)/3<c^2 for c>=7. Thus F(c)/3 is a single prime and c
is counted by B1. This proves the inequality. The proof and
row are credited to Claude, the independent referee. The same
Nielsen and, for k=1, classical inputs establish U>0 in the
exceptional-3 k=0 and k=1 slices.

The optional smallest_source=True argument installs the row
residue-one-entry, preserving the default largest-source
benchmark. The existing k=0 family is cut, but an exact
four-type aggregate family survives both rows. Starting
from Section 7's original k=0 family, decrease c->c by one
(primitive level 3) and increase h->c by one (residual).
Change the CH coordinates to B=B1=1 and C=C1=CSS=n-1;
all other coordinates, counts and masses are unchanged.
Now U=n, B1=1, Z=0. The two inequalities hold for n odd >=7.
The k=1 modified five-type family already satisfies both.
The new tests check every row at the base, huge parameters,
and the homogeneous increment, and verify the separately
scoped exact row certificate. These are abstract witnesses,
not actual OPN configurations. Both refined slices remain
unbounded even with both cuts. No new claim for k>=2 is made.

## 8. Other cases and literature

The exact M7b.1 3-adic budget remains available:

    f = U + sum_{high r != 3, r=1 mod 3} v3(a_r+1)
          + v3(e+1) + E2*v3(p+1).

When f=2,4,6 it bounds the number of ordinary residue-one
primes, and at most 2U ordinary sources can be irregular.
However the regular-product argument above cannot simply be
applied to all ordinary sources when 3 is present: there can
be ordinary residue-one targets, and the factor 3 and the
irregular ordinary product must be accounted for. No such
branch is excluded by the present proof. The exact LTE
budget and forced factors sigma(3^2)=13, sigma(3^4)=11^2,
sigma(3^6)=1093 are useful for further finite closure work;
none is a premise of the present 3-free result.

**Method precedent.** Pascal Ochem and Joshua Zelinsky,
[On odd perfect numbers with exactly one even exponent greater than 2,
arXiv:2607.19746v1, Section 2](https://arxiv.org/html/2607.19746v1#S2)
(22 July 2026), already use a small exponent-pair enumeration and
a convergent infinite product to bound abundancy strictly below two
for the restrained (H=1), 3-free case. The author consulted the
original Section 2 during revision, especially Sections 2.2–2.5.
Our construction extends this method to as many as three unknown
eligible prime labels via finite support compression and an exact
rational tail certificate. We claim these as project contributions,
not priority over other literature.

Other related literature checked includes the factor-chain and sieve literature,
Fletcher–Nielsen–Ochem, *Sieve methods for odd perfect numbers*,
and Yamada's work on fixed exponent sets. The recent preliminary
preprint of R. Nazarov, *On the Number of Prime Divisors with High
Even Exponents in Odd Perfect Numbers*, 15 Dec 2026,
DOI [10.5281/zenodo.25257677](https://doi.org/10.5281/zenodo.25257677),
[aiXiv listing](https://aixiv.online/abs/2612.05849), explicitly
reports stronger results (H>=6 for 3-free OPNs, H>=7 if coprime
to 15, H>=3 for f=2,4,6) using smooth-value product bounds,
closure and valuation arguments. The author's consolidated replay
and independent review remain outstanding. Both Zenodo record and
linked PDF could not be retrieved in this session; the listing and
abstract were accessible. No audit of Nazarov's proof or code is
claimed. The present H>=3 3-free proposition is an independent
weaker result and is not a priority claim. Singh remains external.

Next M7b work: try the same weighted-product bound with 3 present
and limited irregular counts, combine exact forced factor chains
with the 3-adic budget, and independently replay Nazarov if the
proof and supplements become accessible. Do not treat R<=6 as
proved or proceed to M7c/M8 before the editor's review.

## 9. Reproduction

    python -m sigmagraph.restricted_h2_refined
    python -m pytest tests/test_restricted_h2_refined.py -q
    python -m pytest -q

The exact finite arithmetic was also checked locally in a standalone
Python calculation before implementation, using both SymPy and trial
division. At the independently reviewed head df74a3a, the referee
ran the full suite on Python 3.13: 1,211 passed, one skipped, no
failures. The referee's separate attachment had 30 passing tests.
The author checked [CI run 51941770235](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51941770235)
on the same head: 1,211 passed, one skipped, no failures on each
of Python 3.10 and 3.12. The attached tests are incorporated with
disclosed adaptations in the [author response](m7b-2-referee-response.md).
The updated suite uses the same CI workflow.
