"""Lemmas 1-4 of PROOF.md on many colourings, with exact clique numbers.

For each colouring: the partition of Lemma 3 (and random partitions), then the
process of Lemma 4 step by step. Everything that the proof claims about a step is tested.
"""
import math
import random
import sys
import time
from math import comb
from common import bits, blocks, cliques_sharing, grid, need, product, random_colouring

CAP = 6000      # give up on a colouring if a family of maximum cliques is larger


def lemma3(G):
    """the partition of Lemma 3, with its bounds tested"""
    r, N = G.r, G.N
    ell = math.isqrt(N - 1) + 1
    P, left = [], G.all
    for h in range(r - 1):
        part = 0
        while True:
            w, Q = G.omega(h, left)
            if w < ell:
                break
            Q = sum(1 << v for v in list(bits(Q))[:ell])
            part |= Q
            left &= ~Q
        P.append(part)
    P.append(left)
    s = [G.omega(i, G.all & ~P[i])[0] for i in range(r)]
    need(sum(P) == G.all, "parts do not cover V")
    need(all(x * x <= 4 * N for x in s), "Lemma 3: s_i > 2 sqrt(N)")
    need(sum(s) ** 2 <= 4 * (r - 1) ** 2 * N, "Lemma 3: sum of s_i")
    need(r > 2 or all(x * x <= N for x in s), "Lemma 3, r = 2")
    return P


def lemma4(G, P, stat, rng):
    """the process of Lemma 4; returns sigma, D or None if a family is too large"""
    r, V, C = G.r, G.all, comb(G.r, 2)
    D = [0] * r
    rest = [V & ~p for p in P]
    s = [G.omega(i, rest[i])[0] for i in range(r)]
    S = sum(s)
    T = max(S, 2 * (r - 1) * math.sqrt(G.N))
    sig = list(s)
    stepsA = {}

    def family(i):
        return G.cliques_of_size(i, rest[i] | D[i], sig[i], CAP)

    Q = [family(i) for i in range(r)]
    if any(q is None for q in Q):
        return None
    while True:
        f = [sig[i] - D[i].bit_count() for i in range(r)]
        F = sum(f)
        if F <= C:
            break
        for i in range(r):
            need(f[i] <= s[i], "f_i increased")
        # step B
        move = None
        for i in range(r):
            for h in range(r):
                if h != i:
                    for q in Q[i]:
                        E = q & P[h] & ~D[h]
                        if E.bit_count() >= 2:
                            move = (h, E)
                            break
                if move:
                    break
            if move:
                break
        if move:
            h, E = move
            for e in bits(E):
                D[h] |= 1 << e
                new = G.omega(h, rest[h] | D[h])[0]
                need(sig[h] <= new <= sig[h] + 1, "sigma jumped")
                sig[h] = new
                if sum(sig) - sum(d.bit_count() for d in D) <= C:
                    break
            else:
                need(sig[h] - D[h].bit_count() <= f[h] - (E.bit_count() - 1), "step B: f_h did not drop enough")
            stat['B'] += 1
        else:
            need(F <= 3 * C, "step A with F > 3 C(r,2)")
            d = sum(x.bit_count() for x in D)
            M = sum(comb(G.N, a) for a in range(r)) * sum(comb(d, a) for a in range(2 * S + 1))
            need(max(len(q) for q in Q) <= M, "the bound M is wrong")
            # the claim, on random choices
            for _ in range(20):
                ch = [rng.choice(Q[i]) for i in range(r)]
                bad = False
                for i in range(r):
                    for h in range(r):
                        if h != i:
                            E = ch[i] & P[h] & ~D[h]
                            if E and ch[h] & ~G.adj[h][E.bit_length() - 1]:
                                bad = True
                need(bad, "the claim of Lemma 4 fails")
            # an x that is bad for a fraction >= 1/(r(r-1)) of a family
            best = (-1.0, None, None)
            for h in range(r):
                cand = 0
                for i in range(r):
                    if i != h:
                        for q in Q[i]:
                            cand |= q & P[h] & ~D[h]
                for x in bits(cand):
                    b = sum(1 for q in Q[h] if q & ~G.adj[h][x])
                    best = max(best, (b / len(Q[h]), h, x))
            frac, h, x = best
            need(frac >= 1 / (r * (r - 1)) - 1e-12, "no x that is bad for enough cliques")
            stat['A'] += 1
            stat['minfrac'] = min(stat['minfrac'], frac * r * (r - 1))
            stepsA[h, f[h]] = stepsA.get((h, f[h]), 0) + 1
            D[h] |= 1 << x
            sig[h] = G.omega(h, rest[h] | D[h])[0]
            old = len(Q[h])
        q = family(h)
        if q is None:
            return None
        if not move and sig[h] - D[h].bit_count() == f[h]:
            need(len(q) <= (1 - 1 / (r * (r - 1))) * old + 1e-9, "inequality (3) fails")
        Q[h] = q
    size = sum(d.bit_count() for d in D)
    if G.N >= r * r:
        need(size <= 10 * r ** 4 * math.log(2 * r) * T, "Lemma 4: D too large")
    need(len(stepsA) <= r * r, "more than r^2 pairs (h,v)")
    stat['maxsize'] = max(stat['maxsize'], size / max(S, 1))
    return sig, D, f


def lemma1(G, P, sig, D, stat):
    """alpha_i >= N - |P_i| + |D_i| + (k-1-sigma_i), tested exactly for the smallest allowed k"""
    r, N = G.r, G.N
    k = max(sig) + 1
    if N > 26:
        return
    al = [G.alpha(i, k) for i in range(r)]
    for i in range(r):
        need(al[i] >= min(N, N - P[i].bit_count() + D[i].bit_count() + k - 1 - sig[i]), "Lemma 1: alpha_i")
    if max(al) < N:
        need(sum(al) >= (r - 1) * N + r * (k - 1) - comb(r, 2), "Lemma 1: sum of alpha_i")
        stat['lemma1'] += 1


def random_partition(G, rng):
    P = [0] * G.r
    for v in range(G.N):
        P[rng.randrange(G.r)] |= 1 << v
    return P


def samples(rng, rounds):
    for _ in range(rounds):
        for r in (2, 3, 4):
            N = rng.randrange(6, 30)
            yield 'random', random_colouring(N, r, [1] * r, rng)
            yield 'biased', random_colouring(N, r, [rng.random() + .02 for _ in range(r)], rng)
            size = rng.randrange(r, 9)
            n = r * size - comb(r, 2)
            yield 'cliques sharing vertices', cliques_sharing(r, size, n + rng.randrange(0, 5), rng)[0]
            m = r * rng.randrange(1, 3)
            inner = [rng.randrange(r) for _ in range(m)]
            cross = [[0] * m for _ in range(m)]
            for a in range(m):
                for b in range(a):
                    cross[a][b] = cross[b][a] = rng.randrange(r)
            yield 'blocks', blocks([rng.randrange(1, 7) for _ in range(m)], inner, cross, r, rng.choice([0, .05, .2]), rng)[0]
            yield 'product', product(rng.randrange(2, 6), rng.randrange(2, 6), r, rng)
        z = rng.randrange(3, 9)
        # P_1-P_2 colour 1, P_2-P_3 colour 2, P_3-P_1 colour 3: the wins are cyclic
        yield 'cyclic blocks', blocks([z] * 3, [0, 1, 2], [[0, 0, 2], [0, 0, 1], [2, 1, 0]], 3, rng.choice([0, .05]), rng)[0]
    for q in (2, 3, 4, 5):
        yield 'grid', grid(q, 2)
    for q in (3, 5):
        yield 'affine plane', grid(q, 3)
        yield 'affine plane', grid(q, 4, rng)
        yield 'affine plane', grid(q, 3, rng)


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    rng = random.Random(129)
    t0 = time.time()
    stat = dict(A=0, B=0, minfrac=1e9, maxsize=0.0, lemma1=0)
    kinds, skipped, runs = {}, 0, 0
    for name, G in samples(rng, rounds):
        kinds[name] = kinds.get(name, 0) + 1
        parts = [lemma3(G)] + [random_partition(G, rng) for _ in range(3)]
        for P in parts:
            res = lemma4(G, P, stat, rng)
            if res is None:
                skipped += 1
                continue
            runs += 1
            sig, D, f = res
            for i in range(G.r):
                need(D[i] & ~P[i] == 0, "D_i not inside P_i")
                need(G.omega(i, (G.all & ~P[i]) | D[i])[0] == sig[i], "sigma_i is wrong")
            need(sum(f) <= comb(G.r, 2), "Lemma 4: F too large")
            lemma1(G, P, sig, D, stat)
    print("colourings:", kinds)
    print("runs of Lemma 4:", runs, " skipped (too many maximum cliques):", skipped)
    print("steps A:", stat['A'], " steps B:", stat['B'],
          " smallest (bad fraction)*r(r-1) in a step A: %.2f" % stat['minfrac'],
          " largest sum|D_i|/S: %.2f" % stat['maxsize'])
    print("Lemma 1 tested with exact alpha_i, no alpha_i = N:", stat['lemma1'])
    need(stat['A'] > 50 and stat['B'] > 50 and stat['lemma1'] > 50 and skipped * 20 < runs, "too few tests")
    print("OK check_lemmas  %.1f s" % (time.time() - t0))


main()
