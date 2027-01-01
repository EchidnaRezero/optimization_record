Here are the solutions to the 3 problems, with complete rigorous proofs for **imo_2026_02** and **imo_2026_03**, and complete partial progress (with the remaining gap clearly stated) for **imo_2026_06**.

---

## imo_2026_02

**Theorem.** Let $O$ be the circumcentre of $\triangle AKL$. Then $OM = ON$.

### Proof

Let the ray $BK$ intersect the open segment $AC$ at $E$ (which occurs because $K$ lies inside $\triangle BMC$, so ray $BK$ lies strictly inside $\angle ABC$), and let the ray $CL$ intersect the open segment $AB$ at $F$ (symmetrically, since $L$ lies inside $\triangle BNC$). Since $K \in \triangle BMC \subset \triangle ABC$ and $L \in \triangle BNC \subset \triangle ABC$, the point $K$ lies on the open segment $BE$ and $L$ lies on the open segment $CF$. Let $P = BE \cap CF$ (which lies strictly inside $\triangle ABC$).

**Step 1. Cyclic quadrilateral $BCEF$.**
Since $F$ lies on the open segment $AB$ and $E$ lies on the open segment $AC$, the given condition $\angle KBA = \angle ACL$ becomes
$$\angle FBE = \angle ECF.$$
Because $E$ and $F$ lie on the same side of line $BC$, the points $B, C, E, F$ are concyclic. Using Power of a Point at $A$ and at $P$ (with unsigned lengths, since $E \in (AC)$, $F \in (AB)$, and $P$ lies on both open segments $BE, CF$):
$$AF \cdot AB = AE \cdot AC, \qquad PB \cdot PE = PC \cdot PF.$$
Since $M$ and $N$ are the midpoints of $AB$ and $AC$, we have $AM = \tfrac{1}{2}AB$ and $AN = \tfrac{1}{2}AC$, so
$$AF \cdot AM = AE \cdot AN. \tag{1}$$

**Step 2. Circles $\omega_B$ and $\omega_C$.**
We use directed angles modulo $180^\circ$. Since $K$ lies inside $\angle LBA$ and inside $\triangle BMC$, and $L$ lies inside $\angle ACK$ and inside $\triangle BNC$, the rays around $B$ and $C$ have opposite orientations relative to $BA, BC$ and $CA, CB$. Hence $\angle LBK = \angle LNC$ translates in directed angles to
$$\measuredangle(BL, BE) = \measuredangle(BL, BK) = \measuredangle(NL, NC) = \measuredangle(NL, NE).$$
Thus there exists a circle $\omega_B$ passing through $B, E, L, N$ (if $E = N$, we take $\omega_B$ to be the circle through $B, N, L$ tangent to line $AC$ at $N$, which satisfies the same power-of-a-point identities below).

Symmetrically, $\angle LCK = \angle BMK$ translates in directed angles to
$$\measuredangle(CK, CF) = \measuredangle(CK, CL) = \measuredangle(MK, MB) = \measuredangle(MK, MF),$$
so there exists a circle $\omega_C$ passing through $C, F, K, M$ (if $F = M$, $\omega_C$ is the circle through $C, M, K$ tangent to line $AB$ at $M$).

**Step 3. The auxiliary circle $\omega$.**
Let $K_2$ be the second intersection of line $BE$ with $\omega_C$ (setting $K_2 = K$ if $BE$ is tangent to $\omega_C$), and let $L_2$ be the second intersection of line $CF$ with $\omega_B$ (setting $L_2 = L$ if $CF$ is tangent to $\omega_B$). Since $P$ lies on both open segments $BE$ and $CF$, Power of a Point (with directed lengths) gives
$$\overrightarrow{PK} \cdot \overrightarrow{PK_2} = \operatorname{Pow}(P, \omega_C) = \overrightarrow{PC} \cdot \overrightarrow{PF} = \overrightarrow{PB} \cdot \overrightarrow{PE} = \operatorname{Pow}(P, \omega_B) = \overrightarrow{PL} \cdot \overrightarrow{PL_2}.$$
Note that $K \neq P$ and $L \neq P$ (since $K \in CF$ would imply $\angle LCK = 0$, contradicting $\angle BMK > 0$, and symmetrically $L \notin BE$), and $BE \neq CF$. Hence there is a unique circle $\omega$ such that:
- $K, K_2 \in \omega$ (with $\omega$ tangent to $BE$ at $K$ if $K_2 = K$), and
- $L, L_2 \in \omega$ (with $\omega$ tangent to $CF$ at $L$ if $L_2 = L$).

In all cases (secant or tangent), the radical axis of $\omega$ and $\omega_C$ is line $BE$, and the radical axis of $\omega$ and $\omega_B$ is line $CF$. In particular:
$$\operatorname{Pow}(X, \omega) = \operatorname{Pow}(X, \omega_C) \text{ for all } X \in BE, \qquad \operatorname{Pow}(X, \omega) = \operatorname{Pow}(X, \omega_B) \text{ for all } X \in CF. \tag{2}$$

**Step 4. Showing $A \in \omega$ and $OM = ON$.**
Define the function
$$g(X) = \operatorname{Pow}(X, \omega) - \operatorname{Pow}(X, \omega_C).$$
The quadratic terms cancel, so $g$ is an affine-linear function of the point $X$ in the plane. By (2), $g(X) = 0$ for all $X \in BE$. In particular, $g(B) = g(E) = 0$.

Since $C \in \omega_C$ and $C \in CF$, using (2) and noting that $E$ and $N$ both lie on the same side of $C$ along line $AC$:
$$g(C) = \operatorname{Pow}(C, \omega) = \operatorname{Pow}(C, \omega_B) = \overrightarrow{CE} \cdot \overrightarrow{CN} = CE \cdot CN.$$
Because $g$ is affine-linear, vanishes at $E$, and $E$ lies on the open segment $AC$, we have
$$\frac{g(A)}{g(C)} = \frac{\overrightarrow{EA}}{\overrightarrow{EC}} = -\frac{AE}{CE},$$
and therefore
$$g(A) = -\frac{AE}{CE} \cdot (CE \cdot CN) = -AE \cdot CN = -AE \cdot AN,$$
using $CN = AN$.

On the other hand, since $F$ and $M$ both lie on the same side of $A$ along line $AB$,
$$\operatorname{Pow}(A, \omega_C) = \overrightarrow{AF} \cdot \overrightarrow{AM} = AF \cdot AM.$$
Combining these with (1) gives
$$\operatorname{Pow}(A, \omega) = g(A) + \operatorname{Pow}(A, \omega_C) = -AE \cdot AN + AF \cdot AM = 0.$$
Thus $A \in \omega$. Since $K, L \in \omega$ as well, $\omega$ is the circumcircle of $\triangle AKL$, and $O$ is the centre of $\omega$.

Finally, since $M$ is the midpoint of $AB$, $g(B) = 0$, and $M \in \omega_C$, affinity of $g$ gives
$$\operatorname{Pow}(M, \omega) = g(M) = \frac{g(A) + g(B)}{2} = \frac{g(A)}{2} = -\frac{AE \cdot AN}{2}.$$
Symmetrically, defining the affine-linear function $h(X) = \operatorname{Pow}(X, \omega) - \operatorname{Pow}(X, \omega_B)$, we have $h(C) = h(F) = 0$ and $h(B) = \operatorname{Pow}(B, \omega_C) = BF \cdot BM$. Thus $h(A) = -AF \cdot BM = -AF \cdot AM$, and since $N$ is the midpoint of $AC$ with $N \in \omega_B$,
$$\operatorname{Pow}(N, \omega) = h(N) = \frac{h(A) + h(C)}{2} = -\frac{AF \cdot AM}{2}.$$
By (1), $\operatorname{Pow}(M, \omega) = \operatorname{Pow}(N, \omega)$. If $R$ is the radius of $\omega$, this reads $OM^2 - R^2 = ON^2 - R^2$, hence $OM = ON$. $\blacksquare$

*Python usage note (imo_2026_02):* Python was called **7 times**. It was used to find valid numerical configurations, discover the cyclic quadrilaterals $BCEF, BELN, CFKM$, discover that all four intersections $K_1, K_2, L_1, L_2$ lie on $(AKL)$ with radical centre $P$, and verify the exact power-of-a-point equalities numerically.

---

## imo_2026_03

**Answer.** For every positive integer $n$,
$$c = \frac{2^n}{2^{n+1} - 1}.$$

### Proof

Scale the stick to have length $2^{n+1} - 1$; we must show that the largest total length Liu Bang (LB) can guarantee is $2^n$.

**Preliminary observation.** If the final pieces after cutting are sorted in non-increasing order as $y_1 \ge y_2 \ge \dots \ge y_m$, then under optimal play LB claims $y_1, y_3, y_5, \dots$ and Xiang Yu (XY) claims $y_2, y_4, y_6, \dots$.
(Indeed, LB can always guarantee at least $y_1 + y_3 + \dots$ by repeatedly taking the largest remaining piece; symmetrically, XY can always guarantee at least $y_2 + y_4 + \dots$ by repeatedly taking the largest remaining piece. Since these two sums add up to the entire stick length, equality holds.)

Let $S_{\text{LB}}$ and $S_{\text{XY}}$ denote their final total lengths, and let
$$\operatorname{alt}(y_1, \dots, y_m) = y_1 - y_2 + y_3 - y_4 + \dots + (-1)^{m-1} y_m = S_{\text{LB}} - S_{\text{XY}}.$$
Since $S_{\text{LB}} + S_{\text{XY}} = 2^{n+1} - 1$, we have
$$S_{\text{LB}} \ge 2^n \iff S_{\text{XY}} \le 2^n - 1 \iff \operatorname{alt}(y_1, \dots, y_m) \ge 1.$$
Note also that inserting or removing a pair of equal numbers $(u, u)$ from a multiset leaves $\operatorname{alt}$ unchanged (when sorted non-increasingly, the two copies of $u$ can be placed at adjacent indices with opposite signs, and all subsequent indices shift by $2$, keeping their signs).

---

**Part 1: Lower bound ($c \ge \frac{2^n}{2^{n+1}-1}$).**

LB marks $n$ points so as to cut the stick of length $2^{n+1} - 1$ into $n + 1$ pieces of lengths
$$2^n,\; 2^{n-1},\; 2^{n-2},\; \dots,\; 2,\; 1.$$
After XY makes at most $n$ cuts, there are $m \le (n+1) + n = 2n + 1$ pieces. Sort them as $y_1 \ge y_2 \ge \dots \ge y_m$ (padding with zeros if $m < 2n$, so that $y_1, \dots, y_{2n}$ are all defined).

**Claim.** For every $k \in \{1, 2, \dots, n\}$,
$$y_2 + y_4 + \dots + y_{2k} \le 2^{n-1} + 2^{n-2} + \dots + 2^{n-k}.$$

*Proof of Claim.* We proceed by induction on $k$ (taking the empty sum for $k = 0$ as $0$). For any $k \in \{1, \dots, n\}$:
- **Case 1:** $y_{2k} \le 2^{n-k}$. By the induction hypothesis for $k - 1$,
  $$y_2 + y_4 + \dots + y_{2k-2} \le 2^{n-1} + \dots + 2^{n-k+1},$$
  and adding $y_{2k} \le 2^{n-k}$ yields the desired inequality.
- **Case 2:** $y_{2k} > 2^{n-k}$. Then $y_1 \ge y_2 \ge \dots \ge y_{2k} > 2^{n-k}$. Any sub-piece cut from an original piece of length $\le 2^{n-k}$ also has length $\le 2^{n-k}$. Therefore, all $2k$ pieces $y_1, y_2, \dots, y_{2k}$ must come from the original pieces $\{2^n, 2^{n-1}, \dots, 2^{n-k+1}\}$. Consequently,
  $$y_1 + y_2 + \dots + y_{2k} \le 2^n + 2^{n-1} + \dots + 2^{n-k+1}.$$
  Since $y_{2j-1} \ge y_{2j}$ for each $j = 1, \dots, k$, we have
  $$y_2 + y_4 + \dots + y_{2k} \le \frac{y_1 + y_2 + \dots + y_{2k}}{2} \le 2^{n-1} + 2^{n-2} + \dots + 2^{n-k}.$$
This completes the induction.

Setting $k = n$ (and noting that since $m \le 2n+1$, XY claims at most $n$ pieces, namely $y_2, y_4, \dots, y_{2n}$), we obtain
$$S_{\text{XY}} = y_2 + y_4 + \dots + y_{2n} \le 2^{n-1} + 2^{n-2} + \dots + 1 = 2^n - 1,$$
so $S_{\text{LB}} = (2^{n+1} - 1) - S_{\text{XY}} \ge 2^n$.

---

**Part 2: Upper bound ($c \le \frac{2^n}{2^{n+1}-1}$).**

Suppose LB marks $r \le n$ points, creating $r + 1$ pieces of lengths $x_1, \dots, x_{r+1} > 0$ summing to $2^{n+1} - 1$.

- **Case 1:** $r < n$. Then there are $r + 1 \le n$ pieces. XY marks the midpoint of every piece (using $r + 1 \le n$ distinct marks). Every piece length then appears an even number of times, so $\operatorname{alt} = 0$, giving $S_{\text{LB}} = \frac{2^{n+1}-1}{2} < 2^n$.

- **Case 2:** $r = n$. There are $n + 1$ pieces $x_1, \dots, x_{n+1} > 0$ with sum $2^{n+1} - 1$. Consider the $2^{n+1}$ subsets $I \subseteq \{1, \dots, n+1\}$ and their sums $s(I) = \sum_{i \in I} x_i \in [0, 2^{n+1} - 1]$. Partition $[0, 2^{n+1} - 1]$ into the $2^{n+1} - 1$ unit intervals $[0, 1], [1, 2], \dots, [2^{n+1}-2, 2^{n+1}-1]$. By the Pigeonhole Principle, there exist two distinct subsets $I, J$ whose sums lie in the same unit interval, so $|s(I) - s(J)| \le 1$.

  Replacing $I$ and $J$ by $I \setminus J$ and $J \setminus I$, we obtain disjoint subsets (not both empty) with $|s(I) - s(J)| \le 1$. Without loss of generality assume $s(I) \ge s(J)$, so $I \neq \emptyset$.

  - If $J = \emptyset$: then $s(I) \le 1$. XY bisects every piece not in $I$ (using $n + 1 - |I| \le n$ distinct marks). These halved pieces form equal pairs and cancel in $\operatorname{alt}$, leaving only the pieces of $I$, whose alternating sum is at most their total sum $s(I) \le 1$.
  - If $J \neq \emptyset$: XY first bisects every piece not in $I \cup J$ (using $n + 1 - |I| - |J|$ distinct marks). These halved pieces form equal pairs and cancel in $\operatorname{alt}$.
    Now imagine placing the pieces of $I$ end-to-end along $[0, s(I)]$ with interior break points $A$ ($|A| = |I| - 1$), and placing the pieces of $J$ end-to-end along $[0, s(J)]$ with interior break points $B$ ($|B| = |J| - 1$). Let $C = (A \cup B) \cap (0, s(J))$.
    - On the pieces of $I$, XY adds cuts corresponding to all points in $C \setminus A$, and also at $s(J)$ if $s(J) < s(I)$ and $s(J) \notin A$. This uses at most $|B| + 1 = |J|$ new distinct cuts (each strictly inside an original piece of $I$).
    - On the pieces of $J$, XY adds cuts corresponding to all points in $C \setminus B$. This uses at most $|A| = |I| - 1$ new distinct cuts (each strictly inside an original piece of $J$).

    The total number of cuts made by XY is at most
    $$(n + 1 - |I| - |J|) + |J| + (|I| - 1) = n.$$
    Each sub-interval determined by $C \cup \{0, s(J)\}$ appears twice (once in $I$ and once in $J$), so all of them cancel in $\operatorname{alt}$. The remaining pieces partition the tail $[s(J), s(I)]$, so their alternating sum is at most their total length $s(I) - s(J) \le 1$.

In all cases, XY ensures $\operatorname{alt} \le 1$, so $S_{\text{LB}} \le \frac{(2^{n+1}-1) + 1}{2} = 2^n$. Scaling back to length $1$, LB cannot guarantee more than $\frac{2^n}{2^{n+1} - 1}$. $\blacksquare$

*Python usage note (imo_2026_03):* Python was called **5 times**. It was used to discover the optimal configuration $\frac{2^n, 2^{n-1}, \dots, 2, 1}{2^{n+1}-1}$ for $n=2$, verify the $n=3, 4$ lower bounds, refute an overly strong intermediate lemma, and discover/verify the exact partial-sum bound $y_2 + y_4 + \dots + y_{2k} \le 2^{n-1} + \dots + 2^{n-k}$.

---

## imo_2026_06 (Partial Progress — Incomplete)

I have a complete proof for the **even $a_1$** case and a clean structural reduction for the **general** case, but I have **not** yet completed the proof that the set of essential primes / minimal prime sets is finite when $a_1$ is odd.

### What is rigorously proved

1. **Case $a_1$ even ($T = 1, L = 2$).**
   We prove by induction on $n$ that $a_n = a_1 + 2(n-1)$. The base case $n = 1$ holds. Assuming $a_k = a_1 + 2(k-1)$ for all $1 \le k \le n$, we have $\gcd(a_n + 1, a_n) = 1$, so $a_{n+1} \neq a_n + 1$. On the other hand, $a_n + 2$ is even and every $a_k$ ($1 \le k \le n$) is even, so $\gcd(a_n + 2, a_k) \ge 2$ for all $k \le n$. By minimality, $a_{n+1} = a_n + 2 = a_1 + 2n$.

2. **Exact characterization of the sequence (from $n = 1$).**
   For each $n \ge 1$, define
   $$A_n = \{x \in \mathbb{Z}_{>0} : \gcd(x, a_i) > 1 \text{ for all } 1 \le i \le n\}, \qquad A_\infty = \bigcap_{n=1}^\infty A_n.$$
   Then
   $$\{a_1, a_2, a_3, \dots\} = A_\infty \cap [a_1, \infty).$$
   *Proof:* For every $n \ge 1$, $\gcd(a_n, a_m) > 1$ for all $m \ge 1$ (by definition of $a_m$ when $m > n$, by definition of $a_n$ when $m < n$, and since $a_n > 1$ when $m = n$), so $a_n \in A_\infty$. Conversely, if some $x \in A_\infty$ with $x \ge a_1$ did not appear in the sequence, let $a_n$ be the largest term $< x$ (which exists since $a_1 \le x$ and $(a_n)$ is strictly increasing). Then $x > a_n$ and $x \in A_\infty \subseteq A_n$, contradicting the minimality of $a_{n+1}$.

3. **Multiples, gap bound, and self-duality.**
   Let $P(n)$ be the set of prime divisors of $a_n$, and $\operatorname{rad}(a_n) = \prod_{p \in P(n)} p$.
   - For every $i \ge 1$ and every $k \ge 1$, we have $k \cdot \operatorname{rad}(a_i) \in A_\infty$, so every multiple of $\operatorname{rad}(a_i)$ that is $\ge a_1$ appears in the sequence.
   - In particular, $a_{n+1} - a_n \le \operatorname{rad}(a_1)$ for all $n \ge 1$.
   - If a finite set of primes $Q$ intersects $P(n)$ for every $n \ge 1$, then for sufficiently large $t$ the integer $q_1^t \prod_{q \in Q} q$ lies in $A_\infty \cap [a_1, \infty)$, so it appears as some $a_m$, giving $P(m) = Q$.

4. **Reduction to stabilization of $(A_n)$.**
   Let $\mathcal{M}$ be the set of inclusion-minimal elements of $\{P(1), P(2), \dots\}$. If $\mathcal{M}$ is finite, choose $N$ large enough that every $M \in \mathcal{M}$ appears among $P(1), \dots, P(N)$. Then for every $j \ge 1$, $P(j)$ contains some $P(i)$ with $i \le N$, so $A_N = A_\infty$. Setting $L = \operatorname{lcm}(a_1, \dots, a_N)$ (or the product of all primes dividing $a_1 \cdots a_N$), we have $x \in A_\infty \iff x + L \in A_\infty$ for all $x \in \mathbb{Z}_{>0}$. Since $\{a_n\} = A_\infty \cap [a_1, \infty)$, it follows immediately that
   $$a_{n+T} = a_n + L \quad \text{for every } n \ge 1,$$
   where $T = |A_\infty \cap [a_1, a_1 + L)|$.

### Remaining gap

It remains to prove that when $a_1$ is odd, the sequence $A_1 \supseteq A_2 \supseteq \cdots$ stabilizes at some finite $N$ (equivalently, $\mathcal{M}$ is finite, or only finitely many primes appear in $\bigcup_{M \in \mathcal{M}} M$).

*Python usage note (imo_2026_06):* Python was called **11 times**. It was used to compute sequences for small $a_1$, discover the periodicity from $n = 1$ with period $L = \prod_{p \in S} p$ (where $S$ is the finite set of essential primes appearing as a unique common prime factor), test and refute the conjecture that all essential primes satisfy $p \le p_{\max}(a_1)$ (counterexamples: $a_1 = 135, 175, 315, 375, 385$), and inspect the exact minimal prime sets for $a_1 = 15, 35, 77, 95, 99, 105, 135, 143, 175, 187, 375$.