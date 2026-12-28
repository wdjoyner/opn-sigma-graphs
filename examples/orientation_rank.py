"""Baker-Norine rank on the undirected multigraph underlying a sigma-graph."""
from itertools import combinations_with_replacement
from sympy import factorint, divisor_sigma
from fractions import Fraction as Fr

def sigma_graph(n):
    fn = factorint(n)
    W = {}
    for s, a in fn.items():
        for q, w in factorint(int(divisor_sigma(s**a))).items():
            W[(s, q)] = w
    V = sorted(set(fn) | {q for _, q in W})
    return V, W

def setup(n):
    V, W = sigma_graph(n)
    idx = {v: i for i, v in enumerate(V)}
    m = len(V)
    A = [[0]*m for _ in range(m)]
    indeg = [0]*m; outdeg = [0]*m
    for (s, q), w in W.items():
        assert s != q
        A[idx[s]][idx[q]] += w; A[idx[q]][idx[s]] += w
        indeg[idx[q]] += w; outdeg[idx[s]] += w
    return V, A, indeg, outdeg

def effective_class(D, A, q=0):
    m = len(D); D = list(D); deg = [sum(r) for r in A]
    for _ in range(10**6):                      # borrow until nonnegative off q
        bad = [v for v in range(m) if v != q and D[v] < 0]
        if not bad: break
        v = bad[0]
        D[v] += deg[v]
        for u in range(m):
            if u != v: D[u] -= A[v][u]
    else: raise RuntimeError
    while True:                                 # Dhar's burning algorithm
        burnt = {q}; changed = True
        while changed:
            changed = False
            for v in range(m):
                if v not in burnt and D[v] < sum(A[v][u] for u in burnt):
                    burnt.add(v); changed = True
        if len(burnt) == m: break
        S = [v for v in range(m) if v not in burnt]
        for v in S:
            for u in burnt:
                D[v] -= A[v][u]; D[u] += A[v][u]
    return D[q] >= 0

def rank(D, A):
    if not effective_class(D, A): return -1
    m = len(D); k = 0
    while True:
        k += 1
        for E in combinations_with_replacement(range(m), k):
            D2 = list(D)
            for v in E: D2[v] -= 1
            if not effective_class(D2, A): return k-1

def has_directed_cycle(n):
    """True if the sigma-graph of n contains a directed cycle."""
    V, W = sigma_graph(n)
    out = {v: [q for (s, q) in W if s == v] for v in V}
    state = {}
    def visit(v):
        state[v] = 1
        for u in out[v]:
            if state.get(u) == 1 or (u not in state and visit(u)):
                return True
        state[v] = 2
        return False
    return any(v not in state and visit(v) for v in V)

def report(n):
    V, A, indeg, outdeg = setup(n)
    m = len(V); edges = sum(indeg); g = edges - m + 1
    DO = [x-1 for x in indeg]; DR = [x-1 for x in outdeg]
    K = [sum(r)-2 for r in A]
    assert [a+b for a, b in zip(DO, DR)] == K and sum(DO) == g-1 == sum(DR)
    r1, r2 = rank(DO, A), rank(DR, A)
    assert r1 - r2 == sum(DO) + 1 - g           # Riemann-Roch
    s = int(divisor_sigma(n))
    return dict(n=n, k=Fr(s, n), V=V, g=g, DO=DO, DR=DR, rank=r1, rank_rev=r2)

if __name__ == '__main__':
    # sanity of the rank code: Riemann-Roch on random divisors of one graph
    import random
    V, A, indeg, outdeg = setup(120)
    g = sum(indeg) - len(V) + 1; K = [sum(r)-2 for r in A]
    for _ in range(200):
        D = [random.randint(-2, 4) for _ in V]
        assert rank(D, A) - rank([k-d for k, d in zip(K, D)], A) == sum(D) + 1 - g
    print('Riemann-Roch holds on 200 random divisors of the graph of 120; genus', g)
    for n in (6, 28, 496, 120, 672, 8128, 30240, 32760, 523776):
        r = report(n); print(r)
    print('--- non-perfect neighbors and others')
    from collections import Counter
    c = Counter(); neg = []
    for n in range(2, 3000):
        V, A, indeg, outdeg = setup(n)
        if len(V) > 7 or sum(indeg) > 40: continue
        # connected?
        seen = {0}; stack = [0]
        while stack:
            v = stack.pop()
            for u in range(len(V)):
                if A[v][u] and u not in seen: seen.add(u); stack.append(u)
        if len(seen) < len(V): c['disconnected'] += 1; continue
        r = report(n); c[r['rank']] += 1
        # rank >= 0 exactly when the orientation has a directed cycle
        assert (r['rank'] >= 0) == has_directed_cycle(n), n
    print(c)
    for n in (945, 1575, 2205, 3465, 10395, 8190, 5775, 45045):
        try: print(report(n))
        except Exception as e: print(n, 'skip', e)
