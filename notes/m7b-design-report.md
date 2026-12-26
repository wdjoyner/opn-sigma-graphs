# M7b.1 design report: fixed H, S-unit bounds, and H=2

Date: 2026-12-26. Author: ChatGPT. Editor: David Joyner.
Status: proposed for independent mathematical and software review. This is the first independently reviewable M7b substage, not M7c or M8. No nonexistence claim.

## 1. Notation and assumptions

Let N be an odd perfect number, p its Euler prime of exponent e = 1 mod 4, H the number of nonspecial primes of exponent at least four, X the number of nonspecial primes of exponent exactly two (including 3 if applicable), A the sum of exponents of the H exceptional nonspecial primes and the Euler prime, and U the number of ordinary primes congruent to 1 mod 3. Thus omega = X+H+1, Omega = 2X+A. Write f=v_3(N), and E2=1 if p=2 mod 3, otherwise 0. In particular the Clayton–Hansen aggregates ch:S, ch:T and ch:A are NOT X, H and A: the first two omit 3 and the third counts a source class.

The arithmetic below uses exact odd incoming valuation balance from sigma(N)=2N, Euler's form, and omega >= 10 (Nielsen). Classical prime-power results are explicitly imported. The S-unit theorem is separately imported. No assumed exponent upper bound, formalized restrained-case theorem, conjectural row, or numerical optimization is used.

## 2. Regular sources and the capacity lemma

Put F(s)=s^2+s+1. For odd primes s, F(s)>3; every prime divisor r other than 3 has ord_r(s)=3 and hence r=1 mod 3. Indeed r cannot divide s, and if s=1 mod r then r divides 3. The valuation at 3 is precisely 1 when s=1 mod 3 and 0 otherwise (substitute s=1+3t).

Call an ordinary source regular when all factors of F(s) are among 3 and the nonordinary primes; denote their count by R. The remaining sources each contribute at least one unit to an ordinary residue-one target. Let Y be the sum of those ordinary-to-ordinary-residue-one valuations, counting all ordinary sources, including 3. Then Y >= X-R. Exact incoming balance at ordinary residue-one targets gives Y <= 2U. Each ordinary residue-one prime supplies one unit to 3, so U <= f. Furthermore p+1 divides sigma(p^e), and p+1 is divisible by 3 if E2=1. These sources are disjoint, so U+E2 <= f. Thus

    X <= 2U+R <= 2f-2E2+R.

This proof is independent of the sizes of the exceptional exponents.

## 3. Uniform S-unit bound

Let zeta be a primitive cube root of unity, K=Q(zeta), and let k count the nonordinary primes congruent to 1 mod 3. For each regular s let a=s-zeta, b=s-zeta^2, delta=zeta-zeta^2. Then ab=F(s), b=a+delta, and norm(delta)=3. Integrality and the norm show that a,b have no prime-ideal factors outside primes over 3 and these k rational primes. This does not require element factorization or class number one. The field has one complex archimedean place, one ramified prime above 3, and two split primes over each rational prime 1 mod 3. Thus S with all these places has size 2k+2. The proposed ratios u=a/b and v=delta/b are nonzero S-units and satisfy u+v=1. Cross multiplication of u(s)=u(t) gives (s-t)delta=0, hence s=t. This proves the proposed support and injectivity.

For a better constant use the following theorem in the ORIGINAL paper F. Beukers and H. P. Schlickewei, The equation x+y=1 in finitely generated groups, Acta Arith. 78 (1996), 189–199, Theorem 1.1, DOI [10.4064/aa-78-2-189-199](https://doi.org/10.4064/aa-78-2-189-199). For the division closure (called Q-closure) of a finitely generated subgroup of (C*)^2 of rank r, x+y=1 has at most 2^(8r+8) solutions. In particular the same bound applies in the finitely generated subgroup itself. Rank here is multiplicative group rank modulo torsion; this is NOT the number of rational primes or the number of places. The ordinary S-unit group has rank 2k+1 by the S-unit theorem (complex field unit rank zero). Using independent coordinates would give rank 4k+2 and bound 2^(32k+24).

We improve the application without changing the theorem:

* Any common prime ideal of a and b divides delta, so is over 3. At most one of the two prime ideals over each split rational prime can divide a: if both divide a, conjugating shows both divide b as well.
* Choose an orientation, one prime over each of the k primes. There are 2^k choices, allowing arbitrary choices where the prime is unused. For a fixed choice let S_o consist of these k finite places, the unique prime above 3, and the complex place. By the S-unit theorem U_{S_o} has rank k+1.
* Set x=-a/delta and y=b/delta. Then x+y=1, y=conjugate(x), and x is an S_o-unit. The group G={(g,conjugate(g)): g in U_{S_o}} is a finitely generated subgroup of (C*)^2 of rank k+1 (first projection is an isomorphism). Apply the cited theorem to G, or its division closure. Each regular s belonging to the orientation gives a distinct solution since x is an affine function of s.

Summing over orientations gives R <= 2^k * 2^(8(k+1)+8) = 2^(9k+16). Repeated counting of s only increases the bound. This proves a uniform bound regardless of the identities of the k rational primes. For arbitrary H, k <= H+1, and k <= H if 3 is exceptional.

For k=0, R=0 since F(s)>3 and v_3(F(s))<=1. For k=1, the classical M7a exclusions give R<=1 if 3 is absent and R<=2 otherwise. Indeed F(s)=r^a forces a=1 for prime s (the nontrivial solution of the cubic-power Nagell–Ljunggren equation has s=18); F(s)=3r^a forces a<=2 by the imported coefficient-three exclusion as in M7a. Each value has at most one source. F(s)=r and F(t)=3r cannot both hold for distinct odd prime sources: r divides (t-s)(t+s+1), the nonzero even difference has absolute value <2r and cannot be a multiple of odd r; the positive odd sum <3r must equal r. Hence t=s^2, impossible. The prime-power results, not just this last elementary argument, are necessary for the improved k=1 bounds. The example F(313)=3*181^2 (both labels prime) shows the exponent-two possibility is genuine. It does not alone exhibit two distinct prime sources on a single fixed support, so sharpness of R<=2 is not claimed. The independent referee checked Nagell's coefficient-three result via a secondary source (Glasgow Math. J.), not the original paper; the M7a report records the citation chain and the separate quartic argument. The referee also noted that Dickson's classical finiteness for bounded omega gives qualitative finiteness; Nielsen supplies an explicit bound.

Define B(k) to be 0 for k=0, 2 for k=1 (1 if 3 absent), and 2^(9k+16) for k>=2. For H>=1 choose R(H)=2^(9H+25); for H=0 choose 2. In particular:

| k | General bound | 3 absent |
|---|---:|---:|
| 0 | 0 | 0 |
| 1 | 2 | 1 |
| 2 | 17,179,869,184 | 17,179,869,184 |
| 3 | 8,796,093,022,208 | 8,796,093,022,208 |

The exponent sizes do not occur in these bounds. The improvement from the oriented conjugate group over the unrestricted two-coordinate group is substantial, but these are still enormous estimates. Evertse's earlier general S-unit bound (On equations in S-units and the Thue-Mahler equation, Invent. Math. 75 (1984), 561–584) is reported in the introductory literature as 3*7^(d+2|S|), where S includes the infinite places. Its direct application here would give 3*7^(4k+6); the implemented bound instead uses the directly checked Beukers–Schlickewei theorem. Evertse's original theorem was not independently checked in full for this substage.

Specialized arithmetic: the equivalent equation (2s+1)^2+3=4*3^epsilon*product(r_i^a_i) is a generalized Ramanujan–Nagell equation; one must retain prime s, positivity, and the split prime orientations. Standard binary-form Thue–Mahler bounds for degree at least three cannot simply be applied to this quadratic. The classical k=1 argument is far stronger than the general S-unit estimate. No smaller verified uniform constant for k>=2 was obtained in this substage; solving fixed-support smooth-value equations and obtaining bounds uniform in the support are distinct tasks.

## 4. H=2 cases

By Nielsen omega>=10, X>=7 in every H=2 case. The following are necessary restrictions, not claims of existence in surviving branches.

### 4.1 3 absent

U=0, p=1 mod 3 (else p+1 forces 3), and k>=2. If both exceptional nonspecial primes are 2 mod 3, then k=1, every ordinary F(s) is a power of p and the classical exclusion above gives X<=1, contradiction. This reproduces Claude's observation. Thus at least one of the two exceptional nonspecial primes is 1 mod 3. For k=2 or 3 the bounds are those in Section 3. No exclusion of either surviving residue pattern is proved here.

For every residue-one exceptional prime r (including p), 3 must not divide its exponent plus one, by the geometric sum modulo 3. If 5 is ordinary, F(5)=31, and 31 cannot be Euler (31=3 mod 4) or ordinary (U=0), hence 31 must be exceptional. This is a conditional factor-chain restriction; it does not assert that 5 is ordinary.

### 4.2 3 ordinary

f=2 and U<=2-E2. If k<=1 then X<=4+2=6, contrary to X>=7. So k>=2; in the p=2 mod 3 branch both exceptional nonspecial primes must be 1 mod 3. In the p=1 mod 3 branch at least one must be residue one. F(3)=13 forces 13 into the support; it may be ordinary, exceptional or Euler. If 13 is ordinary, F(13)=3*61 forces 61. If 13 is Euler, 13+1 forces 7, and if 7 is ordinary, F(7)=3*19 forces 19. These branches are not automatically contradictory. A simple abundancy restriction is that 3,5,7 cannot all divide N: their minimal allowed factors already give (13/9)*(6/5)*(57/49)>2 (3 and 7 cannot be Euler). This excludes a joint support, not the entire case. The implemented 13 rows express only the necessary type-level restrictions: one valuation goes to a type admitting 13 and no other type, and at least one such type has positive total count. They do not identify a prime within a nonsingleton type.

### 4.3 3 exceptional

f>=4, k<=2, and the uniform bound is X<=2f-2E2+2^34. The k=0 and k=1 bounds are stronger, but f is not bounded. Do not transfer the H=1 conclusion about Euler residue. If p=2 mod 3 then p=5 mod 12, so (3/p)=-1 by quadratic reciprocity. Thus ord_p(3) is even and 3 cannot supply p via sigma(3^f) for even f. No ordinary source can supply a residue-two p either. The only remaining nonspecial prime of exponent >=4 must then supply the entire Euler exponent. Necessarily its order modulo p is odd (including order one), and it is a quadratic residue modulo p. This is an exact incoming-capacity consequence, not an exclusion of this branch. The new zero-edge row implements the reciprocity restriction without assuming E2=0. No general nonexistence result for k=0,1,2 is asserted.

### 4.4 Order, layers, and exact 3-adic budget

For distinct primes s,r, r divides sigma(s^a) iff r divides a+1 when s=1 mod r, and iff ord_r(s) divides a+1 otherwise. Self-divisibility is impossible. For nonspecial sources a+1 is odd. If 3 divides a+1 then Phi_3(s) divides sigma(s^a) even for a high source; similarly 5 divides a+1 forces Phi_5(s), whose prime factors are 5 or 1 mod 5. Example Phi_5(3)=121: no assumption that single-factor image targets of exponent four are impossible.

By LTE, exact 3-balance is

    f = U + sum_{high r != 3, r=1 mod 3} v_3(a_r+1)
          + v_3(e+1) + E2*v_3(p+1).

For p=2 mod 3 the expression follows by LTE applied to p^2 and (e+1)/2; for residue one use LTE on p. The source 3 contributes zero. This constrains exceptional exponent congruences in the f=0,2 cases, but further exponent-class splitting is not part of this PR. The lower bound U+E2<=f and reciprocity row are installed. More detailed order/factor-chain/abundancy restrictions and possibly sharper smooth-value estimates merit a separate M7b continuation. Bounded arithmetic regression tests do not prove general Diophantine exclusions.

## 5. Effective finiteness, not practical enumeration

Nielsen, An upper bound for odd perfect numbers, Integers 3 (2003), A14, proves N < 2^(4^omega). His 2015 result strengthens this bound (and proves omega>=10); see [Odd perfect numbers, Diophantine equations, and upper bounds](https://doi.org/10.1090/S0025-5718-2015-02941-X). Fix H and impose f<=L with L a fixed nonnegative integer. Then omega<=W=H+1+2L+R(H), so N<2^(4^W). This is an explicit effective finiteness theorem for this restricted configuration; it does not rely on a bound for exceptional exponents. In principle a finite search of integers would decide nonexistence in this subset, but its length is astronomically impractical. We do not construct the bound as a Python integer or enumerate it.

For H=2: 3 absent gives W=8,796,093,022,211; 3 ordinary gives W=8,796,093,022,215. If k=2 replace 2^43 by 2^34. An Euler residue-two prime improves the latter by two. With 3 exceptional and no upper bound on f, the argument does not give an absolute bound on omega or N.

## 6. Typed relaxation and certificates

The module sigmagraph/restricted_h2.py extends the general typed M6.1 model, retaining every earlier column and row. Its absent case uses a zero mask rather than deleting types. The new affine equalities fix H=2, count of 3, and mass of 3 in the absent/ordinary branches. Absent-types rows set count, exponent mass and outgoing edges to zero (incoming balance plus nonnegative edges then forces all incident valuations zero). This matters for phantom mass. The ordinary case fixes the ordinary class of 3, not any high class; the exceptional case does the reverse. The absent case also masks U and E2 types. Optional eligible_count fixes k exactly, without classifying it by CH aggregates. The k>=2 row in the absent and ordinary cases is imported because it relies on the classical exclusions; combining it with k=0 or 1 gives the exact infeasibility certificate 0>=2-k.

The main new inequality is Y-X>=-B(k), with the maximum possible k if no residue slice is requested. The construction of h2_capacity_problem returns the objective 2*f-X-2*E2, the bound -B(k), and an exact signed multiplier map:

1. Start with the ordinary-targets row.
2. Add one incoming equality per ordinary residue-one target, subtract its fixed mass equality, and add nonnegativity rows for all incoming edges from nonordinary sources. This cancels Y and gives 2U-X>=-B(k).
3. Add twice the incoming equalities at all 3 types, subtract twice the ordinary3 equalities for ordinary residue-one sources, and add twice the euler-three inequality. Add twice the nonnegativity of the remaining edges into 3 (sources neither ordinary residue-one nor Euler residue-two). This adds 2f-2U-2E2>=0.

All inequality multipliers are nonnegative integers. For fixed f, h2_finite_problem subtracts twice the fixed three-mass equality and adds twice the E2 count nonnegativities, giving -X>=-B(k)-2f. The test suite expands these multipliers independently in Fraction arithmetic and checks the objective, right-hand side, and failure for an unjustified one-unit improvement. It also checks refined partitions and preservation of previous rows and certificates. No floating point LP is required.

Scope metadata: new rows identify case and residue slice via m7b:CASE:TAG:NAME. Elementary restrictions are conservatively marked restricted; imported rows additionally require the relevant theorem assumptions. The omega-minimum row now explicitly requires Nielsen's 2015 omega>=10 premise, and eligible-min requires both Nielsen and the classical prime-power exclusions. The capacity certificate itself does not use either omega-minimum or eligible-min. A case/tag-specific whitelist rejects unknown or inapplicable M7b row names, even with zero weight; it rejects the referee's relabelled imported-row regression. Scope-aware verification requires the exact case and optional residue count and theorem assumption, not merely some other M7 assumption. Serialized records require explicit acceptance of each assumption used by a nonzero multiplier. The previous M7a gate and IDs remain unchanged. Zero-weight rows retain metadata validation. This gate checks consistency of declared assumptions, not theorem truth or cryptographic provenance. No conjectural restriction is installed. Existing API remains unchanged; new API is additive.

## 7. Explicit remaining unbounded family

For default types and levels, let n>=4 be any even integer. Use the following five types (letters here are local, not primes):

| type | description | count | exponent mass |
|---|---|---:|---:|
| q | ordinary residue 11 mod 12 | n | 2n |
| c | ordinary residue 7 mod 12 | n | 2n |
| d | exceptional 3 | 1 | n |
| h | other exceptional residue 7 mod 12 (or 11 for k=1) | 1 | 4 |
| E | Euler residue 1 mod 12 | 1 | 2n+1 |

Nonzero edges: c->c=n, c->d=n, q->c=n, q->E=2n, E->q=1, d->q=2n-5, d->h=4, h->q=4, d->E=1. Ordinary edges are primitive layer 3 except c->d (nonprimitive layer 3); E->q is primitive layer 2; all remaining edges are residual. The aggregate CH variables are B=B1=C=C2=DSfresh=n, S=2n, T=1, f=n, e=2n+1, g=4, O=7n+5, w=2n+3; all other auxiliary coordinates vanish.

Then H=2, X=2n, U=n, E2=0, A=3n+5, and Y=2n. Each positive-mass type has positive count. At n=4 all masses/edges meet their sign requirements; the difference between n=6 and n=4 gives an exact candidate homogeneous direction, with increment of X=4 and H unchanged. Each model row is affine, so the base point and homogeneous checks prove feasibility for all even n>=4, provided the exact regression checks pass. This direction by itself has exceptional mass without count; adding it to the base yields phantom-free points. The implementation tests both k=1,2 and the unrestricted residue-count slice, including very large n. This five-type family does not claim feasibility in every subbranch (in particular k=0 or E2=1). The independent referee verified its exact affine and homogeneous checks for k=1,2 and the unsplit model. A separate k=0 witness follows below.

The family lacks individual labels, distinct-factor and multiplicative-order relations across labels, arithmetic equality for each actual divisor sum, full exponent-dependent cyclotomic layers, and multiplicative abundancy. A type self-edge is not a prime self-loop. Therefore it proves a limitation of the specified relaxation, not an arithmetic example of an odd perfect number. No numerical solver search or actual huge integer factorization is needed.

### 7.1. Referee observation: size ordering

For the five-type family, each c-type source supplies exactly one 3 and, in aggregate, one non-3 valuation to the c-type. Every such source must have at least one non-3 divisor, so these totals force exactly one each. Thus any actual realization would have F(c)=3c' with c' another c-type prime. But F(c)/3>c for c>1, contradicting the existence of a largest c in a finite nonempty set. This rules out realization of this particular family, not all feasible points or all OPNs. No new size-ordering row is installed; a valid refinement must distinguish these single-target chains from multifactor sources.

### 7.2. Exact phantom-free exceptional-3 witness with k=0

The independent referee's floating-point LP diagnostics returned unbounded for all exceptional-3 slices, including k=0. The following four-type family fills the gap with an exact witness for the default partition and levels (2,3). Let n>=7 be odd:

| type | description | count | mass |
|---|---|---:|---:|
| c | ordinary residue 7 mod 12 | n | 2n |
| d | exceptional 3 | 1 | n+1 |
| h | other exceptional residue 11 mod 12 | 1 | 4 |
| E | Euler residue 5 mod 12 | 1 | 1 |

Nonzero edges: c->c=2n (primitive level 3), c->d=n (nonprimitive level 3), E->d=1 (primitive level 2), d->h=4 and h->E=1 (residual). All other edges vanish. The CH coordinates are C=C1=CSS=S=n, T=1, f=n+1, e=1, g=4, O=3n+6, w=n+3. All others vanish. Each positive-mass type has positive count; H=2, k=0, E2=1, X=U=n. All rows are affine, and the exact base n=7 and difference from n=7 to n=9 are checked in the tests. Thus the exceptional-3 k=0 slice is unbounded even without phantom mass in the points. The direction has phantom mass; no arithmetic realization is asserted. The family does not encode full factorization, layer or prime-label constraints.

The referee's numerical results for the bounded-f slices agree with the upper bounds to the solver's relative tolerance. Those diagnostics alone do not prove exact attainment or LP optimality; no exact primal optimality certificate is claimed for those slices.

## 8. Literature and novelty assessment

* P. Ochem and J. Zelinsky, [On odd perfect numbers with exactly one even exponent greater than 2](https://arxiv.org/abs/2607.19746), especially Lemmas 3–8. The imported classical prime-power exclusions are discussed in the M7a referee response; this substage does not independently reprove Nagell's original result. The H=1 Euler residue restriction is not a premise for H=2.
* M. Petrosian, [A capacity refinement of the Clayton and Hansen bounds for odd perfect numbers](https://doi.org/10.5281/zenodo.24730894), Dec 2, 2026. User Library PDF consulted, particularly notation, capacity derivation and numerical examples. M6.1 exact implementation and accepted referee response are retained, not inferred from experiments.
* Evertse (1984) and Beukers–Schlickewei (1996), as above. The latter original theorem is the bound used. See also Evertse, Schlickewei and Schmidt, Linear equations in variables which lie in a multiplicative group, Ann. Math. 155 (2002), 807–836, a more general setting with larger bounds; the two-variable theorem is appropriate here.
* T. Yamada, [On the divisibility of odd perfect numbers, quasiperfect numbers and amicable numbers by a high power of a prime](https://arxiv.org/abs/1609.08795), and [A new upper bound for odd perfect numbers of a special form](https://arxiv.org/abs/1706.09341) (consult versions and corrections). Related finiteness and least-prime problems with exponent restrictions are known, as are sieve methods of Fletcher, Nielsen and Ochem. These do not on their face establish the particular fixed-H, bounded-v3 conclusion by the argument above.
* R. Nazarov, [On the Number of Prime Divisors with High Even Exponents in Odd Perfect Numbers](https://doi.org/10.5281/zenodo.25257677), December 15, 2026; [preprint listing](https://aixiv.online/abs/2612.05849). This recent AI-assisted preliminary work reports much stronger computational exclusions, including H>=6 for 3-free OPNs and H>=3 for v3 in {2,4,6}; the author states that consolidated computational replay and independent review remain outstanding. The full PDF and underlying computational proof were not independently audited here. Do not use these claims as premises.
* Singh's reported formalization of the restrained case is an external result, not a premise.

The search found closely related work, but did not establish either that this specific S-unit argument is unprecedented or that it had appeared previously. The effective finiteness theorem and oriented rank calculation are proposed independently derived results **for the project**, not a publication-priority claim. General S-unit theory and Nielsen's bound are classical. Stronger reported computational exclusions may subsume particular branches if independently verified.

## 9. Review and reproduction

See the new tests and notes/m7b-referee-packet.md. This PR is M7b.1: it supplies the core uniform bound, three-way H=2 split, small-support contradictions, exact certificates, and explicit unbounded families. It does not finish a comprehensive factor-chain or smooth-value classification. No M7c/M8 work.

Repository base: merged PR #12, 09205e07b29e557156f5cb50409db847d6cecd24. Prerequisite files were retrieved, with relevant portions of long TeX drafts and reports examined; this is not a fresh line-by-line audit of the entire project. Local GitHub network access was unavailable to the author; the initial CI on 3.10 and 3.12 had 1,155 passed and one skipped each. The independent referee reproduced 1,155 passed and one skipped locally on Python 3.13, and reported 41 passes and one strict xfail in the separate referee file. See the M7b.1 author response for changes to that file and the subsequent checks.


See [M7b.1 referee response](m7b-1-referee-response.md) for the disposition of the six minor revisions. No M7b.2, M7c or M8 research is begun by this response.
