# Erdős Problem 129 for large cliques: exact values of R(n;k,r) for every number of colours

## 0. Who answered the question, and what is added

R(n;k,r) is the least N such that every colouring of the edges of K_N with r colours has a set of n vertices which, for at least one of the r colours, contains no K_k of that colour. Problem 129 asks for the bound R(n;3,r) < C^{√n} with C = C(r) > 1.

The answer is no: A. Girão observed that a random colouring gives R(n;3,2) ≥ C^n, and Z. Zhu gave exp(n/(64r³)) < R(n;3,r) for every fixed r and n large (doi 10.5281/zenodo.20745739). For r = 2 the working report on this problem at erdosproblemaday.com/report/129 has R(n;3,2) ≥ 2^{(1/4−o(1))n}. For k fixed and n large, and two colours, N. Alon, M. Bucić and B. Sudakov (*Large cliques and independent sets all over the place*, arXiv:2004.04718) had proved R(n;k,2) = 2^{Θ(n/k)}: this is their Proposition 3 and the last paragraph of their Section 5, where R(n;k,2) is called the n-local Ramsey number of K_k and the case of more colours is suggested. The argument of their Proposition 9 gives the upper bound 2^{(2/(k−1)+o(1))n}, and with colours merged it does so for every r (Section 8).

All of this concerns k small compared with n. This note treats the other end, k large, for every number r of colours. There the function is not exponential, and its value can be given exactly.

**Theorem 1.** Let r ≥ 2, k ≥ 2 and n ≥ 1, and let n satisfy

  rk − C(r,2) ≤ n ≤ ( k / (40 r⁵ ln(2r)) )².

Then

  R(n;k,r) = n + 1 + ⌊(n − rk + C(r,2)) / (r−1)⌋.   (1)

Here C(r,2) = r(r−1)/2. For all r ≥ 2, k ≥ 2 and n < rk − C(r,2) one has R(n;k,r) = n.

**Theorem 2.** For two colours the constant can be improved: if 2k−1 ≤ n ≤ k²/110, then R(n;k,2) = 2(n−k+1).

**Proposition 3 (the order k² is the limit).** For all r ≥ 2 and k ≥ r there is an n ≤ 4k² for which (1) is false: the true value is larger. For r = 2 and k ≥ 2 one can take n = 2(k−1)² + 1, where R(n;k,2) ≥ 4(k−1)² + 1 > 2(n−k+1).

**Proposition 4 (the other end: k and r fixed, n → ∞).** For fixed k ≥ 2 and r ≥ 2,

  ( ln(r/(r−1)) / (2(k−1)) − o(1) ) n ≤ ln R(n;k,r) ≤ ( min{ ln 4 , 100 ln r / r } / (k−1) + o(1) ) n.

In particular, for the function of the question, 1/(4r) − o(1) ≤ ln R(n;3,r)/n ≤ min{ ln 2 , 50 ln r/r } + o(1). The bound with ln 4 is the argument of Alon, Bucić and Sudakov; the term 100 ln r/r is the smaller one only for r ≥ 439. For k = 3 the bounds published on this problem are 1/(64r³) and ln 4 (Zhu), and for r = 2 the lower bound of the working report, which is the same as ours. So for k = 3 the new part is r ≥ 3. Proposition 4 follows in a few lines from known theorems (Erdős and Szemerédi; Saxton and Thomason); we include it because it gives the dependence on r up to the factor ln r.

So for every fixed r there is a c_r > 0 such that formula (1) holds for all n from rk − C(r,2) up to c_r k², and k² is the right order: (1) fails for some n ≤ 4k². The ranges in Theorems 1 and 2 are empty unless k is large (k ≥ 220 in Theorem 2, k > 10⁶ in Theorem 1); no attempt was made to optimise the constants.

**Equivalent form.** (For k = 3 this reformulation is in the notes of backlands420 on this problem.) Say that a colour i *survives t deletions* if, after deleting any t vertices, a K_k of colour i is left. A colouring of K_N shows R(n;k,r) > N exactly when every colour survives N − n deletions. So (1) says: in the range of Theorem 1, with n = N − t, the least number of vertices of an r-coloured complete graph in which every colour survives t deletions is r(k+t) − C(r,2). One optimal way is the obvious one: for each colour one clique with k+t vertices, any two of these cliques sharing one vertex.

## 1. Notation and lower bound

A colouring of K_N with vertex set V, |V| = N, is given; the colours are 1, …, r. An *i-clique* is a set of vertices all of whose pairs have colour i (sets with at most one vertex are i-cliques for all i). ω_i(X) is the size of the largest i-clique inside X. α_i is the largest size of a set X ⊆ V with ω_i(X) ≤ k−1. We use all the time:

(a) an i-clique and an h-clique with i ≠ h share at most one vertex;
(b) adding one vertex to X raises ω_i(X) by at most 1.

By definition R(n;k,r) ≤ N if and only if every colouring of K_N has some α_i ≥ n (a subset of a set without K_k of colour i has none either).

**Lower bound in (1).** Let k ≥ r−1, n ≥ rk − C(r,2) and t = ⌊(n − rk + C(r,2))/(r−1)⌋ ≥ 0. Take sets A_1, …, A_r with |A_i| = k+t such that any two share exactly one vertex and these C(r,2) common vertices are distinct; this is possible because k+t ≥ r−1. Their union has r(k+t) − C(r,2) ≤ n+t vertices, by the choice of t. Add vertices to reach N = n+t. Colour the pairs inside A_i with colour i (no pair is in two of the sets) and the other pairs in any way. A set of n vertices omits t vertices, so it contains at least k vertices of each A_i. Hence R(n;k,r) > n+t, which is the lower bound in (1). For r = 2 the right side of (1) is 2(n−k+1).

**The case n < rk − C(r,2).** By (a), r cliques with k vertices, one of each colour, cover at least rk − C(r,2) vertices. So no colouring of K_n contains a K_k of every colour, and R(n;k,r) ≤ n. Clearly R(n;k,r) ≥ n.

## 2. From sets D_i to the upper bound

**Lemma 1.** Let V = P_1 ∪ … ∪ P_r be a partition (parts may be empty), let D_i ⊆ P_i and

  σ_i = ω_i((V∖P_i) ∪ D_i).

If σ_i ≤ k−1 for all i and Σ_i (σ_i − |D_i|) ≤ C(r,2), then either α_i = N for some i, or Σ_i α_i ≥ (r−1)N + r(k−1) − C(r,2).

*Proof.* The set (V∖P_i) ∪ D_i has N − |P_i| + |D_i| vertices. By (b) we can add k−1−σ_i further vertices, or all remaining ones, and keep ω_i ≤ k−1. If no α_i is N, then α_i ≥ N − |P_i| + |D_i| + k−1−σ_i. Add over i and use Σ|P_i| = N. ∎

**Lemma 2.** Let n ≥ rk − C(r,2) and let N be the right side of (1). If in every colouring of K_N the conclusion of Lemma 1 holds, then R(n;k,r) ≤ N.

*Proof.* Suppose all α_i ≤ n−1. Since N ≥ n, no α_i is N. So (r−1)N ≤ r(n−1) − r(k−1) + C(r,2) = rn − rk + C(r,2). But (r−1)(N−n) ≥ (n − rk + C(r,2)) + 1, that is (r−1)N ≥ rn − rk + C(r,2) + 1. Contradiction. ∎

It remains to find P_i and D_i. Lemma 3 gives a partition in which the numbers ω_i(V∖P_i) are of order √N. Lemmas 4 and 5 give the sets D_i.

## 3. The partition

**Lemma 3.** Every colouring of K_N, N ≥ 1, has a partition V = P_1 ∪ … ∪ P_r such that the numbers s_i = ω_i(V∖P_i) satisfy s_i ≤ 2√N for all i and Σ s_i ≤ 2(r−1)√N. For r = 2 one has s_1, s_2 ≤ √N.

*Proof.* Let ℓ = ⌈√N⌉. For h = 1, …, r−1, one after the other, take a maximal family of pairwise disjoint h-cliques with ℓ vertices in V∖(P_1 ∪ … ∪ P_{h−1}); let P_h be its union and p_h the number of its cliques. Let P_r be the rest. Then p_1 + … + p_{r−1} ≤ N/ℓ ≤ √N.

Let Q be an i-clique in V∖P_i. By (a), Q has at most one vertex in each of the cliques that form P_h, h < i. If i < r, then by maximality Q has at most ℓ−1 vertices in V∖(P_1 ∪ … ∪ P_i). So s_i ≤ ℓ − 1 + Σ_{h<i} p_h for i < r, and s_r ≤ Σ_{h<r} p_h. As ℓ − 1 < √N, this gives s_i ≤ 2√N and, for r = 2, s_1, s_2 ≤ √N. In the sum over i each p_h is counted at most r−1 times, so Σ s_i ≤ (r−1)(ℓ−1) + (r−1)Σp_h ≤ 2(r−1)√N. ∎

## 4. The sets D_i, any number of colours

**Lemma 4.** Let N ≥ r², let V = P_1 ∪ … ∪ P_r be a partition, s_i = ω_i(V∖P_i), S = Σ s_i, and let T be a number with T ≥ S and T ≥ 2(r−1)√N. There are D_i ⊆ P_i with

  Σ_i (σ_i − |D_i|) ≤ C(r,2) and Σ_i |D_i| ≤ 10 r⁴ ln(2r) · T,

where σ_i = ω_i((V∖P_i) ∪ D_i) as before.

*Proof.* For the current sets D_i put

  f_i = σ_i − |D_i|, F = Σ f_i, I = ∪ D_i,
  𝒬_i = the family of all i-cliques Q ⊆ (V∖P_i) ∪ D_i with |Q| = σ_i.

f_i and 𝒬_i depend on D_i only. We start with D_i = ∅, where f_i = s_i and F = S, and enlarge the sets step by step. By (b), f_i never increases; so always f_i ≤ s_i. We stop as soon as F ≤ C(r,2). Suppose from now on that F ≥ C(r,2) + 1.

For Q ∈ 𝒬_i and h ≠ i the elements of (Q∩P_h)∖D_h are called *new*. All elements of Q which are not new lie in I.

**Step B.** If some Q ∈ 𝒬_i has a set E of e ≥ 2 new elements in one part P_h, replace D_h by D_h ∪ E. As E is an i-clique, an h-clique contains at most one element of E. So σ_h grows by at most 1, and f_h drops by at least e−1 ≥ e/2. For the same reason, adding only e' of the e elements lowers f_h by at least e'−1.

**Step A.** Suppose no step B is possible. Then every Q ∈ 𝒬_i has at most one new element in each P_h; call it x_h(Q) if it exists.

*Claim.* For every choice of Q_1 ∈ 𝒬_1, …, Q_r ∈ 𝒬_r there are i ≠ h such that x = x_h(Q_i) exists and Q_h ∪ {x} is not an h-clique.

*Proof of the claim.* Suppose not. Fix a pair i ≠ h. We show that at most one of the following three things happens, and that Q_i ∩ Q_h has at most one element: x = x_h(Q_i) exists; y = x_i(Q_h) exists; Q_i ∩ Q_h ≠ ∅. If x and y exist, then the pair xy has colour h, since Q_h ∪ {x} is an h-clique, and colour i, since Q_i ∪ {y} is an i-clique (x ≠ y, as they lie in different parts). If x exists and w ∈ Q_i ∩ Q_h, then w ≠ x, because Q_h ∩ P_h ⊆ D_h and x ∉ D_h; the pair xw has colour i because both are in Q_i, and colour h because both are in Q_h ∪ {x}. The case of y and w is the same. All this is impossible, and |Q_i∩Q_h| ≤ 1 by (a). So

  (number of new elements of Q_1, …, Q_r, each counted once for each Q_i) + Σ_{i<h} |Q_i ∩ Q_h| ≤ C(r,2).

On the other hand the union of the Q_i consists of elements of I and new elements, and |∪Q_i| ≥ Σ|Q_i| − Σ_{i<h}|Q_i∩Q_h|. Therefore Σ (|D_i| + f_i) = Σ |Q_i| ≤ |I| + C(r,2), that is F ≤ C(r,2). Contradiction. ∎

Choose now Q_1, …, Q_r independently, each uniformly from 𝒬_i. By the claim some ordered pair (i,h) is bad with probability at least 1/(r(r−1)). So there is one Q_i ∈ 𝒬_i, with new element x = x_h(Q_i), such that Q_h ∪ {x} is not an h-clique for at least a fraction 1/(r(r−1)) of all Q_h ∈ 𝒬_h. Step A: add this x to D_h.

If f_h does not drop in this step, then σ_h grew by 1, every clique of the new family contains x, and removing x from it gives a Q_h of the old family with Q_h ∪ {x} an h-clique. So

  |new 𝒬_h| ≤ (1 − 1/(r(r−1))) |old 𝒬_h|.   (3)

**Count of steps B.** Every step B with e elements lowers F by at least e/2. Before the last step of the process F ≥ C(r,2)+1. If the last step is a step B, we do not add all of E: we add its elements one at a time and stop as soon as F ≤ C(r,2). Then F = C(r,2) at the end, because one element lowers F by at most 1; the same holds if a step A is the last one. So the total drop of F is at most S, and all steps B together add at most 2S + 1 elements (e ≤ 2·drop for the complete steps, e' ≤ drop + 1 for the last one).

**Count of steps A.** When a step A is made, no step B is possible. So every Q_i ∈ 𝒬_i has at most r−1 new elements, and for any choice of the Q_i we have |I| + F = Σ|Q_i| ≤ |∪Q_i| + C(r,2) ≤ |I| + r(r−1) + C(r,2), that is F ≤ 3C(r,2). As F ≥ C(r,2)+1 at every step A, F drops by less than 2C(r,2) = r(r−1) between the first and the last step A. So the number of pairs (h,v) such that some step A enlarges D_h while f_h = v is at most r + r(r−1) = r².

Fix such a pair (h,v). While f_h = v, D_h changes only by steps A, because a step B on D_h lowers f_h. At most one of these steps lowers f_h, and each of the others satisfies (3). The family 𝒬_h is never empty. So if M is an upper bound for |𝒬_h| just before the first of these steps, there are at most 1 + r(r−1) ln M steps A for the pair (h,v), because ln(1−x) ≤ −x.

*The bound M.* Let d be the final value of |I|. Just before a step A every Q ∈ 𝒬_h consists of at most r−1 new elements and of Q∩I. The set Q∩I is determined by the two disjoint subsets (Q∖P_h)∩I and D_h∖Q of I. For given D_h both can be recovered from their union, because D_h∖Q lies in D_h and (Q∖P_h)∩I lies outside D_h ⊆ P_h. The first one has at most s_h ≤ S elements. For the second one, Q∩P_h ⊆ D_h gives |D_h∖Q| = |D_h| − |Q| + |Q∖P_h| = |Q∖P_h| − f_h ≤ s_h − f_h, and F > 0 gives −f_h < Σ_{l≠h} f_l ≤ S − s_h; so |D_h∖Q| ≤ S. Hence Q is determined by a set of at most r−1 vertices and a subset of I with at most 2S ≤ 2T elements. For real A > 0 a set with d elements has at most (e·max(d,A)/A)^A subsets with at most A elements: for d ≥ A we have Σ_{a≤A} C(d,a) ≤ (d/A)^A Σ_a C(d,a)(A/d)^a ≤ (d/A)^A (1+A/d)^d ≤ (ed/A)^A, and for d < A there are 2^d < e^A subsets. With A = 2T and y = max(d,A)/A ≥ 1 we get

  ln M ≤ (r−1) ln(N+1) + A(1 + ln y).

**Total.** d ≤ 2S + 1 + r²(1 + r(r−1) ln M). If y > 1, then d = yA, and dividing by A we find, with a = r³(r−1),

  y ≤ 1 + (1+r²)/A + a( (r−1) ln(N+1)/A + 1 + ln y ) ≤ 2 + a(1.21 + ln y).   (4)

Here A ≥ 4(r−1)√N ≥ 4(r−1)r ≥ 1 + r², and (r−1) ln(N+1)/A ≤ ln(N+1)/(4√N) < 0.21, because ln(N+1) < 0.81√N for all N ≥ 1. We show y < y_0 := 5r⁴ ln(2r). This is clear for y = 1. Suppose y ≥ y_0. As y_0 > a and u − a ln u increases for u ≥ a, (4) gives y_0 − a ln y_0 ≤ 2 + 1.21a. But ln y_0 = ln 5 + 4 ln r + ln ln(2r) ≤ 1.61 + 5 ln r, because ln(2r) ≤ r. So, using a < r⁴,

  y_0 − a ln y_0 ≥ 5r⁴ ln 2 + 5r⁴ ln r − 1.61a − 5a ln r > 3.46r⁴ − 1.61a > 2 + 1.21a,

because 3.46r⁴ − 2.82a > 0.64r⁴ > 2. Contradiction. So d ≤ yA < 10r⁴ ln(2r)·T. The process stops, since every step adds an element. ∎

## 5. Proof of Theorem 1

Let n ≥ 1 be in the range of the theorem. If k ≤ r, the upper end of the range is less than 1, so k > r. Then rk − C(r,2) > rk/2, so rk/2 < k²/(1600 r¹⁰ ln²(2r)) and k > 800 r¹¹ ln²(2r) > 10⁶. The lower bound was proved in Section 1. Let N be the right side of (1). Then N ≤ n + 1 + (n − rk + C(r,2)) ≤ 2n, because rk > C(r,2), and N > n > rk/2 > r². Take a colouring of K_N, the partition of Lemma 3 and, with T = 2(r−1)√N, the sets D_i of Lemma 4. For each i

  σ_i ≤ s_i + |D_i| ≤ 2√N + 20(r−1) r⁴ ln(2r) √N ≤ 20 r⁵ ln(2r) √N.

Now √N ≤ √2·√n ≤ √2·k/(40 r⁵ ln(2r)). Hence σ_i ≤ (√2/2) k < k−1. Lemma 1 applies, and Lemma 2 gives R(n;k,r) ≤ N. ∎

## 6. Two colours, a better constant

Call the colours red (1) and blue (2).

**Lemma 5.** Let V = P_1 ∪ P_2 be a partition for two colours, s = ω_1(P_2) and t = ω_2(P_1). Let m ≥ 1 be an integer with m·log₂(4/3) ≥ s + t + log₂N, and k−1 ≥ max(s,t) + m + 1. Then the conclusion of Lemma 1 holds: α_i = N for some i, or α_1 + α_2 ≥ N + 2(k−1) − 1.

*Proof.* We build C ⊆ P_1 and D ⊆ P_2, starting with C = D = ∅. For x ∈ P_2∖D let b(x) be the number of c ∈ C such that xc is blue, and w(x) = 2^{−b(x)}. For y ∈ P_1∖C let a(y) be the number of d ∈ D such that yd is red, and w'(y) = 2^{−a(y)}. Let W and W' be the sums of these weights over P_2∖D and P_1∖C. As long as |C| < m, |D| < m, C ≠ P_1 and D ≠ P_2, do this. The sum of w(x)w'(y) over all pairs is WW'. So the blue pairs or the red pairs contribute at least WW'/2.
- If the blue pairs do, there is a y ∈ P_1∖C such that the x with xy blue have total weight at least W/2. Add y to C. The weights of these x are halved, so W becomes at most 3W/4. W' does not increase.
- If the red pairs do, there is an x ∈ P_2∖D such that the y with xy red have total weight at least W'/2. Add x to D. W' becomes at most 3W'/4, and W does not increase.

*The process ends with D = P_2.* Then |D| ≤ m and ω_2(V) ≤ ω_2(P_1) + |P_2| ≤ t + m ≤ k−1, so α_2 = N. In the same way C = P_1 gives α_1 = N.

*The process ends with |C| = m and D ≠ P_2.* Then |D| < m. Let x ∈ P_2∖D. As 2^{−b(x)} ≤ W ≤ N(3/4)^m, we get b(x) ≥ m log₂(4/3) − log₂N ≥ s + t.

Let τ = ω_2(P_1 ∪ D) and let R ⊆ P_1 ∪ D be a blue clique with τ vertices. Put C' = C ∪ (R∩P_1), D_1 = C', D_2 = D, σ = ω_1(P_2 ∪ C') and I = C' ∪ D. So σ_1 = σ and σ_2 = τ in the notation of Lemma 1, and R ⊆ I. We show |I| ≥ σ + τ − 1. Let Q ⊆ P_2 ∪ C' be a red clique with σ vertices.
- If Q ⊆ I, then |I| ≥ |Q ∪ R| ≥ σ + τ − 1.
- Otherwise Q contains an x ∈ P_2∖D. All other vertices of Q are joined to x in red, so |Q∩C| ≤ m − b(x) ≤ m − s − t. Moreover |Q∩P_2| ≤ s, and Q contains at most one vertex of R. So σ ≤ s + (m − s − t) + 1 = m − t + 1. Also τ ≤ t + |D|, because R∩P_1 is a blue clique in P_1. Hence σ + τ − 1 ≤ m + |D| ≤ |I|.

So (σ_1 − |D_1|) + (σ_2 − |D_2|) ≤ 1 = C(2,2). Finally σ ≤ s + m + 1 ≤ k−1 and τ ≤ t + m ≤ k−1. Lemma 1 applies.

*The process ends with |D| = m and C ≠ P_1.* Exchange the colours. ∎

**Proof of Theorem 2.** The lower bound was proved in Section 1. Let N = 2(n−k+1) and j = k−1, so N = 2(n−j) ≥ 2j+2. From n ≤ (j+1)²/110 we get N ≤ (j+1)²/55 − 2j ≤ j²/55. Take a colouring of K_N and the partition of Lemma 3: s, t ≤ √N. Let m be the least integer with m log₂(4/3) ≥ s+t+log₂N. Since log₂(4/3) > 0.41503,

  max(s,t) + m + 1 ≤ √N + (2√N + log₂N)/0.41503 + 2 < 5.819·√N + 2.4095·log₂N + 2.   (5)

From 2j+2 ≤ j²/55 we get j > 110, and √N ≤ j/√55 < 0.13485 j. So the right side of (5) is at most 0.7847 j + 2.4095·log₂(j²/55) + 2. This is at most j for all j ≥ 110: at j = 110 it is less than 86.32 + 18.76 + 2 < 110, and the derivative of 0.2153 j − 2.4095·log₂(j²/55) is more than 0.2153 − 6.953/j > 0 for j ≥ 110. So Lemma 5 applies, and Lemma 2 gives R(n;k,2) ≤ N. ∎

## 7. Proof of Proposition 3

Let q ≥ 2 and suppose that r parallel classes of lines on q² points are given: each class is a partition of the points into q lines with q points, and lines of different classes share one point. For r = 2 a q×q square with its rows and columns will do for every q; for a prime q ≥ r−1 take r classes of parallel lines in the affine plane over the field with q elements. Give the pairs on a line of the i-th class colour i, and other pairs any colour. (For k = 3 and r = q+1 this colouring of the affine plane was used before in Bitmatico's submission pmq7az on this problem.) A set with (k−1)q + 1 points has k points on some line of each class. So

  R((k−1)q + 1; k, r) ≥ q² + 1.   (6)

*r = 2.* Take q = 2k−2 and n = 2(k−1)² + 1. Then (6) gives at least 4(k−1)² + 1, and 2(n−k+1) = 4(k−1)² − 2k + 4 is smaller, since 2k > 3.

*General r ≤ k.* By Bertrand's postulate there is a prime q with 2k ≤ q ≤ 4k. Let n = (k−1)q + 1 ≤ 4k². Here n ≥ rk − C(r,2), because n > 2k(k−1) ≥ k² ≥ rk. The right side of (1) is at most n + 1 + n − rk + C(r,2) ≤ 2n, because rk − C(r,2) ≥ rk/2 ≥ 1. And 2n = 2(k−1)q + 2 ≤ (q−2)q + 2 < q² + 1. So the value (6) is larger than the right side of (1). ∎

## 8. Proof of Proposition 4

**Upper bound with ln 4.** By Erdős and Szekeres a graph with M vertices contains a clique or an independent set with at least ½·log₂M vertices. Let K_N be coloured with r colours. Apply this to the graph of colour 1 on any set of M ≥ N/2 vertices: there are h = ⌈½·log₂(N/2)⌉ vertices among which colour 1 does not occur, or only colour 1 occurs, so that colour 2 does not. If N is large, take 2(k−2) + 1 such sets, pairwise disjoint. Some k−1 of them miss the same colour, and their union contains no K_k of that colour. Hence R(n;k,r) ≤ N as soon as n ≤ (k−1)h, and log₂R(n;k,r) ≤ 2n/(k−1) + O(1). This is the argument of Alon, Bucić and Sudakov (their Proposition 9) with the colours 2, …, r merged.

**Upper bound with 100 ln r/r.** We use the theorem of Erdős and Szemerédi (1972) in the explicit form of D. Liu (arXiv:2602.03865, Theorem 1, with C = 0.01): a graph with M ≥ 3 vertices and at least (1 − 1/r)·C(M,2) edges, 2 ≤ r ≤ M/0.03, contains a clique or an independent set with at least 0.01·r·log₂M/log₂r vertices.

Let K_N be coloured with r colours. In every set of M ≥ N/2 vertices some colour i has at most C(M,2)/r pairs. Apply the theorem to the graph of the pairs that do not have colour i: there is a set of h = ⌈0.01·r·log₂(N/2)/log₂r⌉ vertices in which colour i does not occur, or in which only colour i occurs. In both cases one of the r colours is missing in the set. If N is large, we can take (k−2)r + 1 such sets one after the other, pairwise disjoint. Some k−1 of them miss the same colour. In the union of these k−1 sets a clique of that colour has at most one vertex in each set, so there is no K_k of that colour. Hence R(n;k,r) ≤ N as soon as n ≤ (k−1)h and N ≥ N_0(k,r). So log₂R(n;k,r) ≤ 100·n·log₂r/(r(k−1)) + O(1).

**Lower bound.** Colour the pairs of K_N independently and uniformly with r colours. Let S be a set of n vertices, i a colour and P the probability that S contains no K_k of colour i. For k = 2, P = (1−1/r)^{C(n,2)}. For k ≥ 3 let ε > 0. By Theorem 2.3 of D. Saxton and A. Thomason (*Hypergraph containers*, arXiv:1204.6595) there is a family 𝒞 of graphs on S with ln|𝒞| = o(n²) such that every K_k-free graph on S is contained in a member of 𝒞 and every member has at most (1 − 1/(k−1) + ε)·C(n,2) edges. If S has no K_k of colour i, then for some member of 𝒞 no pair outside it has colour i. So

  P ≤ e^{o(n²)} (1 − 1/r)^{(1/(k−1) − ε) C(n,2)}.

There are at most N^n sets S and r colours. So if ln N ≤ (1/(k−1) − 2ε)·(n/2)·ln(r/(r−1)) and n is large, some colouring has a K_k of every colour in every set of n vertices, and R(n;k,r) > N. Let ε → 0. For k = 3 use ln(r/(r−1)) ≥ 1/r. ∎

The factor ln r between the two bounds is a known open point already for k = 2: R(n;2,r) is the least N such that every r-colouring of K_N has n vertices that miss a colour. In the literature on set-colouring Ramsey numbers it is written R(n;r,r−1), and the bounds are 2^{Ω(n/r)} and r^{O(n/r)} (Erdős and Szemerédi; see the introductions of arXiv:2212.06802 and arXiv:2611.19312).

## 9. Remarks

1. **Erdős's expectation for general k.** The problem comes with the expectation that R(n;k,r) lies between C_1^{n^{1/(k−1)}} and C_2^{n^{1/(k−1)}}, with C_1, C_2 > 1 depending only on r (the exponent is printed as 1/k−1; for k = 3 it has to be 1/2). For fixed k ≥ 3 the exponent is linear in n (Alon, Bucić and Sudakov for two colours, Proposition 4 for every r). In the range of Theorem 1 the quantity n^{1/(k−1)} is bounded, while R(n;k,r) is a linear function of n and k.

2. **The condition g ≥ h² of Erdős and Hajnal.** They asked (see N. Alon and B. Sudakov, arXiv:0706.4099, and Problem 805) for which functions h, g with N > g(N) ≥ h(N)² there is a graph on N vertices such that every g(N) vertices contain a clique and an independent set of size h(N). Theorem 2 is the range below their condition: if 2h−1 ≤ g ≤ h²/110, such a graph on N vertices exists exactly when N ≤ 2(g−h)+1.

3. **Different clique sizes.** (Alon, Bucić and Sudakov also suggest different graphs for the two colours.) Let R(n;k_1,…,k_r) be defined with K_{k_i} in colour i. The proof is the same with k−1 replaced by k_i−1 in Lemma 1 and k by min k_i in the last estimate, and the value is n + 1 + ⌊(n − Σk_i + C(r,2))/(r−1)⌋ for Σk_i − C(r,2) ≤ n ≤ (k/(40 r⁵ ln(2r)))², k = min k_i.

4. **What is not shown.** The constants are far from the truth. For r = 2 and k ≥ 220 the first n ≥ 2k−1 where the formula fails is between k²/110 and 2(k−1)² + 1; we do not know it. For small k the formula fails early: R(7;3,2) = 13 (computed by backlands420), while the formula gives 10. For k = 3, the case of the question, Theorems 1 and 2 say nothing; Proposition 4 gives the exponent up to a factor of order min{r, ln r}.

5. **Small k, by computation only.** A SAT solver confirms (1) far outside the range of the theorems for a few small values: R(n;4,2) = 8, 10, 12 for n = 7, 8, 9; R(n;5,2) = 10, 12, 14 for n = 9, 10, 11; R(n;6,2) = 12, 14 for n = 11, 12; R(9;4,3) = 10 and R(12;5,3) = 13 (`code/small_values.py`; the unsatisfiable cases have no proof file). These values are not used in the proofs.
