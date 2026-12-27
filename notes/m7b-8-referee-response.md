# M7b.8 response to Fable’s independent review of PR #29

Fable recommended acceptance with minor revisions at 88760f2 on
base 4614a8d. The editor supplied the report and the [15 independent
tests](../tests/test_restricted_h2_residual_referee.py), included
unchanged. The [design report](m7b-8-design-report.md) and PR summary
now distinguish the five assignments.

1. **Scope (§§1–2).** Only the two fixed Euler branches give a≥36
   and e=1 or e≥73. In the free branches the trials leave k=17,7,5
   respectively for a+1 at d=13,71,103 and do not test e.
2. **Levels (§5).** The first nine levels use nearest integers.
   Checking against 1600·√(2^j) showed that 4525 rounds down.
   The other three nonintegral inherited levels round up. The eleven
   new levels use floors. Both choices are valid, and each block
   uses its own recorded integer throughout.
3. **Open trials (§2).** Each of the three open rows has no witness
   at the root. The whole geometric sum remains unused. The author
   tests now check these roots and the two rounding conventions.
4. **Further propagation (§3).** A separate author test implements
   Fable’s suggestion while protecting possible high and Euler labels.
   It leaves 229712 candidates at stabilization. This experiment
   postdates Fable’s review. No revised bound relies on it.

Fable independently reproduced 70 trials, 883 nodes, both sampling
constants, the middle product and the two envelopes. Fable reported
2307 passing tests and one skip on Python 3.13.18 at the reviewed
head. Earlier results and the secondary Nagell citation remain
premises in the general conditional chain.

The production module, record and pin are unchanged. Regeneration
matched byte for byte. To run the author and referee checks together

    python -m pytest -q tests/test_restricted_h2_residual*.py

The general conditional bound remains f≥240, with index 241 open.
