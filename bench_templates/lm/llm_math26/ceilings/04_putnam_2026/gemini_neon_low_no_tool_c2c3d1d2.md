Here are complete, rigorous solutions to all four problems (C2, C3, D1, D2).

---

## C2

**Proof.**
Let $0 < a_1 < a_2 < \cdots < a_n$ be the numbers $r_1, r_2, \dots, r_n$ arranged in strictly increasing order, so that $a_k = r_{\pi(k)}$ for a permutation $\pi$ of $\{1, \dots, n\}$.

Set $\delta = \frac{\pi}{2n+1}$ (note $0 < \delta < 2\pi$). For each $k \in \{1, \dots, n\}$, let $j = \pi(k)$ and define the closed interval
$$I_k = [\alpha_k, \beta_k] = \left[-\frac{\pi}{2} + (2j - 1)\delta,\; -\frac{\pi}{2} + 2j\delta\right] \subset \left(-\frac{\pi}{2}, \frac{\pi}{2}\right).$$
Each $I_k$ has length $\delta$, and whenever $j_1 < j_2$, every element of the interval corresponding to $j_1$ is strictly less than every element of the interval corresponding to $j_2$. Since $\sin$ is strictly increasing on $[-\pi/2, \pi/2]$, any $x > 0$ such that $e^{a_k x} \in I_k + 2\pi m_k$ for some integers $m_1, \dots, m_n$ satisfies
$$\sin(e^{r_1 x}) < \sin(e^{r_2 x}) < \cdots < \sin(e^{r_n x}).$$

Choose a real number $M > 0$ sufficiently large so that:
1. $e^{a_1 M} \ge \delta$, and
2. for every $k \in \{1, \dots, n-1\}$,
$$\frac{a_{k+1} \delta}{2 a_k} e^{(a_{k+1} - a_k) M} \ge 4\pi.$$
(This is possible since $a_{k+1} - a_k > 0$ for all $k$.)

We construct nested closed intervals $[u_1, v_1] \supset [u_2, v_2] \supset \cdots \supset [u_n, v_n] \subset [M, \infty)$ and integers $m_1, \dots, m_n$ inductively such that for each $k$, the strictly increasing function $f_k(x) = e^{a_k x}$ maps $[u_k, v_k]$ onto $[\alpha_k + 2\pi m_k, \beta_k + 2\pi m_k]$.

- **Base case ($k = 1$):** Choose an integer $m_1$ large enough that $\alpha_1 + 2\pi m_1 \ge e^{a_1 M}$. Since $f_1(x) = e^{a_1 x}$ is continuous, strictly increasing, and unbounded as $x \to \infty$, we may set
  $$u_1 = \frac{1}{a_1} \ln(\alpha_1 + 2\pi m_1) \ge M, \qquad v_1 = \frac{1}{a_1} \ln(\beta_1 + 2\pi m_1) > u_1.$$

- **Inductive step:** Suppose $[u_k, v_k] \subset [M, \infty)$ has been constructed for some $k < n$. Since $f_k(v_k) - f_k(u_k) = \beta_k - \alpha_k = \delta$ and $f_k'(x) = a_k e^{a_k x}$ is increasing, the Mean Value Theorem gives
  $$\delta = e^{a_k v_k} - e^{a_k u_k} \le a_k e^{a_k v_k} (v_k - u_k) \implies v_k - u_k \ge \frac{\delta}{a_k e^{a_k v_k}}.$$
  Moreover, because $u_k \ge M$ and $a_k \ge a_1$, we have $e^{a_k u_k} \ge e^{a_1 M} \ge \delta$, so $e^{a_k v_k} = e^{a_k u_k} + \delta \le 2 e^{a_k u_k}$.
  Now consider $f_{k+1}(x) = e^{a_{k+1} x}$ on $[u_k, v_k]$. Again by the Mean Value Theorem (since $f_{k+1}'$ is increasing),
  $$e^{a_{k+1} v_k} - e^{a_{k+1} u_k} \ge a_{k+1} e^{a_{k+1} u_k} (v_k - u_k) \ge \frac{a_{k+1} \delta}{a_k} \cdot \frac{e^{a_{k+1} u_k}}{e^{a_k v_k}} \ge \frac{a_{k+1} \delta}{2 a_k} e^{(a_{k+1} - a_k) u_k} \ge 4\pi.$$
  Let $m_{k+1}$ be the smallest integer such that $\alpha_{k+1} + 2\pi m_{k+1} \ge e^{a_{k+1} u_k}$. Then
  $$\beta_{k+1} + 2\pi m_{k+1} = (\alpha_{k+1} + 2\pi m_{k+1}) + \delta < (e^{a_{k+1} u_k} + 2\pi) + 2\pi = e^{a_{k+1} u_k} + 4\pi \le e^{a_{k+1} v_k}.$$
  Hence $[\alpha_{k+1} + 2\pi m_{k+1}, \beta_{k+1} + 2\pi m_{k+1}] \subset [f_{k+1}(u_k), f_{k+1}(v_k)]$. Setting $[u_{k+1}, v_{k+1}] = f_{k+1}^{-1}([\alpha_{k+1} + 2\pi m_{k+1}, \beta_{k+1} + 2\pi m_{k+1}]) \subset [u_k, v_k]$ completes the induction.

Finally, any $x \in [u_n, v_n]$ satisfies $x \ge M > 0$ and $e^{a_k x} \in I_k + 2\pi m_k$ for all $k = 1, \dots, n$, yielding $\sin(e^{r_1 x}) < \sin(e^{r_2 x}) < \cdots < \sin(e^{r_n x})$. $\blacksquare$

---

## C3

**Proof.**
Represent the vertices of the tiling $T_n$ by triples of nonnegative integers $(x, y, z)$ with $x + y + z = n$, where two vertices are adjacent if and only if one coordinate increases by $1$, one decreases by $1$, and the third stays the same. Let the three boundary sides of $T_n$ be
$$X = \{v \in T_n : x(v) = 0\}, \qquad Y = \{v \in T_n : y(v) = 0\}, \qquad Z = \{v \in T_n : z(v) = 0\}.$$

**Claim.** *There exists a monochromatic connected component of $T_n$ that intersects all three sides $X, Y, Z$.*

*Proof of Claim.* Suppose for contradiction that no monochromatic connected component intersects all three sides. For each vertex $v \in T_n$, let $C(v)$ be its monochromatic connected component, and define a label $\ell(v) \in \{1, 2, 3\}$ as the smallest index $i \in \{1, 2, 3\}$ such that $C(v)$ is disjoint from the $i$-th side (taking sides $1, 2, 3$ to be $X, Y, Z$, respectively).

Then:
- Every vertex on $X$ has $\ell(v) \in \{2, 3\}$; every vertex on $Y$ has $\ell(v) \in \{3, 1\}$; every vertex on $Z$ has $\ell(v) \in \{1, 2\}$.
- The corners $A = (n, 0, 0) \in Y \cap Z$ and $B = (0, n, 0) \in Z \cap X$ have $\ell(A) = 1$ and $\ell(B) = 2$.

Call an edge of $T_n$ a *$(1,2)$-edge* if its endpoints have labels $1$ and $2$. For each of the $n^2$ small triangles $\Delta$ of the tiling, let $d(\Delta)$ be the number of $(1,2)$-edges on its boundary. Notice that $d(\Delta) = 1$ if $\Delta$ has all three labels $\{1, 2, 3\}$, and $d(\Delta) \in \{0, 2\}$ otherwise.

Summing $d(\Delta)$ over all small triangles counts every interior $(1,2)$-edge twice and every boundary $(1,2)$-edge once. On the boundary, $X$ and $Y$ contain no $(1,2)$-edges, while along $Z$ the labels belong to $\{1, 2\}$ and start at $\ell(A) = 1$ and end at $\ell(B) = 2$, so $Z$ contains an odd number of $(1,2)$-edges. Hence $\sum_\Delta d(\Delta)$ is odd, so there exists a small triangle $\Delta$ whose three vertices receive all three labels $1, 2, 3$.

However, the three vertices of $\Delta$ are colored with only two colors (black and white), so by the Pigeonhole Principle two of them, say $u$ and $w$, have the same color. Since $u$ and $w$ are adjacent in $T_n$, they belong to the same monochromatic component $C(u) = C(w)$, which implies $\ell(u) = \ell(w)$, a contradiction. This proves the Claim. $\square$

Now let $C$ be a monochromatic connected component intersecting all three sides, and pick $u_1 \in C \cap X$, $u_2 \in C \cap Y$, and $u_3 \in C \cap Z$. Let $T$ be a spanning tree of $C$. In any tree, three vertices $u_1, u_2, u_3$ have a unique median vertex $v = (x, y, z) \in T$ such that the unique paths $P_1, P_2, P_3$ in $T$ from $v$ to $u_1, u_2, u_3$ respectively are pairwise internally disjoint (meeting only at $v$).

Let $L_1, L_2, L_3$ be the numbers of edges in $P_1, P_2, P_3$. Since each edge of $T_n$ changes each coordinate by at most $1$:
- Along $P_1$, the $x$-coordinate goes from $x$ to $x(u_1) = 0$, so $L_1 \ge x$.
- Along $P_2$, the $y$-coordinate goes from $y$ to $y(u_2) = 0$, so $L_2 \ge y$.
- Along $P_3$, the $z$-coordinate goes from $z$ to $z(u_3) = 0$, so $L_3 \ge z$.

Summing gives $L_1 + L_2 + L_3 \ge x + y + z = n$. Without loss of generality, $L_1 \ge L_2 \ge L_3$; then
$$L_1 + L_2 \ge \frac{2}{3}(L_1 + L_2 + L_3) \ge \frac{2n}{3}.$$
Since $L_1 + L_2$ is an integer, $L_1 + L_2 \ge \lceil 2n/3 \rceil$. Because $P_1$ and $P_2$ meet only at $v$, their union $P_1 \cup P_2$ is a simple monochromatic path in $T_n$ with $L_1 + L_2$ edges, hence $L_1 + L_2 + 1 \ge \lceil 2n/3 \rceil + 1$ vertices. $\blacksquare$

---

## D1

**Answer:** The series converges and its sum is **$1$**.

**Proof.**
For each $i \ge 1$, let $x_i = s_1 + s_2 + \cdots + s_i$ be the $x$-coordinate of the right edge of $Q_i$. From the configuration in the diagram, the top-right corner of $Q_i$ is $(x_i, s_i)$ and lies on the hyperbola $xy = 1$, so
$$x_i s_i = 1 \quad \text{for all } i \ge 1.$$
In particular, $s_i = \frac{1}{x_i}$ for all $i \ge 1$, and for $i = 1$ we have $x_1 = s_1$, so $s_1^2 = 1 \implies s_1 = 1$.

Moreover, $x_{i+1} - x_i = s_{i+1}$ for every $i \ge 1$. Therefore,
$$s_i s_{i+1}^2 = s_i s_{i+1} (x_{i+1} - x_i) = \frac{1}{x_i} \cdot \frac{1}{x_{i+1}} (x_{i+1} - x_i) = \frac{1}{x_i} - \frac{1}{x_{i+1}} = s_i - s_{i+1}.$$
Thus the $N$-th partial sum telescopes:
$$\sum_{i=1}^N s_i s_{i+1}^2 = \sum_{i=1}^N (s_i - s_{i+1}) = s_1 - s_{N+1} = 1 - s_{N+1}.$$

We claim that $\lim_{i \to \infty} s_i = 0$. Indeed, $(x_i)$ is strictly increasing; if it were bounded above by some $M > 0$, then $s_i = \frac{1}{x_i} \ge \frac{1}{M}$ for all $i$, which would imply $x_N = \sum_{i=1}^N s_i \ge \frac{N}{M} \to \infty$, a contradiction. Hence $x_i \to \infty$, so $s_i = \frac{1}{x_i} \to 0$ as $i \to \infty$.

Taking $N \to \infty$ gives
$$\sum_{i=1}^\infty s_i s_{i+1}^2 = \lim_{N \to \infty} (1 - s_{N+1}) = 1. \quad \blacksquare$$

---

## D2

**Proof.**
Consider the formal power series $\theta(q) \in \mathbb{Z}[[q]]$ defined by
$$\theta(q) = \sum_{x \in \mathbb{Z}} q^{x^2} = 1 + 2 \sum_{x=1}^\infty q^{x^2}.$$
Then
$$\theta(q)^k = 1 + \sum_{n=1}^\infty S_k(n) q^n.$$
Thus a positive integer $t$ divides $d = \gcd(S_k(1), S_k(2), \dots)$ if and only if $\theta(q)^k \equiv 1 \pmod{t}$ in $\mathbb{Z}[[q]]$.

**Step 1: No odd prime divides $d$.**
Suppose for contradiction that an odd prime $p$ divides $d$. Write $k = p^r m$ with $r \ge 0$ and $p \nmid m$. Working in $\mathbb{F}_p[[q]]$, the Frobenius identity gives
$$\theta(q)^{p^r} \equiv 1 + 2 \sum_{x=1}^\infty q^{p^r x^2} \equiv 1 + 2 q^{p^r} \pmod{p,\; q^{2 p^r}}.$$
Raising both sides to the $m$-th power yields
$$\theta(q)^k = (\theta(q)^{p^r})^m \equiv (1 + 2 q^{p^r})^m \equiv 1 + 2m q^{p^r} \pmod{p,\; q^{2 p^r}}.$$
Comparing the coefficient of $q^{p^r}$ gives $S_k(p^r) \equiv 2m \not\equiv 0 \pmod{p}$ (since $p$ is odd and $p \nmid m$), contradicting $p \mid d$.

Hence $d$ is a power of $2$.

**Step 2: Exact determination of $d$.**
Write $k = 2^e m$ with $e \ge 0$ and $m$ odd.
- First, $S_k(1) = 2k = 2^{e+1} m$ (one coordinate is $\pm 1$ and the rest are $0$). Since $d$ is a power of $2$ dividing $S_k(1)$, we have $d \mid 2^{e+1}$.
- Conversely, we prove by induction on $e \ge 0$ that $\theta(q)^{2^e} \equiv 1 \pmod{2^{e+1}}$ in $\mathbb{Z}[[q]]$.
  - For $e = 0$, $\theta(q) = 1 + 2\sum_{x=1}^\infty q^{x^2} \equiv 1 \pmod{2}$.
  - If $\theta(q)^{2^e} = 1 + 2^{e+1} g(q)$ for some $g(q) \in \mathbb{Z}[[q]]$, then
    $$\theta(q)^{2^{e+1}} = (1 + 2^{e+1} g(q))^2 = 1 + 2^{e+2} g(q) + 2^{2e+2} g(q)^2 \equiv 1 \pmod{2^{e+2}}$$
    since $2e + 2 \ge e + 2$.
  Therefore $\theta(q)^k = (\theta(q)^{2^e})^m \equiv 1^m = 1 \pmod{2^{e+1}}$, which means $2^{e+1} \mid S_k(n)$ for all $n \ge 1$, so $2^{e+1} \mid d$.

Combining both divisibilities yields $d = 2^{e+1}$.

**Step 3: Conclusion.**
Let $\sigma(k)$ denote the sum of all positive integer divisors of $k$. Since $k = 2^e m$ with $\gcd(2^e, m) = 1$ and $\sigma$ is multiplicative,
$$\sigma(k) = \sigma(2^e)\sigma(m) = (1 + 2 + \cdots + 2^e)\sigma(m) = (2^{e+1} - 1)\sigma(m) = (d - 1)\sigma(m).$$
Therefore, $d - 1$ divides $\sigma(k)$. $\blacksquare$
