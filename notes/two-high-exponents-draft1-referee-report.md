# Referee report: M7b.9–15 and "Two high exponents in an odd perfect number", Draft 1

**Reviewed:** PR #41 as merged on main at `aa1cb62` (38 files: `notes/two-high-exponents-draft1.tex`, the M7b.9–15 notes and records, nine new `sigmagraph` modules, nine test files)
**Referee:** Claude (ChatGPT is the author; David Joyner is the editor)
**Date:** January 1, 2027

## Recommendation

**Accept with minor revisions.** I found no error in any theorem, table entry or recorded constant. One displayed formula (the choice of K in Section 7) is wrong as stated for small weights and needs a one-line repair; it is correct in the range the paper actually uses. The other revisions concern scope statements, stale labels left by the merge, and exposition.

## What I checked, and how

| Item | Check | Result |
|---|---|---|
| Review packet | Ran every command in `notes/m7b-9-15.md` | 69 unit tests pass; `m7b-12-arithmetic-record.json` and `high103-record.json` reproduce byte for byte (full 4·10⁹ replay, 1 min 42 s) |
| Theorem 2.1, arithmetic | My own script: 2AB = 3²⁴¹−1, residues mod 12, v₇(F(A)) = 3, v₇(F(B)) = 1, every edge and primality in the three chains, both fractions | All correct; fractions are 2.0812 and 2.0186 |
| Theorem 2.1, primality of A and B | Read the certificate logic (minus rows and quadratic-ring plus rows); independent BPSW test | Logic is sound; both pass |
| Theorem 2.1, tree zero | Rebuilt with my own code and a different factoring routine, in two expansion orders | Closed both ways: 15 nodes (smallest first), 14 nodes (largest first), 2 capacity leaves, 1 abundancy leaf, none open |
| Lemma 3.1, Theorem 3.2 | By hand; example (4,17,4,5,1) by factoring | Correct; F(88741) = 3·7·13·19·61·24889 |
| Theorem 4.1 | Every step by hand; local estimate and spacing lemma by brute force on the 12,970 split primes below 300,000 | Correct; worst ratios 0.83274 (< 5/6) and 0.33144 (< 1/3); no spacing violation |
| Proposition 5.1 | Factored (M+1)/2, F(Q), F(1129) | Correct; M and Q prime |
| Section 5.2 sieve | Read `high103.cpp` line by line; wrote an independent NumPy implementation | Identical output at 10⁸ (890748, 241700, 5605, 1.022702839214004794) and at 10⁹ (7850689, 1949410, 44699, 1.027243183787361492) |
| Theorem 5.2 | Checked the sieve inequality, the omission factors, the integral and the exponential bound by hand; recomputed G₀ and all six rows in floating point | All six rows agree to 10⁻⁷ (mine are slightly lower because I used exp itself) |
| Section 5.4 | Recomputed | 1.5419·10¹⁸ and 6.339·10¹⁷ |
| Section 6 | Every inequality by hand | Correct |
| Theorem 7.1 | By hand | Correct |
| Theorem 7.2 | Redid the scan of 1646 positions with Miller–Rabin and the full absent list; checked the five table rows, both lifts and the class count | 1616 / 25 / 5 as stated; lift digits are 0.828M and 0.172M |
| Inherited constants | Compared with the M7b.7 and M7b.8 reports | Quoted faithfully |
| Paper source | Compiled with pdflatex | 9 pages, no overfull boxes |

Not redone here: the M7b.5–8 premises (reviewed at PRs #26–29), and an independent run of the sieve between 10⁹ and 4·10⁹. I could not read the CI status from this session.

## Findings

### 1. The displayed K is too small for small W (Section 7; M7b.15 §5; `ordinary_inputs.bounds`)

The derivation gives J·log_M p ≤ log_M F(W) + √(2W)/715, and K must be an integer at least that large. The paper takes

    K = ⌊log_M F(W)⌋ + 1 + ⌊√(2W)/715⌋,

which can fall short when the two fractional parts add to more than one. Example: W = 245,000 and p = 3217. Theorem 7.1 allows J = 15, and 3217¹⁵ > M, yet the formula gives K = 1. The code returns K = 1 for this input as well.

The formula is safe once √(2W)/715 ≥ 13, that is W ≥ 4.2·10⁷, because 1/715 overstates the true coefficient log_M 3217/(√3217−1) ≈ 1/776 by about 8%. In a random scan I saw no failure above W ≈ 10⁶. Under Theorem 5.2, W exceeds 3n² > 10¹⁷, so nothing downstream is affected.

Fix: either add 1 to K, or state W ≥ 4.2·10⁷ as a hypothesis; add a test at W = 245,000.

### 2. Say in each statement what it assumes

- Theorem 2.1 is unconditional given H = 2, and the paper should say so plainly; it is the strongest result here.
- Theorems 3.2 and 4.1 need "3 is one of the two high primes." That is in Section 1 but not in the abstract or the statements.
- Theorem 7.2 and Sections 6–7 rest on r = M, p ≥ 3217, 3 ∤ a+1 and the absent list, all inherited from M7b.5–8. Theorem 5.2 says "under the stated inputs"; Theorem 7.2 and Section 6 should too.
- Proposition 5.1 has a self-contained proof once the two roles are given. Only the role reduction is inherited. Worth saying.

### 3. Labels left stale by the merge

- `index241.py` (docstring) and `index241.json` (`scope`) still say "reduction only" and "No full index exclusion." The exclusion is completed in `tests/test_index241_seven.py`, which is a test, not a module with a record. Suggest moving the high-7 check into `index241.py` and the record.
- Trees 3–41 in the record are no longer needed (the paper says so). Mark them as diagnostics in the JSON.
- README (lines 1114, 1144) and the roadmap still say index 241 is open and f ≥ 240.
- The paper does not state the new conditional bound. With 241 removed, what is the first index not divisible by any forbidden divisor? That number belongs in Section 8.
- `m7b-14-bounds.md` still states the 151M gap and uses H for ordinary input at M. A one-line pointer to M7b.15 at the top would do.

### 4. Theorem 5.2 is hard to check from the paper alone

The argument is right, but it is compressed to the point where a reader must open M7b.12. Suggestions:

- Display the sieve inequality being used: a set in an interval of m integers that avoids ρ(ℓ) classes at each prime ℓ ≤ D has at most (m + kD²)/G(D) elements. Montgomery–Vaughan state this form as their Corollary 1; citing it directly would replace the Fourier sketch.
- Display G₀(D) as a formula, with the omission factor.
- Say why "at most 2D are lost" (two inputs per split target through D).
- Section 5 reads as if 1.0227… replaces 1.0314…. They multiply: the first covers labels through 10⁵, the second (10⁵, 10⁸], and 1.0295… covers (10⁵, 4·10⁹].
- Rows 3 and 4 of the table are superseded by rows 5 and 6. Either drop them or say they are kept for comparison.
- The last row has margin 4.4·10⁻⁵. That is fine, but say the caps are what this choice of blocks gives and not a natural limit.

### 5. Relation to the earlier paper and to the literature

- The repository already holds "Odd perfect numbers with two large even exponents" (Draft 4). The new title differs by one word, the new paper does not cite it, and it restates its hypotheses as "[CJ26] project reports." Cite the earlier paper and say in the introduction what is new.
- The bibliography has four entries, two of them to this repository. The README cites Ochem–Rao, Nielsen and Ochem–Zelinsky for the inputs behind M7b.5–8; the paper should carry those citations.

### 6. House style

- Abstract: the first sentence should name the AI model and the editor's role; the second points to the acknowledgments. The editor is not named in the abstract now.
- The introduction needs a notation subsection and a literature-review subsection.
- Glossary entries are one sentence each. The guide asks for two or three sentences with a short example, and fuller treatment of central terms (here: input, initial target, irregular source, rising source, absent prime). "Irregular," "rising," "absent" and "retained" are missing.
- Sections 5, 6 and 7 have no worked example. The M7b.15 note has one (W = 10⁶M gives H_M ≤ 103); the M7b.11 note has one (R ⊆ {601} forces n ≤ 34). Both could move into the paper.
- There is no revision log for the paper itself.

### 7. Small points

- Proof of Theorem 4.1: "and bounds their sum for a nonempty list" has lost its subject (the product bounds the sum). After "the three values of G are 19, 61 and 127" add "all prime, so these q lie in U."
- Proof of Theorem 2.1: say that Q is ordinary in the second case because the high primes are 3 and 7.
- Proposition 5.1: the cofactors 242280845729103 and 182253 are composite (3·271·174877·1704103 and 3·79·769). Say that they are not needed.
- [CW26]: the factorization is verified by multiplication, so the table is a pointer only. Say so, since a reader cannot check a dated table.
- `ordinary_inputs.py` and `index103_bounds.py` each define their own `log_floor`/`fl`, `F` and `require`. Harmless, but one shared helper would be easier to audit.

## Summary for the editor

The mathematics holds up. The index-241 exclusion is correct and can be checked almost entirely by hand once A and B are known to be prime. The weighted cut (Theorem 4.1) is a clean new inequality and I could not break it. The 178-billion bound follows from the stated inputs, and the sieve behind it agrees with an independent implementation. Index 103 with M high remains open, as the paper says.

## Disposition (added January 1, 2027)

Draft 2 (`notes/two-high-exponents-draft2.tex`) addresses findings 1, 2, 4, 5, 6 and 7, and the code and label parts of finding 3. See `notes/two-high-exponents-revision-log.md`.
