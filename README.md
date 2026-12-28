# Erdős problem 129 for large cliques: the exact value of R(n;k,r) when n is at most a constant times k²

R(n;k,r) is the least N such that every r-colouring of the edges of K_N has a set of n vertices without a K_k in one of the colours. The question of Problem 129 (R(n;3,r) < C^{√n}) has the answer no: A. Girão for r = 2, Z. Zhu for every r. For fixed k and large n, Alon, Bucić and Sudakov had proved R(n;k,2) = 2^{Θ(n/k)}. This note adds the other end, k large. Its exact results say nothing for k = 3, the case of the question: they need k ≥ 220 for two colours and k > 10⁶ in general.

**Result.** For every r there is c_r > 0 with R(n;k,r) = n + 1 + ⌊(n − rk + C(r,2))/(r−1)⌋ for rk − C(r,2) ≤ n ≤ c_r k². For r = 2: R(n;k,2) = 2(n−k+1) for 2k−1 ≤ n ≤ k²/110. The order k² cannot be raised: the formula fails for some n ≤ 4k² (r ≤ k), for r = 2 at n = 2(k−1)²+1.

For fixed k and r and n → ∞ the note also gives ln(r/(r−1))/(2(k−1)) − o(1) ≤ ln R(n;k,r)/n ≤ min{ln 4, 100 ln r/r}/(k−1) + o(1); for k = 3 this is between 1/(4r) and min{ln 2, 50 ln r/r}. This part follows quickly from known theorems (for two colours it is known) and is not tested by the programs.

* `PROOF.md`: statement, earlier work with links, complete proof by hand, limits.
* `code/check_statement.py`: arithmetic of the theorems, the lower bound construction tested with the definition, grids and affine planes.
* `code/check_lemmas.py`, `code/check_two_colours.py`: the main steps of Lemmas 1–4 on about 1,900 colourings and of Lemma 5 on 66 colourings, with exact clique numbers.
* `code/small_values.py`: a few small exact values with a SAT solver (needs `python-sat`; not used in the proof).
* `run_all.sh`: runs everything and four controls that must be rejected (about 30 seconds; `PYTHON=... ./run_all.sh` chooses the interpreter, Python 3.10 or later).
* `NOTES.md`: sources, searches, doubts, failed attempts.

The programs are tests. The proof does not depend on them.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked it.
