"""Lemma 3 (r = 2, larger colourings with many crossing cliques) and Lemma 5 of PROOF.md."""
import math
import random
import sys
import time
from common import Colouring, bits, need

LOG43 = math.log2(4 / 3)


def crossing_cliques(N, rng):
    """p disjoint red cliques and p disjoint blue cliques with ceil(sqrt(N)) vertices, any red one and any
    blue one sharing one vertex; the other pairs are random"""
    ell = math.isqrt(N - 1) + 1
    p = 1
    while p + 1 <= ell and 2 * (p + 1) * ell - (p + 1) ** 2 <= N:
        p += 1
    n, c = p * p, {}
    for col in (0, 1):
        for a in range(p):
            Q = [a * p + b if col == 0 else b * p + a for b in range(p)] + list(range(n, n + ell - p))
            n += ell - p
            for u in Q:
                for v in Q:
                    if u < v:
                        need((u, v) not in c, "pair used twice")
                        c[u, v] = col
    need(n <= N, "too many vertices")
    perm = list(range(N))
    rng.shuffle(perm)
    d = {(min(perm[u], perm[v]), max(perm[u], perm[v])): x for (u, v), x in c.items()}
    return Colouring(N, 2, lambda u, v: d[u, v] if (u, v) in d else rng.randrange(2)), p


def partition2(G):
    """Lemma 3 for r = 2"""
    ell = math.isqrt(G.N - 1) + 1
    left, p = G.all, 0
    while True:
        w, Q = G.omega(0, left)
        if w < ell:
            return G.all & ~left, left, p
        left &= ~sum(1 << v for v in list(bits(Q))[:ell])
        p += 1


def lemma5(G, P1, P2, m, stat):
    """the weight process; returns after testing the claims of the proof"""
    N = G.N
    red, blue = G.adj
    s, t = G.omega(0, P2)[0], G.omega(1, P1)[0]
    need(m * LOG43 >= s + t + math.log2(N) - 1e-9, "m too small")
    C = D = 0
    w = {x: 1.0 for x in bits(P2)}
    v = {y: 1.0 for y in bits(P1)}
    while C.bit_count() < m and D.bit_count() < m and C != P1 and D != P2:
        W, Wp = sum(w.values()), sum(v.values())
        done = False
        for y in v:
            if sum(w[x] for x in bits(blue[y] & P2 & ~D)) >= W / 2 * (1 - 1e-12):
                C |= 1 << y
                del v[y]
                for x in bits(blue[y] & P2 & ~D):
                    w[x] /= 2
                need(sum(w.values()) <= .75 * W * (1 + 1e-9), "W did not shrink")
                done = True
                break
        if not done:
            for x in w:
                if sum(v[y] for y in bits(red[x] & P1 & ~C)) >= Wp / 2 * (1 - 1e-12):
                    D |= 1 << x
                    del w[x]
                    for y in bits(red[x] & P1 & ~C):
                        v[y] /= 2
                    need(sum(v.values()) <= .75 * Wp * (1 + 1e-9), "W' did not shrink")
                    done = True
                    break
        need(done, "neither colour carries half of the weight")
    if D == P2:
        need(G.omega(1, G.all)[0] <= t + m, "case D = P_2")
        stat['full'] += 1
        return
    if C == P1:
        need(G.omega(0, G.all)[0] <= s + m, "case C = P_1")
        stat['full'] += 1
        return
    if C.bit_count() == m:
        A, B, X, Y, c, d, a, b = P1, P2, C, D, 0, 1, s, t
    else:
        A, B, X, Y, c, d, a, b = P2, P1, D, C, 1, 0, t, s
    # A is the part that contains the large set X; colour c is the colour of clique number a in B
    for x in bits(B & ~Y):
        need((G.adj[d][x] & X).bit_count() >= s + t, "a vertex with few neighbours in C")
    tau, R = G.omega(d, A | Y)
    X1 = X | (R & A)
    sigma, Q = G.omega(c, B | X1)
    need(X1.bit_count() + Y.bit_count() >= sigma + tau - 1, "|I| < sigma + tau - 1")
    need(sigma <= a + m + 1 and tau <= b + m, "sigma or tau too large")
    stat['large'] += 1
    if Q & ~(X1 | Y):
        stat['Q outside I'] += 1


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    rng = random.Random(1291)
    t0 = time.time()
    tight = 0.0
    for N in (30, 60, 100, 150, 220, 300, 400):
        for _ in range(2):
            G, p = crossing_cliques(N, rng)
            P1, P2, cnt = partition2(G)
            s, t = G.omega(0, P2)[0], G.omega(1, P1)[0]
            need(s * s <= N and t * t <= N and t <= cnt, "Lemma 3, r = 2")
            tight = max(tight, (s + t) / math.sqrt(N))
    print("Lemma 3, r = 2: crossing cliques with N up to 400, largest (s+t)/sqrt(N) = %.2f" % tight)
    stat = {'full': 0, 'large': 0, 'Q outside I': 0}
    for _ in range(rounds):
        for (a, b, pr, pb, pc) in ((150, 150, .97, .03, .5), (260, 120, .97, .04, .3), (120, 260, .96, .03, .7),
                                   (200, 200, .98, .02, .9), (200, 200, .98, .02, .1), (30, 250, .97, .03, .5),
                                   (300, 200, .985, .015, .5), (150, 150, .5, .5, .5),
                                   (150, 150, .7, .4, .5), (200, 9, .97, .03, .95), (9, 200, .97, .03, .05)):
            N = a + b

            def col(u, v):
                p = pr if v < a else (pb if u >= a else pc)
                return 0 if rng.random() < p else 1
            G = Colouring(N, 2, col)
            P1 = (1 << a) - 1
            P2 = G.all & ~P1
            s, t = G.omega(0, P2)[0], G.omega(1, P1)[0]
            m = math.ceil((s + t + math.log2(N)) / LOG43)
            lemma5(G, P1, P2, m, stat)
    print("Lemma 5:", stat)
    need(min(stat.values()) > 0, "a case was never met")
    print("OK check_two_colours  %.1f s" % (time.time() - t0))


main()
