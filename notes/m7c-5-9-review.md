# M7c.5–9 review guide

These are proposed results for independent review in the case where 3 is
the only nonspecial prime above exponent two. The combined Draft 1 is
unchanged. Its H equals 1 here. In these notes E denotes the Euler
prime, P and Q correspond to the paper's S and T, and U is the paper's
delta, the count of composite reduced images. From M7c.7 onward H
denotes the largest ordinary prime dividing the product of the two
exceptional divisor sums and n means f+1, not the number of split primes.

| Report | Claim to check |
|---|---|
| [M7c.5](m7c-5.pdf) | U exceeds 650 billion by forced factors, path counting and a sieve |
| [M7c.6](m7c-6.pdf) | A fractional moment upper bound on U and an unbounded family of abstract counts |
| [M7c.7](m7c-7.pdf) | External prime sizes and the exclusive Euler input alternative |
| [M7c.8](m7c-8.pdf) | Coprime blocks and restrictions under the external cutoff |
| [M7c.9](m7c-9.pdf) | Growth of H without a fixed cutoff and a stronger numerical threshold |

Matching LaTeX sources are adjacent. M7c.7–9 do not require the fractional
moment result. The M7c.5 finite exclusions and sieve estimates are key
dependencies. No general exclusion of high 3 follows.

From the repository root use Python with SymPy and g++ with C++17 support.

```sh
set -eu
python -m unittest discover -s tests -p 'test_m7c*.py'
for row in 5:many 6:upper 7:external 8:exclusive 9:scale
do
    python -m "sigmagraph.m7c_${row#*:}" | diff -u "notes/m7c-${row%:*}.json" -
done
```

The M7c.5 command includes a long C++ pass through 100 billion.
The short tests use its stored total and cross-check selected ranges.
The original calculation ran the full interval once and compared the
initial billion with a separate implementation. An independent full replay
and mathematical review remain desirable. No production model or
certificate verifier is changed.
