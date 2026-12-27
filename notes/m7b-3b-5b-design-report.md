# M7b.3b.5b — Euler-97 exclusion, Case C k=3

26 December 2026. Editor: David Joyner. Mathematical/programming
author: ChatGPT. Base: merged PR #21, 8891e772a3edf9ebd61811896f936fba282768f5.
Proposed for independent referee review.

## 1. Scope and theorem

Assume the reviewed M7b.3b.5a residual Case C k=3 disjunction,
with H=2, v3(N)=2, 5 absent, 7 present and three nonordinary
labels all residue one modulo 3. The earlier theorem is an
explicit premise of the new arithmetic verifier, including its
own earlier imports. For clarity, the five premises inherited
from M7b.3b.5a are:

1. Nielsen (2015): omega(N) >= 10.
2. M7a: the reviewed classical prime-power exclusions.
3. M7b.3b: the exact f=2 branch exclusions.
4. M7b.3b.2: the exact Euler-5 exclusion.
5. M7b.3b.3: the Case C label reduction.

Acceptance of M7b.3b.5a includes these premises; the new
verifier's single explicit premise is unchanged. Neither that
reduction nor its imports were independently re-proved in the
present review. No additional literature theorem is invoked.

**Proposed theorem:** the Euler prime cannot be 97.

The earlier increment excluded 97 with either 19 or127 high.
The residual p=97 branch has high labels 7 and s, where s is
a prime 1 mod3 distinct from 7,19,97,127. In particular the
Euler exponent e is 1 mod4; the high exponents are even >=4.
Here we exclude s=13 and61 by two fixed-support searches,
and all other s by a uniform envelope and a finite disjunction.

No upper bound on any high exponent or possible prime label
is assumed. Neither a complete Case C exclusion nor the
conclusion H=2 implies v3(N)>=8 is asserted.

## 2. Special supports s=13 and61

Use the same fixed-support proof as Section 4 of the independently
reviewed M7b.3b.5a design report. Write F(t)=t^2+t+1 and
I(q^a)=sigma(q^a)/q^a. Q={7,97,s}. The code represents
absent, Euler, ordinary and high labels by 0,1,2,4 (the minimum
exponents). Initially 3 is ordinary, 5 absent, 7 high, 97 Euler
and s high. The forced incoming counter starts with 13 once
from F(3)=13, and 7 twice from 98=2*7^2 dividing sigma(97^e).
No F(7) is assumed, since 7 is high.

The exact 3-adic budget bounds the number U of ordinary
residue-one labels by two. Scan ordinary/absent assignments
of primes >=11 through 500, omitting Q and already assigned
labels. Expand any pending ordinary residue-one label outside
the cutoff. If both ordinary residue-one slots are occupied
by assigned or pending labels, stripping all allowed factors
from F(t) must leave 1; any larger cofactor contradicts
closure. Otherwise factor completely by exact trial division.

Prune for excess U or incoming v3, incoming to an absent
label, excess incoming valuation at an ordinary label, the
smoothness contradiction, or a strict minimum abundance
product >2. For an upper bound, let O be the assigned ordinary
residue-one labels and c(q) their known incoming valuations.
There are at most 2-|O| further ordinary residue-one sources
and 4-sum_(q in O)c(q) irregular residue-two sources. The
latter consume at least one unit of ordinary-target capacity.
Pad with the smallest distinct unassigned primes, using
q/(q-1), and multiply by the assigned ordinary factors and
upper nonordinary factors. Call the result A. The unprocessed
regular residue-two sources have F(t) supported on Q and
are bounded by 1/(1-T), as in Section 3 below. Remove an
assigned prefix solution from T, but never shorten the
infinite tail. Close only if 0<=T<1 and A<2(1-T). Preserve
any other terminal leaf as unresolved.

The two fixed-support replays visit 29 and 23 nodes,
respectively, with no unresolved leaves. Both have empty
admissible degree-16 prefixes. The rational tails, terminal
counts and SHA-256 transcript digests are pinned in the record.

## 3. All other s: capacity and exact coverage

If s is neither 13 nor61, both are ordinary, since 13 divides
F(3) and 61 divides F(13). In particular

    F(3)=13, F(13)=3*61, F(61)=3*13*97.

Consequently U=2, ordinary 13 has already received two incoming
units and ordinary 61 one. All other ordinary primes are
residue two modulo3 and >=11 (5 absent). Every such source t
has non-3 targets in Q union {13,61}, with no target13 and
at most one incoming unit at 61 across all such sources.
Partition these sources into regular (F(t) supported on Q)
and irregular (F(t) divisible by61). There is at most one
irregular source, and v61(F(t))=1 for it. Contributions of
the high or Euler components, if any, only reduce the remaining
capacity; they need not be determined.

The base upper factor, excluding s and all these remaining
ordinary sources, is

    K = I(3^2) I(13^2) I(61^2) (7/6)(97/96)
      = 65863/35136.

Take L=1000. Include every eligible s<=L in a finite candidate
set. For every prime t<=L with t>=11 and t=2 mod3, factor
F(t) exactly. Discard the seed if 13 divides F(t), if
v61(F(t))>1, or if it has more than one distinct prime factor
outside {7,97,61}. These possibilities violate the capacity
or the support constraint for every s under consideration.
If a unique outside factor remains, it must be s. Include it
if eligible; otherwise the seed cannot occur. If no outside
factor remains, retain a free seed (one not constraining s).
There are no free seeds at L=1000. There are 39 compatible
seed rows, two of which have v61=1, and the union with the
small eligible s gives 109 distinct candidates (maximum 830833).
There are 74 candidates <=L and 35 above it.

This proves an exhaustive disjunction: s belongs to this list,
or s>L and every other ordinary prime t exceeds L.
It is not a claim that s<=L, nor an exhaustive upper bound
on prime labels. The code explicitly refuses to close the
all-large complement using this argument if any free seed
is found. A diagnostic weaker search retains unresolved cases.
The independent referee found no free seed below 20000 either.
No actual seed through L=1000 exercises the free-seed or v61>=2
rejection branches. The committed independent tests therefore
retain synthetic F(11) substitutions: 7*97 (free regular),
61*7 (free irregular), 61^2*1009 (rejected) and 61*1009
(accepted). These test both the unresolved all-large flag and
lowering the finite-candidate irregular floor. They are software
regressions, not asserted arithmetic values of F(11).

## 4. Regular-source envelope

Put z_t=(t+1)/t^2 for t>=m, so I(t^2)=1+z_t and

    z_t sqrt(F(t)) < ((t+1)/t)^2 <= ((m+1)/m)^2 = C_m.

For fixed Q, F(t)=prod_(q in Q)q^a_q, with nonnegative
exponents and nonzero total degree. Each vector has at most
one positive t. Let B=10^6 and x_q=(isqrt(floor(B^2/q))+1)/B,
which strictly exceeds 1/sqrt(q) and is less than 1.
For degree D=16 enumerate the entire prefix by exact
quadratic discriminants, retaining t>=m, t=5 mod6 and
t not divisible by5. The threshold excludes absent 5
and the latter filter excludes composite proper multiples
of 5; other composites may be retained conservatively.
The tail sum of z_t is bounded by

    T_tail = C_m [ prod_(q in Q)(1-x_q)^(-1)
                  - sum_(sum a_q<=D) prod x_q^a_q ].

The prefix has 968 nonzero vectors for three labels and
152 for two labels. For a finite actual collection with
sum z_t<=T<1, the product of (1+z_t) is <=1/(1-T),
by bounding each elementary symmetric sum of degree d
by T^d. Prefix solutions may alternatively be multiplied
as exact abundance upper factors and the tail bounded
separately. The vector sum covers every degree >D and
requires no bound on the exponents of N.

## 5. Finite candidates

For each of the 109 candidates s, set Q=(7,97,s) and m=11.
Let q_s be the minimum of the first prime >L (1009),
all compatible irregular seed labels for this s, and any
free irregular seeds. Any actual irregular source must
be >=q_s. Monotonicity of I(t^2) bounds its factor by
I(q_s^2); this factor can be used even when no irregular
source exists. In particular s=37 has q_s=47, and
s=1087 has q_s=257. Other rows have q_s=1009.

Use the exact product over admissible regular prefix solutions,
including any allowed composite solutions conservatively. Set

    A_s = K * s/(s-1) * I(q_s^2) *
          prod_(t in regular prefix) I(t^2).

The classes (assigned, irregular, regular prefix, regular
tail) of actual sources are disjoint. For each candidate
the replay verifies 0<=T_tail<1 and A_s<2(1-T_tail).
All 109 close. The largest ratio A_s/(1-T_tail) occurs
at s=307 and is approximately 1.9997577717, strictly
less than 1.9998. This decimal is descriptive only;
the proof tests strict rational inequalities, not floating
point approximations. The complete candidate rows can be
reconstructed using finite_rows(*seed_data(1000),1000,16,10**6).
The record pins their exact deterministic SHA-256 digest.

The referee identified the source of the tightest bound:
F(17)=307, so 17 is a regular prefix source for s=307. Its
exact finite factor A_s is 2108676562448239/1054466205003648;
the tail is approximately 2.0e-7 and the strict margin
2(1-T_tail)-A_s is approximately 2.42e-4. At the pinned
D=16 and grid, an irregular floor of 907 closes this row,
whereas 887 fails; hence 907 is the minimum prime floor
for this particular envelope (no prime lies between them).
The production floor 1009 is not excessively conservative.
At the production floor and grid, D=8 gives an upper ratio
approximately 2.00073, so D must exceed 8 for this row under
the stated envelope. We do not claim D=16 is the least
successful degree. These sensitivity statements concern the
chosen bounds, not mathematical restrictions on actual labels.

## 6. All-large complement

Here s>=m=1009 and every nonfixed ordinary residue-two
label t>=m. The finite factor is bounded by

    A = K * m/(m-1) * I(m^2)
      = 3196209073/1701706752.

For the regular sources with no s in F(t), use the
two-variable prefix/tail formula of Section 4 with
Q=(7,97) and minimum m. The admissible prefix is empty.
Write T0 for its tail (in general add the prefix z_t).
For the sources with a positive s exponent, use x=x_7,
y=x_97 and z=x_m, and sum *all* vectors with positive
third exponent, not just the tail:

    T1 = C_m * z/[(1-x)(1-y)(1-z)].

Indeed s>=m implies 1/sqrt(s)<=1/sqrt(m)<z.
Each vector describes at most one source for the actual
fixed s. The sum is a uniform bound, not a count of
sources simultaneously realized by different s.

With T=T0+T1 the exact record verifies 0<=T<1 and
A<2(1-T), with A/(1-T) approximately 1.9944697888.
The entire unbounded complement is excluded. Thus no
remaining Euler-97 case survives.

Parameter sensitivity: the independent replay leaves this
complement open at L=900, with ratio approximately 2.00196,
even though all the finite rows at that cutoff close. At
L=800, both the all-large complement and the s=307 row
remain open. Thus L=1000 is a reasonably tight successful
choice for this proof, not a claimed minimal cutoff. The
weaker-run tests require explicit reporting of unresolved
finite rows, the all-large complement and special-search leaves.

## 7. Reproducibility and scope

The pinned record includes the 109 candidates, 39 seed
rows, free seeds, exact all-large A,T, finite-row digest,
two special-support tails/counts/transcript digests, and
an explicit unresolved list (empty for pinned parameters).
It records complete_euler97=true and complete_case_c=false.
The verifier requires explicit acceptance of the reviewed
M7b.3b.5a residual disjunction, independently pins the
production parameters and special/excluded labels, and
regenerates the exact canonical JSON. It is a replay
gate, not authentication of a theorem or its premises.
A weak-parameter run retains unresolved leaves; it is
not accepted as an exclusion.

Local standalone Python 3.13.5: 9 author tests passed.
The module uses exact standard-library integer/rational
arithmetic; tests use SymPy for an independent seed
factorization check. The source, test and record Git
blob hashes match the locally tested files. The author
container lacks a usable repository clone; full integrated
suite was not run locally by the author. The independent referee
reproduced the exact 109 rows, both special search transcripts,
the all-large envelope and canonical JSON. The referee reported
1826 passed, 1 skipped, 0 failed on each of Python 3.10.20,
3.12.3 and 3.13.18, including the 73 independent tests.
GitHub Actions run 52033551320 completed successfully on
Python 3.10 and 3.12 for reviewed head
a7799265b76739cfd4109210ccbe1c6eb0abb4b7.
The independent tests are committed unchanged, with their Git
blob hash checked against the supplied attachment. These include
synthetic capacity regressions and weaker-parameter checks
covering omitted unresolved finite rows, special leaves and
incorrect finite tail pruning. The production code and canonical
arithmetic record are unchanged by review. The revised-head
integrated CI is distinct from the reviewed-head result.
See [referee response](m7b-3b-5b-referee-response.md).

    python -m sigmagraph.restricted_h2_case_c_euler97
    python -m pytest tests/test_restricted_h2_case_c_euler97.py -q
    python -m pytest -q

## 8. Remaining research

Pending independent review, the residual Case C k=3
disjunction is now:

* p=13: at least one high label in {7,19,127}, other high
  unknown.
* p outside {13,61,97}: one of six high pairs
  {(13,7),(13,19),(13,127),(61,7),(61,19),(97,7)},
  Euler label unknown.

Euler 61 was excluded in M7b.3b.5a and Euler 97 here.
The next research increment should investigate Euler 13.
No new typed row, no change to prior APIs, no Nazarov or
Singh import, and no work on M7b.4/M7c/M8.
