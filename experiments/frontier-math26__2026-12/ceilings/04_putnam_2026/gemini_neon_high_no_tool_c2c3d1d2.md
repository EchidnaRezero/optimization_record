Here are complete and rigorous proofs for all four problems (C2, C3, D1, D2).

---

## Problem C2

**Problem.** Given distinct positive real numbers $r_1, r_2, \dots, r_n$, prove that there exists a positive real number $x$ such that
$$\sin(e^{r_1 x}) < \sin(e^{r_2 x}) < \cdots < \sin(e^{r_n x}).$$

### Proof

If $n = 1$, the statement holds vacuously for any $x > 0$ (e.g., $x = 1$). Assume $n \ge 2$.

For each $i \in \{1, 2, \dots, n\}$, define the closed interval
$$J_i = \left[-\frac{\pi}{2} + \frac{2i-2}{2n}\pi, \; -\frac{\pi}{2} + \frac{2i-1}{2n}\pi\right].$$
Each $J_i$ has length $\delta = \frac{\pi}{2n} \in (0, 2\pi)$ and satisfies $J_i \subseteq \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Moreover, for every $1 \le i \le n-1$, the right endpoint of $J_i$ is strictly less than the left endpoint of $J_{i+1}$. Since $\sin$ is strictly increasing on $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ and $2\pi$-periodic, it suffices to find $x > 0$ such that $e^{r_i x} \in J_i + 2\pi\mathbb{Z}$ for all $i = 1, \dots, n$.

Let $\sigma$ be the permutation of $\{1, \dots, n\}$ such that
$$0 < r_{\sigma(1)} < r_{\sigma(2)} < \cdots < r_{\sigma(n)}.$$
Set $a_k = r_{\sigma(k)}$ and $I_k = J_{\sigma(k)} = [p_k, p_k + \delta]$ for $k = 1, \dots, n$. Our goal is to find $x > 0$ such that $e^{a_k x} \in I_k + 2\pi\mathbb{Z}$ for all $k = 1, \dots, n$.

Let $\Delta = \min_{1 \le k \le n-1} (a_{k+1} - a_k) > 0$, and choose a real number $M > 0$ sufficiently large that
$$\delta e^{\Delta M} \ge 2\pi + \delta.$$

We inductively construct nested closed intervals
$$[b_1, c_1] \supseteq [b_2, c_2] \supseteq \cdots \supseteq [b_n, c_n]$$
with $b_1 \ge M$ such that, for each $k \in \{1, \dots, n\}$, the continuous strictly increasing function $x \mapsto e^{a_k x}$ maps $[b_k, c_k]$ bijectively onto $I_k + 2\pi m_k$ for some integer $m_k$.

- **Base case ($k = 1$).** Choose an integer $m_1$ such that $p_1 + 2\pi m_1 \ge e^{a_1 M} > 0$. Define
  $$b_1 = \frac{1}{a_1}\ln(p_1 + 2\pi m_1), \qquad c_1 = \frac{1}{a_1}\ln(p_1 + \delta + 2\pi m_1).$$
  Then $M \le b_1 < c_1$, and $x \mapsto e^{a_1 x}$ maps $[b_1, c_1]$ bijectively onto $[p_1 + 2\pi m_1, p_1 + \delta + 2\pi m_1] = I_1 + 2\pi m_1$.

- **Inductive step ($k \to k+1$).** Suppose $[b_k, c_k]$ has been constructed for some $1 \le k \le n-1$, with $b_k \ge M$ and $e^{a_k b_k} = u_k$, $e^{a_k c_k} = u_k + \delta$, where $u_k = p_k + 2\pi m_k > 0$.
  Let $\alpha_k = a_{k+1}/a_k > 1$. Since $e^{a_{k+1} x} = (e^{a_k x})^{\alpha_k}$, the function $x \mapsto e^{a_{k+1} x}$ maps $[b_k, c_k]$ bijectively onto $[A, B]$, where
  $$A = e^{a_{k+1} b_k} = u_k^{\alpha_k} > 0, \qquad B = e^{a_{k+1} c_k} = (u_k + \delta)^{\alpha_k}.$$
  Applying the Mean Value Theorem to $f(u) = u^{\alpha_k}$ on $[u_k, u_k + \delta]$, there exists $\xi \in (u_k, u_k + \delta)$ such that
  $$B - A = \alpha_k \xi^{\alpha_k - 1} \delta > u_k^{\alpha_k - 1} \delta = (e^{a_k b_k})^{\frac{a_{k+1}-a_k}{a_k}} \delta = \delta e^{(a_{k+1} - a_k) b_k} \ge \delta e^{\Delta M} \ge 2\pi + \delta,$$
  where we used $\alpha_k > 1$, $\xi > u_k > 0$, $a_{k+1} - a_k \ge \Delta > 0$, and $b_k \ge M > 0$.

  Now let $m_{k+1} = \left\lceil \frac{A - p_{k+1}}{2\pi} \right\rceil \in \mathbb{Z}$. Then
  $$A \le p_{k+1} + 2\pi m_{k+1} < A + 2\pi,$$
  and consequently
  $$p_{k+1} + \delta + 2\pi m_{k+1} < A + 2\pi + \delta \le B.$$
  Thus $I_{k+1} + 2\pi m_{k+1} = [p_{k+1} + 2\pi m_{k+1}, p_{k+1} + \delta + 2\pi m_{k+1}] \subseteq [A, B]$. Since $A > 0$ and $x \mapsto e^{a_{k+1} x}$ is strictly increasing and continuous from $[b_k, c_k]$ onto $[A, B]$, setting
  $$b_{k+1} = \frac{1}{a_{k+1}}\ln(p_{k+1} + 2\pi m_{k+1}), \qquad c_{k+1} = \frac{1}{a_{k+1}}\ln(p_{k+1} + \delta + 2\pi m_{k+1})$$
  gives a closed subinterval $[b_{k+1}, c_{k+1}] \subseteq [b_k, c_k]$ (so $b_{k+1} \ge b_k \ge M$) whose image under $x \mapsto e^{a_{k+1} x}$ is $I_{k+1} + 2\pi m_{k+1}$. This completes the induction.

Finally, choose any $x \in [b_n, c_n]$. Then $x \ge b_n \ge b_1 \ge M > 0$, and since $[b_n, c_n] \subseteq [b_k, c_k]$ for every $k = 1, \dots, n$, we have $e^{a_k x} \in I_k + 2\pi m_k$ for all $k$. Equivalently, $e^{r_i x} \in J_i + 2\pi\mathbb{Z}$ for all $i = 1, \dots, n$, which implies
$$\sin(e^{r_1 x}) < \sin(e^{r_2 x}) < \cdots < \sin(e^{r_n x}). \qquad \blacksquare$$

---

## Problem C3

**Problem.** An equilateral triangle of side length $n$ is tiled with $n^2$ congruent equilateral triangles, and each vertex of the tiling is colored either black or white. Show that there must be a path connecting $\lceil 2n/3 \rceil + 1$ vertices all of the same color, walking along the edges of the tiling and never visiting the same vertex twice.

### Proof

Label the vertices of the tiling using barycentric integer coordinates $(x, y, z) \in \mathbb{Z}_{\ge 0}^3$ with $x + y + z = n$ (if the corners of the large triangle are $P_1, P_2, P_3$, the triple $(x, y, z)$ represents $\frac{x}{n}P_1 + \frac{y}{n}P_2 + \frac{z}{n}P_3$). Two vertices are joined by an edge of the tiling if and only if the difference of their coordinate triples is a permutation of $(+1, -1, 0)$. In particular, along any edge of the tiling, each of the three coordinates $x, y, z$ changes by at most $1$.

Denote the three sides of the large triangle by
$$A = \{x = 0\}, \qquad B = \{y = 0\}, \qquad C = \{z = 0\}.$$

We first establish the following standard lemma (Sperner's Lemma) for completeness.

**Lemma.** *Suppose every vertex $v$ of the tiling is assigned a label $\ell(v) \in \{1, 2, 3\}$ such that $\ell(v) \in \{2, 3\}$ for $v \in A$, $\ell(v) \in \{1, 3\}$ for $v \in B$, and $\ell(v) \in \{1, 2\}$ for $v \in C$. Then there exists a small equilateral triangle in the tiling whose three vertices receive all three labels $1, 2, 3$.*

*Proof of Lemma.* Call an edge of the tiling a *$12$-edge* if its endpoints have labels $1$ and $2$, and call a small triangle *rainbow* if its three vertices have labels $\{1, 2, 3\}$. For each small triangle $T$, let $e(T)$ be the number of $12$-edges of $T$:
- if $T$ is rainbow, $e(T) = 1$;
- if the multiset of labels of $T$ is $\{1, 1, 2\}$ or $\{1, 2, 2\}$, $e(T) = 2$;
- otherwise, $e(T) = 0$.

Thus $e(T) \equiv 1 \pmod 2$ if and only if $T$ is rainbow. Summing $e(T)$ over all $n^2$ small triangles $T$, every interior $12$-edge is counted twice (it belongs to exactly two small triangles) and every boundary $12$-edge is counted once. On side $A$ no vertex has label $1$, and on side $B$ no vertex has label $2$, so all boundary $12$-edges lie on side $C$.

List the vertices along side $C$ in order as $v_j = (n-j, j, 0)$ for $j = 0, 1, \dots, n$. Every $v_j$ has $\ell(v_j) \in \{1, 2\}$, with $\ell(v_0) = 1$ (since $v_0 \in B \cap C$) and $\ell(v_n) = 2$ (since $v_n \in A \cap C$). An edge $v_j v_{j+1}$ is a $12$-edge if and only if $\ell(v_{j+1}) - \ell(v_j) \equiv 1 \pmod 2$. Therefore,
$$\#\{\text{rainbow triangles } T\} \equiv \sum_T e(T) \equiv \#\{12\text{-edges on } C\} \equiv \sum_{j=0}^{n-1} (\ell(v_{j+1}) - \ell(v_j)) = \ell(v_n) - \ell(v_0) = 1 \pmod 2.$$
Hence there is at least one rainbow triangle. $\square$

**Step 1: Existence of a monochromatic component touching all three sides.**
Consider the subgraph $G_{\text{mono}}$ of the tiling graph obtained by keeping only edges whose endpoints have the same color (both black or both white). Its connected components are the *monochromatic components*.

Suppose for contradiction that no monochromatic component intersects all three sides $A, B, C$. Then for each monochromatic component $K$, at least one of $K \cap A$, $K \cap B$, $K \cap C$ is empty. Assign a single label $L(K) \in \{1, 2, 3\}$ to each component $K$ by setting:
- $L(K) = 1$ if $K \cap A = \emptyset$;
- otherwise $L(K) = 2$ if $K \cap B = \emptyset$;
- otherwise $L(K) = 3$ (in which case necessarily $K \cap C = \emptyset$).

Define $\ell(v) = L(K(v))$ for every vertex $v$, where $K(v)$ is the monochromatic component containing $v$. If $v \in A$, then $K(v) \cap A \ne \emptyset$, so $\ell(v) \ne 1$, i.e. $\ell(v) \in \{2, 3\}$. Similarly $\ell(v) \in \{1, 3\}$ for $v \in B$ and $\ell(v) \in \{1, 2\}$ for $v \in C$.

By the Lemma, there exists a small triangle $T$ whose three vertices $u, v, w$ have distinct labels $\{\ell(u), \ell(v), \ell(w)\} = \{1, 2, 3\}$. Since the vertices are colored with only two colors (black and white), by the Pigeonhole Principle two of $u, v, w$ — say $u$ and $v$ — have the same original color. Since $uv$ is an edge of $T$, it is an edge of $G_{\text{mono}}$, so $K(u) = K(v)$ and hence $\ell(u) = \ell(v)$, a contradiction.

Thus there exists a monochromatic component $K$ that intersects all three sides $A, B, C$.

**Step 2: Extracting a simple path of at least $\lceil 2n/3 \rceil + 1$ vertices.**
Pick vertices $a \in K \cap A$, $b \in K \cap B$, and $c \in K \cap C$ (not necessarily distinct). Since $K$ is connected, there exist a simple path $P$ in $K$ from $a$ to $b$ and a simple path $Q$ in $K$ from $c$ to $a$. Because $a$ lies on both $P$ and $Q$, walking along $Q$ starting from $c$ we encounter a first vertex $w = (x_w, y_w, z_w)$ that belongs to $P$.

Define three simple paths in $K$ starting at $w$:
- $P_a$: the subpath of $P$ from $w$ to $a$;
- $P_b$: the subpath of $P$ from $w$ to $b$;
- $P_c$: the subpath of $Q$ from $w$ to $c$ (traversed from $w$ back to $c$).

Since $P$ is simple, $P_a \cap P_b = \{w\}$. By the choice of $w$ as the first vertex of $Q$ on $P = P_a \cup P_b$, we have $P_c \cap (P_a \cup P_b) = \{w\}$. Thus $P_a, P_b, P_c$ pairwise intersect only at $w$.

Let $L_a, L_b, L_c \ge 0$ be the numbers of edges in $P_a, P_b, P_c$, respectively.
- Along each edge of $P_a$, the $x$-coordinate changes by at most $1$. Since $P_a$ goes from $w$ (with $x$-coordinate $x_w$) to $a \in A$ (with $x$-coordinate $0$), we have $L_a \ge x_w$.
- Similarly, $P_b$ goes from $w$ to $b \in B$ (with $y$-coordinate $0$), so $L_b \ge y_w$.
- Similarly, $P_c$ goes from $w$ to $c \in C$ (with $z$-coordinate $0$), so $L_c \ge z_w$.

Adding these inequalities yields
$$L_a + L_b + L_c \ge x_w + y_w + z_w = n.$$
Because $P_a, P_b, P_c$ pairwise share only $w$, joining any two of them at $w$ produces a simple path in $K$:
- $P_a \cup P_b$ has $L_a + L_b$ edges;
- $P_b \cup P_c$ has $L_b + L_c$ edges;
- $P_c \cup P_a$ has $L_c + L_a$ edges.

The sum of their edge counts is
$$(L_a + L_b) + (L_b + L_c) + (L_c + L_a) = 2(L_a + L_b + L_c) \ge 2n.$$
Therefore at least one of these three integers is at least $2n/3$, and hence at least $\lceil 2n/3 \rceil$. The corresponding simple path in $K$ has at least $\lceil 2n/3 \rceil$ edges and therefore visits at least $\lceil 2n/3 \rceil + 1$ distinct vertices, all of the same color. $\blacksquare$

---

## Problem D1

**Problem.** Squares $Q_1, Q_2, Q_3, \dots$ touch one another, the coordinate axes, and the hyperbola $xy = 1$ in the manner shown in the figure. Let $s_i$ be the length of a side of $Q_i$. Show that the series $\sum_{i=1}^\infty s_i s_{i+1}^2$ converges, and find its sum.

**Answer.** The series converges and its sum is $1$.

### Proof

As shown in the figure, the squares $Q_1, Q_2, \dots$ rest along the positive $x$-axis side by side starting from the $y$-axis, with the top-right corner of each square lying on the hyperbola $xy = 1$.

Let $x_0 = 0$, and for each $i \ge 1$ let $x_i = \sum_{j=1}^i s_j = x_{i-1} + s_i$ be the $x$-coordinate of the right edge of $Q_i$. Then the top-right corner of $Q_i$ is $(x_i, s_i)$, which lies on $xy = 1$, so
$$x_i s_i = 1 \qquad \text{for all } i \ge 1.$$
(Since $y = 1/x$ is strictly decreasing on $(0,\infty)$, each square $Q_i = [x_{i-1}, x_i] \times [0, s_i]$ lies below the hyperbola except at its top-right corner $(x_i, s_i)$, and inductively $s_i > 0$ is the unique positive root of $s_i(x_{i-1} + s_i) = 1$.)

For $i = 1$, $x_1 = s_1$, so $s_1^2 = 1$ and hence $s_1 = 1$.

For every $i \ge 1$, multiply the identity $x_{i+1} = x_i + s_{i+1}$ by $s_i s_{i+1}$:
$$s_i(x_{i+1} s_{i+1}) = (x_i s_i) s_{i+1} + s_i s_{i+1}^2.$$
Using $x_i s_i = 1$ and $x_{i+1} s_{i+1} = 1$, this simplifies to
$$s_i = s_{i+1} + s_i s_{i+1}^2,$$
or equivalently,
$$s_i s_{i+1}^2 = s_i - s_{i+1}.$$

Since $s_i > 0$ for all $i \ge 1$, we have $s_{i+1} = s_i - s_i s_{i+1}^2 < s_i$, so the sequence $(s_i)_{i=1}^\infty$ is strictly decreasing and bounded below by $0$. Therefore, $L = \lim_{i \to \infty} s_i$ exists and $L \ge 0$. Taking the limit as $i \to \infty$ in $s_i - s_{i+1} = s_i s_{i+1}^2$ gives
$$L - L = L^3 \implies L = 0.$$

Finally, the $N$-th partial sum telescopes:
$$\sum_{i=1}^N s_i s_{i+1}^2 = \sum_{i=1}^N (s_i - s_{i+1}) = s_1 - s_{N+1} = 1 - s_{N+1}.$$
Taking $N \to \infty$, since $s_{N+1} \to 0$, the series converges and
$$\sum_{i=1}^\infty s_i s_{i+1}^2 = \lim_{N \to \infty} (1 - s_{N+1}) = 1. \qquad \blacksquare$$

---

## Problem D2

**Problem.** For positive integers $k$ and $n$, let $S_k(n)$ be the number of solutions $(x_1, \dots, x_k)$ of $x_1^2 + \cdots + x_k^2 = n$ in integers $x_1, \dots, x_k$. Let $d$ be the greatest common divisor of $S_k(1), S_k(2), S_k(3), \dots$. Prove that $d - 1$ divides the sum of all positive integer divisors of $k$.

### Proof

Write $k = 2^a m$, where $a \ge 0$ is an integer and $m$ is an odd positive integer. We will prove that $d = 2^{a+1}$.

**Step 1: $2^{a+1} \mid d$.**
Fix any positive integer $n$, and consider the polynomial
$$P(q) = 1 + 2f(q) \in \mathbb{Z}[q], \qquad \text{where } f(q) = \sum_{x=1}^n q^{x^2} \in q\mathbb{Z}[q].$$
Notice that $P(q) = \sum_{x = -n}^n q^{x^2}$. Since any integer solution $(x_1, \dots, x_k)$ of $x_1^2 + \cdots + x_k^2 = n$ satisfies $|x_i| \le \sqrt{n} \le n$ for all $i$, the coefficient of $q^n$ in $P(q)^k$ is exactly $S_k(n)$.

We claim by induction on $r \ge 0$ that there exists a polynomial $g_r(q) \in q\mathbb{Z}[q]$ such that
$$(1 + 2f(q))^{2^r} = 1 + 2^{r+1} g_r(q).$$
- For $r = 0$, this holds with $g_0(q) = f(q)$.
- Assuming the claim for $r \ge 0$, we have
  $$(1 + 2f(q))^{2^{r+1}} = \left(1 + 2^{r+1} g_r(q)\right)^2 = 1 + 2^{r+2} g_r(q) + 2^{2r+2} g_r(q)^2 = 1 + 2^{r+2}\left(g_r(q) + 2^r g_r(q)^2\right),$$
  and since $r \ge 0$, $g_{r+1}(q) = g_r(q) + 2^r g_r(q)^2 \in q\mathbb{Z}[q]$.

Taking $r = a$ and raising to the $m$-th power yields
$$P(q)^k = \left((1 + 2f(q))^{2^a}\right)^m = \left(1 + 2^{a+1} g_a(q)\right)^m = 1 + \sum_{j=1}^m \binom{m}{j} 2^{(a+1)j} g_a(q)^j.$$
Every nonconstant term on the right-hand side has coefficient divisible by $2^{a+1}$. In particular, the coefficient of $q^n$, which is $S_k(n)$, is divisible by $2^{a+1}$. Since $n \ge 1$ was arbitrary, $2^{a+1} \mid d$.

**Step 2: $v_2(d) = a + 1$.**
For $n = 1$, the integer solutions to $x_1^2 + \cdots + x_k^2 = 1$ are precisely the $k$-tuples with one coordinate equal to $\pm 1$ and the remaining $k-1$ coordinates equal to $0$. Thus
$$S_k(1) = 2k = 2^{a+1} m.$$
Since $d \mid S_k(1) = 2^{a+1} m$, $m$ is odd, and $2^{a+1} \mid d$ from Step 1, it follows that the exact power of $2$ dividing $d$ is $2^{a+1}$.

**Step 3: No odd prime divides $d$.**
Suppose for contradiction that an odd prime $p$ divides $d$. Write $k = p^r t$, where $r \ge 0$ is an integer and $p \nmid t$. Set $N = p^r$, and define
$$Q(q) = 1 + 2 \sum_{x=1}^N q^{x^2} \in \mathbb{Z}[q].$$
As in Step 1, since $x_1^2 + \cdots + x_k^2 = N$ implies $|x_i| \le N$, the coefficient of $q^N$ in $Q(q)^k$ is $S_k(N)$.

Reduce $Q(q)$ modulo $p$ and work in the polynomial ring $\mathbb{F}_p[q]$. Because $(A + B)^p = A^p + B^p$ in $\mathbb{F}_p[q]$ and $c^p = c$ for all $c \in \mathbb{F}_p$, we have $Q(q)^p = Q(q^p)$, and by induction on $r$,
$$Q(q)^{p^r} = Q(q^{p^r}) = 1 + 2 \sum_{x=1}^N q^{x^2 N} \qquad \text{in } \mathbb{F}_p[q].$$
For every $x \ge 2$, we have $x^2 N \ge 4N > N$, so all terms with $x \ge 2$ vanish modulo $q^{N+1}$. Hence, in $\mathbb{F}_p[q]$,
$$Q(q)^{p^r} \equiv 1 + 2 q^N \pmod{q^{N+1}}.$$
Raising both sides to the $t$-th power gives
$$Q(q)^k = \left(Q(q)^{p^r}\right)^t \equiv (1 + 2q^N)^t = 1 + 2t q^N + \sum_{j=2}^t \binom{t}{j} 2^j q^{jN} \equiv 1 + 2t q^N \pmod{q^{N+1}}$$
in $\mathbb{F}_p[q]$, since $jN \ge 2N > N$ for all $j \ge 2$. Comparing the coefficients of $q^N$, we obtain
$$S_k(N) \equiv 2t \pmod p.$$
Because $p$ is odd and $p \nmid t$, we have $p \nmid 2t$, so $p \nmid S_k(N)$. This contradicts $p \mid d$.

**Step 4: Conclusion.**
Combining Steps 1–3, we conclude that $d = 2^{a+1}$. Let $\sigma(n)$ denote the sum of all positive integer divisors of $n$. Since $\gcd(2^a, m) = 1$ and $\sigma$ is multiplicative,
$$\sigma(k) = \sigma(2^a)\sigma(m) = (1 + 2 + 2^2 + \cdots + 2^a)\sigma(m) = (2^{a+1} - 1)\sigma(m) = (d - 1)\sigma(m).$$
Since $\sigma(m)$ is a positive integer, $d - 1$ divides $\sigma(k)$. $\blacksquare$