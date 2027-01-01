Here are the complete, rigorous solutions to IMO 2026 Problems 1, 4, and 5.

---

## imo_2026_01 (IMO 2026 #1)

### Part (a)
Let $P$ be the product of all $2026$ integers on the blackboard, and let $k$ be the number of integers on the blackboard that are greater than $1$.

Consider a single move in which Confucius replaces two integers $m > 1$ and $n > 1$ with $d = \gcd(m, n)$ and $q = \operatorname{lcm}(m, n) / \gcd(m, n)$.
Since $mn = \gcd(m, n)\operatorname{lcm}(m, n)$, the product of the two new integers is
$$dq = \operatorname{lcm}(m, n) = \frac{mn}{\gcd(m, n)}.$$
Thus:
- If $\gcd(m, n) > 1$, then $P$ strictly decreases (being divided by $\gcd(m, n) > 1$).
- If $\gcd(m, n) = 1$, then $P$ remains unchanged, and $(m, n)$ is replaced by $(1, mn)$. Since $m, n > 1$, we have $mn > 1$, so $k$ strictly decreases by $1$.

Hence, the ordered pair $(P, k)$ strictly decreases in lexicographical order after every move. Since $P \ge 1$ and $k \ge 0$ are integers, the process must terminate after finitely many moves.

Furthermore, in any move on $m > 1$ and $n > 1$:
- if $\gcd(m, n) > 1$, then $d > 1$;
- if $\gcd(m, n) = 1$, then $q = mn > 1$.

In either case, at least one of the two replacement integers is greater than $1$. Since initially all $2026$ integers are greater than $1$, there is always at least one integer greater than $1$ on the blackboard. When no more moves are possible, there can be at most one integer greater than $1$. Therefore, after finitely many moves, **exactly one** integer $M > 1$ remains on the blackboard.

---

### Part (b)
Let $x_1, x_2, \dots, x_{2026}$ be the initial integers on the blackboard. For any prime $p$ and any positive integer $x$, let $v_p(x)$ denote the exponent of $p$ in the prime factorization of $x$.

Fix an arbitrary prime $p$. Suppose a move replaces $m$ and $n$ with $d = \gcd(m, n)$ and $q = \operatorname{lcm}(m, n) / \gcd(m, n)$. Let $a = v_p(m)$ and $b = v_p(n)$. Then
$$v_p(d) = \min(a, b) \quad \text{and} \quad v_p(q) = \max(a, b) - \min(a, b) = |a - b|.$$
Without loss of generality, assume $a \le b$. Then the two exponents $(a, b)$ are replaced by $(a, b - a)$. Since $\gcd(a, b - a) = \gcd(a, b)$, the greatest common divisor of all $2026$ exponents of $p$ on the blackboard (with the standard convention $\gcd(0, 0, \dots, 0) = 0$) is **invariant** under every move.

At the end of the process, $2025$ of the integers on the blackboard are equal to $1$ (each having $p$-adic valuation $0$), and the remaining integer is $M$. Thus,
$$v_p(M) = \gcd(v_p(M), 0, 0, \dots, 0) = \gcd\bigl(v_p(x_1), v_p(x_2), \dots, v_p(x_{2026})\bigr).$$
Since this holds for every prime $p$, the final integer
$$M = \prod_{p} p^{\gcd(v_p(x_1), \dots, v_p(x_{2026}))}$$
is uniquely determined by the initial integers and does not depend on the choices of Confucius. $\blacksquare$

---

## imo_2026_04 (IMO 2026 #4)

**Answer:** Mulan can guarantee her victory in finitely many steps if and only if
$$\theta = \frac{180^\circ}{m}$$
for some integer $m \ge 2$.

---

### Proof of Necessity (Shan-Yu's strategy when $\theta \neq 180^\circ / m$)
Suppose $\theta \in (0^\circ, 180^\circ)$ is not of the form $180^\circ / m$ for any integer $m \ge 2$. Let $\mathbb{Z}\theta = \{k\theta : k \in \mathbb{Z}\}$. Then $180^\circ \notin \mathbb{Z}\theta$.

We show that Shan-Yu can maintain the invariant that **none of the three angles of $T$ belongs to $\mathbb{Z}\theta$** (and in particular, none equals $\theta$).

1. **Initial choice:** Since $\mathbb{Z}\theta$ is countable, Shan-Yu can choose $\alpha \in (0^\circ, 90^\circ) \setminus \mathbb{Z}\theta$, and then choose $\beta \in (0^\circ, 180^\circ - \alpha)$ avoiding the countable set $\mathbb{Z}\theta \cup (180^\circ - \alpha - \mathbb{Z}\theta)$. Then $\gamma = 180^\circ - \alpha - \beta \notin \mathbb{Z}\theta$, so the initial triangle $T$ satisfies the invariant.

2. **Inductive step:** Suppose $T = \triangle ABC$ has angles $\alpha, \beta, \gamma \notin \mathbb{Z}\theta$. Without loss of generality, Mulan chooses $P$ on the interior of side $BC$ and cuts along $AP$. Let $x = \angle BAP$. The two resulting triangles are:
   - $\triangle ABP$, with angles $x$, $\beta$, and $180^\circ - \beta - x$;
   - $\triangle ACP$, with angles $\alpha - x$, $\gamma$, and $\beta + x$.

   Suppose for contradiction that both $\triangle ABP$ and $\triangle ACP$ have at least one angle in $\mathbb{Z}\theta$. Since $\beta, \gamma \notin \mathbb{Z}\theta$, we must have:
   - either $x \in \mathbb{Z}\theta$ or $180^\circ - \beta - x \in \mathbb{Z}\theta$; and
   - either $\alpha - x \in \mathbb{Z}\theta$ or $\beta + x \in \mathbb{Z}\theta$.

   Checking all four combinations:
   - If $x \in \mathbb{Z}\theta$ and $\alpha - x \in \mathbb{Z}\theta$, then $\alpha = x + (\alpha - x) \in \mathbb{Z}\theta$, contradiction.
   - If $x \in \mathbb{Z}\theta$ and $\beta + x \in \mathbb{Z}\theta$, then $\beta = (\beta + x) - x \in \mathbb{Z}\theta$, contradiction.
   - If $180^\circ - \beta - x \in \mathbb{Z}\theta$ and $\alpha - x \in \mathbb{Z}\theta$, then $\gamma = 180^\circ - \alpha - \beta = (180^\circ - \beta - x) - (\alpha - x) \in \mathbb{Z}\theta$, contradiction.
   - If $180^\circ - \beta - x \in \mathbb{Z}\theta$ and $\beta + x \in \mathbb{Z}\theta$, then $180^\circ = (180^\circ - \beta - x) + (\beta + x) \in \mathbb{Z}\theta$, contradiction.

   Thus at least one of $\triangle ABP$ and $\triangle ACP$ has all three angles outside $\mathbb{Z}\theta$. Shan-Yu keeps that triangle and continues indefinitely, preventing Mulan from ever winning.

---

### Proof of Sufficiency (Mulan's strategy when $\theta = 180^\circ / m$, $m \ge 2$)
Assume $\theta = 180^\circ / m$ for an integer $m \ge 2$. Note that $\theta \le 90^\circ$ and $180^\circ - \theta = (m - 1)\theta$.

**Claim 1.** *If $T$ has an angle equal to $k\theta$ for some integer $k \in \{1, 2, \dots, m - 1\}$, then Mulan can win in at most $k - 1$ moves.*

*Proof.* We induct on $k$. For $k = 1$, Mulan has already won in $0$ moves. For $k \ge 2$, let $\angle A = k\theta$. Mulan chooses $P$ on the interior of $BC$ such that $\angle BAP = \theta$ (possible since $0^\circ < \theta < k\theta$). If Shan-Yu keeps $\triangle ABP$, Mulan wins immediately. If Shan-Yu keeps $\triangle ACP$, then $\angle CAP = (k - 1)\theta$, and by the induction hypothesis Mulan wins in at most $k - 2$ further moves. $\square$

**Claim 2.** *If $T$ has an angle strictly less than $\theta$, then Mulan can win in at most $m - 1$ moves.*

*Proof.* Let $T = \triangle ABC$ with $\gamma = \angle C < \theta$. If $\alpha = \theta$ or $\beta = \theta$, Mulan has already won. Otherwise, since $\alpha + \beta = 180^\circ - \gamma < 180^\circ$ and $180^\circ - \theta \ge 90^\circ$, at least one of $\alpha, \beta$ is strictly less than $180^\circ - \theta$; without loss of generality, $\beta < 180^\circ - \theta$.

As $P$ moves continuously along the interior of $BC$ from $B$ to $C$, the angle $\angle APB$ varies continuously from $180^\circ - \beta$ down to $\gamma$. Since $\gamma < \theta < 180^\circ - \beta$, there exists a point $P$ in the interior of $BC$ such that $\angle APB = \theta$. Mulan makes this cut:
- If Shan-Yu keeps $\triangle ABP$, Mulan wins immediately.
- If Shan-Yu keeps $\triangle ACP$, then $\angle APC = 180^\circ - \theta = (m - 1)\theta$, and by Claim 1 Mulan wins in at most $m - 2$ further moves. $\square$

**General strategy.** From any initial triangle $T$, while all three angles of $T$ are strictly greater than $\theta$, Mulan chooses a vertex $A$ with the smallest angle $\alpha = \min(\alpha, \beta, \gamma) > \theta$, and cuts from $A$ to $P$ on $BC$ such that $\angle BAP = \theta$. If Shan-Yu keeps $\triangle ABP$, Mulan wins immediately. If Shan-Yu keeps $\triangle ACP$, its angles are $\alpha - \theta$, $\gamma$, and $\beta + \theta$, so the smallest angle of the triangle becomes $\alpha - \theta$ (strictly decreasing by $\theta$).

After finitely many such moves, $T$ must have an angle $\le \theta$: if it equals $\theta$, Mulan wins immediately; if it is $< \theta$, Mulan wins by Claim 2. $\blacksquare$

---

## imo_2026_05 (IMO 2026 #5)

**Answer:** All functions of the form
$$f(x) = x + c \qquad \text{for all } x \in \mathbb{R}_{>0},$$
where $c \ge 0$ is a constant.

---

### Proof

**Verification.** If $f(x) = x + c$ with $c \ge 0$, then $f(x) > 0$ for all $x > 0$, and $f(x) + y = x + c + y = x + f(y)$. The given inequalities become
$$\sqrt{\frac{x^2 + f(y)^2}{2}} \ge \frac{x + f(y)}{2} \ge \sqrt{x f(y)},$$
which hold for all $x, y > 0$ by the QM-AM-GM inequality.

**Uniqueness.** Suppose $f : \mathbb{R}_{>0} \to \mathbb{R}_{>0}$ satisfies
$$\sqrt{\frac{x^2 + f(y)^2}{2}} \ge \frac{f(x) + y}{2} \ge \sqrt{x f(y)} \qquad \forall x, y \in \mathbb{R}_{>0}.$$

**Step 1.** Set $x = f(y)$ for any $y > 0$. Then both the leftmost and rightmost expressions equal $f(y)$:
$$f(y) = \sqrt{\frac{f(y)^2 + f(y)^2}{2}} \ge \frac{f(f(y)) + y}{2} \ge \sqrt{f(y) \cdot f(y)} = f(y).$$
Hence $\frac{f(f(y)) + y}{2} = f(y)$, which gives
$$f(f(y)) = 2f(y) - y \qquad \forall y > 0.$$

Define $d(x) = f(x) - x$. Then $d(f(x)) = f(f(x)) - f(x) = f(x) - x = d(x)$. By induction, for every integer $n \ge 0$ and every $x > 0$,
$$f^n(x) = x + n d(x) \quad \text{and} \quad d(f^n(x)) = d(x).$$
Since $f^n(x) > 0$ for all $n \ge 0$, we must have $d(x) \ge 0$ for all $x > 0$.

**Step 2.** Squaring the first inequality $\sqrt{\frac{x^2 + f(y)^2}{2}} \ge \frac{f(x) + y}{2}$ and substituting $f(x) = x + d(x)$, $f(y) = y + d(y)$ yields
$$2x^2 + 2(y + d(y))^2 \ge (x + y + d(x))^2.$$
Expanding and rearranging gives
$$(x - y)^2 + 4y d(y) + 2d(y)^2 \ge 2(x + y)d(x) + d(x)^2 \qquad \forall x, y > 0. \tag{$*$}$$

**Step 3.** Suppose $x, y > 0$ satisfy $d(x) > 0$ and $d(y) > 0$. For each integer $n \ge 1$, let $x_n = f^n(x) = x + n d(x)$. Since $x_n \to \infty$ as $n \to \infty$, for all sufficiently large $n$ there exists a positive integer $m$ such that $y_m = f^m(y) = y + m d(y)$ satisfies $|x_n - y_m| \le d(y)$.

Since $d(x_n) = d(x)$ and $d(y_m) = d(y)$, applying $(*)$ to $(x_n, y_m)$ gives
$$d(y)^2 + 4y_m d(y) + 2d(y)^2 \ge 2(x_n + y_m)d(x) + d(x)^2.$$
Dividing by $y_m$ and letting $n \to \infty$ (so $y_m \to \infty$ and $x_n / y_m \to 1$), we obtain
$$4 d(y) \ge 4 d(x) \implies d(y) \ge d(x).$$
By symmetry, $d(x) \ge d(y)$, so $d(x) = d(y)$.

**Step 4.** From Step 3, there exists a constant $c \ge 0$ such that $d(x) \in \{0, c\}$ for all $x > 0$. If $c = 0$, then $f(x) = x$ for all $x > 0$.

Now suppose $c > 0$. If there exist $u, v > 0$ with $d(u) = 0$ and $d(v) = c$, then applying $(*)$ to $(x, y) = (v, u)$ gives
$$(v - u)^2 \ge 2(v + u)c + c^2 > c^2 \implies |v - u| > c.$$
Suppose for contradiction that both sets $A = \{x > 0 : d(x) = 0\}$ and $B = \{x > 0 : d(x) = c\}$ are nonempty. Pick $a \in A$ and $b \in B$, and choose a positive integer $N$ such that $\frac{|b - a|}{N} < c$. Consider the points
$$t_k = a + \frac{k}{N}(b - a) \in \mathbb{R}_{>0} \qquad (k = 0, 1, \dots, N).$$
Since $t_0 = a \in A$ and $t_N = b \in B$, there exists some $k \in \{0, 1, \dots, N - 1\}$ such that one of $t_k, t_{k+1}$ lies in $A$ and the other lies in $B$. Then $|t_{k+1} - t_k| > c$, contradicting $|t_{k+1} - t_k| = \frac{|b - a|}{N} < c$.

Therefore $A = \emptyset$, so $d(x) = c$ for all $x > 0$, i.e., $f(x) = x + c$. $\blacksquare$
