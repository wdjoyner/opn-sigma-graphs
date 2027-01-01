# M7b.16 — Prime indices 251 through 373 under H = 2

Proposed for independent review, 1 January 2027. Mathematics and programming
by Claude (Fable). Editor David Joyner. **Not yet refereed.**

## Claim

Let N be odd perfect in Euler form with exactly two nonspecial exponents at
least four (H = 2), and let f = v₃(N). Then f+1 is divisible by none of

    251 257 263 269 271 277 281 283 293 307 311
    313 317 331 337 347 349 353 359 367 373.

These are all the primes d with 241 < d ≤ 373. The argument uses only Euler
form, σ(N) = 2N and the recorded arithmetic. It does not use the M7b.5–8
premises or any earlier lower bound on f.

**Consequence, conditional on the earlier premises.** The 57 divisors of
Proposition 3.1 of the two-large-exponents paper, together with 13, 71 and 103,
leave only primes among the odd numbers in [241, 377]. With the index-241
exclusion of M7b.9, the earlier conditional bound f ≥ 240 becomes **f ≥ 378**.
The first index not examined is 379. It was not tried.

## Method

Fix d and suppose d divides f+1. Then M_d = (3^d−1)/2 divides σ(3^f), f ≥ 250,
3 is high, and exactly one other prime r is high. Start from known prime
factors of M_d, each with one input. At each node take the smallest unexpanded
tracked prime q and branch:

* **high**, if no tracked prime is high yet. Nothing is forced.
* **special**, if no tracked prime is special yet and q ≡ 1 mod 4. The known
  prime factors of (q+1)/2 are forced.
* **ordinary**, if q has at most two inputs. The known prime factors of
  q²+q+1 are forced.

A node closes when a certainly ordinary prime has more than two inputs, or when
the lower abundancy product exceeds two. A prime is certainly ordinary if it
was expanded as ordinary, or if it is unexpanded while the high role is taken
and either the special role is taken or q ≡ 3 mod 4. The product uses
σ(3^(d−1))/3^(d−1), σ(q⁴)/q⁴ at the high prime, 1+1/q+1/q² where the exponent is
certainly even, and 1+1/q elsewhere. The case in which r or p is never tracked
is the path that never takes the high or special branch. Its end is an open
leaf unless a contradiction appears first.

All 21 trees close: 2995 nodes, 247 capacity leaves, 443 abundancy leaves,
no open leaf.

## Data and certificates

`notes/m7b-16-certificates.json` holds

* `rows`: for each d, the prime factors of M_d used (2 to 8 of them). The
  replay checks each divides M_d.
* `extra`: 185 primes above 10⁵ added to the trial pool (all primes below 10⁵
  are always used). Unfactored cofactors contribute nothing.
* `orders`: for each of 155 primes above 10¹⁰, a base and the complete
  factorization of q−1. The replay checks the base has order q−1, recursively.
  Smaller primes are checked by trial division.

The factors of M_d for 251, 257, 311, 313, 317, 331, 347, 349, 359, 367 and 373
were read from the [Cunningham table](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt),
row by row. The others were found by trial division and PARI. The table and
PARI are pointers only. Divisibility and primality are checked by the replay.
At 349 and 373 the two factors of M_d have 80 and 87, and 73 and 106 digits.
Both are needed and both carry complete certificates.

## Checks made by the author

* Two implementations: an exploratory one with PARI factoring and this
  standard-library replay. Node and leaf counts agree on all 21 trees.
* Controls: with the single label M_d the trees for d = 13 and 103 stay open,
  as they must. With the single label 503 the tree for 251 has one open leaf
  (503 high).

## Reproduction and referee checklist

From the project root with Python 3.12 and the standard library (about 1 s):

    python -m sigmagraph.index_frontier > /tmp/m7b16.json
    diff -u notes/m7b-16-record.json /tmp/m7b16.json
    python -m unittest discover -s tests -p test_index_frontier.py -v

Please check independently

1. that the three-way branch is exhaustive, including an exceptional prime
   that is never tracked;
2. the definition of "certainly ordinary" for unexpanded primes;
3. that each abundancy factor is a true lower bound in its role;
4. the trees in a different expansion order;
5. the finite check that the odd numbers in [241, 377] with no divisor among
   the 57 and not divisible by 13, 71, 103 are exactly the primes.

## Not claimed

No exclusion of H = 2. No statement about 379 or beyond. The indices 13, 71
and 103 are untouched, since M_d is prime there and the high branch stays open.
