"""Checks for "Graph-theoretical equivalences to the odd perfect number conjecture", Draft 4.

Run from the repository root:  python examples/graph_equivalences.py

Needs SymPy.  Uses examples/orientation_rank.py to build the sigma-graph.
"""
import itertools
import os
import sys
from fractions import Fraction as Fr
from math import lcm

from sympy import Matrix, divisor_sigma, factorint

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orientation_rank import setup  # noqa: E402

TEN = (6, 28, 496, 8128, 120, 672, 30240, 32760, 523776, 2178540)


def sigma(n):
    return int(divisor_sigma(n))


def val(x, primes):
    fn, fd = factorint(x.numerator), factorint(x.denominator)
    return [fn.get(p, 0) - fd.get(p, 0) for p in primes]


def is_circuit(rows):
    M = Matrix(rows)
    if M.rank() != M.rows - 1:
        return False
    return all(
        Matrix([M.row(i) for i in range(M.rows) if i != j]).rank() == M.rows - 1
        for j in range(M.rows)
    )


def circuit_check(n):
    """Valuation and enlarged circuit forms (and so the fixed matroid form) for n with sigma(n) = k n, the multiplier k replacing 2."""
    fn = factorint(n)
    k = Fr(sigma(n), n)
    primes = sorted(set(fn) | set(factorint(sigma(n))))
    X = [val(Fr(sigma(q**a), q**a), primes) for q, a in sorted(fn.items())]
    target = val(k, primes)
    assert [sum(c) for c in zip(*X)] == target
    assert is_circuit(X + [target])
    m = len(X)
    aux = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        aux[i][i] += 1
        aux[i][(i + 1) % (m + 1)] -= 1
    Y = [[-c for c in target] + aux[0]] + [X[i] + aux[i + 1] for i in range(m)]
    assert is_circuit(Y)


def enlarged_circuit_fails(n):
    """Enlarged circuit form for a number that is not perfect: the enlarged vectors are independent."""
    fn = factorint(n)
    primes = sorted(set(fn) | set(factorint(sigma(n))) | {2})
    X = [val(Fr(sigma(q**a), q**a), primes) for q, a in sorted(fn.items())]
    m = len(X)
    aux = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        aux[i][i] += 1
        aux[i][(i + 1) % (m + 1)] -= 1
    Y = [val(Fr(1, 2), primes) + aux[0]] + [X[i] + aux[i + 1] for i in range(m)]
    return Matrix(Y).rank() == m + 1


def arborescence_check(n):
    """Arborescence kernel: the kernel of diag(in-degree) - W is spanned by arborescence counts."""
    fn = factorint(n)
    S = sorted(fn)
    W = {(s, r): factorint(sigma(s**fn[s])).get(r, 0) for s in S for r in S}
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
    assert kappa == cofactors(L)
    return S, kappa


def cofactors(L):
    """Determinants of L with row and column i deleted (directed matrix-tree theorem)."""
    k = L.rows
    if k == 1:
        return [1]
    return [int(L.minor_submatrix(i, i).det()) for i in range(k)]


def arborescence_form(n):
    """Arborescence equivalence and its even analog.  None if the closure assumptions fail;
    otherwise whether kappa > 0 and (diag(target) - W) kappa = 0."""
    fn, fs = factorint(n), factorint(sigma(n))
    S = sorted(fn)
    if n % 2:
        if fs.get(2, 0) != 1 or any(p != 2 and p not in fn for p in fs):
            return None
        target = [fn[q] for q in S]
    else:
        if any(p not in fn for p in fs):
            return None
        target = [fn[q] + (q == 2) for q in S]
    k = len(S)
    W = Matrix(k, k, lambda i, j: factorint(sigma(S[i] ** fn[S[i]])).get(S[j], 0))
    indeg = [sum(W[i, j] for i in range(k)) for j in range(k)]
    kappa = Matrix(cofactors(Matrix.diag(*indeg) - W))
    if any(x <= 0 for x in kappa):
        return False
    return (Matrix.diag(*target) - W) * kappa == Matrix([0] * k)


def reduced(D, A, q=0):
    """The q-reduced divisor linearly equivalent to D on a connected multigraph (Dhar)."""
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


def components(A):
    m, seen, out = len(A), set(), []
    for i in range(m):
        if i in seen:
            continue
        comp, stack = [i], [i]
        seen.add(i)
        while stack:
            v = stack.pop()
            for u in range(m):
                if A[v][u] and u not in seen:
                    seen.add(u)
                    comp.append(u)
                    stack.append(u)
        out.append(sorted(comp))
    return out


def principal(diff, A):
    """Whether diff = L f for an integer f, component by component."""
    for comp in components(A):
        d = [diff[i] for i in comp]
        if sum(d):
            return False
        if len(comp) > 1 and any(reduced(d, [[A[i][j] for j in comp] for i in comp])):
            return False
    return True


def linear_equivalence_census(limit):
    """Linear equivalence census: n whose orientation divisor is equivalent to A(n)."""
    connected, disconnected = [], []
    for n in range(2, limit):
        V, A, indeg, _ = setup(n)
        if 2 not in V:
            continue
        f2 = factorint(2 * n)
        diff = [indeg[i] - f2.get(V[i], 0) for i in range(len(V))]
        if principal(diff, A):
            (connected if len(components(A)) == 1 else disconnected).append(n)
    return connected, disconnected


def cut_data(n):
    """Cut and orientation forms and numerical example.  None if the closure assumptions fail;
    otherwise (condition (i), condition (ii)) on the multigraph on the primes of n."""
    fn, fs = factorint(n), factorint(sigma(n))
    S = sorted(fn)
    if n % 2:
        if fs.get(2, 0) != 1 or any(p != 2 and p not in fn for p in fs):
            return None
        target = [fn[q] for q in S]
    else:
        if any(p not in fn for p in fs):
            return None
        target = [fn[q] + (q == 2) for q in S]
    k = len(S)
    W = [[factorint(sigma(s**fn[s])).get(r, 0) for r in S] for s in S]
    A = [[W[i][j] + W[j][i] for j in range(k)] for i in range(k)]
    indeg = [sum(W[i][j] for i in range(k)) for j in range(k)]
    equivalent = principal([indeg[j] - target[j] for j in range(k)], A)
    cuts = all(
        sum(target[j] for j in U) > sum(W[i][j] for i in U for j in U)
        for size in range(1, k)
        for U in itertools.combinations(range(k), size)
    )
    return equivalent, cuts


def cut_census(limit):
    table = {}
    for n in range(2, limit):
        data = cut_data(n)
        if data is not None:
            table.setdefault((n % 2, data), []).append(n)
    return table


def spoof_checks():
    """Spoof filter for the Descartes spoof."""
    labels = {3: 2, 7: 2, 11: 2, 13: 2, 22021: 1}
    local = {q: (22022 if q == 22021 else q * q + q + 1) for q in labels}
    D = 3**2 * 7**2 * 11**2 * 13**2 * 22021
    assert 22021 == 19**2 * 61 and 22022 == 2 * 7 * 11**2 * 13
    product = Fr(1)
    for q, a in labels.items():
        product *= Fr(local[q], q**a)
    assert product == 2
    small = [d for d in range(1, 3**2 * 7**2 * 11**2 * 13**2 + 1)
             if (3**2 * 7**2 * 11**2 * 13**2) % d == 0]
    formal = small + [22021 * d for d in small]
    assert len(set(formal)) == 162 and sum(formal) == 2 * D
    primes = [2, 3, 7, 11, 13, 19, 61]
    vectors = [val(Fr(local[q], q**a), primes) for q, a in labels.items()]
    assert [sum(c) for c in zip(*vectors)] == [1, 0, 0, 0, 0, 0, 0]
    assert Matrix(vectors).rank() == 5
    assert is_circuit(vectors + [[1, 0, 0, 0, 0, 0, 0]])
    received = {}
    for q in labels:
        assert local[q] % 22021
        for r, e in factorint(local[q]).items():
            received[r] = received.get(r, 0) + e
    assert received == {2: 1, 3: 2, 7: 2, 11: 2, 13: 2, 19: 2, 61: 1}


def gain_rank_and_class_order_checks():
    """Exact checks of the new rank formula and class-order example."""
    gains = [Fr(1), Fr(40, 27), Fr(6, 5), Fr(1, 2)]
    A = Matrix([val(g, [2, 3, 5]) for g in gains]).T
    B = Matrix([[-1, 0, 0, 1], [1, -1, 0, 0],
                [0, 1, -1, 0], [0, 0, 1, -1]])
    for k in range(1, 5):
        for F in itertools.combinations(range(4), k):
            a, b = A[:, list(F)], B[:, list(F)]
            ker = b.nullspace()
            gain_rank = (a * Matrix.hstack(*ker)).rank() if ker else 0
            assert a.col_join(b).rank() == b.rank() + gain_rank
    assert A * Matrix([1] * 4) == Matrix([3, -2, 0])
    L, d = Matrix([[4]]), Matrix([1])
    potential = L.inv() * d
    assert potential == Matrix([Fr(1, 4)])
    assert lcm(*(int(x.q) for x in potential)) == 4


if __name__ == "__main__":
    for n in TEN:
        circuit_check(n)
    assert all(enlarged_circuit_fails(n) for n in range(3, 2000, 2))
    print("valuation and enlarged circuit forms hold for ten perfect and multiperfect numbers")
    for n in (28, 120, 672, 30240):
        print("arborescence counts", n, *arborescence_check(n))
    assert Fr(sigma(135), 135) == Fr(sigma(819), 819) == Fr(16, 9)
    print("135 and 819 have abundancy index 16/9")
    assert 421 % (4 * 3 * 5 * 7) == 1 and factorint(421) == {421: 1} and 422 == 2 * 211
    assert val(Fr(422, 421), [2, 3, 5, 7]) == [1, 0, 0, 0]
    assert sigma(121) == 7 * 19
    print("Finite-coordinate example (q = 421) and the example n = 121 check")
    gain_rank_and_class_order_checks()
    print("gain-cycle rank formula and class-order example check")
    spoof_checks()
    print("Descartes spoof: product 2, formal divisors sum to 2D, label 22021 receives no edge")

    connected, disconnected = linear_equivalence_census(60000)
    perfect = [n for n in connected + disconnected if sigma(n) == 2 * n]
    assert (len(connected), len(disconnected)) == (2007, 85)
    assert perfect == [6, 28, 496, 8128] and disconnected[:5] == [605, 726, 1210, 2645, 2989]
    print("linear equivalence below 60000:", len(connected), "connected,",
          len(disconnected), "disconnected; perfect:", perfect)

    table = cut_census(300000)
    assert not any(parity for parity, _ in table)
    assert table[(0, (True, True))] == [6, 28, 496, 8128]
    assert table[(0, (True, False))] == [3276, 24948]
    assert len(table[(0, (False, True))]) == 15 and sum(map(len, table.values())) == 1465
    print("cut form below 300000: 1465 even n with closed support, no odd n;")
    print("  (i) and (ii):", table[(0, (True, True))])
    print("  (i) only:", table[(0, (True, False))])
    print("  (ii) only:", table[(0, (False, True))])

    results = {n: arborescence_form(n) for n in range(2, 300000)}
    closed = {n: r for n, r in results.items() if r is not None}
    assert len(closed) == 1465 and not any(n % 2 for n in closed)
    assert [n for n, r in closed.items() if r] == [6, 28, 496, 8128]
    print("arborescence form below 300000 holds exactly for 6, 28, 496, 8128")
