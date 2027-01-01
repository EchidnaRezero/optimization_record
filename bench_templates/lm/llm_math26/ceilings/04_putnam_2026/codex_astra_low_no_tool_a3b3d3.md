All three problems admit short proofs. The key ideas are an exponential distribution identity for A3, double counting for B3, and an exact expectation recurrence for D3.

## Problem 1 (A3)

**Proof.** Let \(X,Y\) be independent exponential random variables with density \(e^{-x}\) on \([0,\infty)\).

Applying the given inequality to \(\min(X,Y)\) and \(|X-Y|\), whose sum is \(\max(X,Y)\), gives
\[
f(X)+f(Y)+f(|X-Y|)\le 1.
\]

We claim that \(|X-Y|\) has the same distribution as \(X\) and \(Y\). Indeed, for every \(t\ge 0\), independence and symmetry give
\[
\begin{aligned}
\Pr(|X-Y|>t)
&=2\Pr(X>Y+t)\\
&=2\int_0^\infty e^{-(y+t)}e^{-y}\,dy\\
&=2e^{-t}\int_0^\infty e^{-2y}\,dy\\
&=e^{-t}.
\end{aligned}
\]
This proves the claim.

Since \(f\) is nonnegative, the given inequality also implies that \(f\le 1\), so all the expectations below exist. Taking expectations yields
\[
\begin{aligned}
1
&\ge \mathbb E[f(X)+f(Y)+f(|X-Y|)]\\
&=3\mathbb E[f(X)]\\
&=3\int_0^\infty f(x)e^{-x}\,dx.
\end{aligned}
\]
Consequently,
\[
\boxed{\displaystyle \int_0^\infty f(x)e^{-x}\,dx\le \frac13.}
\]
Equality is attained by \(f(x)=1/3\). \(\square\)

## Problem 2 (B3)

**Proof.** Suppose, for a contradiction, that every member of \(F\) has at least four elements.

Write
\[
F=\{S_1,\ldots,S_n\},\qquad s_i=|S_i|.
\]

For each \(k\in\{1,\ldots,n\}\), define
\[
a_k=\sum_{\substack{1\le i\le n\\k\in S_i}}\frac1{s_i}.
\]
Each set contributes a total weight of \(1\), so
\[
\sum_{k=1}^n a_k
=\sum_{i=1}^n\frac{|S_i|}{s_i}=n.
\]
By the Cauchy–Schwarz inequality,
\[
\sum_{k=1}^n a_k^2
\ge \frac1n\left(\sum_{k=1}^n a_k\right)^2=n.
\]

On the other hand, expanding the squares and applying the intersection hypothesis gives
\[
\begin{aligned}
\sum_{k=1}^n a_k^2
&=\sum_{i,j=1}^n\frac{|S_i\cap S_j|}{s_i s_j}\\
&=\sum_{i=1}^n\frac1{s_i}
+\sum_{i\ne j}\frac{|S_i\cap S_j|}{s_i s_j}\\
&\le \sum_{i=1}^n\frac1{s_i}
+\frac{7}{9n}n(n-1).
\end{aligned}
\]
Combining these inequalities, we obtain
\[
\boxed{\displaystyle
\sum_{i=1}^n\frac1{s_i}\ge \frac{2n+7}{9}.}
\tag{1}
\]

We now derive a contradictory upper bound.

Since every \(s_i\ge4\), inequality (1) implies
\[
\frac n4\ge\frac{2n+7}{9},
\]
which simplifies to
\[
n\ge28.
\]

Let \(m\) denote the number of sets of size exactly four. For any two distinct such sets \(S_i,S_j\), we have
\[
|S_i\cap S_j|
\le\frac79\frac{16}{n}
=\frac{112}{9n}
\le\frac49<1.
\]
Because intersection sizes are integers, these sets are pairwise disjoint. Therefore
\[
4m\le n.
\]

Every remaining set has at least five elements. Hence
\[
\begin{aligned}
\sum_{i=1}^n\frac1{s_i}
&\le\frac m4+\frac{n-m}{5}\\
&=\frac n5+\frac m{20}\\
&\le\frac n5+\frac n{80}\\
&=\frac{17n}{80}.
\end{aligned}
\]
But
\[
\frac{17n}{80}<\frac{2n}{9}<\frac{2n+7}{9},
\]
contradicting (1).

Thus some member of \(F\) must have at most three elements. \(\square\)

## Problem 3 (D3)

**Proof.** Call a space *winning* if the player whose turn it is can force a win from that space, and *losing* otherwise.

Since every arrow points toward a smaller label, these classifications can be determined successively from space \(1\) through space \(n\). A space is losing precisely when it has no arrow to any losing space with a smaller label.

Set
\[
q=1-\frac1n,
\]
and let \(L_k\) be the number of losing spaces among \(1,\ldots,k\), with \(L_0=0\).

Conditional on the board formed by the first \(k\) spaces, the arrows from space \(k+1\) are independent of everything revealed so far. Consequently,
\[
\Pr(k+1\text{ is losing}\mid L_k)=q^{L_k}.
\]
Thus, conditional on \(L_k\),
\[
L_{k+1}=
\begin{cases}
L_k+1,&\text{with probability }q^{L_k},\\
L_k,&\text{with probability }1-q^{L_k}.
\end{cases}
\]

The key observation is that **\(q^{-L_k}\) has a constant expected increment**. Indeed,
\[
\begin{aligned}
\mathbb E[q^{-L_{k+1}}\mid L_k]
&=q^{L_k}q^{-(L_k+1)}
 +(1-q^{L_k})q^{-L_k}\\
&=q^{-1}+q^{-L_k}-1\\
&=q^{-L_k}+\frac1{n-1}.
\end{aligned}
\]
Taking expectations gives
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
\]

Now the probability that the starting space \(n\) is losing equals
\[
\Pr(n\text{ is losing})
=\mathbb E[q^{L_{n-1}}].
\]
By the Cauchy–Schwarz inequality,
\[
\mathbb E[q^{L_{n-1}}]\,
\mathbb E[q^{-L_{n-1}}]
\ge
\left(\mathbb E[1]\right)^2=1.
\]
It follows that
\[
\Pr(n\text{ is losing})
\ge\frac1{\mathbb E[q^{-L_{n-1}}]}
=\frac12.
\]

Therefore,
\[
\boxed{\Pr(\text{the first player has a winning strategy})
\le\frac12.}
\]
This completes the proof. \(\square\)