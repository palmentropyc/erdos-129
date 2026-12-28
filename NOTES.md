# Notes on problem 129 (large cliques)

## Status
Theorem 1 (every number of colours), Theorem 2 (two colours, explicit constant) and Proposition 3 (order k² is the limit): proved by hand in PROOF.md, all steps tested by programs. Small values with k ≤ 6: by computation only (SAT solver, unsatisfiable cases without proof file). One longer SAT run outside run_all.sh (190 s) gave R(10;4,2) ≤ 14, again the value of the formula.

## Weakest points
- The constants. Theorem 1 needs k > 10⁶; in the tests the sets D_i of Lemma 4 were never larger than 1.7·S, while the proof allows 10 r⁴ ln(2r)·T. Theorem 2 needs k ≥ 220. Between k²/110 and 2(k−1)²+1 the first failure for r = 2 is not known.
- The exact result is not about k = 3, the case of the printed question; for k = 3 there is only Proposition 4, which is short and rests on known theorems. It belongs to #129 because the function R(n;k,r) and the general expectation for all k and r are part of the problem.
- The leading term r(n−k)/(r−1) + O(√n) is easy (Lemma 1 with D_i = ∅ and Lemma 3). The work is in the exact value.
- Lemma 4 is the delicate step: the claim, inequality (3), and the bound for the number of largest cliques at a step A.

## Failed attempts and earlier versions
- First version of Lemma 3: recursion on the pairwise intersections of the unions of cliques, with constant 1+√2 for r = 2. A test showed that the recursion was never used; the greedy choice of PROOF.md is simpler and gives √N.
- For r ≥ 3 the weight process of Lemma 5 gives for each pair of parts one that "wins". If the wins are cyclic (P_1–P_2 in colour 1, P_2–P_3 in colour 2, P_3–P_1 in colour 3), the bookkeeping of Lemma 5 does not close. Lemma 4 avoids this by counting largest cliques.
- First version of Lemma 4 bounded the number of largest cliques by (N+1)^{2S} and lost a factor ln k. At a step A all but r−1 elements of a largest clique lie in the union of the D_i, which removes the factor.

- Attempt to remove the factor ln r in Proposition 4 (on paper, no result). For one colour of density 1/r in a set X, a random part of a largest set without that colour shows that the largest such set in a suitable subset of X drops by a constant factor at a cost proportional to its size divided by r; going down from r to a constant costs ln r steps, and this is the loss of Erdős and Szemerédi. For colourings that are random over a fixed kernel the factor can be removed. For the general case nothing was found; it is an open problem in the literature (arXiv:2212.06802, arXiv:2611.19312).

## Sources opened
- arXiv:2602.03865 (D. Liu), whole text: the theorem of Erdős and Szemerédi with C = 0.01. arXiv:1204.6595 (Saxton, Thomason), Section 2: Theorem 2.3. arXiv:2212.06802 and arXiv:2611.19312, introductions: set-colouring Ramsey numbers with s = r−1, bounds 2^{Ω(n/r)} and r^{O(n/r)}.
- arXiv:2004.04718 (Alon, Bucić, Sudakov), whole text. Proposition 3, Section 5: R(n;k,2) = LR_n(K_k) = 2^{Θ(n/k)} for n large compared with k; more colours suggested there.
- arXiv:0706.4099 (Alon, Sudakov): the question of Erdős and Hajnal with g ≥ h², large sets only.
- arXiv:2604.20962 (Bitonti, Hogan, Walker Mackay): every vertex in a k-clique and in an independent k-set; another quantity (4k−4).
- The claim pages for #129 in github.com/plasma-ai/erdos (Girão, Zhu, Snyder, LordDavidDev); the DataCite record of Zhu's preprint 10.5281/zenodo.20745739 (abstract only).
- The page of #129 on erdosproblemaday.com, its working report, and the submissions 9qrs9r, 6jduqe, pmq7az, kisbz5, k3cv7q: all on k = 3.
- Repositories AItoBit/erdos-129-lean, Mandrilsquad1441/erdos-resultados (erdos129), Aleznox/erdos-129, backlands420/erdos-129-small-values: only k = 3. methuku-git-hub/locally-ramsey-lean (Balogh, Bucić, Luo, Methuku; README) and 1337isnot1337/solved-conjectures (issue 1370): k close to log n, that is #805.
- Not opened: the 1972 paper of Erdős and Szemerédi, the 1997 papers of Erdős and of Erdős and Gyárfás; Linial and Rabinovich, Local and global clique numbers (1994), known to us only from the references above (one colour, title and citations).

## Searches (27 and 28 December 2026)
- prior.py (DataCite; OpenAlex answered 429 every time): "Erdős Problem 129" (4 records, all Bitmatico, k = 3), "local Ramsey number" clique (0), "clique and independent set in every induced subgraph large k exact" (44, volumes of T. Rudd's working notes; the description of the latest one was searched for clique, independent set and Ramsey: unrelated), "R(n;k,r) every n-set contains monochromatic K_k in every colour" (0), locally Ramsey (nothing on this range).
- zfile.py 129, ztitle.py 129, ghtree.py 129, ghprior.sh 129: nothing on general k.
- arXiv API: all:"locally Ramsey" (11, set theory and unrelated), abs:"local Ramsey number(s)" (0), "clique and an independent set" with "induced subgraph" (unrelated).
- Web: three searches in words ("every subset of more than half of the vertices contains a clique and an independent set of size k", "deleting any t vertices leaves a monochromatic K_k in every colour", "local Ramsey number LR_m(K_r) large r exact value more colours"): only the paper of Alon, Bucić and Sudakov is close.
- GitHub code search "local Ramsey number" erdos: unrelated (the term has another meaning, local k-colourings). open-math-swarm has no folder for 129.
- arXiv API, set-coloring Ramsey in title or abstract (10 papers); web search for the gap between 2^{Ω(n/r)} and r^{O(n/r)}: no paper that removes the logarithm.
- Semantic Scholar, papers that cite arXiv:2004.04718: 2604.20962 and 2409.06650, other questions.

## Review before publication (28 December 2026)
A second instance of the same model, with no access to the discussion, rederived all lemmas, theorems and constants, ran its own programs (Lemma 4: about 380,000 runs with 2 to 5 colours; Lemma 5: 1,687 runs with |C| = m or |D| = m that reach the last step of the proof, 748 of them under the exact hypothesis on m, and 2,563 runs that end earlier; small values by SAT, 15 of 16 decided cases with k ≥ 3 in agreement with the formula, among them R(10;4,2) = 14 and R(10;4,3) = 11, both equal to the formula, and R(7;3,3) = 10, where the formula gives 8) and found no gap. Changes made after it: the bound with ln 4 in Proposition 4, which is better than 100 ln r/r for r ≤ 438 and was missing; the known case r = 2 of that proposition; credits to backlands420 and Bitmatico; the description of the tests.

## Changes after the review at erdosproblemaday.com (28 December 2026)
Lemma 4, "The bound M": it now says why the two subsets of I can be recovered from their union (one lies in D_h, the other outside it). Nothing else changed.
