# M7b.3a — Small 3-adic valuations: exact factor chains and disjoint abundance

Date: 26 December 2026. Editor: David Joyner. Mathematical/programming
author: ChatGPT. Base: merged PR #14, e1e1d8f8571229e110f8cba834c998a6bf4f0d0d.
Proposed first independently reviewable increment of M7b.3. No M7c or M8.

## 1. Results and scope

Use the notation of companion Draft 2 and M7b.1: H is the number of
nonspecial prime exponents >=4, X counts nonspecial exponent-two
primes, U counts the ordinary primes 1 mod 3, f=v3(N), E2 indicates
an Euler prime p=2 mod 3, and k counts the nonordinary primes
1 mod 3. In particular, 3 itself is never eligible. Throughout H=2.

* f=4: independently reconstructed computer-assisted exclusion of the
  entire branch. This uses Euler form, Nielsen's omega>=10 and the
  classical k<=1 regular-source exclusions from M7b.1. The search
  is over finite small prime labels, not bounded exceptional exponents.
* f=2: k>=2 already follows from M7b.1. New forced nonordinary
  label restrictions in Section 5. Neither k=2 nor k=3 is fully excluded.
* f=6: k=0 excluded by a short factor chain; new necessary label
  restrictions for k=1 and k=2 in Section 5. Neither of those
  remaining slices is fully excluded.
* A regular-source tail estimate valid when 3 is present, not yet a
  uniform abundance contradiction for f=2 or f=6.

These are project results proposed for review, not a claim of publication
priority. No Nazarov result or unreviewed external computation is a premise.

## 2. Arithmetic prerequisites and exact 3-budget

Put F(s)=s^2+s+1 and I(p^a)=sigma(p^a)/p^a. Odd closure and exact
incoming valuations follow from sigma(N)=2N. For ordinary s,
every non-3 factor of F(s) is 1 mod 3; v3(F(s)) is 1 precisely
when s=1 mod 3 and otherwise 0. LTE gives the full budget

    f = U + sum_{high r != 3, r=1 mod 3} v3(a_r+1)
          + v3(e+1) + E2*v3(p+1).

For nonspecial r=2 mod 3 the odd geometric sum is 1 mod 3.
For the Euler source p+1 divides its divisor sum, and LTE for
p^2 gives the extra v3(p+1) term if p=2 mod 3. In particular
U+E2<=f. This does not bound the other prime exponents.

A regular ordinary source has all its F(s) factors in 3 and the
eligible nonordinary set Q. Each irregular source sends at least one
unit to an ordinary residue-one target, whose total capacity is 2U.
Consequently X<=2U+R. From the reviewed M7b.1 classical
exclusions, R=0 for k=0 and R<=2 for k=1 (the only possible
values for the latter are q,3q,3q^2, and q and 3q cannot both occur
at prime sources). We reuse these results, not reprove the original
Nagell theorem. By Nielsen, X=omega-3>=7. For k>=2 no small
uniform source-count bound is assumed.

The forced initial factorizations are exact:
sigma(3^2)=13, sigma(3^4)=11^2, sigma(3^6)=1093.

## 3. Complete f=4 reduction

Here 3 is high and 11 must divide N. As 11=3 mod 4 it cannot be
Euler. If ordinary, F(11)=7*19 forces both 7 and 19. Both are
3 mod 4 and have exponent at least two. Thus

    I(3^4) I(11^2) I(7^2) I(19^2) = 127/63 > 2,

impossible by multiplicativity and monotonicity of local abundancy.
So 11 is the other high nonspecial prime. There is only one possible
eligible nonordinary prime: the Euler prime. If it is residue two,
k=0, U<=3, and X<=2U<=6 contradicts Nielsen. Therefore k=1,
p=1 mod 12, U<=4, and 7<=X<=2U+2<=10.

In particular 5 cannot be Euler or high. If ordinary, the minimum
product is I(3^4)I(11^4)I(5^2)=99851/49005>2.
Thus 5 is absent. Prime 7, if present, must be ordinary; F(7)=3*19
forces 19 (ordinary, since the two high slots are occupied and 19
cannot be Euler). Its minimum product is

    I(3^4)I(11^4)I(7^2)I(19^2)=2045335/1013859>2.

Thus 7 is absent. In particular 13 cannot be Euler, since
13+1 forces 7. Also 3 does not divide a_11+1, since otherwise
F(11) divides sigma(11^a_11) and forces 7. These latter statements
are consequences, not extra assumptions of the search.

The exact budget in this branch simplifies to
4=U+v3(e+1). We use the relaxation U<=4, permitting all
unknown Euler exponents and not assuming any congruence class
beyond Euler form. The proof below does not require the stronger
exact constraint at every node.

## 4. Exhaustive exact f=4 label search

### Coverage

Fix L=1000. Start with 3 and 11 high, 5 and 7 absent, and an
incoming counter containing two units at 11 from sigma(3^4).
Process primes 13<=s<=L in increasing order. Branch on the status
of each: absent, ordinary (exponent 2), Euler (exponent arbitrary).
The Euler choice requires s=1 mod 12 and no previously chosen Euler
prime. A forced label cannot be absent. At ordinary s factor F(s)
exactly and add all its valuations to the counter; at Euler s add
the odd prime factors of s+1 with multiplicity, because s+1 divides
sigma(s^e) for odd e. No divisor sum for high 11 or an unknown Euler
exponent is enumerated. Missing valuations merely relax the search.
Each hypothetical OPN determines a branch, since the preceding
reduction proves these are the only statuses.

Each node has assigned ordinary labels O, Euler label P (empty or
singleton), assigned absent labels A, and pending labels W: the
distinct positive incoming labels not assigned and not 3 or 11.
Pending labels are allowed to exceed L. All assigned and pending
labels are disjoint sets. The following pruning tests are necessary:

1. U_assigned<=4, |O|<=10, |P|<=1. No counter entry at A.
   No ordinary label has known incoming valuation >2.
2. |O|+|P|+|W|<=11, because there are at most 10 ordinary
   and one Euler label outside 3,11. At most one pending
   residue-one label can be Euler if P is empty, so
   U_assigned+|{q in W:q=1 mod 3}|-1_{P empty}<=4.
   Subtracting one even when the Euler choice is impossible
   is only a relaxation.
3. Exact lower bound: multiply I(3^4)I(11^4), I(q^2) for q in O,
   I(p) if P is known, and I(q^2) for q in W except that
   I(q) is used for a pending q=1 mod 12 when P is empty.
   Allowing several pending labels the Euler minimum weakens
   the lower bound. Monotonicity of abundancy proves this product
   is <=I(N). A product >2 is a contradiction.
4. Exact upper bound: multiply I(3^4)*(11/10), I(q^2) for q in O,
   and p/(p-1) if P is known. Let M=11-|O|-|P|. Multiply
   additionally t/(t-1) over the first M distinct unprocessed
   prime labels t, starting at the next prime to be assigned
   (or the first prime >L at a terminal node).
   Since I(t^a)<t/(t-1) for all finite a, and t/(t-1) decreases
   with t, these factors dominate any choice of at most M distinct
   remaining labels. Inserting extra factors if there are fewer
   than M only increases the bound. Pending large primes are not
   multiplied separately here: they compete for the SAME slots.
   Similarly an unknown Euler prime consumes one slot, not a
   separate additional abundancy factor. Known ordinary labels,
   known Euler label and the two high labels are never duplicated.
   A product <2 is a contradiction.

All comparisons are strict; equality is never pruned. The last test
covers arbitrarily large labels and arbitrarily large exceptional
exponents. It is not a claim that all small primes can be realized
simultaneously. The uniform count X<=10 is load-bearing.
There is no truncation of an unbounded product without a bound on
the number of factors. The proof requires neither an upper bound
on N nor a numerical LP optimum.

### Replay

The DFS uses deterministic trial division (multiplicity retained)
and fractions.Fraction. At L=1000 it visits 1,649 nodes, with the
following terminal reasons (the first applicable test in code):

| terminal reason | count |
|---|---:|
| known or pending count/budget | 314 |
| forced label absent | 475 |
| ordinary incoming capacity >2 | 0 |
| lower product >2 | 5 |
| upper product <2 | 73 |
| unresolved leaf | 0 |

Total terminal nodes 867. The remaining 782 nodes branch.
The JSON summary stores the exact lower comparisons and counts;
the verifier regenerates the tree rather than trusting its summary.
An alternative standalone Python replay used L=1500, omitted the
pending factors from the lower product, and also closed (1,714
nodes, no survivors). The repository regression independently uses
SymPy factorization, an iterative stack, the larger cutoff and
the weaker lower bound. The cutoff L=200 diagnostic with the
author's search has two unresolved leaves; it is not a proof
at that cutoff. No proof relies on the search being efficient.

The independent referee reproduced the 1,649-node tree exactly at
L=500,1000,1500,2000, and found 32, 2 and 1 unresolved leaves at
L=100,200,300 respectively. In a separate sensitivity experiment,
the referee relaxed (U cap, total ordinary/Euler slots) from (4,11)
to (5,12) and (6,13); both relaxed searches still closed. At (8,16)
37 leaves survived. These are referee-reported exact arithmetic
sensitivity results, not additional installed certificates; the pinned
proof still uses (4,11) and L=1000, with its original imported premises.

Thus H=2 and f=4 are incompatible, conditional on the reviewed
classical and Nielsen premises. No claim for H>2 is made.

## 5. Forced chains for f=2 and f=6

### f=2

The exact initial label is 13. If it is ordinary, F(13)=3*61
forces 61. If 61 is ordinary, F(61)=3*13*97 forces 97.
All three labels are 1 mod 3 and U<=2. Therefore at least
one of {13,61,97} must be nonordinary. If E2=1 then U<=1,
so at least one of {13,61} must be nonordinary (in fact high,
since Euler is residue two). If 13 and 61 are both ordinary,
U=2, E2=0, and 97 must be nonordinary; the entire other-source
3-adic budget vanishes, and the incoming capacity of 13 is
filled by 3 and 61. If 13 is Euler, 13+1 forces 7; 5 cannot
also divide N, since even the minimum product
I(3^2)I(5)I(7^2)>2. If 7 and 19 are ordinary in this branch,
F(7)=3*19 and F(19)=3*127 force 127 to be high (U already
equals 2 and 127 cannot be Euler). These are necessary
restrictions; none proves the remaining k=2 or k=3 impossible.

### f=6

Write B={1093,398581,1621,32668561}. Direct factorization gives

    F(1093)     = 3*398581
    F(398581)   = 3*1621*32668561
    F(1621)     = 3*7*13*9631
    F(32668561) = 3*7*13*1693*2309087647.

All listed non-3 labels are distinct where required and 1 mod 3.
In the k=0 slice every such label must be ordinary. Closure from
1093 through 398581 and 1621 forces the seven residue-one labels
B union {7,13,9631}. Then U>=7 contradicts f=6 (even without
the Euler contribution). This is an elementary complete exclusion
of k=0, requiring neither Nielsen nor classical prime-power results.

For k=1, suppose 1093 and 398581 are both ordinary. Then all of
B are present. If 32668561 is ordinary, eight distinct residue-one
labels are forced, namely B union {7,13,1693,2309087647}.
At most one is nonordinary, so U>=7, impossible. Hence 32668561
must be the unique eligible nonordinary prime. In particular 1621
is ordinary and forces 7,13,9631. This gives seven labels, so U>=6;
the budget U+E2<=6 implies E2=0. Thus the unique eligible prime
32668561 must be Euler. But 19 divides 32668561+1, and is a
new residue-one label, necessarily ordinary, giving U>=7 again.
Therefore at least one of {1093,398581} is nonordinary:
1093 is forced, and if ordinary then 398581 is forced.

For all k<=2, assuming all four labels of B ordinary forces nine
distinct residue-one labels (the union of the two expanded sets).
Even with two nonordinary labels, U>=7. Starting with 1093
and following the same chain shows at least one label of B must
be nonordinary. This weaker statement also applies without
fixing k. For k=2 both the Euler prime and the other high
prime must be 1 mod 3. These are partial restrictions,
not complete k=1 or k=2 exclusions.

A numerical or finite exploratory search for f=6,k=1 with L=200
was not closed; its incomplete branch list is not promoted to a
certificate or installed in the model.

## 6. Analytic tail when 3 is present

For any fixed Q={q_1,...,q_k}, k<=3, every regular ordinary s>=5
has F(s)=3^epsilon product(q_i^a_i), epsilon in {0,1},
d=sum a_i>=1. The map s to (epsilon,a_1,...,a_k) is injective
because F is strictly increasing. As in M7b.2, all q_i>=7 and
(1/s+1/s^2)*sqrt(F(s))<2. Thus for s>L and d<=D the
summand is <=(L+1)/L^2; for d>D it is <2*(2/5)^d.
There are at most TWO sources per exponent vector, even if
only one residue case is actually allowed. Summing both
geometric tails therefore gives the rational upper bound
2*T_k(L,D), with T_k defined in M7b.2. For k=0 there
are no regular sources. Whenever 2*T_k<1, the regular tail
product is at most 1/(1-2*T_k). The bounds at (2000,9) for
the sum are 7277663/750000000, 13991083/225000000,
366052417/1350000000 respectively.

The finite prefix can be evaluated for specified Q by checking
smoothness of F(s)/3^epsilon. It must exclude every known
nonordinary label (and handle 3 separately). In compressing Q
for a uniform bound, replacing a label may change the allowed
ordinary prefix; one must track the original/padded status or use
an explicitly one-sided relaxation. In particular the M7b.2
compression that permits overlap cannot be described as a
disjointness proof. The present f=4 exclusion instead uses the
distinct-label slot envelope. We do not yet have a uniform
disjoint compressed-support maximum that closes f=2 or f=6.
The analytic estimate controls a product, not the number of
regular sources and not the irregular-source product.

## 7. Typed model and certificates

New optional module sigmagraph.restricted_h2_small_v3 retains all
M7b.2 variables, rows and APIs. build_small_v3_model(f,eligible_count=...)
adds exact mass of prime 3, exactly its outgoing valuation to
types admitting the forced label, zero other outgoing valuation,
and a positive target-count lower bound. Coarse types are not
individual prime labels; these are necessary aggregate rows.

The nonordinary-chain rows sum the UNION of nonordinary types
admitting any of the relevant labels (one coefficient per type).
That sum dominates the actual count of the distinct listed
nonordinary labels even for coarse partitions. The f=2 Euler
residue-two cut subtracts E2. The f=6 k=1 row uses the two-label
set; other f=6 slices use B. Exact f=4 and f=6,k=0 exclusions
install 0>=1 only after the relevant arithmetic check. The
resulting single-row dual certificate records an independent
arithmetic theorem, not a contradiction derived from old LP rows.

The serialized certificate gate checks the exact f and k metadata
and case. The f=4 theorem also requires explicit acceptance of
Nielsen, the classical exclusions and the arithmetic proof;
the f=6,k=0 theorem requires acceptance of its arithmetic proof.
Unknown row names and inappropriate case/tag combinations are
rejected. Existing M7b scopes remain unchanged. Metadata checking
is not cryptographic authentication, and the arithmetic checker
alone does not establish the mathematical coverage lemma.

## 8. Literature and remaining work

Ochem–Zelinsky, [arXiv:2607.19746v1](https://arxiv.org/html/2607.19746v1),
Sections 1–4: reviewed the original introduction, Lemmas 3–6,
factor-tree method and the prior M7b reports. Their H=1 theorem is
not transferred to H=2. Section 2 is the precedent for the
smooth-value infinite product. Section 3, in particular, is the direct
method precedent for the f=4 finite factor-tree and abundancy pruning:
Ochem–Zelinsky treat 3^2 with H=1 using factor trees and the XS/F
pruning tests. Our f=4 proof uses that general method in the H=2
setting, exploiting the two fixed high labels and the small ordinary-
source count, with a disjoint upper envelope for remaining labels.
It is not a transfer of their H=1 theorem.
The factor-tree pruning by local abundance and excess valuation
also has precedent in Fletcher–Nielsen–Ochem,
[Sieve methods for odd perfect numbers](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf)
and [Ochem–Rao](https://www.lirmm.fr/~ochem/opn/).
Clayton–Hansen, [Integers 23 (2023), A79](https://arxiv.org/abs/2303.11974),
and Petrosian, [DOI 10.5281/zenodo.24730894](https://doi.org/10.5281/zenodo.24730894),
supply the prior typed capacity framework. Consulted the accepted
M6.1 reconstruction and relevant original CH abstract;
Petrosian's direct DOI was inaccessible in this session.
Neither CH's global Omega bound nor Petrosian's K+ row is needed
for the arithmetic contradictions here, and both remain intact.

Nazarov, *On the Number of Prime Divisors with High Even Exponents
in Odd Perfect Numbers*, 15 Dec 2026,
[DOI 10.5281/zenodo.25257677](https://doi.org/10.5281/zenodo.25257677),
[aiXiv 2612.05849](https://aixiv.online/abs/2612.05849), reports
H>=3 for f=2,4,6. DOI, record and API attempts failed; the abstract
and author summary were accessible. Neither full manuscript nor
computational supplements were obtained or replayed. The f=4
proof here was independently reconstructed from elementary closure,
M7b.1 and exact enumeration; do not claim a stronger or novel
literature result without reviewing Nazarov. No Nazarov premise.

Next M7b.3 increment: exploit the forced nonordinary labels
to shrink the possible Q for f=2 and f=6, split Euler residue,
combine the finite irregular capacity with disjoint regular-prefix
and analytic-tail bounds, and test whether those branches close.
The unrestricted exceptional-3 model remains an unbounded
relaxation as previously shown; imposing fixed f is a separate
arithmetic hypothesis. Do not begin M7c or M8.

## 9. Reproduction and limitations

    python -m sigmagraph.restricted_h2_small_v3
    python -m pytest tests/test_restricted_h2_small_v3.py -q
    python -m pytest -q

Local repository clone failed (DNS/network); standalone exact
arithmetic search and alternate search were executed locally.
The integrated suite is submitted to the unchanged Python 3.10/3.12
CI workflow; do not infer its result from the standalone replay.
The relevant portions of the two long TeX drafts, README, roadmap,
M7b reports, source modules, verifier and referee tests were
examined; this is not a fresh line-by-line audit of the entire
repository. See referee packet for independent coverage review.
