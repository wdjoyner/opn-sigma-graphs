"""M7c.5 under ERH: the tail sieve redone on primes (conditional, exploratory).

M7c.5 bounds the labels above Y = 10^11 with a large sieve on integers.
The labels are primes, so a Selberg sieve on primes applies once the
primes in residue classes are controlled.  This module computes what
that gives under three kinds of hypothesis on

    E(x; m, a) = |pi(x; m, a) - li(x)/phi(m)|:

  "ehp"    ERH, through the explicit theorem of Ernvall-Hytonen and
           Palojarvi (Math. Comp. 91 (2022), Theorem 1);
  "c"      E <= c sqrt(x) log x for squarefree m <= sqrt(x);
  "ideal"  no remainder for m <= sqrt(x) (the ceiling of the method).

Floating point is used throughout, unlike the exact M7c.5 replay.
The finite part of M7c.5 (labels through 10^11) is taken from its record.
"""
from bisect import bisect_right
from functools import lru_cache
from math import log, sqrt, pi
from pathlib import Path
import json

NOTES = Path(__file__).resolve().parents[1]/"notes"
Y = 10**11
S = 10**15
KAPPA = 3999/3997          # the Euler prime is not a sifting prime
EULER_GAMMA = 0.5772156649015329
GRID = sorted({round(10**(k/16)) for k in range(16, 81)})


def room():
    """log(4/3) minus everything in M7c.5 except the tail above Y."""
    rec = json.loads((NOTES/"m7c-5.json").read_text())
    finite = (rec["small_units"]+rec["middle_units"])/S
    internal = 2*300000/Y+9/300000
    powers = 4000/(3999*240000)
    return (log(4/3)-1/3999)*3999/4000-finite-internal-powers


def li(x):
    """Logarithmic integral, principal value from 0 (x > 1)."""
    u = log(x)
    term, total, k = 1.0, 0.0, 0
    while True:
        k += 1
        term *= u/k
        add = term/k
        total += add
        if add < 1e-18*total:
            return EULER_GAMMA+log(u)+total


@lru_cache(None)
def split_primes(n):
    mask = bytearray([1])*(n+1)
    for i in range(2, int(sqrt(n))+1):
        if mask[i]:
            mask[i*i::i] = bytes(len(mask[i*i::i]))
    return [p for p in range(7, n+1) if mask[p] and p % 3 == 1]


def moduli(D):
    """Squarefree products d <= D of primes 1 mod 3, as (d, g, h, primes).

    Two classes (the roots of t^2+t+1) are removed from the p-1 reduced
    classes, so g(p) = 2/(p-3) and h(p) = (p-1)/(p-3).
    """
    primes, out = split_primes(D), []

    def extend(i, d, g, h, ps):
        out.append((d, g, h, ps))
        for j in range(i, len(primes)):
            p = primes[j]
            if d*p > D:
                break
            extend(j+1, d*p, g*2/(p-3), h*(p-1)/(p-3), ps+(p,))
    extend(0, 1, 1.0, 1.0, ())
    out.sort()
    return out


def weights(D):
    """Selberg's G(D) and |lambda_d| for d <= D."""
    ds = moduli(D)
    keys = [d for d, *_ in ds]
    G = sum(g for _, g, _, _ in ds)
    lam = []
    for d, _, h, ps in ds:
        head = ds[:bisect_right(keys, D//d)]
        lam.append(h*sum(g for _, g, _, pl in head
                         if not any(p in ps for p in pl))/G)
    return ds, G, lam


@lru_cache(None)
def table(D):
    """G(D), discards, and T_w = sum |lam||lam| w^omega([d1,d2]), w = 2, 4/3."""
    ds, G, lam = weights(D)
    T = []
    for w in (2.0, 4/3):
        acc = {}
        for (d, _, _, ps), la in zip(ds, lam):
            a = la*w**len(ps)
            for mask in range(1 << len(ps)):
                e, f = 1, 1.0
                for t, p in enumerate(ps):
                    if mask >> t & 1:
                        e *= p
                        f *= 1/w-1
                if e in acc:
                    acc[e][1] += a
                else:
                    acc[e] = [f, a]
        T.append(sum(f*s*s for f, s in acc.values()))
    return dict(D=D, G=G, T2=T[0], T43=T[1], discards=2*len(split_primes(D)))


def ehp(x, q):
    """Ernvall-Hytonen--Palojarvi, Theorem 1 (GRH; q >= 3, x >= q),
    with phi(q) >= 2.  Increasing in q, and in x for x >= 10^11."""
    lx, lq, r = log(x), log(q), sqrt(x)
    return ((1/(16*pi)+1/(6*pi))*r*lx+(0.184*lq+8.396)*r
            + (6.05*lq+158.745)*r/lx
            + (5.048*lq*lq+152.085*lq+1731.270)*r/lx**2
            + (0.184*lq+8.250)*x**.25*log(lx)
            + (5.254*lq*lq+121.765*lq+939.260)*x**.25
            + (80.768*lq*lq+1753.168*lq+11605.056)*r/lx**3-237.934)


def main_integral(a):
    """Integral of (li(x)-li(Y))/x^2 over [a, 2a], by parts."""
    return li(a)/a-li(2*a)/(2*a)+log(log(2*a)/log(a))-li(Y)/(2*a)


def cost(a, D, mode, c=0.0, characters=False):
    """Upper bound for the integral of C(x)/x^2 over [a, 2a]; None if
    the level D is not allowed."""
    t = table(D)
    value = KAPPA*main_integral(a)/t["G"]+t["discards"]/(2*a)
    if mode == "ehp":
        if D*D > Y:
            return None
        q = max(3, D*D)
        rem = (ehp(2*a, q)+ehp(Y, q))/(2*a)
    elif D**4 > a:
        return None
    elif mode == "ideal":
        return value
    else:
        rem = 2*c*log(2*a)*2*(1-2**-.5)/sqrt(a)
    return value+KAPPA**2*t["T43" if characters else "T2"]*rem


def bound(mode, c=0.0, characters=False, blocks=60):
    """Largest K for which U <= K is contradictory, over the number of
    dyadic blocks; returns (K, blocks, tail sum, levels)."""
    slack, total, best, levels = room(), 0.0, (0.0, 0, 0.0), []
    for i in range(blocks):
        a = Y << i
        options = [(cost(a, D, mode, c, characters), D) for D in GRID]
        value, D = min(o for o in options if o[0] is not None)
        total += value
        levels.append(D)
        K = ((slack-total)*(Y << (i+1))-1)/3-1
        if K > best[0]:
            best = (K, i+1, total)
    return best+(levels[:best[1]],)


CASES = [("unconditional M7c.5", None),
         ("ERH (Ernvall-Hytonen--Palojarvi)", dict(mode="ehp")),
         ("c = 1", dict(mode="c", c=1.0)),
         ("c = 0.1", dict(mode="c", c=0.1)),
         ("c = 1/(6 pi)", dict(mode="c", c=1/(6*pi))),
         ("c = 1/(6 pi), character form", dict(mode="c", c=1/(6*pi), characters=True)),
         ("c = 0.01", dict(mode="c", c=0.01)),
         ("c = 0.001", dict(mode="c", c=0.001)),
         ("no remainder up to sqrt(x)", dict(mode="ideal"))]


def record():
    rec = json.loads((NOTES/"m7c-5.json").read_text())
    base = sum(row[2] for row in rec["blocks"])/S
    rows = [dict(case=CASES[0][0], K=f"{((room()-base)*(Y << 10)-1)/3-1:.3e}",
                 blocks=10, tail=round(base, 5))]
    for name, args in CASES[1:]:
        K, n, total, levels = bound(**args)
        rows.append(dict(case=name, K=f"{K:.3e}", blocks=n,
                         tail=round(total, 5), first_level=levels[0],
                         last_level=levels[-1]))
    return dict(Y=Y, room=round(room(), 9), rows=rows)


if __name__ == "__main__":
    print(json.dumps(record(), indent=2))
