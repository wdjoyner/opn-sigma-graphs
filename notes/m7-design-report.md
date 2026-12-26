# M7 design report — Stage M7a (restrained case)

Status: revised after independent referee recommendation of minor revisions; not a nonexistence proof. Base:
`6980289c24aee76341eec2d2062eabd66670be4a` (merged PR #11). This stage preserves M0–M6.1
and does not implement M7b, M7c, or M8.

## 1. Sources and conventions

- P. Ochem and J. Zelinsky, *On odd perfect numbers with exactly one even exponent greater than 2*,
  [arXiv:2607.19746](https://arxiv.org/abs/2607.19746), v1,
  22 July 2026, particularly Lemmas 3–8 and Theorem 1.
- P. Ochem, [restrained OPN project and open questions](https://www.lirmm.fr/~ochem/opn/restrained/).
- M. Petrosian, *A capacity refinement of the Clayton and Hansen bounds
  for odd perfect numbers*, 2 December 2026,
  [doi:10.5281/zenodo.24730894](https://doi.org/10.5281/zenodo.24730894).
  The supplied 16-page manuscript is accessible; DOI was independently
  confirmed by the M6.1 referee. M7a uses the existing implementation,
  not a reconstruction from the numerical experiments in that manuscript.
- M. Bennett and A. Levin, [The Nagell–Ljunggren equation via Runge's
  method](https://arxiv.org/abs/1312.4037), Proposition 1.
  See also Y. Bugeaud and P. Mihăilescu, *On the Nagell–Ljunggren equation*,
  Math. Scand. 101 (2007), 177–183, [DOI](https://doi.org/10.7146/math.scand.a-15038),
  Theorem NL. Theorem 2 of that paper is a reduction for the unweighted
  equation, not by itself a statement of the coefficient-3 exclusion.
  For the latter use T. Nagell, *Des équations indéterminées
  x²+x+1=yⁿ et x²+x+1=3yⁿ*, Norsk Mat. Forenings Skr. ser. I no. 2,
  14 pp. (1920 in Bugeaud–Mihăilescu's bibliography, also cited as
  1921); P. Ribenboim, *My Numbers, My Friends*, result (3.4)(b);
  and M. A. Bennett and G. Walsh, *The Diophantine equation
  b²X⁴−dY²=1*, Proc. Amer. Math. Soc. 127 (1999), Theorem 1.2,
  [author copy](https://www.math.ubc.ca/~bennett/paper15.pdf).
- P. Ochem and M. Rao (2014), *On the number of prime factors of an odd
  perfect number*, Lemma 3; J. Zelinsky (2018), A48, Lemma 2.
- P. Nielsen (2015), *Odd perfect numbers, Diophantine equations, and upper
  bounds*: omega >= 10.
- S. Singh, [formalization of the restrained case](https://github.com/savirsingh/restrained-odd-perfect-numbers).
  Reports elimination of H=1 entirely. The independent referee inspected
  the repository's README, paper, final Lean statements and axiom report;
  no build or dependency audit was performed. The reported 630 native
  integer comparisons depend on the Lean compiler/runtime. This is a
  self-published, AI-assisted and unrefereed result, with no independent
  replication identified by the referee. We do not accept it as a premise.
  If established, the slice is empty for actual OPNs but remains a useful
  relaxation benchmark. No novelty claim is made.

Use companion-paper notation: p is the Euler prime, exponent e=1 mod 4;
X counts nonspecial primes of exact exponent 2; H counts nonspecial
primes of exponent >=4; A is the sum of all exceptional exponents, including the Euler exponent.
Thus omega = X+H+1 and Omega = 2X+A; in the H=1 slice A=q+e. In the H=1 slice let n be the
exceptional prime and q its even exponent. In the CH/Petrosian
implementation, ch:A is a different statistic, ch:S excludes 3, and
ch:T counts nonspecial high-exponent primes other than 3. In particular,
if n=3, ch:T=0 is consistent with H=1, not H=0.

## 2. Independently reconstructed arithmetic

Write F(s)=s²+s+1. For distinct odd primes s,r and a>=0:
if s=1 mod r, r divides sigma(s^a) exactly when r divides a+1;
otherwise r divides the sum exactly when ord_r(s) divides a+1.
This follows from the geometric sum modulo r. For s=r the sum is 1
modulo r. Hence even order cannot supply a target from an even exponent
(Lemma 4). When d=ord_r(s)>1 and r divides sigma(s^a), d divides a+1
and r divides sigma(s^(d-1)). More precisely, for distinct primes
s,r,t with s and r not dividing t-1, if ord_s(t) divides ord_r(t),
then r | sigma(t^a) implies s | sigma(t^a) (Lemma 5). This follows
by transitivity of divisibility of the orders into a+1. Also, if
a+1 divides b+1 then sigma(t^a) divides sigma(t^b).
The modular predicate in restricted.py does not evaluate enormous powers.

Every prime divisor r of F(s) is 3 or 1 mod 3; v_3(F(s)) is 1 when
s=1 mod 3 and zero otherwise. These elementary conditions are already
represented by M3. The following stronger facts use classical arithmetic.

1. F(s) cannot be a proper power of a prime for prime s: the classified
   positive solution x>1 of x²+x+1=y^t, t>1, is x=18, y=7, t=3
   (Nagell–Ljunggren, n=3; Theorem NL of Bugeaud–Mihăilescu).
   For F(s)=3r^t, t>=3, split by the prime divisors of t. If an odd
   prime ell divides t, set y=r^(t/ell) and use Nagell's exclusion of
   x²+x+1=3y^ell for x,y>1 and ell an odd prime (as reported in
   secondary references). Otherwise t is a power of two >=4. Put
   y=r^(t/4). Then x²+x+1=3y⁴ implies x=1 mod 3, so
   Z=(2x+1)/3 is a positive integer, and 4y⁴−3Z²=1. Bennett–Walsh
   Theorem 1.2 applies since b=2 and d=3 are squarefree integers >1.
   The solution (y,Z)=(1,1) exhausts the positive solutions, contrary
   to y>1. This closes the quartic case raised by the referee.
   For example, 313²+313+1=3*181² with both primes, so exponent two
   cannot be excluded. These are imported theorems, not proved by
   bounded scans. The author inspected Theorem NL, the statement and
   proof of Bugeaud–Mihăilescu Theorem 2, and Bennett–Walsh Theorem 1.2.
   Nagell's original paper remains uninspected; Ribenboim (3.4)(b)
   is a secondary statement of the full exclusion.
2. F(a)=r and F(b)=3r cannot occur for distinct odd primes a,b.
   Indeed a<r and b<2r, and r divides (b-a)(b+a+1).
   The nonzero even difference has absolute value <2r and cannot be a
   multiple of the odd prime r. The positive odd sum is <3r, so equals
   r. Then b=r-a-1=a², impossible. F is strictly increasing, so each
   prescribed value occurs at most once.

### Euler prime and exceptional prime (selected Lemmas 6–7)

Assume H=1. Suppose p=2 mod 3. Since p+1 divides sigma(p^e), 3
divides N. If n != 3, then 3 has exponent two; the Euler contribution
to 3 leaves at most one ordinary source of residue one. There are at
least eight ordinary primes (Nielsen). Hence at least seven ordinary
sources not of residue one, including 3. They cannot send to p, or to
3, and can send only to n or the possible single ordinary residue-one
target. At most two can send to that latter target, by its exponent-two
capacity. At least five would therefore have F(s) a power of n, which
contradicts the prime-power exclusion and injectivity. If n=3, the
only possible contributor to p is 3^q. Its order modulo p must be odd,
so 3 is a quadratic residue modulo p. But p=5 mod 12, giving
(3/p)=-1 by quadratic reciprocity. Thus p=1 mod 3 in both cases.

If 3 does not divide N, all ordinary primes are 2 mod 3. All their
targets must be p or n. If n were 2 mod 3, F(s) would always be a
power of p, giving at most one ordinary source, contrary to Nielsen.
Consequently n=1 mod 3 in this branch.

The full Ochem–Zelinsky Theorem 1 states n=3 and q>=23,000,000,000.
We do not independently reconstruct the large factor-chain exclusions
or sieve giving this threshold. The model explicitly assumes n=3;
the large lower bound is a separate opt-in literature premise.
No power 3^q is constructed. This does not reproduce the complete
restrained-case theorem from first principles. The introduction to
Ochem–Zelinsky also lists earlier restrictions q != 2 mod 3 and
q not in {4,6,10,12}; these are not encoded as new typed constraints
in M7a. In the unbounded witness family one can take arbitrarily
large multiples of six, so these exclusions on q alone do not
remove that family. This is not a witness for all restrictions
in the paper.

### Capacity lemma (Lemma 8)

In the n=3 branch split the X ordinary primes into O1 and O2, according
to residue 1 or 2 modulo 3, and put U=|O1|. If an ordinary source has
no ordinary target, F(s) is supported on {3,p}. Since v_3(F(s))<=1,
the two Diophantine exclusions above leave only p, 3p, 3p².
The first two cannot coexist for prime sources. Injectivity gives at
most two such sources overall. Every other source supplies at least
one valuation to O1. With Y denoting all ordinary-to-ordinary
residue-one valuation mass, we obtain

    Y >= X-2,    Y <= 2U,    U <= q.

The last inequality is from the exact 3-valuations. Thus

    X <= 2U+2 <= 2q+2,    q >= (omega-4)/2.

This is not a uniform bound on X in terms of H.

## 3. Typed implementation and exact certificate

The new model is a conditional subclass of the CH/Petrosian typed
model. It retains all types, columns, and base rows. A zero-sum equality
sets count, exponent mass and outgoing weights of absent types to zero,
using nonnegativity; incoming balance then forces zero inflow too.
This avoids phantom contributions from eliminated types. The unique
higher-exponent 3 class has total count one; ordinary 3 and all
other nonspecial higher classes are absent. The Euler residue-two
classes are absent by the preceding proof. No upper bound is introduced.
Nielsen's omega>=10 is included.

Add the row Y-X>=-2. For each residue-one ordinary target, add its
incoming balance, add nonnegativity of edges from all nonordinary
sources, and subtract its fixed exponent-mass equality. This yields
2U-X>=-2. Next add twice the incoming balance at every 3 type, twice
the nonnegativity of incoming edges from sources not in O1, and
subtract twice each O1 ordinary3 equality. This yields 2q-2U>=0.
The named multiplier dictionary checks the sum with the existing exact
rational verifier, for alternative partitions and tracked levels too.
The resulting objective is 2q-X with lower bound -2. All inequality
multipliers are nonnegative. The optional external exponent lower bound
is not used by this certificate.

After referee review, slice rows use restricted_opn_necessary_condition
and the optional bound uses imported_literature_result. The minimum-omega
row is conservatively marked as a slice row although its premise is
general. The optional imported premise is not attached to the other
slice rows. Model verification checks that a model declares the
necessary assumptions. Serialized verification defaults to rejecting any
nonzero multiplier on either new scope unless the caller explicitly
passes the required assumptions. The declarations must occur in both the
row hypotheses and the record assumptions. The slice certificate does
not require acceptance of the imported bound even if present in the
model. Existing scopes and the seven previously committed certificates
are unchanged. This is a scope gate, not a provenance/authenticity check.

## 4. Explicit limitation: unbounded X even at H=1

For the default typed partition use four active types q0 (ordinary
residue 11 mod 12), c (ordinary residue 7 mod 12), d (exceptional 3),
and E (Euler residue 1 mod 12). Here k is any even integer >=4.

| Type | Count | Exponent mass |
|---|---:|---:|
| q0 | k | 2k |
| c | k | 2k |
| d | 1 | k |
| E | 1 | 2k+1 |

The nonzero directed weights are c->c=k, c->d=k, q0->c=k,
q0->E=2k, E->q0=1, d->q0=2k-1, d->E=1. Ordinary-source
weights are primitive level 3, except c->d (nonprimitive);
E->q0 is primitive level 2; d's outgoing weights are residual.
CH auxiliary counts B=B1=C=C2=DSfresh=k, S=2k, T=0,
f=k, e=2k+1, g=0, O=7k+1, w=2k+2; all others zero.

Every abstract feasible point in this family has positive count in each positive-mass type.
The regression tests check exact feasibility, the homogeneous
difference between points at k and k+2, and arbitrarily large
integer sample parameters. In particular the same recession direction
persists with the imported q>=23 billion condition. The increment
in X is four and H remains one. The direction by itself has zero
exceptional counts but nonzero exceptional mass; this is a direction,
not a claim of a realizable prime-power configuration. The points
themselves have no phantom mass at zero counts.

These are aggregate feasible configurations only. They do not
assign distinct prime labels, enforce all actual factor chains,
abundancy, or realizability. For example a within-type c->c edge
can represent edges between distinct labels, never a prime self-loop.
No assertion is made that any such abstract point is an OPN.
This is an obstruction to the *specified relaxation* proving
X<=C1 H+C0, not a counterexample to that inequality for OPNs.

## 5. Regression arithmetic and subsequent stages

Small exact modular-sum tests check the divisibility predicate
independently. As a short factor-chain example, 5 cannot divide a
restrained OPN with n=3: Lemma 6 excludes 5 as Euler prime, and
5² forces 31, then 31² forces 331, then 331² forces 7.
The primes 31, 331 and 7 are all 3 mod 4, so none is Euler.
But sigma(3² 5² 7²)/(3² 5² 7²) = 7657/3675 > 2, a contradiction.
The three divisor-sum identities are regression-tested; the full
factor-tree search is not. Factorization identities from Petrosian show that
local image capacity is not simply a distinct-neighbor count:
F(521)=31²*283 and F(119747)=31*307*1506721. The largest Phi5 factors
of 24979 and 44491 coincide at 363731, so injectivity of that map
cannot be assumed. The square-full F(s) example listed on Ochem's project page
settles Question 9 of the arXiv version; it is not a counterexample
to a theorem or attributed solely to Ochem. The referee notes that at
least four people found the same example. The independent tests prove
primality by a recursive full n−1 factorization and modular witnesses
and check the product. There are five distinct prime factors, so the
two-prime square-full shape subsequently requested on the page is
not settled by this example.
These examples are not OPN realizations.

M7b should first distinguish 3 absent, 3 ordinary, and 3 exceptional.
The mod-3 identity implies U<=v3(N); when 3 is absent U=0,
and when 3 is ordinary U<=2. The n=3 capacity lemma does not
automatically generalize because additional exceptional targets
allow mixed-prime F(s) products. Neither the huge lower exponent
bound nor the exclusion of residue-two Euler primes is asserted
for H=2 without a new argument.

The referee suggests the following agenda (not new implemented rows).
Call an ordinary source regular if F(s) is supported entirely on 3,
the Euler prime and the exceptional nonspecial primes; otherwise it
sends a valuation unit to an ordinary residue-one target. Writing R
for the count of regular sources, the same counting argument gives
X <= 2U+R <= 2*v3(N)+R. A uniform bound R(H) may follow from S-unit
theory: in Q(zeta_3), both (s-zeta_3)/(s-zeta_3²) and
(zeta_3-zeta_3²)/(s-zeta_3²) are units outside prime ideals above the
allowed rational primes (include 3), and the first plus the second
is 1. The first ratio is injective in s. There are at most 2(H+2)
such prime ideals, so a uniform S-unit solution-count theorem would
give R(H) independent of exponent sizes. The exact source, hypotheses
and explicit constant must be checked in M7b before encoding a row.
This would bound X for 3 absent or ordinary but not when v3 is
unbounded; it does not establish a linear bound in H. For H=2 and
3 absent, if both exceptional primes are 2 mod 3, the Euler prime
must be 1 mod 3 (otherwise 3 divides p+1); every ordinary F(s) then
is a power of that Euler prime. By the prime-power exclusion and
injectivity there is at most one ordinary prime, contradicting omega>=10.
This short argument is recorded as a referee direction, not an M7b
implementation. The remaining H=2 branches need new work.

M7c should investigate exponent-four image targets and their
Phi3/Phi5 interactions, joint use of single-factor targets and
higher-multiplicity source classes, with the explicit unbounded
direction as a regression challenge. No assertion that exponent
four is impossible is made. No unproved premise is installed.
A uniform inequality remains open in this project. The companion toy LP already has the direction delta X=delta A=1, delta H=0; the four-type construction above exhibits a corresponding obstruction after the M6.1 refinements.

## 6. Reproduction and review

Run python -m pytest tests/test_restricted.py -q and python -m pytest -q.
The exact certificate is constructed deterministically by
restrained_capacity_problem(); verify using model.verify and
model.certificate_record / verify_certificate_record(record,
accepted_assumptions=(RESTRAINED_ASSUMPTION,)). Import the assumption
identifier from sigmagraph.certificates.
The GitHub Actions workflow covers Python 3.10 and 3.12.
No local full-repository run is claimed. See the referee packet.
