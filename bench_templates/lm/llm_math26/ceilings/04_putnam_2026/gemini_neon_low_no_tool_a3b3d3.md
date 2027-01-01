Here are complete, rigorous proofs for all three problems (A3, B3, and D3).

---

### Problem A3

**Statement.** Let $f\colon [0, \infty) \to [0, \infty)$ be a continuous function such that $f(x) + f(y) + f(x+y) \leq 1$ for all $x, y \geq 0$. Prove that
$$\int_0^\infty f(x)e^{-x}\,dx \leq \frac{1}{3}.$$

**Proof.**
We construct a probability density $p\colon [0, \infty) \to (0, \infty)$ such that
$$2p(t) + (p * p)(t) = 3e^{-t} \quad \text{for all } t \geq 0,$$
where $(p*p)(t) = \int_0^t p(x)p(t-x)\,dx$ is the convolution of $p$ with itself.

Define $p\colon [0, \infty) \to (0, \infty)$ by
$$p(t) = \frac{3}{\pi} e^{-t} \int_0^1 \sqrt{\frac{1-v}{v}}\, e^{-3tv}\,dv.$$
Since $\int_0^1 \sqrt{\frac{1-v}{v}}\,dv = \frac{\pi}{2}$, the function $p$ is continuous on $[0, \infty)$ and satisfies $0 < p(t) \leq \frac{3}{2} e^{-t}$ for all $t \geq 0$. In particular, $p \in L^1([0, \infty))$, and its Laplace transform
$$\phi(s) = \int_0^\infty p(t) e^{-st}\,dt$$
is well-defined for all $s \geq 0$.

By the substitution $u = tv$ (for $t > 0$), we have
$$t p(t) = \frac{3}{\pi} e^{-t} \int_0^t \sqrt{\frac{t-u}{u}}\, e^{-3u}\,du = \frac{3}{2} \int_0^t \left(\frac{e^{-4u}}{\sqrt{\pi u}}\right) \left(\frac{2\sqrt{t-u}\, e^{-(t-u)}}{\sqrt{\pi}}\right) du = \frac{3}{2} (h_1 * h_2)(t),$$
where $h_1(u) = \frac{e^{-4u}}{\sqrt{\pi u}}$ and $h_2(u) = \frac{2\sqrt{u}\,e^{-u}}{\sqrt{\pi}}$ for $u > 0$.
The Laplace transforms of $h_1$ and $h_2$ for $s \geq 0$ are
$$\int_0^\infty h_1(u) e^{-su}\,du = \frac{\Gamma(1/2)}{\sqrt{\pi}\,(s+4)^{1/2}} = (s+4)^{-1/2}, \qquad \int_0^\infty h_2(u) e^{-su}\,du = \frac{2\Gamma(3/2)}{\sqrt{\pi}\,(s+1)^{3/2}} = (s+1)^{-3/2}.$$
Differentiating $\phi(s)$ under the integral sign (justified by dominated convergence since $t p(t) e^{-st} \leq \frac{3}{2} t e^{-t} \in L^1([0,\infty))$) and using the convolution theorem for Laplace transforms, we obtain for all $s > 0$:
$$-\phi'(s) = \int_0^\infty t p(t) e^{-st}\,dt = \frac{3}{2} (s+4)^{-1/2} (s+1)^{-3/2}.$$
On the other hand, the function $\psi(s) = \sqrt{\frac{s+4}{s+1}} - 1$ satisfies
$$\psi'(s) = \frac{1}{2}\left(\frac{s+4}{s+1}\right)^{-1/2} \frac{-3}{(s+1)^2} = -\frac{3}{2} (s+4)^{-1/2} (s+1)^{-3/2} = \phi'(s).$$
Since $\lim_{s\to\infty} \phi(s) = 0$ (by dominated convergence, as $0 \leq p(t)e^{-st} \leq \frac{3}{2} e^{-t}$) and $\lim_{s\to\infty} \psi(s) = 0$, it follows that
$$\phi(s) = \sqrt{\frac{s+4}{s+1}} - 1 \quad \text{for all } s \geq 0.$$
In particular, $\int_0^\infty p(t)\,dt = \phi(0) = \sqrt{4} - 1 = 1$.

Now compute the Laplace transform of the continuous $L^1$ function $2p + p*p$: for all $s \geq 0$,
$$\int_0^\infty (2p(t) + (p*p)(t)) e^{-st}\,dt = 2\phi(s) + \phi(s)^2 = (\phi(s)+1)^2 - 1 = \frac{s+4}{s+1} - 1 = \frac{3}{s+1} = \int_0^\infty 3e^{-t} e^{-st}\,dt.$$
By uniqueness of the Laplace transform for continuous $L^1$ functions on $[0, \infty)$, we have
$$2p(t) + (p*p)(t) = 3e^{-t} \quad \text{for all } t \geq 0.$$

Finally, integrate the inequality $f(x) + f(y) + f(x+y) \leq 1$ against $p(x)p(y)\,dx\,dy$ over $[0, \infty)^2$. Since $f \geq 0$ and $p > 0$, Tonelli's theorem and $\int_0^\infty p(t)\,dt = 1$ yield
\begin{align*}
1 = \iint_{[0,\infty)^2} p(x)p(y)\,dx\,dy &\geq \iint_{[0,\infty)^2} \bigl(f(x) + f(y) + f(x+y)\bigr) p(x)p(y)\,dx\,dy \\
&= \int_0^\infty f(x)p(x)\,dx + \int_0^\infty f(y)p(y)\,dy + \int_0^\infty f(z)(p*p)(z)\,dz \\
&= \int_0^\infty f(t)\bigl(2p(t) + (p*p)(t)\bigr)\,dt = 3\int_0^\infty f(t)e^{-t}\,dt.
\end{align*}
Dividing by $3$ gives $\int_0^\infty f(x)e^{-x}\,dx \leq \frac{1}{3}$. $\blacksquare$

---

### Problem B3

**Statement.** Let $n$ be a positive integer, and let $F$ be a family of $n$ distinct nonempty subsets of $\{1, 2, \dots, n\}$ satisfying $|S \cap T| \leq \frac{7}{9} \cdot \frac{|S| \cdot |T|}{n}$ whenever $S, T \in F$ are distinct. Show that some set $S \in F$ has at most three elements.

**Proof.**
Suppose for the sake of contradiction that $|S| \geq 4$ for every $S \in F$.

For each $S \in F$, let $u_S \in \mathbb{R}^n$ be the normalized indicator vector of $S$:
$$(u_S)_i = \begin{cases} \frac{1}{|S|} & \text{if } i \in S, \\ 0 & \text{if } i \notin S. \end{cases}$$
Then for every $S \in F$, we have $\sum_{i=1}^n (u_S)_i = 1$ and $\|u_S\|^2 = \frac{1}{|S|}$. Moreover, for any distinct $S, T \in F$,
$$\langle u_S, u_T \rangle = \frac{|S \cap T|}{|S| \cdot |T|} \leq \frac{7}{9n}.$$

Set $w = \sum_{S \in F} u_S \in \mathbb{R}^n$. Then $\sum_{i=1}^n w_i = \sum_{S \in F} 1 = n$, so by the Cauchy–Schwarz inequality,
$$\|w\|^2 = \sum_{i=1}^n w_i^2 \geq \frac{1}{n}\left(\sum_{i=1}^n w_i\right)^2 = n.$$

On the other hand, let $k = |\{S \in F : |S| = 4\}|$. Every remaining set in $F$ has size at least $5$, so
$$n \leq \|w\|^2 = \sum_{S \in F} \|u_S\|^2 + \sum_{\substack{S, T \in F \\ S \neq T}} \langle u_S, u_T \rangle \leq \frac{k}{4} + \frac{n-k}{5} + n(n-1) \cdot \frac{7}{9n} = \frac{k}{20} + \frac{44}{45}n - \frac{7}{9}.$$
Rearranging gives
$$\frac{k}{20} \geq \frac{n}{45} + \frac{7}{9} \implies k \geq \frac{4}{9}n + \frac{140}{9}.$$

Since $k \leq n$, this implies
$$n \geq \frac{4}{9}n + \frac{140}{9} \implies \frac{5}{9}n \geq \frac{140}{9} \implies n \geq 28.$$

Now consider any two distinct sets $S, T \in F$ with $|S| = |T| = 4$. Since $n \geq 28$, we have
$$|S \cap T| \leq \frac{7}{9} \cdot \frac{4 \cdot 4}{n} = \frac{112}{9n} \leq \frac{112}{9 \cdot 28} = \frac{4}{9} < 1.$$
Because $|S \cap T|$ is a nonnegative integer, $|S \cap T| = 0$. Hence the $k$ sets of size $4$ in $F$ are pairwise disjoint subsets of $\{1, 2, \dots, n\}$, which forces $4k \leq n$, i.e., $k \leq \frac{n}{4}$.

Combining this with our lower bound on $k$ yields
$$\frac{n}{4} \geq k \geq \frac{4}{9}n + \frac{140}{9},$$
a contradiction since $n > 0$ and $\frac{1}{4} < \frac{4}{9}$. Therefore, some set $S \in F$ has at most three elements. $\blacksquare$

---

### Problem D3

**Statement.** Let $n \geq 2$ be a fixed integer. A game board with $n$ spaces, labeled $1, 2, \dots, n$, is constructed by randomly drawing arrows as follows: for each pair of spaces $i > j$, independently with probability $1/n$, an arrow is drawn from $i$ to $j$, and no other arrows are drawn. A token starts on space $n$, and two players alternate moving along arrows; a player with no legal move loses. Prove that the probability that the first player has a winning strategy is at most $1/2$.

**Proof.**
Since every arrow goes from a larger label to a smaller label, the game is finite and acyclic, so every space $k \in \{1, \dots, n\}$ is uniquely classified as either a $P$-position (the player to move loses, i.e., the second player has a winning strategy from $k$) or an $N$-position (the first player has a winning strategy from $k$). Specifically:
- Space $1$ has no outgoing arrows, so it is always a $P$-position.
- For $k \geq 2$, space $k$ is a $P$-position if and only if there is no arrow from $k$ to any $P$-position $j < k$.

Let $q = 1 - \frac{1}{n} = \frac{n-1}{n}$. For each $k \in \{1, \dots, n\}$, let $X_k$ be the number of $P$-positions in $\{1, \dots, k\}$. Then $X_1 = 1$.

For any $1 \leq k \leq n-1$, the arrows leaving space $k+1$ are independent of all arrows among $\{1, \dots, k\}$, and thus independent of the set of $P$-positions in $\{1, \dots, k\}$. Conditioned on $X_k = m$:
- With probability $q^m$, there is no arrow from $k+1$ to any of the $m$ $P$-positions in $\{1, \dots, k\}$, so $k+1$ is a $P$-position and $X_{k+1} = m + 1$.
- With probability $1 - q^m$, space $k+1$ is an $N$-position and $X_{k+1} = m$.

Therefore,
$$\mathbb{E}\bigl[q^{-X_{k+1}} \mid X_k = m\bigr] = q^m \cdot q^{-(m+1)} + (1 - q^m) \cdot q^{-m} = q^{-1} + q^{-m} - 1 = q^{-m} + (q^{-1} - 1).$$
Taking expectations over $X_k$ gives
$$\mathbb{E}[q^{-X_{k+1}}] = \mathbb{E}[q^{-X_k}] + (q^{-1} - 1).$$
Since $\mathbb{E}[q^{-X_1}] = q^{-1} = 1 + (q^{-1} - 1)$, induction on $k$ yields
$$\mathbb{E}[q^{-X_k}] = 1 + k(q^{-1} - 1) \quad \text{for all } 1 \leq k \leq n-1.$$
Since $q^{-1} - 1 = \frac{n}{n-1} - 1 = \frac{1}{n-1}$, setting $k = n - 1$ gives
$$\mathbb{E}[q^{-X_{n-1}}] = 1 + (n-1)\cdot \frac{1}{n-1} = 2.$$

Now, the probability that the second player has a winning strategy (i.e., space $n$ is a $P$-position) is
$$\mathbb{P}(n \text{ is a } P\text{-position}) = \mathbb{E}\bigl[\mathbb{P}(n \text{ is a } P\text{-position} \mid X_{n-1})\bigr] = \mathbb{E}[q^{X_{n-1}}].$$
By the Cauchy–Schwarz inequality (or Jensen's inequality applied to the convex function $x \mapsto 1/x$ on $(0, \infty)$),
$$\mathbb{E}[q^{X_{n-1}}] \cdot \mathbb{E}[q^{-X_{n-1}}] \geq \Bigl(\mathbb{E}\bigl[q^{X_{n-1}/2} \cdot q^{-X_{n-1}/2}\bigr]\Bigr)^2 = 1,$$
so
$$\mathbb{P}(n \text{ is a } P\text{-position}) = \mathbb{E}[q^{X_{n-1}}] \geq \frac{1}{\mathbb{E}[q^{-X_{n-1}}]} = \frac{1}{2}.$$
Hence the probability that the first player has a winning strategy is $1 - \mathbb{P}(n \text{ is a } P\text{-position}) \leq \frac{1}{2}$. $\blacksquare$
