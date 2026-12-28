"""Small exact values of R(n;k,r) by a SAT solver (needs the package python-sat).

R(n;k,r) <= N if and only if no colouring of K_N has a k-clique of every colour in every n-set. The clauses say
that such a colouring exists; the first k vertices may be assumed to be a clique of colour 0."""
import itertools
import sys
import time
from math import comb
from common import Colouring, need

try:
    from pysat.solvers import Cadical153
except ImportError:
    print("FAILED: this check needs the package python-sat")
    sys.exit(1)


def colouring(n, k, r, N):
    """a colouring of K_N in which every n-set has a k-clique of every colour, or None"""
    var = {}

    def v(*a):
        return var.setdefault(a, len(var) + 1)
    s = Cadical153()
    pairs = list(itertools.combinations(range(N), 2))
    for e in pairs:
        s.add_clause([v(e, i) for i in range(r)])
        for i in range(r):
            for h in range(i):
                s.add_clause([-v(e, i), -v(e, h)])
    cl = list(itertools.combinations(range(N), k))
    for K in cl:
        for i in range(r):
            for e in itertools.combinations(K, 2):
                s.add_clause([-v(K, i, 'c'), v(e, i)])
    for X in itertools.combinations(range(N), n):
        for i in range(r):
            s.add_clause([v(K, i, 'c') for K in itertools.combinations(X, k)])
    s.add_clause([v(tuple(range(k)), 0, 'c')])
    if not s.solve():
        return None
    model = set(x for x in s.get_model() if x > 0)
    return Colouring(N, r, lambda a, b: next(i for i in range(r) if v((a, b), i) in model))


def main():
    t0 = time.time()
    cases = [(3, 2, (0, 1)), (4, 2, (0, 1, 2)), (5, 2, (0, 1, 2)), (6, 2, (0, 1)), (4, 3, (0,)), (5, 3, (0,))]
    for k, r, ts in cases:
        for t in ts:
            n = r * k - comb(r, 2) + (r - 1) * t
            N = n + 1 + t
            need(colouring(n, k, r, N) is None, "R(%d;%d,%d) > %d" % (n, k, r, N))
            G = colouring(n, k, r, N - 1)
            need(G is not None, "no colouring for the lower bound")
            need(all(G.alpha(i, k) <= n - 1 for i in range(r)), "the colouring found is wrong")
            print("R(%d;%d,%d) = %d   %.1f s" % (n, k, r, N, time.time() - t0), flush=True)
    # beyond the range: the formula gives 10 for R(7;3,2), but a colouring of K_10 exists
    G = colouring(7, 3, 2, 10)
    need(G is not None and all(G.alpha(i, 3) <= 6 for i in (0, 1)), "control: R(7;3,2) > 10")
    print("control: R(7;3,2) > 10, although formula (1) would give 10")
    if sys.argv[1:] == ["control-sat"]:
        need(colouring(7, 3, 2, 10) is None, "R(7;3,2) > 10: formula (1) is wrong for n = 7, k = 3")
    print("OK small_values  %.1f s" % (time.time() - t0))


main()
