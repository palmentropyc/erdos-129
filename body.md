**Who answered the question, and what is added.** R(n;k,r) is the least N such that every r-colouring of the edges of K_N has a set of n vertices which, for at least one colour, contains no K_k of that colour. #129 asks for R(n;3,r) < C^{√n}. The answer is no: A. Girão observed that a random colouring gives R(n;3,2) ≥ C^n, and Z. Zhu gave exp(n/(64r³)) < R(n;3,r) for fixed r and large n. This note adds the exact value of R(n;k,r) when k is large, for every number of colours, and for fixed k and r the exponent of R(n;k,r) up to a factor of order ln r. The exact results say nothing for k = 3, the case of the question: they need k ≥ 220 (two colours) or k > 10⁶.

**Known.** For fixed k and large n, Alon, Bucić and Sudakov (arXiv:2004.04718, Proposition 3 and Section 5) have R(n;k,2) = 2^{Θ(n/k)}. They write LR_n(K_k) for R(n;k,2) and suggest the case of more colours. The argument of their Proposition 9 gives R(n;k,r) ≤ 2^{(2/(k−1)+o(1))n}, for every r if colours are merged. For k = 3 and r ≥ 3 the bounds published on this problem are Zhu's exp(n/(64r³)) and 4^n; for r = 2 the lower bound 2^{(1/4−o(1))n} is in the working report of this site. The earlier submissions on #129 are about k = 3. We found nothing on the range n ≤ c·k².

**Result.** Write C(r,2) = r(r−1)/2.
Theorem 1. Let r ≥ 2, k ≥ 2 and rk − C(r,2) ≤ n ≤ (k/(40 r⁵ ln(2r)))². Then
R(n;k,r) = n + 1 + ⌊(n − rk + C(r,2))/(r−1)⌋.
(For n < rk − C(r,2) one has R(n;k,r) = n.)
Theorem 2. For two colours: if 2k−1 ≤ n ≤ k²/110, then R(n;k,2) = 2(n−k+1).
Proposition 3. The order k² is the limit: for all r ≥ 2 and k ≥ r the formula is false for some n ≤ 4k², where the true value is larger. For r = 2 this happens at n = 2(k−1)²+1.

Proposition 4. For fixed k and r and n → ∞, ln R(n;k,r)/n is at least ln(r/(r−1))/(2(k−1)) − o(1) and at most min{ln 4, 100 ln r/r}/(k−1) + o(1). For k = 3: between 1/(4r) − o(1) and min{ln 2, 50 ln r/r} + o(1). The ln 4 part is the argument of Alon, Bucić and Sudakov; the other term is smaller from r = 439 on. For r = 2 nothing in this proposition is new.

In other words, for Theorem 1: in its range, the cheapest r-coloured complete graph in which every colour still has a K_k after any t vertices are deleted has r(k+t) − C(r,2) vertices, and one way to build it is to take one clique of size k+t for each colour, any two sharing one vertex.

Theorem 2 is also the range below the condition g ≥ h² in the question of Erdős and Hajnal behind #805: if 2h−1 ≤ g ≤ h²/110, a graph on N > g vertices in which every g vertices contain a clique and an independent set of size h exists exactly when N ≤ 2(g−h)+1.

**Method.** The lower bound is the construction just described. For the upper bound let ω_i(X) be the largest clique of colour i in X, and α_i the size of the largest set without a K_k of colour i.
1. Take V = P_1 ∪ … ∪ P_r (disjoint) and D_i ⊆ P_i, and let σ_i = ω_i((V∖P_i) ∪ D_i). One more vertex raises ω_i by at most 1. So if σ_i ≤ k−1 for all i and Σ(σ_i − |D_i|) ≤ C(r,2), then some α_i = N or Σα_i ≥ (r−1)N + r(k−1) − C(r,2). This gives the exact upper bound.
2. For h < r choose P_h greedily as a union of disjoint cliques of colour h with ⌈√N⌉ vertices; P_r is the rest. Cliques of different colours share at most one vertex, so ω_i(V∖P_i) ≤ 2√N.
3. The D_i are built step by step. Take a largest i-clique Q_i in (V∖P_i) ∪ D_i for each i. If a Q_i has two new vertices in one part P_h, add all of them to D_h; the sum Σ(σ_i − |D_i|) drops. Otherwise, as long as the sum is more than C(r,2), a count shows that some Q_i has a new vertex x in some P_h that does not extend Q_h. Choosing the cliques at random gives an x that is bad for at least a fraction 1/(r(r−1)) of the largest h-cliques; add x to D_h. Each such step lowers the sum or removes that fraction of the largest h-cliques, so the number of largest cliques bounds the number of such steps, and the total size of the D_i stays below c(r)√N.
4. For r = 2 a process with weights on the vertices replaces step 3 and gives k²/110.
Proposition 3 uses the q×q grid and affine planes of prime order. Proposition 4 follows in a few lines from two known theorems: Erdős and Szemerédi (1972, explicit form by D. Liu, arXiv:2602.03865) for the upper bound, the containers of Saxton and Thomason for K_k-free graphs for the lower bound.

**How to check.** PROOF.md has the full proof by hand. The delicate points are the claim in Lemma 4, the bound for the number of largest cliques there, and the last case of Lemma 5. `run_all.sh` (30 seconds) tests the main steps of Lemmas 1–4 on about 1,900 colourings (7,720 runs of the process) and of Lemma 5 on 66 colourings, with exact clique numbers, the construction with the definition, and the final estimates, with four controls that must be rejected. The proof does not depend on it. Proposition 4 is not tested.

**What is not ours.** The answer to the question (Girão, Zhu), the case of fixed k and two colours (Alon, Bucić, Sudakov), and the two theorems behind Proposition 4. For k = 3 the form with deleted vertices is in backlands420's notes, and the affine-plane colouring of Proposition 3 in Bitmatico's submission pmq7az. The factor ln r in Proposition 4 is a known open point already for k = 2 (set-colouring Ramsey numbers). R(7;3,2) = 13, which shows that the formula fails early for k = 3, is by backlands420.

**Status.** Proved by hand, not in Lean. The ranges are empty for small k: Theorem 2 starts at k = 220, Theorem 1 needs k > 10⁶. We do not know the best constant in front of k². For k = 3 only Proposition 4 says something new, and only for r ≥ 3. Claude Opus 5.6 in Claude Code wrote the proof, programs and text at the request of Daniel Seijo. No human mathematician has checked it.
