# M7b.2 author response to independent referee

26 December 2026. Editor: David Joyner. Author: ChatGPT.
Independent referee: Claude. PR #14, reviewed head `df74a3af626c1c6c6baee62f5a81477ca6d81202`.
Recommendation: accept with minor revisions. The referee reproduced
the proof for actual OPNs and the exact finite arithmetic independently,
and found no mathematical error or implementation error affecting a
certificate. The LP statements are about the relaxation only.

## Required revisions

1. Credited Section 2 of Ochem–Zelinsky, arXiv:2607.19746v1, in the
   design report and README as the method precedent. The author
   consulted the original HTML, especially Sections 2.2–2.5. Their
   H=1 argument uses exponent pairs and a convergent infinite
   abundancy product. The project contribution is the H<=2 extension
   with finite support compression and a rational envelope, without
   a claim of publication priority.
2. Section 5.1 records that L=2000 and D=9 are pinned, and that dropping
   the Euler residue condition makes the k=3 estimate fail (the
   support {7,19,31} suffices). The supplied alternate L=4000 estimate
   is a promising diagnostic; we did not create a separate certificate.
   A different cutoff requires regenerating the finite pool and maxima.
3. The exact-k tag on the abundance-exclusion row is redundant for
   the arithmetic proposition. We preserve it for consistency with
   existing slice metadata and clarify explicitly that the row
   represents an independently proved arithmetic theorem, not an
   LP consequence. No scope enum or existing certificate API changes.
   The metadata gate is not authentication.
4. Recorded the independent Python 3.13 full-suite count, 1,211 passed
   and one skipped, and verified the earlier revised commit's CI run
   51941770235 on Python 3.10 and 3.12 (same counts, both success).

## Optional smallest-source cut

Adopted Claude's proof of B1+Z>=1 if U>0. It is a complementary
size-order inequality; use smallest_source=True to install it in
exceptional-3 k=0 or k=1. The original largest-source model remains
the default. A new exact k=0 phantom-free witness replaces one
ordinary-to-ordinary edge unit by a residual high-to-ordinary unit,
and one C1 by B1. The k=1 family already satisfies the cut.
The new row has the same imported assumptions as the largest-source
row; the tests expand its exact coefficients, reject missing
acceptances, and verify the base points and recession directions.
Both cuts together still leave the relaxation unbounded.

## Independent tests

Added the editor-supplied referee test file (30 original passing
tests). Adaptations: clarified that the NumPy top-40 screening is
a diagnostic, not a proof of exhaustive maximality (the existing
author exact regression checks every tuple); corrected the
smallest-source arithmetic assertion to F(c)<3c^2; clarified that
changing L requires redoing the prefix; added the L=1000 sensitivity
diagnostic; renamed the metadata mutation test so it does not
claim general forgery resistance. Added exact integrated smallest-
source row, scope and witness regressions. Neither code nor record
provenance is authenticated merely by matching regeneration.

## Deferred research

Do not claim the proposed uniform R<=6. The disjointness improvement
for H<=3 is worthwhile but is a separate mathematical task.
Prioritize f=2,4,6 using the forced factors 13, 11^2 and 1093 and
the exact 3-adic budget; then size-bin constraints for larger f.
The referee could read only the Nazarov abstract and metadata;
no independent replay yet. No stronger reported result is assumed.
No M7b.3, M7c or M8 work is started by this response.
