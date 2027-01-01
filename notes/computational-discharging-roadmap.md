# Computational discharging — research and programming roadmap

Status: Draft 2, 25 December 2026 (revised after Neon's referee report). This is a plan, not a claim of an OPN proof.
The mathematical foundation is [Draft 16](OPNs-and-sigma-graphs_AI-notes-draft16.tex), revised after Neon's review of Draft 15;
the focused companion paper is [Draft 2](computational-discharging-draft2.tex).

## Roles and suggested models

- Mathematical author: GPT-6.3 Astra Medium to start; Pro reasoning for
  unusually difficult arithmetic arguments if available.
- Implementation: GPT-6.3 Astra in Codex, with an actual Python environment,
  repository checkout, and tests. Use Standard speed initially; choose the
  highest available effort only for hard design/debugging tasks (Ultra in
  Codex where available). Conventional programs, not LLM tokens, should
  perform long factorization and optimization jobs.
- Independent referee: Neon has reviewed the companion Draft 1. Neon, Claude Opus or Fable can independently
  reconstruct the arithmetic argument, rather than just assess prose.
- Editor: David Joyner. GPT-6.2 High is suitable for a further check or
  educational exposition.
- Model names/access can change. On the default ChatGPT slider, Astra Medium
  is available on Plus and Astra Pro on Pro as of the date above; verify
  the account's actual selector. See
  https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt .
  No subscription upgrade is required to begin the project.

## Existing foundation

Do not reimplement the existing package. The Python/SymPy implementation
already has SigmaGraph, exact local divisor sums and valuations,
cyclotomic_layers, primitive_prime_divisors, spoof_sigma, a graph CLI,
multiperfect data, and tests. Keep the core dependency set small. SageMath
is an optional experimental environment for exact LP, not a prerequisite
for running the existing package.

## Milestones and gates

| ID | Deliverable | Acceptance test |
|---|---|---|
| M0 | Exact linear certificate verifier | Reproduce the companion toy certificate; reject wrong signs, dimensions, inexact numbers, and invalid bounds. Starter implementation included. |
| M1 | Cyclotomic layer representation in sigmagraph | Aggregate all layer valuations to the existing extended graph for fully factored examples; include 2 and boundary primes explicitly; check the internal odd projection separately. |
| M2 | Exact cuts, balance and capacity predicates | Compare the integer cut formula with exact abundancy for OPN-assumption inputs; distinguish general integers, hypothetical OPNs and spoof factorizations. |
| M3 | Typed LP model and provenance | Every row has a lemma identifier and scope; include residual/unbounded types, special-subtype count and edge exclusions, layer aggregation and nonnegative domains. Test phantom-mass behavior. Reproduce the toy bound without injecting it. Verify certificates independently. |
| M4 | Reproduce Ochem–Rao | Encode the published premises for the affine (18 omega - 31)/7 bound. Match a verified certificate, or document precisely which premises are missing. |
| M5 | Reproduce Clayton–Hansen | Target (99 omega - 187)/37 and (51 omega - 46)/19 when 3 does not divide N. Separate record bound from project-reported numerical extensions. |
| M6 | Arithmetic refinement | Extract an extremal type configuration, prove a local exclusion, add its row, and compare exact objectives. An abstract LP point is not an actual prime configuration. |
| M7 | Restricted H | Reproduce selected restrained-case lemmas of Ochem–Zelinsky; study H=2. Do not enumerate the huge exceptional exponent or claim a uniform bound without proof. Test the toy LP's unbounded direction at fixed H and identify which additional arithmetic restrictions could rule it out. |
| M8 | Nonexistence strategy | Seek a theorem handling the unbounded tail (absolute bound on omega, uniform reducibility, or well-founded descent). This is open; no timetable or guarantee. |

M0 is a starter implementation, not the completed computational engine.
M1–M8 are proposed work, subject to mathematical review.

## Proposed interfaces

- layers.py: represent (source, exponent, level, target, valuation,
  factorization status). For each exact source use all divisors d>1 of a+1;
  primitive status is order_r(source)==d where defined.
- cuts.py: return exact crossing products and balance checks for complete
  labeled inputs. For partial inputs return a separate unresolved status,
  unless a valid one-sided bound proves a contradiction.
- certificates.py: independent Fraction-based verifier, no solver required.
- types.py / relaxation.py: finite type partitions, rational constraint rows,
  source citations, scopes, and normalized or affine objectives. Include layer-to-edge identities and distinguish actual count data from relaxed variables. Use proved upper bounds only; record phantom sinks when unbounded types admit them.
- Solver adapter: initially SageMath or an optional LP solver, producing
  proposed rational certificates. An external optimizer is untrusted.
- Factor-chain interface: PARI/GP or GMP-ECM may provide candidate factors;
  retain unresolved cofactors and distinguish probable primes from proved
  primes. Avoid constructing sigma(3^a) for a of order billions.

## Certificate and experiment records

Use a versioned JSON schema with ordered variable identifiers, rational
coefficients as strings or integers, inequality/equality rows with lemma
IDs, objective and bound, dual multipliers, assumptions, commit SHA, and
solver versions. A search run must also record unresolved branches,
timeouts, and the exact input configuration. A certificate checker validates
linear combinations for LP bounds; an integer-only improvement requires independently verified branch coverage and leaf certificates or valid cutting planes. A referee verifies the arithmetic premises and that
the type partition covers all cases. A finite exclusion must include its
proved coverage and a checkable contradiction at each leaf.

## Testing and review

Run the existing test suite and new negative tests at each milestone.
Known perfect and multiperfect numbers validate the general graph
infrastructure, not the OPN-only constraints. Descartes' spoof tests that
formal multiplicative identities do not substitute for primality. Check
cyclotomic factorizations independently against local divisor sums.
Use tiny exhaustive examples before optimizing. No numerical lower bound
or solver timeout is a proof of nonexistence. Prefer small PRs and an
independent mathematical referee before merging.

## First Codex task (after review of this PR)

Read the two drafts, README, sigmagraph/arith.py, sigmagraph/graph.py, and
tests. Implement M1, retaining the public API and existing test suite.
Provide an explicit layer data representation and exact aggregation tests
on 6, 28, 120, 945, 13^2, 3^4, and an exponent with multiple cyclotomic
layers. Include prime 2 and boundary primes. Distinguish the complete
extended factorization from odd/internal projections. Do not start an LP
solver or attempt to solve the OPN conjecture. Submit a separate PR with
test output, limits, and an explanation of every modeling decision.


### M7 subdivision (25 December 2026)

- M7a: reproduce selected restrained-case arithmetic and conditional typed
  restrictions; exact certificate and explicit unbounded family. Proposed
  implementation: [design report](m7-design-report.md) and
  [referee packet](m7-referee-packet.md). Full factor-chain threshold is an
  imported optional literature result, not independently reproduced.
- M7b: independently investigate H=2, splitting the three possible statuses
  of prime 3; add only proved restrictions and exact certificates.
- M7c: study exponent-four image targets, Phi3/Phi5 interactions, shared
  image capacity, and recession directions. Seek uniform bounds without
  assuming an exponent cap. No conjectural row in the proved model.

Each stage requires independent review before proceeding. M8 is not begun.

### M7b investigation (26 December 2026)

Proposed implementation: [design report](m7b-design-report.md) and
[referee packet](m7b-referee-packet.md). The S-unit bound supplies
effective finiteness for fixed H and bounded v3, not unrestricted v3.
H=2 split models and residue-count branches have exact capacity
certificates; the exceptional-3 branch still has unbounded phantom-free
abstract families. Independent referee review is required. Any deeper
H=2 factor-chain or smooth-value abundancy exclusions remain a
separate M7b continuation, not M7c or M8.

### M7b.2 first research increment (26 December 2026)

Merged PR #13 supplies the M7b.1 baseline. The proposed M7b.2
[design report](m7b-2-design-report.md) and
[referee packet](m7b-2-referee-packet.md) give an elementary
analytic tail bound and exact finite small-support check excluding
the 3-free H=2 branch (indeed H<=2). This does not prove the proposed
uniform source-count bound R<=6. A largest-source row cuts the prior
pure B1 chain family in exceptional-3 k=1, but a revised exact
phantom-free unbounded family survives. The k=0 family survives too.
The 3-ordinary case, f=4 or 6 cases, and unrestricted exceptional-3
arithmetic remain M7b research. No M7c or M8 work is started.

### M7b.3a first small-v3 increment (26 December 2026)

Proposed after merged PR #14:
[design report](m7b-3a-design-report.md),
[arithmetic record](m7b-3a-arithmetic-record.json) and
[referee packet](m7b-3a-referee-packet.md).
The f=4 branch is excluded by a disjoint finite-label search with
a proved count bound and unbounded-label envelope. The f=6,k=0
branch is excluded by a short forced factor chain. New f=2 and f=6
nonordinary-label restrictions and a two-residue analytic regular tail
are proved. Independent review is required. Remaining M7b.3:
f=2 with k=2 or 3 and f=6 with k=1 or 2; combine the forced labels,
3-adic capacity and disjoint smooth-product bounds. Nazarov's
reported exclusions remain external and unverified here.
Do not start M7c/M8 in this increment.

### M7b.3b: ordinary 3 (26 December 2026)

Proposed after merged PR #15:
[design report](m7b-3b-design-report.md),
[arithmetic record](m7b-3b-arithmetic-record.json) and
[referee packet](m7b-3b-referee-packet.md).
For f=2 the elementary ordinary-5 exclusion and six exact
branch replays force exactly one of 5 and7 to divide N, and
restrict residue-two Euler to p=5,e>=9, with 3 not dividing e+1.
The regular smooth-value tail uses per-node lower bounds for
unknown support labels, and finite slots reserve forced pending
labels without duplicating actual classes. Remaining f=2:
p=5,e>=9 (exact 3- and 5-adic budgets), or residue-one Euler
with 5 high or7 present. Complete f=2 exclusion is still open
in the project. Independently review this increment before
more f=2 work or M7b.3c (f=6). No M7c or M8 work.

### M7b.3c: exceptional 3, f=6 (26 December 2026)

Proposed after merged PR #16:
[design report](m7b-3c-design-report.md),
[arithmetic record](m7b-3c-arithmetic-record.json) and
[referee packet](m7b-3c-referee-packet.md).
Complete proposed H=2,f=6 exclusion: k=0 from reviewed M7b.3a;
k=1 via the unique eligible label, finite witness graph and
classical R<=2 count; k=2 via absence of5 and7, finite support
disjunctions, 1236 assignments and two exact rational disjoint
abundance envelopes. No Nielsen needed and no classical bound
for k=2. Subject to independent review. M7b.3b remains partial
(f=2); next research increment may use the 5-adic cyclotomic
chain in the surviving Euler-5 case. Do not start M7c or M8.

### M7b.3b.2: Euler-5 exclusion (26 December 2026)

Proposed after merged PR #17:
[design report](m7b-3b-2-design-report.md),
[arithmetic record](m7b-3b-2-arithmetic-record.json) and
[referee packet](m7b-3b-2-referee-packet.md).
For H=2,f=2, the Euler-5 configuration is excluded via
the 61 and 13 reductions, exact concentration of the 5-adic
valuation, finite cyclotomic/ordinary witnesses and a disjoint
four-slot smooth-tail envelope. The optional Euler residue-one
row is conditional on the reviewed earlier reductions and
the new exact arithmetic. Case B (5 high) now has
gcd(a+1,15)=1 at 5; Case C (7 present) with k=2 has only
four necessary eligible ordered assignments. Both B and C
remain unresolved. Further f=2 work requires independent
review of this increment. No M7c/M8.

### M7b.3b.3: residue-one Euler, Case C k=2 (26 December 2026)

Proposed after merged PR #18:
[design report](m7b-3b-3-design-report.md),
[arithmetic record](m7b-3b-3-arithmetic-record.json) and
[referee packet](m7b-3b-3-referee-packet.md).
All four fixed-support Case C k=2 assignments close by an
exact fixed-label smooth-value tail, ordinary-target capacity,
finite closure (1171 nodes) and five small order/cyclotomic
witnesses. The proof is conditional on the reviewed prior
reductions, with no exceptional exponent cap. Case B remains
open with high residue-one label 13 or61; Case C k=3 remains
open with a partial Euler-61 disjunction. Further f=2 work
requires independent review of this increment. No new typed
rows, M7c or M8.


### M7b.3b.4: Case B, high residue-one prime 13 or61 (26 December 2026)

Proposed complete conditional exclusion of Case B, pending independent
referee review. The exact 5-adic budget excludes positive contributions
from high61, without assuming Euler supplies a positive valuation at
the outset. Uniform all-large envelopes and finite ordinary-seed
closures reduce the unknown Euler label to 39/70 candidates, all
excluded by ordinary chains or the final p=1249 cyclotomic witness.
See [design report](m7b-3b-4-design-report.md) and
[referee packet](m7b-3b-4-referee-packet.md). No exponent cap,
new typed-model row, Nazarov or Singh premise. Case C k=3
(M7b.3b.5) remains open and should begin only after review.
M7b.4, M7c and M8 are not begun.


### M7b.3b.5a: Case C k=3, fixed-support exclusions (26 December 2026)

Proposed after merged and independently reviewed PR #20:
[design report](m7b-3b-5a-design-report.md),
[arithmetic record](m7b-3b-5a-arithmetic-record.json) and
[referee packet](m7b-3b-5a-referee-packet.md).
The eight fixed-support assignments for Euler 61 and Euler 97
with high 19 or127 close (226 nodes, zero unresolved leaves).
Three of nine high pairs for Euler outside {13,61,97} close
by the ordinary residue-one budget alone. The remaining cases
are Euler 13 with one high in {7,19,127}, Euler 97 with high7
and neither 19 nor127 high, and Euler outside {13,61,97} with
six specified high pairs. The unknown-label branches remain
open. M7b.3b.5b should investigate them using rigorously
covered finite disjunctions and unbounded-label envelopes,
after independent review. No M7b.4/M7c/M8 work is begun.


### M7b.3b.5b: Case C k=3, Euler-97 exclusion (26 December 2026)

Proposed after merged and independently reviewed PR #21:
[design report](m7b-3b-5b-design-report.md),
[arithmetic record](m7b-3b-5b-arithmetic-record.json),
[referee packet](m7b-3b-5b-referee-packet.md).
The residual Euler97 branch with high7 and an unknown high
label s closes: s=13,61 by two fixed-support searches (52 nodes);
other s by the forced ordinary13/61 one-unit capacity, 39
compatible seeds, 109 candidates and an unbounded complement.
The finite candidate and all-large bounds are exact, strictly
below two, with no exceptional exponent cap. Next proposed
increment after independent review: M7b.3b.5c, Euler13.
The six unknown-Euler high pairs remain open as well.
No new typed row, M7b.4/M7c/M8.

### M7b.3b.5c — Euler 13 (27 December 2026)

Based on merged PR #22. Independent review recommended acceptance
with minor revisions. See the [response](m7b-3b-5c-referee-response.md).
The [design report](m7b-3b-5c-design-report.md) derives
gcd(e+1,105)=1 and a supplier obstruction at 191. The
[arithmetic record](m7b-3b-5c-arithmetic-record.json) covers
155, 123 and 73 finite supports for first high 7, 19 and 127
respectively, plus all three unbounded complements. See the
[referee packet](m7b-3b-5c-referee-packet.md).

Under the reviewed premises, Case C with k=3 remains open only for
Euler outside {13,61,97} with high pair (13,7), (13,19),
(13,127), (61,7), (61,19) or (97,7). This milestone leaves
all six untouched. No complete f=2 exclusion or new typed row.

### M7b.3b.5d — Unknown Euler prime (27 December 2026)

After merged PR #23, the [proof](m7b-3b-5d-design-report.md)
closes the six remaining Case C families. It uses the ordinary seed
chains twice, first to identify possible Euler primes and then to
bound the small ordinary labels at each fixed Euler prime. Euler
divisor closure includes residue-two labels. The [exact replay](m7b-3b-5d-arithmetic-record.json)
has no open cases, including the six unbounded complements.

Claude recommended acceptance with minor revisions. See the
[review packet](m7b-3b-5d-referee-packet.md) and
[response](m7b-3b-5d-referee-response.md). At cutoff 450 three
bounds remain open. The reviewed computation uses 500.

Assume Euler form, exact odd valuation balance, Nielsen (2015),
the classical M7a/M7b.1 prime-power exclusions and the M7b.3b
reductions through 5c. This completes f=2. With M7b.2 (f=0),
M7b.3a (f=4 and part of f=6), M7b.3c (remaining f=6) and Euler
parity, the conditional conclusion is H=2 implies v3(N)>=8.
The verifier requires acceptance of prior results without replaying
them. Human review of the chain, especially the Nagell–Ljunggren
step, is recommended before external use. No new typed row or
work on M7b.4, M7c or M8 is included.

### M7b.4 — Divisor sieve after independent review

The [proof](m7b-4-design-report.md), [sieve](m7b-4-sieve.json)
and [response](m7b-4-referee-response.md) incorporate Claude's
additional exclusion of 43. Under H=2, no multiple of 9, 11, 15, 17,
19, 21, 23, 25, 29, 31, 35, 37, 39, 41, 43, 47, 49 or 53 can be f+1.
If 13 divides f+1 then f>80. These tests stand alone. Combining
them with M7b.3b.5d under its documented assumptions gives f≥58.
Retain the secondary citation qualification for Nagell.

Next M7b question after review: can the cases f+1=59,61 be closed
with additional certified layer factors, and can ordinary-source
compatibility bound the irregular contribution independently of f?
The unbounded family and the distinct H=1 question remain open here.
No M7c or M8 implementation.

### M7b.5 — Capacity sieve and extension to f≥162

[Design report](m7b-5-design-report.md) · [Review packet](m7b-5-referee-packet.md)

The proposed extension counts at most two hits per small ordinary
target, giving a uniform O(1/log x) reciprocal tail. Increasing edges
among ordinary residue-one vertices form paths and rule out the
exact M7b.1 §7.2 support. For k=0 the other high prime divides the
repunit. No unconditional new typed inequality is installed.

The arithmetic adds 21 forbidden divisors and three bounded gaps.
Combining with M7b.4 and its earlier premises (Nagell via secondary
sources) gives H=2 ⇒ f≥162. Next investigate effective finite
sieve sums and ordered suppliers, especially when both roles are
free. Index 163 and the general unbounded case remain open.

### M7b.6 — Full squarefree sum and sieved padding

[Proof](m7b-6-design-report.md) · [Record](m7b-6-arithmetic-record.json) ·
[Review packet](m7b-6-referee-packet.md) · [Response](m7b-6-referee-response.md)

Independently reviewed uniform reciprocal tail 94/log x for x≥exp(24) when H=2
and 3 is high. Seven new uniform exclusions and six bounded families
through f=50000 yield f≥222 under the M7b.5 premises. The first open
index is 223. Further M7b work could propagate absent targets through
ordinary intermediates under a common Euler choice. H=1 is separate.

### M7b.7 — Recursive exclusions and interval sieves

[Proof](m7b-7-design-report.md) · [Record](m7b-7-arithmetic-record.json) ·
[Review packet](m7b-7-referee-packet.md) ·
[Response to Claude](m7b-7-referee-response.md)

Added 11 uniform exclusions for
57 total. Recursive ordinary and Euler propagation with common-role
closure and translated interval counts gives f>100000000 at 13,71,103.
Under the earlier premises H=2 implies f≥240. The reciprocal-tail
constants are now 67 generally with 3 high and 40 on these families.
The f-independent product estimate remains too large. Index 241,
unrestricted exceptional assignments and the separate H=1 problem
remain open.

### M7b.8 — Remaining cofactors and exceptional exponents

[Design report](m7b-8-design-report.md) ·
[Arithmetic record](m7b-8-arithmetic-record.json) ·
[Independent review packet](m7b-8-referee-packet.md) ·
[Response to Fable](m7b-8-referee-response.md)

If 13, 71 or 103 divides f+1 then f>350000000
and 3 does not divide a+1. In both fixed Euler branches all prime
factors of a+1 and (e+1)/2 are at least 37. For H=2 with 3 high,
the ordinary reciprocal tail above x≥exp(24) is ≤59.1/log x,
improved to 35.35/log x on the three families. The uniform product
bound remains insufficient. The earlier conditional f≥240 stands,
with index 241 open.

## M7b.9–16 — Two high exponents (under review)

See the [review packet](m7b-9-15.md) and the paper
[Two high exponents in an odd perfect number, Draft 2](two-high-exponents-draft2.pdf).
Under H=2 no prime from 241 through 373 divides f+1 (M7b.9 for 241 by ChatGPT,
refereed; [M7b.16](m7b-16-index-frontier.md) for 251–373 by Claude, not yet
refereed). With the earlier premises this raises f≥240 to **f≥378**. The first
index not examined is 379. At index 103 the fixed Euler case is excluded and the
remaining case (M₁₀₃ high) forces more than 178 billion split ordinary primes,
conditional on M7b.5–8. Index 103 with M₁₀₃ high, and the indices 13 and 71,
remain open. H=1 and H=2 remain open.
