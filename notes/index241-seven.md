# Excluding high 7 at index 241

Proposed follow-up to the index-241 reduction, for independent review.

**Lemma.** Let N be odd perfect with exactly two nonspecial prime
exponents at least four. Suppose 241 divides f+1 where f is the exponent
of 3. Then 7 cannot have exponent at least four.

Assume otherwise. Since f ≥ 240, the high primes are 3 and 7.
Every other prime divisor except the Euler prime is ordinary (exponent
two). Write u → v for v dividing F(u) = u²+u+1. If u is ordinary
and v prime, v divides N by σ(N)=2N. For an Euler prime p the odd
part of p+1 divides N since its exponent is odd.

Set A = 553788718707122198751861425724478919, Q = 36490245061,
R = 208513. The prime A divides (3^241−1)/2 and hence N.
It is 3 modulo 4 and therefore ordinary. Since A → Q, Q divides N.

1. If Q is Euler, 23 divides (Q+1)/2. Follow
   23 → 79 → 43 → 631 → 433 → 37. All these primes are ordinary.
2. Otherwise Q → 36919 → R, since 36919 is 3 modulo 4.
   If R is ordinary, 43² divides F(R). Also
   43 → 631 → 307 → 43. All three cycle primes are 3 modulo 4
   and ordinary. The distinct sources R and 307 give at least
   three inputs at 43, exceeding its exponent two.
3. Thus in the second case R must be Euler. Then 137 divides
   (R+1)/2 and F(137) is divisible by both 37 and 73.
   These three primes are ordinary.

In either Euler case the Euler role is occupied. Follow the ordinary chain

    37 → 67 → 31 → 331 → 5233 → 42073 → 19.

Write I(m)=σ(m)/m. By multiplicativity and monotonicity on prime powers,

    2 = I(N) ≥ I(3^8) I(7^4) I(19²) I(31²) I(37²) I(67²) I(t²).

For Q Euler take t=23, giving 91540050283643/43983302712957 > 2.
For R Euler take t=73, giving 2086881399504317/1033843189099833 > 2.
This proves the lemma without any assumption about divisors of a+1.

**Conditional consequence.** Combined with the earlier index-241
reduction forcing high 7, this excludes 241 dividing f+1 under H=2.
The lemma alone does not handle A high. That case still uses the
earlier second repunit factor and tree 0. If the project's earlier
conditional f ≥ 240 is accepted, parity gives f ≥ 242. No exclusion
of 7 in general or of all H=2 follows.

**Replay.** Run python tests/test_index241_seven.py without optimization.
The file checks all displayed divisibilities, primalities and ratios.
For each large candidate n in links, every prime divisor l of n has
the order of 2 modulo l divisible by every listed q, by the power and
gcd checks. Their product exceeds √n, ruling out l ≤ √n.
All remaining primalities use trial division. Review role exhaustion
and the two distinct sources of input at 43 by hand.
