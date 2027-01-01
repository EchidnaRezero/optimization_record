Here are my results and proofs/progress for IMO 2026 Problems 2, 3, and 6. I have been completely rigorous and explicitly marked the remaining gaps where a full proof was not yet closed.

---

## imo_2026_02 (IMO 2026 #2)

### Goal
Prove that $OM = ON$, where $O$ is the circumcentre of $\triangle AKL$.

### Key Reductions & Proved Lemmas
Let $\alpha = \angle KBA = \angle ACL$, $\beta = \angle LBK = \angle LNC$, and $\gamma = \angle LCK = \angle BMK$. Using directed angles modulo $180^\circ$ (with $\triangle ABC$ positively oriented):
$$\measuredangle KBM = \measuredangle NCL = +\alpha, \quad \measuredangle LBK = \measuredangle LNC = +\beta, \quad \measuredangle LCK = \measuredangle BMK = +\gamma.$$

1. **Antipode Reduction:**
   Let $O'$ be the antipode of $A$ on $(AKL)$. Since $O$ is the midpoint of $AO'$, $M$ is the midpoint of $AB$, and $N$ is the midpoint of $AC$, the midline theorem gives $OM = \frac{1}{2} O'B$ and $ON = \frac{1}{2} O'C$. Thus $OM = ON \iff O'B = O'C$.

2. **Auxiliary Points $P$ and $Q$:**
   Let $P$ be the second intersection of line $BL$ with $(BMK)$, and let $Q$ be the second intersection of line $CK$ with $(CNL)$.
   - Since $P, B, M, K$ are concyclic,
     $$\measuredangle KPL = \measuredangle KPB = \measuredangle KMB = -\gamma = \measuredangle KCL,$$
     so $P, K, L, C$ are concyclic.
   - Symmetrically, since $Q, C, N, L$ are concyclic,
     $$\measuredangle LQK = \measuredangle LQC = \measuredangle LNC = +\beta = \measuredangle LBK,$$
     so $Q, B, K, L$ are concyclic.

3. **Pair of Opposite Similarities:**
   - In $\triangle PMK$, $\measuredangle KPM = \measuredangle KBM = +\alpha$ and $\measuredangle PMK = \measuredangle PBK = \measuredangle LBK = +\beta$.
     In $\triangle CNL$, $\measuredangle NCL = +\alpha$ and $\measuredangle LNC = +\beta$.
     Hence $\triangle PMK \sim \triangle CNL$ (oppositely similar), with scale factor $r = \frac{MK}{NL} = \frac{PM}{CN} = \frac{PK}{CL}$.
   - Symmetrically, $\triangle QNL \sim \triangle BMK$ (oppositely similar), with scale factor $\frac{1}{r} = \frac{NL}{MK} = \frac{QN}{BM} = \frac{QL}{BK}$.

4. **Gluing to $\triangle AMP \sim \triangle QNA$ and Global Opposite Similarity $f$:**
   - From the two ratios above and $AM = BM$, $AN = CN$:
     $$\frac{PM}{AN} = \frac{PM}{CN} = r = \frac{BM}{QN} = \frac{AM}{QN}.$$
   - Also,
     $$\measuredangle AMP = \measuredangle BMP = \measuredangle BMK + \measuredangle KMP = \gamma - \beta,$$
     $$\measuredangle ANQ = \measuredangle CNQ = \measuredangle CNL + \measuredangle LNQ = -\beta + \gamma = \gamma - \beta.$$
     Hence $\triangle AMP \sim \triangle QNA$ (oppositely similar) with scale factor $r$.
   - Let $K', P'$ be the reflections of $K, P$ across $M$, and $L', Q'$ be the reflections of $L, Q$ across $N$. Since the opposite similarity $f$ taking $\triangle QNA \mapsto \triangle AMP$ has ratio $r$ and maps $N \mapsto M$, $A \mapsto P$ (hence $C \mapsto P'$), it agrees with the opposite similarity $\triangle CNL \mapsto \triangle P'MK'$, so $f(L) = K'$. By symmetry, $f^{-1}$ maps $K \mapsto L'$, so $f(L') = K$. Thus $f$ maps:
     $$(Q, N, A, C, L, L') \mapsto (A, M, P, P', K', K).$$

### Status / Remaining Gap
The final step connecting this opposite similarity $f$ (and $P \in (CKL)$, $Q \in (BKL)$) to $OM = ON$ (or $O'B = O'C$) is not yet closed.

---

## imo_2026_03 (IMO 2026 #3)

### Answer
$$c = \frac{2^n}{2^{n+1} - 1}.$$

### Analysis & Partial Proof
Once the stick is cut into pieces of lengths $x_1 \ge x_2 \ge \dots \ge x_N$, optimal play in the claiming phase is greedy: Liu Bang gets $L = x_1 + x_3 + \dots$ and Xiang Yu gets $Y = x_2 + x_4 + \dots$.

**Pair Insertion Lemma:** Inserting a pair of equal pieces $(u, u)$ into any multiset of pieces increases Xiang Yu's score $Y$ by exactly $u$.
*Proof:* If $x_p \ge u \ge x_{p+1}$, inserting $u, u$ between $x_p$ and $x_{p+1}$ places exactly one of the two $u$'s at an even index and shifts all subsequent indices by $2$ (preserving their parity). $\square$

#### 1. Upper Bound ($c \le \frac{2^n}{2^{n+1}-1}$, i.e., Xiang Yu can guarantee $Y \ge \frac{2^n - 1}{2^{n+1} - 1}$)
Suppose Liu Bang creates pieces $a_1 \ge a_2 \ge \dots \ge a_{n+1} \ge 0$ (padding with $0$s if fewer than $n$ marks are used) with $\sum_{i=1}^{n+1} a_i = 1$.

- **Superincreasing case** ($a_j \ge a_{j+1} + \dots + a_{n+1}$ for all $1 \le j \le n$):
  For each $j \in \{1, \dots, n+1\}$, Xiang Yu uses strategy $S_j$: cut each of $a_1, \dots, a_{j-1}$ in half ($j-1$ cuts), and cut $a_j$ into $a_{j+1}, \dots, a_{n+1}$ and $a_j - \sum_{i=j+1}^{n+1} a_i$ ($n - j + 1$ cuts). Total cuts: $n$.
  By the Pair Insertion Lemma, Xiang Yu's score is:
  $$Y_j = \frac{a_1 + \dots + a_{j-1}}{2} + \sum_{i=j+1}^{n+1} a_i.$$
  Taking the weighted sum with weights $2^{j-1}$:
  $$\sum_{j=1}^{n+1} 2^{j-1} Y_j = \sum_{i=1}^{n+1} a_i \left(\sum_{j=1}^{i-1} 2^{j-1} + \frac{1}{2}\sum_{j=i+1}^{n+1} 2^{j-1}\right) = \sum_{i=1}^{n+1} a_i \left((2^{i-1} - 1) + (2^n - 2^{i-1})\right) = (2^n - 1)\sum_{i=1}^{n+1} a_i = 2^n - 1.$$
  Since $\sum_{j=1}^{n+1} 2^{j-1} = 2^{n+1} - 1$, there exists $j$ with $Y_j \ge \frac{2^n - 1}{2^{n+1} - 1}$.

- **Remaining gap for Upper Bound:** Completing the non-superincreasing case (when $a_j < \sum_{i=j+1}^{n+1} a_i$ for some $j$) for general $n \ge 3$ (verified for $n=1, 2$).

#### 2. Lower Bound ($c \ge \frac{2^n}{2^{n+1}-1}$, i.e., Liu Bang's strategy)
Liu Bang marks $n$ points to create $n+1$ pieces of lengths
$$\frac{2^n}{2^{n+1}-1}, \frac{2^{n-1}}{2^{n+1}-1}, \dots, \frac{2}{2^{n+1}-1}, \frac{1}{2^{n+1}-1}.$$
Rescaling by $2^{n+1}-1$, the pieces have lengths $2^n, 2^{n-1}, \dots, 2, 1$, and we need to show that after $k \le n$ cuts by Xiang Yu, $Y \le 2^n - 1$ (equivalently $L - Y = \int_0^\infty \mathbf{1}[c(\tau) \text{ is odd}]\,d\tau \ge 1$).
- **Status / Remaining Gap:** Verified for $n=1, 2$ (and tested on $n=3$), but a complete proof for general $n$ is not yet closed.

---

## imo_2026_06 (IMO 2026 #6)

### Key Reduction (Proved)
For each $n \ge 1$, let $S_n = \{x \in \mathbb{Z}_{>0} : \gcd(x, a_i) > 1 \text{ for all } 1 \le i \le n\}$, and let $S_\infty = \bigcap_{n=1}^\infty S_n$.
Clearly $S_1 \supseteq S_2 \supseteq \dots \supseteq S_\infty$, and every $S_n$ is a union of residue classes modulo $M_n = \prod_{p \mid a_1 \cdots a_n} p$.

**Lemma (Stabilization Implies Full Periodicity from $n = 1$):**
If there exists $N \ge 1$ such that $S_N = S_\infty$, then there exist positive integers $T$ and $L$ such that $a_{n+T} = a_n + L$ for *every* positive integer $n \ge 1$.

*Proof:*
1. Every $a_i$ ($i \ge 1$) belongs to $S_\infty$: for any $j \ge 1$, $\gcd(a_i, a_j) > 1$ (by definition of $a_i$ if $j < i$, since $a_i > 1$ if $j = i$, and by definition of $a_j$ if $j > i$).
2. Every $x \in S_\infty$ with $x > a_1$ is a term of the sequence $\{a_n\}$: since $a_n$ is strictly increasing, there is a unique $n \ge 1$ with $a_n < x \le a_{n+1}$. Because $x \in S_\infty \subseteq S_n$ and $a_{n+1}$ is the smallest element of $S_n$ greater than $a_n$, we must have $x = a_{n+1}$.
3. Therefore, $\{a_1, a_2, a_3, \dots\} = S_\infty \cap [a_1, \infty) = S_N \cap [a_1, \infty)$.
4. Since $S_N$ is periodic modulo $L = M_N = \prod_{p \mid a_1 \cdots a_N} p$ and $S_N \neq \emptyset$ (as $a_1 \in S_N$), let $T = |S_N \cap [1, L]| \ge 1$. Then $S_N \cap [a_1, \infty)$ is shifted by $L$ every $T$ elements, so $a_{n+T} = a_n + L$ for all $n \ge 1$. $\square$

### Status / Remaining Gap
It remains to prove that $S_n$ stabilizes (i.e., $S_N = S_\infty$ for some $N$). Note that every multiple of $a_1$ lies in $S_\infty$, so $a_{n+1} - a_n \le a_1$ for all $n \ge 1$. Also, an abstract intersecting-family argument alone (using only that every finite hitting set of $\{P_n\}$ appears in $\{P_n\}$) is insufficient, as there exist infinite intersecting families of finite sets closed under finite hitting sets that still have infinite minimal hitting sets; thus the proof of stabilization must use the arithmetic/minimality property of $a_{n+1}$.
