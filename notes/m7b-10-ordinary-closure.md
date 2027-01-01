# M7b.10 — Reconstruction of the ordinary primes by descending edges

Proposed for independent review, 1 January 2027. This argument uses Euler
form and the defining equation of perfectness. It needs neither the
conditional lower bound on f nor the proposed index-241 exclusion.
It refines the split-target accounting in M7b.7–8. No priority claim
is made.

## Setting

Suppose N is odd perfect, H=2 and 3 is high. Write

    N = 3^f r^a p^e ∏(q²),     E = {3,r,p},

where f,a are even and at least four, p and e are 1 modulo 4,
and the ordinary primes q are distinct and outside E. Write S for
ordinary primes congruent to 1 modulo 3 and T for those congruent to 2.
Set F(x)=x²+x+1. An edge q → t has multiplicity v_t(F(q)).
At each odd target its total input from all components is its exponent,
since σ(N)=2N. Any prime t other than 3 dividing F(q) is split
(1 modulo 3), since q has order three modulo t. Further, v₃(F(q))
is one for q in S and zero for q in T, by substitution modulo 9.

## Lemma 1. Increasing edges inside S form disjoint paths

Fix t in S. For 0 < q < t, F(q) ≤ t²−t+1 < t², so q contributes
at most one unit. Two distinct smaller roots of F modulo t have
sum t−1, by the quadratic root sum and the size bounds. This is
zero modulo 3. Two members of S would sum to two modulo 3.
Thus at most one smaller member of S feeds t.

The restriction matters. Both 7 and 11 feed 19, and 11 belongs to T.
An argument based only on oddness fails.

Conversely two factors larger than q, counted with multiplicity,
would have product at least (q+1)² > F(q). Thus the increasing edges
inside S have in-degree and out-degree at most one, and strict increase
forbids cycles. Isolated vertices count as paths.

## Theorem 2. Exact reconstruction

Given the exceptional components define

    C = σ(3^f) σ(r^a) σ(p^e) / 2.

1. Every prime outside E congruent to 2 modulo 3 dividing C must
   have exponent exactly two in C. These primes are exactly T.
   Indeed no ordinary component can supply such a prime.
2. Put B = C ∏_{q in T} F(q). Let R consist of the split primes
   outside E dividing B. All belong to S. Also |S| = f − v₃(B).
3. Start with R. For each reached q, add every prime t outside E
   dividing F(q)/3 with t < q. Repeat to closure D. Then D = S.

For the last step, D is contained in S by perfectness and the order
argument. If S minus D is nonempty, choose its largest member t.
It receives no input from B. No larger member of S can feed t,
since every such member is already reached. There is no self-loop.
Lemma 1 allows at most one remaining unit, contradicting v_t(N)=2.

Consequently the ordinary support is uniquely determined for a fixed
exceptional tuple. The descent terminates even on inconsistent tuples,
since only labels at most max R are reached. Empty R gives empty S.
When S is nonempty, max S = max R. In particular the largest split
ordinary prime is already visible before any split source is expanded.
Every split ordinary prime lies on a descending path from R, possibly
of length zero. Selecting one larger parent per nonroot gives a forest.

A useful variant needs no full factorization. For any certified subset
of roots, a partially factored descent produces a lower bound on |S|.
More than f distinct reached labels already contradict perfectness.
A certified lower bound on v₃(B) improves this threshold accordingly.
Missing factors cannot justify absence of a parent or equality D=S.

## Local checks and sufficiency

Write d(t) for input from B plus input from strictly larger S labels.
Then d(t) is 1 or 2. When it is 1 there must be exactly one smaller
S root, which must be prime and present. When it is 2 no such source
is permitted. An increasing path starts precisely where d(t)=2.
These statements include repeated factors on descending edges.

For exact fixed tuples one must also check all omitted upward edges,
all exceptional valuations and any new targets. Equivalently verify

    B ∏_{q in D} F(q) = 3^f r^a p^e ∏_{q in D union T} q².

This is sufficient as well as necessary by multiplicativity. The
implementation compares prime counters, including unexpected labels.

## Hand example

Take (f,r,a,p,e)=(4,17,4,5,1). This small diagnostic uses no previous
exclusions. Here C = 11² · 88741 · 3 and F(11)=7·19. Thus T={11},
R={7,19,88741} and exactly three split labels are required. But

    F(88741) = 3 · 7 · 13 · 19 · 61 · 24889.

All five non-3 targets are smaller and ordinary. The resulting six
distinct split labels exceed three. Even just the new label 13 suffices.
This example illustrates the test and carries no claim of a new global
valuation bound.

## Replay and referee checklist

From the project root with standard Python 3.12 run

    python -m unittest discover -s tests -p test_ordinary_closure.py -v

The ten checks cover the mixed-residue counterexample, increasing
edges for split prime sources below 20000, descending closure, exceptional
stops, multiplicity, the example, nonsplit input, budget exhaustion and
malformed tuples and an unexpected upward target (19 feeds 127 for the tuple (6,17,4,13,1)). The finite scan is a regression check. The proof of
Lemma 1 is uniform. The audit uses exact integers and trial division.
Its limit bounds trial divisors, not exponent sizes or running time.
Use small inputs. Exhaustion returns unresolved. The low-level descend
helper assumes certified split seeds outside E.

Please rederive the root-sum argument, the largest-missing-label step
and the identity for B. Check separately that the final balance catches
new upward targets and that exceptional primes are never expanded as
ordinary. The exceptional tuple remains unbounded. This reconstruction
does not eliminate high 3 or H=2, or increase the known bound on f.
