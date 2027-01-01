Here are complete, rigorous proofs for all three problems (A3, B3, D3).

---

## Problem A3

**Statement.** Let $f\colon [0, \infty) \to [0, \infty)$ be a continuous function such that $f(x) + f(y) + f(x+y) \leq 1$ for all $x, y \geq 0$. Prove that
$$\int_0^\infty f(x)e^{-x}\,dx \leq \frac{1}{3}.$$

### Proof

First note that setting $y = 0$ in the hypothesis gives $2f(x) + f(0) \leq 1$. Since $f \geq 0$, we have $0 \leq f(x) \leq \frac{1}{2}$ for all $x \geq 0$, so $f$ is bounded and continuous on $[0,\infty)$.

We construct a positive probability density $g$ on $[0,\infty)$ satisfying the convolution identity
$$2g(t) + (g * g)(t) = 3e^{-t} \qquad \text{for all } t \geq 0,$$
where $(g * g)(t) = \int_0^t g(x) g(t-x)\,dx$.

Define, for $t \geq 0$,
$$g(t) = \frac{3}{\pi} \int_0^1 \sqrt{\frac{v}{1-v}} \, e^{-t(4-3v)} \, dv.$$

**Step 1: Well-definedness, bounds, and continuity.**
For $v \in [0, 1)$ and $t \geq 0$, we have $4 - 3v \geq 1$, so $0 < e^{-t(4-3v)} \leq e^{-t}$. Using the substitution $v = \sin^2\theta$ ($\theta \in [0, \pi/2]$),
$$\int_0^1 \sqrt{\frac{v}{1-v}}\,dv = \int_0^{\pi/2} 2\sin^2\theta\,d\theta = \frac{\pi}{2}.$$
Hence the integral defining $g(t)$ converges absolutely for all $t \geq 0$, and
$$0 < g(t) \leq \frac{3}{\pi}\cdot\frac{\pi}{2} e^{-t} = \frac{3}{2}e^{-t}.$$
Moreover, for any $t, t' \geq 0$ and $v \in [0,1]$, the Mean Value Theorem gives $|e^{-t(4-3v)} - e^{-t'(4-3v)}| \leq (4-3v)|t-t'| \leq 4|t-t'|$, so
$$|g(t) - g(t')| \leq \frac{12}{\pi}|t-t'|\int_0^1 \sqrt{\frac{v}{1-v}}\,dv = 6|t-t'|,$$
showing that $g$ is continuous (in fact, Lipschitz) on $[0,\infty)$.

Consequently, $(g * g)(t) = \int_0^t g(x) g(t-x)\,dx$ is also continuous on $[0,\infty)$, and satisfies
$$0 \leq (g * g)(t) \leq \int_0^t \frac{9}{4} e^{-x} e^{-(t-x)}\,dx = \frac{9}{4} t e^{-t}.$$

**Step 2: Laplace transform of $g$.**
For any $s \geq 0$, let $G(s) = \int_0^\infty g(t) e^{-st}\,dt$. Since the integrand is positive, Tonelli's theorem gives
$$G(s) = \frac{3}{\pi} \int_0^1 \sqrt{\frac{v}{1-v}} \left(\int_0^\infty e^{-t(s+4-3v)}\,dt\right) dv = \frac{3}{\pi} \int_0^1 \frac{1}{s+4-3v}\sqrt{\frac{v}{1-v}}\,dv.$$
Make the substitution $v = \frac{u^2}{1+u^2}$ for $u \in [0,\infty)$, so that
$$1-v = \frac{1}{1+u^2}, \qquad \sqrt{\frac{v}{1-v}} = u, \qquad dv = \frac{2u}{(1+u^2)^2}\,du, \qquad s+4-3v = \frac{(s+4) + (s+1)u^2}{1+u^2}.$$
Substituting these into $G(s)$ yields
$$G(s) = \frac{3}{\pi} \int_0^\infty \frac{2u^2}{(1+u^2)\bigl((s+4)+(s+1)u^2\bigr)}\,du.$$
Using the partial fraction identity
$$\frac{3u^2}{(1+u^2)\bigl((s+4)+(s+1)u^2\bigr)} = \frac{s+4}{(s+4)+(s+1)u^2} - \frac{1}{1+u^2},$$
we obtain
$$G(s) = \frac{2}{\pi} \int_0^\infty \left(\frac{s+4}{(s+4)+(s+1)u^2} - \frac{1}{1+u^2}\right) du.$$
Both terms are individually integrable on $[0,\infty)$. Substituting $w = u\sqrt{\frac{s+1}{s+4}}$ in the first term gives
$$\int_0^\infty \frac{s+4}{(s+4)+(s+1)u^2}\,du = \sqrt{\frac{s+4}{s+1}} \int_0^\infty \frac{dw}{1+w^2} = \frac{\pi}{2}\sqrt{\frac{s+4}{s+1}},$$
while $\int_0^\infty \frac{du}{1+u^2} = \frac{\pi}{2}$. Therefore,
$$G(s) = \sqrt{\frac{s+4}{s+1}} - 1 \qquad \text{for all } s \geq 0.$$
In particular, setting $s = 0$ gives
$$\int_0^\infty g(t)\,dt = G(0) = \sqrt{4} - 1 = 1.$$

**Step 3: Verification of $2g(t) + (g*g)(t) = 3e^{-t}$.**
For any $s \geq 0$, Tonelli's theorem and the change of variable $y = t - x$ yield
$$\int_0^\infty (g*g)(t) e^{-st}\,dt = \int_0^\infty \int_0^t g(x) g(t-x) e^{-st}\,dx\,dt = \int_0^\infty \int_x^\infty g(x) e^{-sx} g(t-x) e^{-s(t-x)}\,dt\,dx = G(s)^2.$$
Let $\phi(t) = 2g(t) + (g*g)(t) - 3e^{-t}$. Then $\phi$ is continuous on $[0,\infty)$, satisfies $|\phi(t)| \leq \bigl(6 + \frac{9}{4}t\bigr)e^{-t}$, and for all $s \geq 0$,
$$\int_0^\infty \phi(t) e^{-st}\,dt = 2G(s) + G(s)^2 - \frac{3}{s+1} = \bigl(G(s) + 1\bigr)^2 - 1 - \frac{3}{s+1} = \frac{s+4}{s+1} - 1 - \frac{3}{s+1} = 0.$$
In particular, taking $s = k + 1$ for every integer $k \geq 0$ gives
$$\int_0^\infty \phi(t) e^{-t} (e^{-t})^k\,dt = 0.$$
Define $\psi\colon [0, 1] \to \mathbb{R}$ by $\psi(u) = \phi(-\ln u)$ for $u \in (0, 1]$ and $\psi(0) = 0$. Since $\lim_{t\to\infty} \phi(t) = 0$, the function $\psi$ is continuous on $[0, 1]$. Substituting $u = e^{-t}$ ($du = -e^{-t}\,dt$) yields
$$\int_0^1 \psi(u) u^k\,du = 0 \qquad \text{for all } k = 0, 1, 2, \dots$$
By linearity, $\int_0^1 \psi(u) P(u)\,du = 0$ for every polynomial $P$. By the Weierstrass Approximation Theorem, there exists a sequence of polynomials $P_m$ converging uniformly to $\psi$ on $[0,1]$, so
$$\int_0^1 \psi(u)^2\,du = \lim_{m\to\infty} \int_0^1 \psi(u) P_m(u)\,du = 0.$$
Since $\psi$ is continuous, $\psi \equiv 0$ on $[0,1]$, and thus $\phi(t) = 0$ for all $t \geq 0$; that is,
$$2g(t) + (g*g)(t) = 3e^{-t} \qquad \text{for all } t \geq 0.$$

**Step 4: Conclusion.**
Since $f(x) + f(y) + f(x+y) \leq 1$ and $g(x)g(y) > 0$ for all $x, y \geq 0$, integrating over $[0,\infty)^2$ gives
$$\int_0^\infty \int_0^\infty \bigl(f(x) + f(y) + f(x+y)\bigr) g(x) g(y)\,dx\,dy \leq \int_0^\infty \int_0^\infty g(x) g(y)\,dx\,dy = \left(\int_0^\infty g(x)\,dx\right)^2 = 1.$$
All integrands on the left-hand side are nonnegative and bounded by $g(x)g(y)$. By Tonelli's theorem:
- $\displaystyle \int_0^\infty \int_0^\infty f(x) g(x) g(y)\,dx\,dy = \left(\int_0^\infty f(x) g(x)\,dx\right)\left(\int_0^\infty g(y)\,dy\right) = \int_0^\infty f(t) g(t)\,dt,$
- $\displaystyle \int_0^\infty \int_0^\infty f(y) g(x) g(y)\,dx\,dy = \int_0^\infty f(t) g(t)\,dt,$
- $\displaystyle \int_0^\infty \int_0^\infty f(x+y) g(x) g(y)\,dy\,dx = \int_0^\infty \int_x^\infty f(t) g(x) g(t-x)\,dt\,dx = \int_0^\infty f(t) (g*g)(t)\,dt.$

Summing these three expressions gives
$$3\int_0^\infty f(t) e^{-t}\,dt = \int_0^\infty f(t)\bigl(2g(t) + (g*g)(t)\bigr)\,dt \leq 1,$$
whence $\displaystyle \int_0^\infty f(x) e^{-x}\,dx \leq \frac{1}{3}$. $\blacksquare$

---

## Problem B3

**Statement.** Let $n$ be a positive integer, and let $F$ be a family of $n$ distinct nonempty subsets of $\{1,2,\dots,n\}$ such that whenever $S, T \in F$ are distinct,
$$|S \cap T| \leq \frac{7}{9}\cdot\frac{|S|\cdot |T|}{n}.$$
Show that some set $S \in F$ has at most three elements.

### Proof

Suppose for the sake of contradiction that $|S| \geq 4$ for every $S \in F$.

For each element $i \in \{1, 2, \dots, n\}$, define its weighted degree
$$a_i = \sum_{\substack{S \in F \\ i \in S}} \frac{1}{|S|}.$$
Summing $a_i$ over all $i$ gives
$$\sum_{i=1}^n a_i = \sum_{S \in F} \sum_{i \in S} \frac{1}{|S|} = \sum_{S \in F} 1 = n.$$
By the Cauchy–Schwarz inequality,
$$\sum_{i=1}^n a_i^2 \geq \frac{1}{n}\left(\sum_{i=1}^n a_i\right)^2 = \frac{n^2}{n} = n.$$

On the other hand, expanding $a_i^2$ and interchanging the order of summation gives
$$\sum_{i=1}^n a_i^2 = \sum_{S \in F} \sum_{i \in S} \frac{1}{|S|^2} + \sum_{\substack{S, T \in F \\ S \neq T}} \sum_{i \in S \cap T} \frac{1}{|S|\cdot |T|} = \sum_{S \in F} \frac{1}{|S|} + \sum_{\substack{S, T \in F \\ S \neq T}} \frac{|S \cap T|}{|S|\cdot |T|}.$$
By the given condition, each of the $n(n-1)$ ordered pairs $(S, T)$ of distinct sets in $F$ satisfies $\frac{|S \cap T|}{|S|\cdot |T|} \leq \frac{7}{9n}$. Therefore,
$$n \leq \sum_{i=1}^n a_i^2 \leq \sum_{S \in F} \frac{1}{|S|} + n(n-1)\cdot\frac{7}{9n} = \sum_{S \in F} \frac{1}{|S|} + \frac{7}{9}(n-1).$$
Rearranging yields
$$\sum_{S \in F} \frac{1}{|S|} \geq n - \frac{7}{9}(n-1) = \frac{2}{9}n + \frac{7}{9}. \tag{1}$$

Since $|S| \geq 4$ for all $S \in F$, we have $\sum_{S \in F} \frac{1}{|S|} \leq \frac{n}{4}$. Combining this with $(1)$ gives
$$\frac{2}{9}n + \frac{7}{9} \leq \frac{n}{4} \implies \frac{7}{9} \leq \frac{n}{36} \implies n \geq 28.$$

Now let $k$ be the number of sets in $F$ of size exactly $4$. For any two distinct sets $S, T \in F$ with $|S| = |T| = 4$, the hypothesis and $n \geq 28$ imply
$$|S \cap T| \leq \frac{7}{9}\cdot\frac{4 \cdot 4}{n} \leq \frac{7}{9}\cdot\frac{16}{28} = \frac{4}{9} < 1.$$
Since $|S \cap T|$ is a nonnegative integer, $|S \cap T| = 0$. Hence the $k$ sets of size $4$ in $F$ are pairwise disjoint subsets of $\{1, 2, \dots, n\}$, which forces $4k \leq n$, i.e., $k \leq \frac{n}{4}$.

Every one of the remaining $n - k$ sets in $F$ has size at least $5$. Thus,
$$\sum_{S \in F} \frac{1}{|S|} \leq \frac{k}{4} + \frac{n - k}{5} = \frac{n}{5} + \frac{k}{20} \leq \frac{n}{5} + \frac{n}{80} = \frac{17}{80}n.$$
Combining this with $(1)$ yields
$$\frac{2}{9}n + \frac{7}{9} \leq \frac{17}{80}n \implies \frac{7}{720}n + \frac{7}{9} \leq 0,$$
which is impossible since $n > 0$.

Therefore, at least one set $S \in F$ must have $|S| \leq 3$. $\blacksquare$

---

## Problem D3

**Statement.** Let $n \geq 2$ be a fixed integer. On spaces $1, 2, \dots, n$, for each pair $i > j$ independently with probability $1/n$, an arrow is drawn from $i$ to $j$. Two players alternate moving a token starting at space $n$ along arrows; a player with no legal move loses. Prove that the probability that the first player has a winning strategy is at most $1/2$.

### Proof

Set $p = \frac{1}{n}$ and $q = 1 - p = \frac{n-1}{n} \in (0, 1)$.

Every arrow goes from a larger label to a strictly smaller label, so the game board is a finite directed acyclic graph and every play terminates in at most $n-1$ moves with no draws. By backward induction on the space label, for any realized game board, each space $k \in \{1, 2, \dots, n\}$ is uniquely classified as either:
- a **winning** space (the player to move from $k$ has a winning strategy), or
- a **losing** space (the player to move from $k$ loses against optimal play).

Specifically:
- Space $1$ has no outgoing arrows, so space $1$ is always a losing space.
- For each $k \in \{2, \dots, n\}$, space $k$ is a winning space if and only if there is an arrow from $k$ to at least one losing space $j < k$ (moving to such a $j$ leaves the opponent in a losing position, whereas if all outgoing arrows lead to winning spaces, or if there are no outgoing arrows, the current player loses). Equivalently, space $k$ is a losing space if and only if there is **no** arrow from $k$ to any losing space $j < k$.

For each $k \in \{1, 2, \dots, n\}$, let $L_k$ denote the number of losing spaces in $\{1, 2, \dots, k\}$. Note that $L_1 = 1$ deterministically, and the classification of spaces $\{1, \dots, k-1\}$ (and hence the value of $L_{k-1}$) depends only on the arrows among $\{1, \dots, k-1\}$.

Fix $k \in \{2, \dots, n\}$. The outgoing arrows from space $k$ to $\{1, \dots, k-1\}$ are mutually independent and independent of all arrows among $\{1, \dots, k-1\}$. Consequently, conditional on any realization of the arrows among $\{1, \dots, k-1\}$ having $L_{k-1} = \ell$, space $k$ is a losing space if and only if none of the $\ell$ potential arrows from $k$ to the losing spaces in $\{1, \dots, k-1\}$ is drawn; this occurs with probability $q^\ell$. Since this probability depends only on $\ell$, we have for every $\ell \in \{1, \dots, k-1\}$ with $\mathbb{P}(L_{k-1} = \ell) > 0$:
$$\mathbb{P}(k \text{ is losing} \mid L_{k-1} = \ell) = q^\ell.$$
In particular, conditional on $L_{k-1} = \ell$, we have $L_k = \ell + 1$ with probability $q^\ell$, and $L_k = \ell$ with probability $1 - q^\ell$.

Now compute $\mathbb{E}[q^{-L_k}]$ for $k \in \{2, \dots, n\}$ using the law of total expectation:
\begin{align*}
\mathbb{E}[q^{-L_k}] &= \sum_{\ell=1}^{k-1} \mathbb{P}(L_{k-1} = \ell)\Bigl(q^\ell \cdot q^{-(\ell+1)} + (1 - q^\ell) \cdot q^{-\ell}\Bigr) \\
&= \sum_{\ell=1}^{k-1} \mathbb{P}(L_{k-1} = \ell)\bigl(q^{-1} + q^{-\ell} - 1\bigr) \\
&= \mathbb{E}[q^{-L_{k-1}}] + q^{-1} - 1.
\end{align*}
Since $L_1 = 1$, we have $\mathbb{E}[q^{-L_1}] = q^{-1}$. By induction on $k$, for every $k \in \{1, 2, \dots, n\}$,
$$\mathbb{E}[q^{-L_k}] = q^{-1} + (k - 1)(q^{-1} - 1).$$
Substituting $k = n - 1$ and $q = \frac{n-1}{n}$ (so $q^{-1} = \frac{n}{n-1}$ and $q^{-1} - 1 = \frac{1}{n-1}$) gives
$$\mathbb{E}[q^{-L_{n-1}}] = \frac{n}{n-1} + (n - 2)\cdot\frac{1}{n-1} = \frac{2n - 2}{n - 1} = 2.$$

Finally, the probability that space $n$ is a losing space (i.e., that the first player does not have a winning strategy) is
$$\mathbb{P}(n \text{ is losing}) = \sum_{\ell=1}^{n-1} \mathbb{P}(L_{n-1} = \ell)\, q^\ell = \mathbb{E}[q^{L_{n-1}}].$$
Since $q^{L_{n-1}} > 0$, the Cauchy–Schwarz inequality gives
$$\mathbb{E}[q^{L_{n-1}}] \cdot \mathbb{E}[q^{-L_{n-1}}] = \left(\sum_{\ell=1}^{n-1} \mathbb{P}(L_{n-1} = \ell)\, q^\ell\right)\left(\sum_{\ell=1}^{n-1} \mathbb{P}(L_{n-1} = \ell)\, q^{-\ell}\right) \geq \left(\sum_{\ell=1}^{n-1} \mathbb{P}(L_{n-1} = \ell)\right)^2 = 1.$$
Because $\mathbb{E}[q^{-L_{n-1}}] = 2$, it follows that
$$\mathbb{P}(n \text{ is losing}) = \mathbb{E}[q^{L_{n-1}}] \geq \frac{1}{2}.$$
Hence the probability that the first player has a winning strategy is
$$\mathbb{P}(n \text{ is winning}) = 1 - \mathbb{P}(n \text{ is losing}) \leq 1 - \frac{1}{2} = \frac{1}{2}. \quad \blacksquare$$