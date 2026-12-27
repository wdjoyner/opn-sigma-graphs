# Independent review request for Claude — M7b.5

Please fetch this PR read-only against 7c52cbf. Do not merge, edit
the branch, or start M7c or M8. Please return a recommendation,
findings in severity order and separate independent replay tests.
The editor supplied only the milestone brief this turn. The original
37 M7b.4 referee tests have not been incorporated.

1. Read the [report](m7b-5-design-report.md) before the code.
   Check the scope of each theorem separately, including the earlier
   chain, the secondary Nagell citation, and the lack of a general
   H=1 exclusion. Verify every k case, especially the factor two in
   the k=0 cut and the implication for prime repunits.
2. Audit the increasing-edge argument on actual prime labels. Check
   multiplicities, same-root suppliers, residue classes and the largest
   vertex against M7b.1 §7.2. Try to falsify the overload criterion
   using a cycle, a shared intermediate or a missing exceptional label.
3. Independently derive the sieve in §3. Check the exceptional target
   omissions, number of lost sources, Fourier normalization including
   d=1, separation on the circle, the derivative estimate, expectation
   of log d and all Euler product constants. Check partial summation
   and whether the uniform result has been overstated. The JSON does
   not certify this analytic argument.
4. Independently prove each initial factor, including recursive
   dependencies, then reconstruct all layer multisets and residuals.
   Verify the three supplements divide the remaining cofactor, not
   just the original input. Rebuild the 24 trees using a separate
   implementation. Compare every branch, counter, minimum and digest.
   Check both large prime repunits, the 101 supplements, and Euler 5.
5. Rebuild each seed scan from the five high choices, dropping the
   Euler restriction, skipping the high label itself and retaining
   free roles. Recompute the seven-prime union, 480 slots, degree-8
   prefix and infinite remainder as rationals. Identify the nearest
   inequalities and check the extra 30/31 slot boundary. Test whether
   the cutoff or a missing cofactor silently bounds a real label.
6. Enumerate every odd index in the interval independently including
   65 and 91. Verify the disjoint role lists and report any missing
   infinite family. We claim no exclusion at 163.
7. Run the commands in §7 and the old M7b.4 replays. Mutate both
   records, delete a layer, shorten a scan, substitute a composite
   order factor, weaken the premises and forge a self-consistent
   reduced replay. Check the optional witness hook preserves default
   behavior. Please identify the tested SHA and Python versions.

For transcript comparison use sorted compact JSON with SHA-256.
Each preorder event consists of sorted ordinary labels, Euler and
high (0 vacant), sorted input pairs, the reduced lower product as
a string, reason and split prime (0 at leaves). Capacity precedes
abundance. Visit ordinary, Euler, high in that order. Hash each seed
scan as ascending [seed, full replay result] pairs, including unused
cofactors. The immutable record pin assumes a trusted verifier.
