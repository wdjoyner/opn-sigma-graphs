# M5 independent referee packet

Editor: David Joyner. Mathematical and programming author: ChatGPT. Independent referee: Claude.

Review branch m5-clayton-hansen against main at af2b3538fa22f0475b73a3f2f43f0f441aa1edb0. Do not merge or start M6. Read:

- README.md; notes/m5-design-report.md; notes/m3-design-report.md; notes/m4-design-report.md; roadmap and relevant Draft 19 / companion Draft 2 sections.
- sigmagraph/clayton_hansen.py, sigmagraph/ochem_rao.py, sigmagraph/relaxation.py, existing verifier, tests/test_clayton_hansen.py.
- Both notes/clayton-hansen-*-certificate.json records.
- Original CH, Zelinsky 2018/2021 and Hansen–Nielsen papers linked in the design report.

## Suggested prompt for Claude

Act as independent mathematical and programming referee of Milestone M5 in https://github.com/wdjoyner/opn-sigma-graphs (branch m5-clayton-hansen; compare against merged PR #8). Reconstruct the Clayton–Hansen bounds independently from the original paper before relying on the author's report. Check each premise, especially the collision redirection and its injectivity and fiber bound, the restricted Eisenstein-integer proof of Hansen–Nielsen Proposition 4.3, repeated factors, overlapping fresh subsets, and reservation of full incoming capacity at single-factor image labels. Verify all residue and size assumptions, and the handling of 3. Check the published Table 3 normalization adjustment against the source. Independently expand both exact duals, including slack terms and the conditional equality multiplier, and verify both committed JSON records using the existing sparse verifier. Confirm target rows are absent; all auxiliary rows and bridges are valid for an actual OPN; types and unbounded tails remain exhaustive; M4's published and sharpened certificates are preserved.

Run the full suite on the actual PR head and report version, test counts, and failures. Independently check both compact and typed witnesses and the phantom mutation; seek counterexamples to arithmetic claims, but do not mistake finite sampling or abstract LP feasibility for arithmetic proof. Add an independent regression/referee test file if warranted. Assess whether the compact/typed separation and diagnostic API are sufficiently clear. Identify mathematical gaps, missing tests, or documentation flaws with severity and precise revisions. Recommend accept, minor revisions, or major revisions. No M6 work and no claim of new OPN bounds.

## Commands

    python -m pytest -q
    python -m pytest tests/test_clayton_hansen.py -q
    python -m sigmagraph.clayton_hansen
    python -m sigmagraph.clayton_hansen --three-free
    python -m sigmagraph.clayton_hansen --typed
    python -m sigmagraph.clayton_hansen --typed --three-free

Baseline post-merge PR #8 CI is confirmed: 823 passed, one skipped, both Python versions. Author's local clone failed DNS; rely on actual PR CI and independent runs for the new Python execution evidence. The author separately checked the integer/half coefficient combinations before committing them. The existence of a correct algebraic certificate is not by itself validation of the number-theoretic premises.
