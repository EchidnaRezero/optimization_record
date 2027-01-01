# Gemini Helium (Medium) — no_tool (IMO 2026 P2, P3, P6)

## imo_2026_02 (IMO 2026 #2) — Complete Proof

### Step 1: Angle reduction
Since $K$ lies inside $\angle LBA$ and $N$ lies on segment $AC$ (so $\angle ACL = \angle NCL$), the given equalities give
$$\angle LBA = \angle LBK + \angle KBA = \angle LNC + \angle NCL = 180^\circ - \angle NLC,$$
so $\angle LBA + \angle NLC = 180^\circ$.

Symmetrically, since $L$ lies inside $\angle ACK$ and $M$ lies on segment $AB$ (so $\angle KBA = \angle MBK$),
$$\angle ACK = \angle ACL + \angle LCK = \angle KBA + \angle BMK = \angle MBK + \angle BMK = 180^\circ - \angle MKB,$$
so $\angle MKB + \angle ACK = 180^\circ$.

Notice that this decouples the condition on $K$ and $L$: setting $\theta = \angle KBA = \angle ACL$, the point $K$ depends only on $(A, B, C, M, \theta)$ and $L$ depends only on $(A, B, C, N, \theta)$.

### Step 2: Verification that $A, K, L$ are non-collinear
Suppose for contradiction that $A, K, L$ are collinear. Since $K$ lies inside $\triangle BMC$ and $L$ lies inside $\triangle BNC$, they lie on the same ray from $A$ inside $\angle BAC$.
- If $K = L$, then $\angle LBK = 0 < \angle LNC$, contradiction.
- If $K$ lies strictly between $A$ and $L$, then ray $CK$ lies between $CA$ and $CL$, contradicting that $L$ lies inside $\angle ACK$.
- If $L$ lies strictly between $A$ and $K$, then ray $BL$ lies between $BA$ and $BK$, contradicting that $K$ lies inside $\angle LBA$.

Hence $\triangle AKL$ is non-degenerate and has a unique circumcentre $O$.

### Step 3: Coordinate setup and explicit identification of $O$
By similarity (scaling so the altitude from $A$ to $BC$ has length $1$), place the triangle in the Cartesian plane as
$$A = (0, 0), \qquad B = (-p, 1), \qquad C = (q, 1),$$
where $p = \cot B$ and $q = \cot C$. Then:
- $BC = p + q = \cot B + \cot C = \dfrac{\sin A}{\sin B \sin C} > 0$,
- $M = \left(-\dfrac{p}{2}, \dfrac{1}{2}\right)$ and $N = \left(\dfrac{q}{2}, \dfrac{1}{2}\right)$,
- the perpendicular bisector of $MN$ is the vertical line $x = \dfrac{q - p}{4}$.

Because $K$ lies inside $\triangle BMC$, we have $0 < \theta < B < 180^\circ$, so $0 < B - \theta < 180^\circ$ and $u = \cot(B - \theta) \in \mathbb{R}$ is finite. Moreover, since $A + B + C = 180^\circ$, we have $0 < A + \theta < A + B < 180^\circ$, so $\cot(A + \theta)$ is finite and
$$q + u = \cot C + \cot(B - \theta) = \frac{\sin(B + C - \theta)}{\sin C \sin(B - \theta)} = \frac{\sin(A + \theta)}{\sin C \sin(B - \theta)} > 0,$$
$$\cot(A + \theta) = -\cot\bigl(C + (B - \theta)\bigr) = \frac{1 - qu}{q + u}.$$

Define the point
$$O = \left(\frac{q - p}{4},\; \frac{1}{2} - \frac{p + q}{4}\cot(A + \theta)\right) = \left(\frac{q - p}{4},\; \frac{1}{2} - \frac{p + q}{4}\cdot\frac{1 - qu}{q + u}\right).$$
Since $O$ lies on the perpendicular bisector $x = \frac{q - p}{4}$ of $MN$, we immediately have $OM = ON$. It therefore suffices to show that $OK = OA$ and $OL = OA$.

Let $\Gamma$ be the circle with centre $O$ passing through $A(0, 0)$. Its equation is
$$\Gamma(x, y) := x^2 + y^2 - \frac{q - p}{2}x - \left(1 - \frac{p + q}{2}\cdot\frac{1 - qu}{q + u}\right)y = 0.$$

### Step 4: Proof that $K \in \Gamma$ (and symmetrically $L \in \Gamma$)
Since $K$ lies inside $\triangle BMC$, we have $y_K \in (0, 1)$, so write $s = 1 - y_K \in (0, 1)$. The ray $BA$ has direction $(\cot B, -1) = (p, -1)$, and rotating it counterclockwise by $\theta$ towards $BC$ gives the ray $BK$ with direction $(\cot(B - \theta), -1) = (u, -1)$. Thus
$$K = (-p + us,\; 1 - s).$$
Compute the vectors:
$$\overrightarrow{KM} = M - K = \left(\frac{p}{2} - us,\; s - \frac{1}{2}\right), \qquad \overrightarrow{KB} = B - K = s(-u, 1),$$
$$\overrightarrow{CA} = A - C = (-q, -1), \qquad \overrightarrow{CK} = K - C = \bigl(-(p + q) + us,\; -s\bigr).$$
Using $\det((v_x, v_y), (w_x, w_y)) = v_x w_y - v_y w_x$:
$$\det\bigl(\overrightarrow{KM}, (-u, 1)\bigr) = \left(\frac{p}{2} - us\right) + u\left(s - \frac{1}{2}\right) = -\frac{u - p}{2} < 0$$
(as $u - p = \cot(B - \theta) - \cot B = \frac{\sin\theta}{\sin(B - \theta)\sin B} > 0$),
$$\overrightarrow{KM} \cdot (-u, 1) = -u\left(\frac{p}{2} - us\right) + \left(s - \frac{1}{2}\right) = (1 + u^2)s - \frac{1 + pu}{2},$$
$$\det\bigl(\overrightarrow{CA}, \overrightarrow{CK}\bigr) = (-q)(-s) - (-1)\bigl(-(p+q) + us\bigr) = (q + u)s - (p + q) < 0$$
(since $A, B, C$ are oriented counterclockwise and $K$ lies strictly inside $\triangle ABC$),
$$\overrightarrow{CA} \cdot \overrightarrow{CK} = q(p + q) + (1 - qu)s.$$

Because $\angle MKB + \angle ACK = 180^\circ$, we have $\cot(\angle MKB) + \cot(\angle ACK) = 0$. Since both determinants above are negative,
$$\cot(\angle MKB) = -\frac{\overrightarrow{KM} \cdot (-u, 1)}{\det(\overrightarrow{KM}, (-u, 1))} = \frac{2(1 + u^2)s - (1 + pu)}{u - p},$$
$$\cot(\angle ACK) = -\frac{\overrightarrow{CA} \cdot \overrightarrow{CK}}{\det(\overrightarrow{CA}, \overrightarrow{CK})} = -\frac{q(p + q) + (1 - qu)s}{(q + u)s - (p + q)}.$$
Hence
$$\frac{2(1 + u^2)s - (1 + pu)}{u - p} = \frac{q(p + q) + (1 - qu)s}{(q + u)s - (p + q)}.$$
Clearing denominators (both nonzero) gives
$$\bigl[2(1 + u^2)s - (1 + pu)\bigr]\bigl[(q + u)s - (p + q)\bigr] - (u - p)\bigl[q(p + q) + (1 - qu)s\bigr] = 0.$$
Collecting powers of $s$:
- Coefficient of $s^2$: $2(q + u)(1 + u^2)$.
- Coefficient of $s$:
  $$-2(1 + u^2)(p + q) - (1 + pu)(q + u) - (u - p)(1 - qu) = -(p + 3q + 2u + 2pqu + 3pu^2 + qu^2).$$
- Constant term:
  $$(p + q)\bigl[1 + pu - q(u - p)\bigr] = (p + q)(1 + pq + pu - qu).$$

Now compute $2(q + u)\,\Gamma(K)$ for $K = (-p + us, 1 - s)$:
$$\Gamma(K) = (-p + us)^2 + (1 - s)^2 - \frac{q - p}{2}(-p + us) - \left(1 - \frac{p + q}{2}\cdot\frac{1 - qu}{q + u}\right)(1 - s)$$
$$= (1 + u^2)s^2 - \left(1 + \frac{3pu + qu}{2} + \frac{p + q}{2}\cdot\frac{1 - qu}{q + u}\right)s + \frac{p + q}{2}\left(p + \frac{1 - qu}{q + u}\right).$$
Multiplying by $2(q + u)$:
- Coefficient of $s^2$: $2(q + u)(1 + u^2)$.
- Coefficient of $s$:
  $$-(q + u)(2 + 3pu + qu) - (p + q)(1 - qu) = -(p + 3q + 2u + 2pqu + 3pu^2 + qu^2).$$
- Constant term:
  $$(p + q)\bigl[p(q + u) + (1 - qu)\bigr] = (p + q)(1 + pq + pu - qu).$$

Thus $2(q + u)\,\Gamma(K) = 0$, so $K \in \Gamma$, i.e., $OK = OA$.

Finally, reflect the plane across the $y$-axis via $(x, y) \mapsto (-x, y)$. This fixes $A = (0, 0)$, swaps $B \leftrightarrow C$ and $M \leftrightarrow N$, swaps $p \leftrightarrow q$, preserves the $y$-coordinate $\frac{1}{2} - \frac{p+q}{4}\cot(A + \theta)$ of $O$, and negates its $x$-coordinate $\frac{q - p}{4}$, so the image of $O$ is the corresponding point for the reflected triangle. Applying the exact same identity to the reflected $L$ yields $OL = OA$.

Therefore $OA = OK = OL$, so $O$ is the circumcentre of $\triangle AKL$, and $OM = ON$. $\blacksquare$

---

## imo_2026_03 (IMO 2026 #3) — Answer and Proof (Upper Bound Complete, Lower Bound Partial)

### Claimed Answer
$$c = \frac{2^n}{2^{n+1} - 1}.$$

### Reduction to the alternating sum
Once the stick is cut into pieces of lengths $x_1 \ge x_2 \ge \dots \ge x_m > 0$ summing to $1$, optimal play in the claiming phase is for both players to repeatedly take the largest remaining piece. Liu Bang collects $x_1 + x_3 + x_5 + \dots$ and Xiang Yu collects $x_2 + x_4 + x_6 + \dots$. Let
$$D(x_1, \dots, x_m) = \sum_{i=1}^m (-1)^{i-1} x_i \ge 0.$$
Then Liu Bang's total length is $\dfrac{1 + D}{2}$, so maximizing Liu Bang's guaranteed total length is equivalent to maximizing the guaranteed value of $D$. In particular, $c \le \frac{2^n}{2^{n+1} - 1}$ is equivalent to Xiang Yu being able to ensure $D \le \frac{1}{2^{n+1} - 1}$.

Note that **any pair of equal pieces cancels in $D$** (we may place them adjacent in non-increasing order, where they contribute $0$ and shift all smaller pieces' indices by $2$, preserving signs). In particular, bisecting a piece of length $x$ into $x/2, x/2$ (1 cut) removes $x$ from the alternating sum.

### Proof of the Upper Bound: $c \le \dfrac{2^n}{2^{n+1} - 1}$ (Complete & Rigorous)
Suppose Liu Bang marks $k \le n$ points, creating $m = k + 1 \le n + 1$ pieces of lengths $a_1, a_2, \dots, a_m > 0$ with $\sum_{i=1}^m a_i = 1$.

- **Case 1: $m \le n$.**
  Xiang Yu bisects every piece of Liu Bang's using $m \le n$ cuts. Every piece becomes a pair of equal halves, which cancel in $D$, giving $D = 0 \le \frac{1}{2^{n+1} - 1}$.

- **Case 2: $m = n + 1$.**
  Consider the $2^{n+1}$ subset sums $s(S) = \sum_{i \in S} a_i \in [0, 1]$ for all $S \subseteq \{1, 2, \dots, n+1\}$. By the Pigeonhole Principle (since if all consecutive gaps in the sorted list of $2^{n+1}$ values exceeded $\frac{1}{2^{n+1} - 1}$, the span from $s(\emptyset) = 0$ to $s(\{1, \dots, n+1\}) = 1$ would exceed $1$), there exist two distinct subsets $S, T \subseteq \{1, \dots, n+1\}$ such that
  $$|s(S) - s(T)| \le \frac{1}{2^{n+1} - 1}.$$
  Remove $S \cap T$ from both to obtain disjoint subsets $P = S \setminus T$ and $N = T \setminus S$, not both empty. Without loss of generality, $s(P) \ge s(N)$. Set $\delta = s(P) - s(N) \in \left[0, \frac{1}{2^{n+1} - 1}\right]$.

  Xiang Yu marks cuts as follows:
  1. Place the pieces indexed by $P$ conceptually end-to-end along $[0, s(P)]$, and the pieces indexed by $N$ end-to-end along $[0, s(N)]$.
  2. Mark on the $P$-pieces every interior breakpoint of the $N$-strip (at most $|N| - 1$ points) and the endpoint $s(N)$ (at most $1$ point; skip any point that already coincides with a breakpoint of the $P$-strip). This uses at most $|N|$ cuts.
  3. Mark on the $N$-pieces every interior breakpoint of the $P$-strip lying strictly in $(0, s(N))$ (at most $|P| - 1$ points; skip any that already coincide with a breakpoint of the $N$-strip). This uses at most $|P| - 1$ cuts.
     (If $N = \emptyset$, we make no cuts in steps 2–3, using $0 = |P| + |N| - 1$ cuts since $|P| \ge 1$.)
  4. Bisect each piece not indexed by $P \cup N$. This uses $n + 1 - |P| - |N|$ cuts.

  All cuts are strictly interior to their respective pieces and distinct from Liu Bang's marks and from each other. The total number of cuts made by Xiang Yu is at most
  $$|N| + (|P| - 1) + (n + 1 - |P| - |N|) = n.$$
  Every sub-interval of $[0, s(N)]$ between consecutive points in the union of the breakpoints of both strips appears exactly twice (once in $P$ and once in $N$), and every piece outside $P \cup N$ splits into two equal halves. Canceling all equal pairs leaves only the sub-pieces of $P$ lying in $[s(N), s(P)]$, whose total length is $\delta$. Since the alternating sum of any multiset of nonnegative reals is at most its total sum,
  $$D \le \delta \le \frac{1}{2^{n+1} - 1}.$$
  Hence Liu Bang gets at most $\frac{1 + D}{2} \le \frac{2^n}{2^{n+1} - 1}$.

### Lower Bound Strategy and Status
Liu Bang marks $n$ points to produce $n + 1$ pieces of lengths (scaled by $2^{n+1} - 1$):
$$A_n = \{2^n, 2^{n-1}, \dots, 2^1, 2^0\}.$$
To prove $c \ge \frac{2^n}{2^{n+1} - 1}$, we need to prove that whenever $A_n$ is subdivided by $k \le n$ cuts into a multiset $S = \{x_1 \ge x_2 \ge \dots \ge x_m > 0\}$, we have
$$D(S) \ge 1 \qquad \text{(equivalently, } \sum_{j=1}^{\lfloor m/2 \rfloor} x_{2j} \le 2^n - 1\text{)}.$$

**What I proved rigorously for the lower bound:**
- Base cases $n = 0, 1, 2$ proved completely.
- Inductive step for $r \in \{1, 2\}$ (where $r$ is the number of pieces into which $P_n = 2^n$ is cut) proved completely.
- **Gap:** Did not finish the inductive step for $r \ge 3$.

---

## imo_2026_06 (IMO 2026 #6) — Complete Reduction to Finiteness of $\mathcal{M}_\infty$ (Gap Noted)

1. $\mathcal{M}_\infty$ is nonempty, and every $S \in \mathcal{F}_\infty$ contains some $M \in \mathcal{M}_\infty$.
2. $\mathcal{M}_\infty$ is pairwise intersecting.
3. Exact characterization: $\{a_n : n \ge 1\} = \{x \in \mathbb{Z} : x \ge a_1 \text{ and } d_M \mid x \text{ for some } M \in \mathcal{M}_\infty\}$.
4. Finiteness of $\mathcal{M}_\infty$ implies pure periodicity from $n = 1$ with $L = \prod_{p \in \bigcup \mathcal{M}_\infty} p$.
- **Gap:** Did not complete the proof that $\mathcal{M}_\infty$ is finite.
