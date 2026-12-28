"""Colourings of complete graphs as bit sets, exact clique numbers, and the test colourings."""
import random
import sys


def fail(msg):
    print("FAILED:", msg)
    sys.exit(1)


def need(cond, msg):
    if not cond:
        fail(msg)


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


class Colouring:
    """col(u, v) in 0..r-1; adj[i][v] = bit set of the neighbours of v in colour i."""

    def __init__(self, N, r, col):
        self.N, self.r = N, r
        self.adj = [[0] * N for _ in range(r)]
        for u in range(N):
            for v in range(u + 1, N):
                c = col(u, v)
                need(0 <= c < r, "colour out of range")
                self.adj[c][u] |= 1 << v
                self.adj[c][v] |= 1 << u
        self.all = (1 << N) - 1

    def is_clique(self, i, Q):
        a = self.adj[i]
        return all((Q & ~(1 << v)) & ~a[v] == 0 for v in bits(Q))

    def omega(self, i, X):
        """largest i-clique inside X, with a clique that attains it (greedy colouring bound)."""
        a = self.adj[i]
        best = [0, 0]

        def rec(P, R, size):
            order, bound, U, c = [], [], P, 0
            while U:
                c += 1
                W = U
                while W:
                    b = W & -W
                    v = b.bit_length() - 1
                    U ^= b
                    W &= ~b & ~a[v]
                    order.append(v)
                    bound.append(c)
            for p in range(len(order) - 1, -1, -1):
                if size + bound[p] <= best[0]:
                    return
                v = order[p]
                NP = P & a[v]
                if NP:
                    rec(NP, R | 1 << v, size + 1)
                elif size + 1 > best[0]:
                    best[0], best[1] = size + 1, R | 1 << v
                P &= ~(1 << v)

        rec(X, 0, 0)
        return best[0], best[1]

    def cliques_of_size(self, i, X, s, cap):
        """all i-cliques with s vertices inside X; None if there are more than cap."""
        a = self.adj[i]
        out = []

        def rec(P, R, left):
            if left == 0:
                out.append(R)
                return len(out) <= cap
            if P.bit_count() < left:
                return True
            for v in bits(P):
                if P.bit_count() < left:
                    return True
                P &= ~(1 << v)
                if not rec(P & a[v], R | 1 << v, left - 1):
                    return False
            return True

        return out if rec(X, 0, s) else None

    def alpha(self, i, k):
        """largest set without a k-clique of colour i, by branching on a k-clique (small N only)."""
        best = [0]

        def rec(X, forced):
            if X.bit_count() <= best[0]:
                return
            w, Q = self.omega(i, X)
            if w < k:
                best[0] = X.bit_count()
                return
            Q = sum(1 << v for v in list(bits(Q))[:k])
            f = forced
            for v in bits(Q & ~forced):
                rec(X & ~(1 << v), f)
                f |= 1 << v

        rec(self.all, 0)
        return best[0]


# ---------------------------------------------------------------- test colourings
def random_colouring(N, r, weights, rng):
    return Colouring(N, r, lambda u, v: rng.choices(range(r), weights)[0])


def grid(q, r, rng=None):
    """q prime (or r = 2): r parallel classes of lines on q*q points; other pairs get colour r-1 or random."""
    def col(u, v):
        x, y, z, w = u // q, u % q, v // q, v % q
        if x == z:
            return 0
        if y == w:
            return 1
        for s in range(1, r - 1):
            if (y - w - s * (x - z)) % q == 0:
                return s + 1
        return rng.randrange(r) if rng else r - 1
    return Colouring(q * q, r, col)


def cliques_sharing(r, size, N, rng):
    """r cliques of different colours, any two sharing one vertex; other pairs random."""
    parts = [[] for _ in range(r)]
    n = 0
    for i in range(r):
        for h in range(i):
            parts[i].append(n)
            parts[h].append(n)
            n += 1
    for i in range(r):
        while len(parts[i]) < size:
            parts[i].append(n)
            n += 1
    need(n <= N, "too few vertices")
    owner = {}
    for i in range(r):
        for a in parts[i]:
            for b in parts[i]:
                if a < b:
                    need((a, b) not in owner, "two cliques share a pair")
                    owner[a, b] = i
    return Colouring(N, r, lambda u, v: owner.get((u, v), None) if (u, v) in owner else rng.randrange(r)), parts, n


def blocks(sizes, inner, cross, r, noise, rng):
    """vertex classes with given sizes; colour inner[c] inside class c, cross[c][d] between classes."""
    cl = [c for c, s in enumerate(sizes) for _ in range(s)]

    def col(u, v):
        if rng.random() < noise:
            return rng.randrange(r)
        c, d = cl[u], cl[v]
        return inner[c] if c == d else cross[c][d]
    return Colouring(len(cl), r, col), cl


def product(q, m, r, rng):
    """lexicographic product of two random colourings"""
    A = [[rng.randrange(r) for _ in range(q)] for _ in range(q)]
    B = [[rng.randrange(r) for _ in range(m)] for _ in range(m)]
    return Colouring(q * m, r, lambda u, v: A[u // m][v // m] if u // m != v // m else B[u % m][v % m])
