## Problem 1

**Proof.** Let \(X\) and \(Y\) be independent exponential random variables with density \(e^{-x}\) on \([0,\infty)\).

The key observation is that \(|X-Y|\) has the same distribution as \(X\) and \(Y\). Indeed, for every \(t\geq 0\),
\[
\begin{aligned}
\Pr(|X-Y|>t)
&=2\Pr(X>Y+t)\\
&=2\int_0^\infty e^{-(y+t)}e^{-y}\,dy\\
&=e^{-t}.
\end{aligned}
\]

Now apply the given inequality with
\[
x=\min(X,Y),\qquad y=|X-Y|.
\]
Since \(x+y=\max(X,Y)\), we obtain
\[
f(X)+f(Y)+f(|X-Y|)\leq 1.
\]

Taking expectations and using the fact that all three random variables have the same distribution gives
\[
3\int_0^\infty f(x)e^{-x}\,dx\leq 1.
\]
Consequently,
\[
\boxed{\displaystyle \int_0^\infty f(x)e^{-x}\,dx\leq\frac13.}
\]
\(\square\)

The bound is sharp, as witnessed by \(f(x)\equiv 1/3\).

---

## Problem 2

**Proof.** Suppose, for the sake of contradiction, that every member of \(F\) has at least four elements.

For each \(i\in\{1,\ldots,n\}\), define
\[
a_i=\sum_{\substack{S\in F\\i\in S}}\frac1{|S|}.
\]
By double counting,
\[
\sum_{i=1}^n a_i
=\sum_{S\in F}\frac{|S|}{|S|}
=n.
\]
Thus, by the Cauchy–Schwarz inequality,
\[
\sum_{i=1}^n a_i^2
\geq \frac1n\left(\sum_{i=1}^n a_i\right)^2
=n.
\]

On the other hand, expanding the squares and applying the given intersection bound yields
\[
\begin{aligned}
\sum_{i=1}^n a_i^2
&=\sum_{S,T\in F}
\frac{|S\cap T|}{|S||T|}\\
&=\sum_{S\in F}\frac1{|S|}
+\sum_{\substack{S,T\in F\\S\ne T}}
\frac{|S\cap T|}{|S||T|}\\
&\leq\sum_{S\in F}\frac1{|S|}
+n(n-1)\frac7{9n}.
\end{aligned}
\]
Combining these inequalities gives
\[
\boxed{\displaystyle
\sum_{S\in F}\frac1{|S|}\geq\frac{2n+7}{9}.}
\tag{1}
\]

Since every set has at least four elements, we immediately obtain
\[
\frac n4\geq\frac{2n+7}{9},
\]
which implies \(n\geq 28\).

**Now consider the sets of size exactly four.** Let \(m\) denote their number. For any two distinct such sets \(S,T\),
\[
|S\cap T|
\leq\frac79\frac{16}{n}
=\frac{112}{9n}
\leq\frac49<1.
\]
As the intersection size is an integer, these sets must be pairwise disjoint. Therefore
\[
4m\leq n.
\]

Every remaining set has at least five elements. It follows that
\[
\begin{aligned}
\sum_{S\in F}\frac1{|S|}
&\leq\frac m4+\frac{n-m}{5}\\
&=\frac n5+\frac m{20}\\
&\leq\frac n5+\frac n{80}\\
&=\frac{17n}{80}.
\end{aligned}
\]
But
\[
\frac{17n}{80}<\frac{2n}{9}<\frac{2n+7}{9},
\]
contradicting (1).

Hence some \(S\in F\) satisfies
\[
\boxed{|S|\leq 3.}
\]
\(\square\)

---

## Problem 3

**Proof.** Call a space *winning* if the player whose turn begins there has a winning strategy, and *losing* otherwise.

Since every arrow points to a smaller label, the status of each space can be determined successively in increasing order. A space is winning precisely when it has an arrow to at least one losing space.

Write
\[
q=1-\frac1n,
\]
and let \(L_k\) be the number of losing spaces among \(1,\ldots,k\), with \(L_0=0\).

Suppose we have revealed all arrows among the first \(k\) spaces. If \(L_k=\ell\), then space \(k+1\) is losing exactly when none of its arrows point to those \(\ell\) losing spaces.

By independence, the conditional probability of this event is \(q^\ell\). Thus
\[
L_{k+1}=
\begin{cases}
\ell+1 &\text{with probability }q^\ell,\\
\ell &\text{with probability }1-q^\ell.
\end{cases}
\]

**The key is to examine \(q^{-L_k}\).** Its conditional expectation satisfies
\[
\begin{aligned}
\mathbb E[q^{-L_{k+1}}\mid L_k=\ell]
&=q^\ell q^{-(\ell+1)}
 +(1-q^\ell)q^{-\ell}\\
&=q^{-\ell}+q^{-1}-1\\
&=q^{-\ell}+\frac1{n-1}.
\end{aligned}
\]
Taking expectations gives the simple recurrence
\[
\mathbb E[q^{-L_{k+1}}]
=\mathbb E[q^{-L_k}]+\frac1{n-1}.
\]
Since \(L_0=0\), induction yields
\[
\mathbb E[q^{-L_k}]=1+\frac{k}{n-1}.
\]
In particular,
\[
\boxed{\mathbb E[q^{-L_{n-1}}]=2.}
\tag{2}
\]

Now the probability that the starting space \(n\) is losing is
\[
\Pr(n\text{ is losing})
=\mathbb E[q^{L_{n-1}}].
\]

By the Cauchy–Schwarz inequality,
\[
\begin{aligned}
1
&=\left(
\mathbb E\left[
q^{L_{n-1}/2}q^{-L_{n-1}/2}
\right]\right)^2\\
&\leq
\mathbb E[q^{L_{n-1}}]\,
\mathbb E[q^{-L_{n-1}}]\\
&=2\mathbb E[q^{L_{n-1}}],
\end{aligned}
\]
where the last equality follows from (2).

Therefore
\[
\Pr(n\text{ is losing})\geq\frac12.
\]
Taking complements, we conclude that
\[
\boxed{\Pr(\text{the first player has a winning strategy})
\leq\frac12.}
\]
\(\square\)