"""The arithmetic of Theorems 1 and 2, the lower bound construction, and Proposition 3."""
import itertools
import math
import random
import sys
import time
from math import comb
from common import cliques_sharing, grid, need


def value(n, k, r):
    """right side of (1)"""
    return n + 1 + (n - r * k + comb(r, 2)) // (r - 1)


def lemma2():
    """if all alpha_i <= n-1 and sum alpha_i >= (r-1)M + r(k-1) - C(r,2), then M < value; value is best possible"""
    c = 0
    for r in range(2, 9):
        for k in range(2, 40):
            for n in range(max(1, r * k - comb(r, 2)), r * k - comb(r, 2) + 60):
                N = value(n, k, r)
                need(N >= n, "N < n")
                need((r - 1) * N + r * (k - 1) - comb(r, 2) > r * (n - 1), "Lemma 2")
                if k >= r - 1:
                    t = N - 1 - n
                    need(r * (k + t) - comb(r, 2) <= N - 1, "lower bound: the cliques do not fit")
                    need(r * (k + t + 1) - comb(r, 2) > N, "lower bound: one more vertex would fit")
                c += 1
    print("Lemma 2 and lower bound, arithmetic:", c, "triples (n,k,r)")


def every_set_has(G, n, k):
    """definition: every n-set contains a k-clique of every colour"""
    for T in itertools.combinations(range(G.N), G.N - n):
        X = G.all & ~sum(1 << v for v in T)
        for i in range(G.r):
            if G.omega(i, X)[0] < k:
                return False
    return True


def construction(rng):
    c = 0
    for r, k, t in [(2, 2, 1), (2, 3, 2), (2, 4, 3), (2, 5, 4), (3, 3, 1), (3, 4, 2), (3, 5, 2), (4, 4, 1), (4, 5, 1), (4, 6, 2), (5, 5, 1)]:
        n = r * k - comb(r, 2) + (r - 1) * t
        for extra in range(r - 1):
            N = value(n + extra, k, r) - 1
            G, _, used = cliques_sharing(r, k + t, N, rng)
            need(N == n + extra + t and used <= N, "wrong size")
            need(every_set_has(G, n + extra, k), "construction fails")
            c += 1
    print("lower bound construction, tested with the definition:", c, "cases")


def proposition3():
    c = 0
    for q, k, r in [(2, 2, 2), (4, 3, 2), (3, 2, 3), (3, 2, 4), (5, 2, 3)]:
        G = grid(q, r)
        n = (k - 1) * q + 1
        for i in range(r):
            need(G.alpha(i, k) <= (k - 1) * q, "a set without a k-clique is too large")
        need(value(n, k, r) <= q * q, "formula not violated")
        c += 1
    for k in range(2, 3000):
        q = 2 * k - 2
        n = (k - 1) * q + 1
        need(n == 2 * (k - 1) ** 2 + 1 and q * q + 1 > value(n, k, 2), "Proposition 3, r = 2")
    for k in range(2, 400):
        q = 2 * k
        while any(q % d == 0 for d in range(2, math.isqrt(q) + 1)):
            q += 1
        n = (k - 1) * q + 1
        need(q <= 4 * k and n <= 4 * k * k, "no prime")
        for r in range(2, k + 1):
            need(n >= r * k - comb(r, 2) and q >= r - 1 and q * q + 1 > value(n, k, r), "Proposition 3")
    print("Proposition 3:", c, "grids or planes with exact alpha_i; arithmetic for k < 3000 (r = 2), k < 400 (2 <= r <= k)")


def theorem2(c):
    """for all k, the largest n <= k*k/c: is max(s,t)+m+1 <= k-1 with the bounds of Lemma 3?  first bad k or None"""
    for k in range(2, 60001):
        n = k * k // c
        if n < 2 * k - 1:
            continue
        N = 2 * (n - k + 1)
        ell = math.isqrt(N - 1) + 1
        s, t = ell - 1, N // ell
        m = math.ceil((s + t + math.log2(N)) / math.log2(4 / 3) + 1e-9)
        if max(s, t) + m + 1 > k - 1:
            return k
    return None


def theorem1():
    worst = 0
    for r in range(2, 13):
        a, y0 = r ** 3 * (r - 1), 5 * r ** 4 * math.log(2 * r)
        need(y0 > a and y0 - a * math.log(y0) > 2 + 1.21 * a, "y_0 is too small")
        k = 3
        while k < 10 ** 40:
            n = int((k / (40 * r ** 5 * math.log(2 * r))) ** 2)
            if n >= r * k - comb(r, 2) and n >= 1:
                N = value(n, k, r)
                need(n < N <= 2 * n and N >= r * r and k > 10 ** 6, "sizes in the proof of Theorem 1")
                sig = 2 * math.sqrt(N) + 20 * (r - 1) * r ** 4 * math.log(2 * r) * math.sqrt(N)
                need(sig <= k - 1, "Theorem 1: sigma_i >= k")
                worst = max(worst, sig / k)
            k = k * 11 // 10 + 1
    need(worst > 0, "no k tested")
    need(all(math.log(N + 1) < .81 * math.sqrt(N) for N in range(1, 10 ** 5)), "ln(N+1) < 0.81 sqrt(N)")
    print("Theorem 1: final estimate, r = 2..12, k up to 10^40, largest sigma_i/k = %.3f" % worst)


def main():
    t0 = time.time()
    rng = random.Random(1292)
    if sys.argv[1:] == ["control-range"]:       # 5.819*sqrt(2/60) > 1: must fail
        need(theorem2(60) is None, "with k^2/60 the estimate of Theorem 2 is violated at k = %s" % theorem2(60))
        return
    if sys.argv[1:] == ["control-grid"]:        # formula (1) used beyond its range: must fail
        G = grid(4, 2)
        n, k = 9, 3
        N = value(n, k, 2)
        need(N <= G.N, "grid too small")
        need(max(G.alpha(i, k) for i in (0, 1)) >= n,
             "4x4 grid: 16 vertices, no 9 vertices without a triangle of one colour, although (1) would give R(9;3,2) = %d" % N)
        return
    if sys.argv[1:] == ["control-construction"]:  # one clique has one vertex less: must fail
        G, parts, _ = cliques_sharing(2, 6, 11, rng)
        v = parts[0][-1]
        for u in range(11):                       # all pairs at v become colour 1
            if u != v:
                G.adj[0][v] &= ~(1 << u)
                G.adj[0][u] &= ~(1 << v)
                G.adj[1][v] |= 1 << u
                G.adj[1][u] |= 1 << v
        need(every_set_has(G, 9, 4), "a 9-set without a 4-clique of one colour exists")
        return
    lemma2()
    construction(rng)
    proposition3()
    need(theorem2(110) is None, "Theorem 2: estimate violated")
    print("Theorem 2: final estimate with exact integers for all k <= 60000")
    theorem1()
    print("OK check_statement  %.1f s" % (time.time() - t0))


main()
