"""Checks for "Graph-theoretical equivalences to the odd perfect number conjecture".

Run from the repository root:  python examples/graph_equivalences.py [limit]

Needs SymPy.  Uses the rank routines of examples/orientation_rank.py.
"""
import itertools
import os
import sys
from fractions import Fraction as Fr

from sympy import Matrix, divisor_sigma, factorint

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orientation_rank import setup  # noqa: E402


def val(x, primes):
    fn, fd = factorint(x.numerator), factorint(x.denominator)
    return [fn.get(p, 0) - fd.get(p, 0) for p in primes]


def circuit_check(n):
    """Theorem 4.1: the valuation vectors of I(q^a) and of the multiplier form a circuit."""
    fn = factorint(n)
    k = Fr(int(divisor_sigma(n)), n)
    primes = sorted(set(fn) | set(factorint(int(divisor_sigma(n)))))
    X = [val(Fr(int(divisor_sigma(q**a)), q**a), primes) for q, a in fn.items()]
    target = val(k, primes)
    assert [sum(c) for c in zip(*X)] == target
    M = Matrix(X + [target])
    assert M.rank() == len(X)
    for j in range(M.rows):
        assert Matrix([M.row(i) for i in range(M.rows) if i != j]).rank() == M.rows - 1


def arborescence_check(n):
    """Theorem 4.4: the kernel of diag(in-degree) - W is spanned by arborescence counts."""
    fn = factorint(n)
    S = sorted(fn)
    W = {(s, r): factorint(int(divisor_sigma(s**fn[s]))).get(r, 0) for s in S for r in S}
    indeg = [sum(W[(s, r)] for s in S) for r in S]
    L = Matrix(len(S), len(S), lambda i, j: (indeg[i] if i == j else 0) - W[(S[i], S[j])])
    (ker,) = L.nullspace()

    def count(root):
        total, others = 0, [v for v in S if v != root]
        for parents in itertools.product(S, repeat=len(others)):
            par, weight = dict(zip(others, parents)), 1
            for v, u in par.items():
                weight *= 0 if u == v else W[(u, v)]
            if not weight:
                continue
            for v in others:
                seen, x = set(), v
                while x != root and x not in seen:
                    seen.add(x)
                    x = par[x]
                if x != root:
                    break
            else:
                total += weight
        return total

    kappa = [count(s) for s in S]
    assert all(ker[i] * kappa[0] == ker[0] * kappa[i] for i in range(len(S)))
    return S, kappa


def reduced(D, A, q=0):
    """The q-reduced divisor linearly equivalent to D (Dhar's burning algorithm)."""
    m, D, deg = len(D), list(D), [sum(r) for r in A]
    while True:
        bad = [v for v in range(m) if v != q and D[v] < 0]
        if not bad:
            break
        v = bad[0]
        D[v] += deg[v]
        for u in range(m):
            if u != v:
                D[u] -= A[v][u]
    while True:
        burnt, changed = {q}, True
        while changed:
            changed = False
            for v in range(m):
                if v not in burnt and D[v] < sum(A[v][u] for u in burnt):
                    burnt.add(v)
                    changed = True
        if len(burnt) == m:
            return D
        for v in [v for v in range(m) if v not in burnt]:
            for u in burnt:
                D[v] -= A[v][u]
                D[u] += A[v][u]


def linear_equivalence_census(limit):
    """Proposition 5.4: integers whose orientation divisor is equivalent to A(n)."""
    hits = []
    for n in range(2, limit):
        V, A, indeg, _ = setup(n)
        if 2 not in V:
            continue
        f2 = factorint(2 * n)
        if sum(indeg) != sum(f2.values()):
            continue
        seen, stack = {0}, [0]
        while stack:
            v = stack.pop()
            for u in range(len(V)):
                if A[v][u] and u not in seen:
                    seen.add(u)
                    stack.append(u)
        if len(seen) < len(V):
            continue
        diff = [indeg[i] - f2.get(V[i], 0) for i in range(len(V))]
        if not any(reduced(diff, A)):
            hits.append(n)
    return hits


if __name__ == "__main__":
    for n in (6, 28, 496, 8128, 120, 672, 30240, 32760, 523776, 2178540):
        circuit_check(n)
    print("circuit form holds for ten perfect and multiperfect numbers")
    for n in (28, 120, 672, 30240):
        print("arborescence counts", n, *arborescence_check(n))

    def I(q, a):
        return Fr(sum(q**j for j in range(a + 1)), q**a)

    assert I(3, 2) * I(7, 2) * I(11, 2) * I(13, 2) * Fr(22022, 22021) == 2
    assert 22021 == 19**2 * 61 and 22022 == 2 * 7 * 11**2 * 13
    print("Descartes product is exactly 2")
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
    hits = linear_equivalence_census(limit)
    perfect = [n for n in hits if int(divisor_sigma(n)) == 2 * n]
    print("linear equivalence below", limit, ":", len(hits), "integers; perfect among them:", perfect)
    print("first few:", hits[:12])
