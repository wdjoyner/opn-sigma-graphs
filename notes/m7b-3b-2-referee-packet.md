# M7b.3b.2 independent referee packet

Editor David Joyner; author ChatGPT; independent referee Claude.
Base merged PR #17. Please do not merge until the editor decides.
The proposed result is full exclusion of Euler 5 conditional on
the previous M7b.3b reductions, not the full f=2 exclusion.

Read the [design report](m7b-3b-2-design-report.md),
[exact arithmetic summary](m7b-3b-2-arithmetic-record.json),
and sigmagraph/restricted_h2_ordinary_three_refined.py. Compare
the prior M7b.3b and M7b.3c proof methods and scope conventions.

1. Reconstruct the two budgets, Lemma 1 (61 cannot feed 5),
   and Lemma 2 (13 high, r supplies all e copies of 5).
   Verify the elementary primitive-target lemma for every
   level, including hypotheses and absence of an implicit
   mod3 restriction. Reconstruct the incoming capacity
   contradiction at ordinary 13 for j=2,3.
2. Independently check every ordinary and cyclotomic witness
   by primality and modular arithmetic. Distinguish witnesses
   from complete factorization and validate the four final
   discovery-branch closures.
3. Reconstruct the finite coverage argument. Independently
   enumerate eight small r candidates, nine lower-abundance
   seed exclusions, 81 first seed closures and 25 second
   assignments. In particular, verify why an unknown r
   outside the first seen set cannot invalidate its proof.
   Try a different closure traversal order; if it changes
   the candidate list, distinguish weaker diagnostics from
   mathematical counterexamples. Inspect full replay() trace.
4. Independently compute A,T as exact rationals, prove the
   finite-slot class and regular class are disjoint, check
   all degrees above D and unknown r>=541. Test margins and
   alternate grids, degrees, slots and label cutoffs. No
   exponent or absolute label cap is permitted.
5. Check the Case B exact 5-adic identity and two divisibility
   exclusions; check Case C disjoint triples and four
   residual ordered assignments. Do not treat these necessary
   assignments as possible OPNs.
6. Check that the optional typed model leaves all earlier
   rows/columns intact; scope, row name, slice, multiplier
   and explicit acceptances; reconstruct canonical row,
   mutate metadata, and distinguish the gate from theorem
   authentication. Earlier certificate semantics must remain.
7. Run the complete suite and new independent tests. Report
   Python version, counts, and any failures. Do not assume
   author standalone replay implies integrated CI.
8. If Nazarov's actual manuscript or supplements can be
   obtained, assess overlap, dependencies and priority
   separately. Do not introduce his reported theorem as
   a premise without review.

Recommendation requested: accept, minor revisions, major
revisions, or reject. Please identify any proof gap, even
if an exact computation happens to reproduce the counts.
No work on M7c or M8 is requested.
