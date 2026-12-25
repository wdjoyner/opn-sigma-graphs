# M5 design report: Clayton–Hansen reproduction

Status: submitted for independent mathematical and programming review. No M6 work. Base: merged PR #8, af2b3538fa22f0475b73a3f2f43f0f441aa1edb0. Its [post-merge CI](https://github.com/wdjoyner/opn-sigma-graphs/actions/runs/51831039791) reports 823 passed, 1 skipped on Python 3.10 and 3.12. The author used the GitHub connector because a local clone failed DNS resolution. New Python execution is therefore delegated to repository CI, not claimed as a local run.

## 1. Sources and scope

- Graeme Clayton and Cody Hansen, *On inequalities involving counts of the prime factors of an odd perfect number*, Integers 23 (2023), A79, [paper](https://math.colgate.edu/~integers/x79/x79.pdf), DOI 10.5281/zenodo.10075859 (CH). Sections 2–5, particularly (5.1)–(5.19), (5.21), Tables 2–3.
- Joshua Zelinsky, *An improvement of an inequality of Ochem and Rao concerning odd perfect numbers*, Integers 18 (2018), A48, [paper](https://math.colgate.edu/~integers/s48/s48.pdf) (Z18). Lemmas 1 and 3 and the residue-dependent bounds.
- Joshua Zelinsky, *On the total number of prime factors of an odd perfect number*, Integers 21 (2021), A76, [paper](https://math.colgate.edu/~integers/v76/v76.pdf) (Z21). Equations (26)–(47).
- Cody Hansen and Pace P. Nielsen, *Prime factors of the cyclotomic polynomial Phi_3(x) of the same form*, Integers 22 (2022), A71, [paper](https://math.colgate.edu/~integers/w71/w71.pdf) (HN), Proposition 4.3.
- Ochem–Rao and project Draft 19, companion Draft 2, M3 and M4 reports.

The objective is to reproduce published results, not improve them or make a novelty claim. Z18 used the difference-of-quadratics argument and separate injective maps on one- and two-factor source classes, obtaining slopes 8/3 (3-free) and 21/8 (3 divides). Z21 strengthened the counting method to slopes 302/113 (3-free) and 66/25 (general). CH's Table 1 compares its premises with Z21: CH equations 5.4, 5.5, 5.6, 5.7, 5.8, 5.1, 5.10, 5.11, 5.9, 5.16, 5.14, 5.15, 5.3, 5.13 and 5.2 correspond respectively to Z21 (26), (27), (28), (29), (30), (31), (32), (33), (34), (35), (36), (37), (38), (41), (47), with changes in some premises. CH combines the strengthened linked-prime counts with the HN exclusion of a triple of factors in the image of single-factor sources. We reconstruct the premises needed for CH, rather than import any of the previous bounds as rows.

## 2. Notation and arithmetic

Let N be an odd perfect number. Euler form gives a unique special prime E with positive exponent e congruent to 1 modulo 4, all other exponents positive even. Write f for the exponent of 3 (zero if absent). Let S be the set of nonspecial primes other than 3 with exponent two, T the remaining nonspecial primes other than 3, H=T union {E}, and g the total exponent mass of T. Use S,T also for their cardinalities in formulas. O=Omega(N), w=omega(N). No upper bound on exponents is assumed.

Write F(p)=p^2+p+1. Every p in S has outgoing valuations precisely those of F(p). Odd closure follows from sigma(N)=2N and multiplicativity; every odd target divides N, and the incoming valuation sum is its exponent. For p>3, direct reduction modulo 9 gives v_3(F(p))=1 if p is 1 modulo 3, and zero otherwise. For any other prime r dividing F(p), the order of p modulo r is 3, so r is 1 modulo 3. Also p^2<F(p)<(p+1)^2, hence F(p) is not a square.

Partition S by total prime-factor multiplicity of F(p): A (one), B (two), C (three), D (at least four). The same letters denote counts. Refine B,C,D into subscripts 1,2 by p modulo 3; A consists entirely of residue-2 sources. The tail D is unbounded. A_S,A_T,A_E count A sources with their unique target in S,T,{E}. Let I be the image of A under F. On C1, F(p)=3qr with q,r not 3, possibly equal. CSS, CHH, CSH count both occurrences in S, both in H, or one in each. CSfresh and CHfresh count mixed C1 sources whose respective S or H factor is outside I. DSfresh and DHfresh count C2 sources having at least one S or H factor outside I (the D in these two implementation names does not denote the tail). These pairs of fresh subsets may overlap. All counts are nonnegative. Definitions involve actual labels and factor multiplicities; the LP only relaxes these statistics.

## 3. Independent reconstruction of linking lemmas

For distinct odd primes a,b>3, a shared non-3 factor d divides (a-b)(a+b+1), the difference of F values. Suppose d is the largest non-3 factor of both and each has at most two non-3 factors. An unscaled expression F(a)=du has u<=d and a<d. A scaled expression F(a)=3du has u<=d and a<2d. In an unscaled pair a,b are both 2 modulo 3; the difference has magnitude <d, so d=a+b+1, contradicting d=1 modulo 3. In a scaled pair both are 1 modulo 3; d divides (a-b)/3 or (a+b+1)/3. The former has magnitude <d; the latter is positive <2d. Thus 3d=a+b+1 and a-b=u-v. In a mixed pair F(a)=3du, F(b)=dv, the difference is nonzero even with magnitude <2d and cannot be divisible by odd d. The sum a+b+1 is odd, <4d and 1 modulo 3, so its only possible positive multiple of d is d itself. Consequently d=a+b+1 and a-b=3u-v. These elementary cases also permit repeated prime factors.

For an A source b, F(b)=d. Sharing its target with a scaled source a would imply a=d-b-1=b^2, impossible; sharing with an unscaled source was already excluded. B1 sources have F(b)=3d; their largest targets are distinct by monotonicity. Sharing a largest target with C1 would similarly force the C1 source to equal b^2. At most two C1 sources share a largest factor, since the scaled-pair identity 3d=a+b+1 determines b given a,d. A B2 source sharing a largest factor with C1 determines that C1 source uniquely by the mixed-pair identity.

One exceptional collision is possible between B2 and B1. Write F(a)=cd with c>d>3 for the B2 source, and F(b)=3c for the B1 source. The shared-largest case yields c=a+b+1 and d=a-b+3, hence

    a=(b^2-2b-2)/3,
    d=(b^2-5b+7)/3,
    2d-a=(b-4)^2/3>0.

Here b>=7. Redirect the B2 link to d. The polynomial for d is strictly increasing on b>=7, so distinct redirected sources cannot share d. Nor can d be the largest target of another relevant source g. If F(g)=dh, then g<d, a<2d, and a>=d follows from F(a)>d^2. The nonzero even difference cannot be divisible by d. The odd sum a+g+1 is <4d and 2 modulo 3, ruling out all positive multiples of d in that range. If F(g)=3dh, then g<2d, opposite residues force a!=g, and the same difference argument and mixed residue force d=a+g+1; comparison with d=a-b+3 gives b+g=2, impossible.

Therefore link A, B1 and C1 to their largest factors; link B2 to its largest unless it collides with B1, in which case redirect as above. The restriction to A union B is injective (CH Lemma 3.10). On the enlarged domain A union B union C1, the A and B1 images are exclusive, while any target in the remaining image has at most two preimages from B2 union C1 (CH Lemma 4.8). Every target is residue 1, so there are at most T+B1+C1+D1+1 available labels. The image need not exhaust the available target set; only the fiber upper bounds are used.

In particular the largest factor of every C1 source is outside I. This proves the fresh-factor claim for CSH.

## 4. Independent restricted proof of HN Proposition 4.3

We need only the following statement: if x,a,b,c are odd primes >3 and F(a),F(b),F(c) are primes, then F(x) cannot equal F(a)F(b)F(c). This rules out all three factor occurrences of a C2 source belonging to I, even when factors repeat.

Let z be a primitive sixth root of unity, z^2=z-1, and work in R=Z[z] with norm m^2+mn+n^2. This ring is norm-Euclidean: rounding the two coefficients of a quotient gives errors of absolute value at most 1/2 and norm at most 3/4. It is therefore a UFD. A prime norm F(a) gives an irreducible a+z; its conjugate times it equals F(a). The two conjugate factors are not associates since any common prime divisor divides 2z-1, of norm 3. The same argument for x+z prevents a prime of norm >3 from dividing both x+z and its conjugate. Thus unique factorization, conjugation and permutation imply x+z (or its conjugate) is associated to either

    (a+z)(b+z)(c+z), or
    (a+z)(b+z)(1+cz).

The second uses 1+cz=z conjugate(c+z). Repetitions cause no problem. The six units are plus or minus 1,z,z^2; for an associate of x+z or its conjugate at least one of m,n,m+n equals plus or minus 1.

In the first case the product has m=abc-a-b-c-1 and n=ab+ac+bc+a+b+c; each and their sum exceeds one. In the second case

    m=ab-ac-bc-c-1,
    n=abc+ac+bc+a+b+1,
    m+n=c(ab-1)+ab+a+b.

The last two exceed one. If m=-1 then c=ab/(a+b+1)<min(a,b), impossible for a prime dividing ab. If m=1 then c=(ab-2)/(a+b+1). Since a,b,c must each be 2 modulo 3 for their F values to be prime, reduction modulo 3 instead gives c=1 modulo 3, impossible. This proves the restricted exclusion. It is a reconstruction of the relevant HN result, not a new theorem or a claim to reproduce all their general parametrizations.

## 5. Premise inventory and graph interpretation

All rows below are equalities or lower inequalities. Subscripts in the following table are implementation identifiers (e.g. ch:5.15). The hypothesis throughout is an OPN, including Euler form, distinct prime labels and odd closure; the 3-free rows additionally assume 3 does not divide N.

| CH row | Expression | Derivation / graph interpretation |
|---|---|---|
| 5.1 | O-e-f-2S-g=0 | Exponent mass partition; M3 definitions |
| 5.2 | S+T-w>=-2 | One special prime and at most one 3; M3 singleton counts; 3-free equality =-1 |
| 5.3 | g-4T>=0 | M3 minimum exponent, unbounded tail |
| 5.4 | e>=1 | M3 Euler form |
| 5.5 | A+B+C+D-S=0 | Exhaustive out-degree-by-multiplicity partition |
| 5.6 | B1+B2-B=0 | Residue refinement |
| 5.7 | C1+C2-C=0 | Residue refinement |
| 5.8 | D1+D2-D=0 | Residue refinement, no cap |
| 5.9 | AS+AT+AE-A=0 | Unique outgoing target lies in S,T,E |
| 5.10 | CSS+CHH+CSH-C1=0 | Two non-3 occurrences partition by target group |
| 5.11 | CSfresh+CHfresh-CSH>=0 | Section 3: largest C1 factor outside I |
| 5.12 | DSfresh+DHfresh-C2>=0 | Section 4: at least one C2 factor outside I |
| 5.13 | -AE>=-1 | Injectivity and unique Euler prime; M4 already implies normalized-value injectivity |
| 5.14 | f-B1-C1-D1>=0 | M3 3-adic incoming balance |
| 5.15 | g+e+B1-A-2B2-3C2-4D2-D1>=0 | Non-3 incoming capacity; M3 balance plus source pattern counts |
| 5.16 | T+B1+C1+D1-A-B>=-1 | Injective linking; Section 3 |
| 5.17 | T+C1/2+D1-A-B2/2>=-1 | Exclusive A,B1 and at most double B2,C1 fibers; Section 3 |
| 5.18 | 2(B1+C1+D1)-2AS-CSS-CSfresh-DSfresh>=0 | Reserve incoming capacity at distinct A targets in S, count fresh incidences |
| 5.19 | g+e-4AT-CHH-CHfresh-DHfresh>=0 | Reserve incoming capacity at distinct A targets in T, count fresh H incidences |
| 5.21 | f=0 | 3-free hypothesis only |

For 5.15, non-3 outgoing valuations from S are at least A+B1+2B2+2C1+3C2+3D1+4D2. Their targets are residue 1 and have total exponent capacity at most g+e+2(B1+C1+D1). Subtract. For 5.16 the available number of residue-1 labels is at most T+B1+C1+D1+1. For 5.17 the exclusive and double-fiber claims give A+B1+(B2+C1)/2 bounded by the same count. For 5.18 reserve the *full* two incoming units for each distinct label in I intersect S; every CSS source has a factor outside I in S, and each CSfresh and DSfresh source gives at least one such valuation. These three source classes are disjoint. Multiple contributions to a single fresh label consume distinct incoming valuation units. For 5.19 reserve at least four units for each label in I intersect T, not four units at the Euler prime. Each CHH, CHfresh and DHfresh source contributes at least one incoming valuation at a label outside I in H; the same disjoint-source reasoning applies. This is a capacity count, not an assertion that an A source itself emits two or four units.

M3 has the residue and valuation arithmetic, minima, unique Euler label and singleton 3. M4 adds normalized-value injectivity and further capacity rows. Neither stores sourcewise factor-multiplicity classes, the collision-redirection map, or fresh-target incidence counts. The new rows express those facts rather than assume the final inequalities.

## 6. Exact dual certificates

In order 5.1 through 5.19 the unconditional integer multipliers are

    37,99,28,28,25,20,25,25,4,1,1,1,4,37,8,5,8,2,1.

Their weighted sum gives

    37O-99w-3D1-7D2-CSS-CSfresh-DSfresh >= -187.

Add the five nonnegativity rows with coefficients 3,7,1,1,1. This establishes 37O-99w>=-187.

For the 3-free case the multipliers are

    19,51,14,14,13,8,13,13,4,1,1,1,4,21,4,5,0,2,1.

Use 5.2 as an equality with RHS -1, and add -2 times equality 5.21. The sum is

    19O-51w-3D1-3D2-CSS-CSfresh-DSfresh >= -46.

The nonnegativity multipliers are 3,3,1,1,1. The published Table 3 gives 10/19 instead of 14/19 at row 5.4. Taken literally, after scaling, its combination leaves -4e on the left and RHS -50. Adding four copies of e>=1 gives the displayed exact target. This is a normalization adjustment, not a correction to the theorem. In particular no target row was inserted.

Each certificate is valid for real-valued relaxed counts. Integer arithmetic on distinct prime labels was essential in proving the premises, but there is no LP integer rounding, integer-only cutting plane or hidden case split. The unconditional 5.2 relaxes the two possible cases for 3; the separate 3-free certificate uses the corresponding equality and zero exponent. All coefficients are integers or exact halves.

## 7. Model and implementation

sigmagraph/clayton_hansen.py supplies a compact 27-coordinate published counting model and a typed M4 extension. Existing M4 rows are preserved with their column dimension extended. The bridge equalities identify O,w,e,f,S,T,g with the same typed support statistics. Another equality identifies the residue-1 exponent-two counts with B1+C1+D1. The outgoing lower bridge encodes the multiplicity lower bound in 5.15 against actual typed edges; three additional destination lower bridges link AS,AT,AE to the corresponding typed edge masses. The old type partition and all tails remain unchanged. These are conservative aggregate constraints, not a complete label-incidence polytope.

The typed proof uses the compact dual plus scale times the O bridge and minus the slope times the w bridge, so the objective is the existing typed affine objective. Other bridge rows and all M4 rows have zero multipliers in this particular proof; they remain in the model and available for inspection. The stronger M4 certificates remain valid on the extended model after appending zero objective coefficients.

The exact diagnostics pattern_counts and ClaytonHansenModel.aggregate_internal compute auxiliary statistics from complete Euler-form cyclotomic blowups; they require closure of S sources and reject unresolved factors. They do not infer perfectness. The compact model has no typed support; use its explicit objective rather than the inherited type-based objective or aggregation helpers.

Both version-1 compact JSON certificates include full sparse premises, exact rational strings, named multipliers, objective, hypotheses, and the source revision. The typed exporter can generate the larger records. Solver is recorded as "none": no floating-point result is a premise. The existing sparse verifier is unchanged. Tests also independently compare the compact records and use the existing dense verifier.

## 8. Extremals, phantom mass, and slack

The compact model has exact integral minimizers for both targets: A=2, AE=AT=1, C=C2=DHfresh=1, O=11,S=3,T=1,e=1,g=4, w=6 (unconditional) or 5 (3-free); all other coordinates zero. In the unconditional projection f=0,w=6 is allowed by relaxed 5.2 but cannot describe an actual OPN. 

The default typed model has candidate exact witnesses attaining both targets (see test_typed_extremal_and_phantom). In the unconditional case the nonzero pattern groups are A=24, AS=6, AT=17, AE=1, B=B1=6, C=C2=DHfresh=25; O=209,w=80,e=1,f=6,g=92,S=55,T=23. In the 3-free case the compact witness with w=5 extends to a typed point. All coordinates and edge valuations in these witnesses are integers. The certificates supply matching lower bounds; feasibility checks in CI test every row of the default typed relaxation. These are not realizable OPNs. For example, the unconditional aggregate permits a singleton 3 at exponent six with a residual edge to a residue-2 class; sigma(3^6)=1093 does not permit such an edge. In the 3-free witness the A targets exhaust the two H labels, yet a fresh H incidence is allowed in the aggregate. These demonstrate precisely the loss of label correlations.

The test adds one exponent unit on a zero-count higher-exponent type and one matching incoming edge, and updates g,O. The candidate remains feasible while the existing phantom-sink diagnostic detects it; objective increases by 37 or 19. This is a deliberate relaxation artifact, not an OPN claim.

The difference between objective and bound is the sum of nonnegative weighted row slacks (including the five nonnegativity terms). At an exact minimizer every positive-weight inequality is tight. Row 5.17 is unused in the 3-free dual; the extra M4 and typed bridge rows other than the two objective bridges have zero weights. No numerical improvement or claim of sharpness for actual odd perfect numbers is made.

## 9. Reproducibility

    python -m pytest -q
    python -m pytest tests/test_clayton_hansen.py -q
    python -m sigmagraph.clayton_hansen
    python -m sigmagraph.clayton_hansen --three-free
    python -m sigmagraph.clayton_hansen --typed
    python -m sigmagraph.clayton_hansen --typed --three-free

See m5-referee-packet.md. Tests include wrong bounds, invalid weights, missing premises, M4 preservation, multiple type refinements, exact compact records, witness feasibility, phantom detection, concrete factorization diagnostics, overlap of fresh subsets, and finite arithmetic regression for linking and triple exclusion. Finite prime samples are tests only, not proof of universal arithmetic. The referee should reconstruct the mathematical claims independently and confirm CI on the actual PR head.
