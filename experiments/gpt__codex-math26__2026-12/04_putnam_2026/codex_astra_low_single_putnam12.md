## Final answers

| Problem | Answer |
|---|---|
| A1 | \(\boxed{675}\) |
| A2 | \(\boxed{2026}\) |
| A3 | The inequality holds, with sharp constant \(1/3\). |
| B1 | \(\boxed{n\equiv 2\pmod 4}\) |
| B2 | \(\boxed{r=s\text{ or }s=1}\) |
| B3 | Some member has cardinality at most \(3\). |
| C1 | \(\boxed{17751}\) |
| C2 | Such an \(x\) always exists. |
| C3 | The stated monochromatic path always exists. |
| D1 | \(\boxed{1}\) |
| D2 | In fact, \(\boxed{d=2^{v_2(k)+1}}\). |
| D3 | The probability is at most \(\boxed{1/2}\). |

All proofs below use only mathematical reasoning.

---

## A1

Every element of \(S\) is congruent to \(1\pmod 3\), since
\[
(3a-1)(3b-1)\equiv(-1)(-1)\equiv1\pmod3.
\]
Consequently, every difference of two elements of \(S\) is divisible by \(3\).

Conversely, let \(m\) be any positive integer. We seek positive integers \(a,b\) satisfying
\[
2(3a-1)-5(3b-1)=3m.
\]
This is equivalent to
\[
2a-5b=m-1.
\]

Choose a sufficiently large positive integer \(b\) such that \(b\equiv m-1\pmod2\). Then
\[
a=\frac{m-1+5b}{2}
\]
is a positive integer.

Both \(2(3a-1)\) and \(5(3b-1)\) belong to \(S\), so every positive multiple of \(3\) is attainable.

Thus the answer is
\[
\boxed{\left\lfloor\frac{2026}{3}\right\rfloor=675}.
\]

---

## A2

Let
\[
P=\{i:x_i>0\},\qquad N=\{i:x_i<0\}.
\]

The first equation implies that both sets are nonempty and
\[
\sum_{i\in P}x_i=\sum_{i\in N}(-x_i)=M>0.
\]

The second equation becomes
\[
\sum_{i\in P}i\frac{x_i}{M}
=
\sum_{i\in N}i\frac{-x_i}{M}.
\]

Thus the indices in \(P\) and \(N\) must admit equal weighted averages, with every weight strictly positive.

For a nonempty finite set \(T\subset\mathbb R\), its possible weighted averages with strictly positive weights are precisely
\[
I(T)=
\begin{cases}
(\min T,\max T),&|T|\ge2,\\
\{t\},&T=\{t\}.
\end{cases}
\]
Indeed, any interior point can be obtained by assigning sufficiently small positive weights to the nonextreme elements and distributing the remaining weight between the two extremes.

Therefore, a sign pattern is attainable exactly when
\[
I(P)\cap I(N)\ne\varnothing.
\]

Because \(P\) and \(N\) partition the distinct integers \(1,\ldots,11\), these intervals fail to intersect precisely when all indices of one sign precede all indices of the other sign. This includes the singleton cases.

Hence the impossible patterns are:

- The two constant sign patterns.
- The patterns having exactly one sign change, with \(10\) possible change positions and \(2\) possible initial signs.

There are consequently \(2+20=22\) impossible patterns.

Since there are \(2^{11}\) sign patterns altogether, the answer is
\[
\boxed{2^{11}-22=2026}.
\]

---

## A3

Let \(X,Y\) be independent exponential random variables with density \(e^{-t}\) on \([0,\infty)\).

Apply the hypothesis to
\[
x=\min(X,Y),\qquad y=|X-Y|.
\]
Since their sum is \(\max(X,Y)\), we obtain
\[
f(X)+f(Y)+f(|X-Y|)\le1.
\]

The key observation is that \(|X-Y|\) has the same distribution as \(X\). Indeed, for \(t\ge0\),
\[
\begin{aligned}
\Pr(|X-Y|>t)
&=2\Pr(X>Y+t)\\
&=2\int_0^\infty e^{-(y+t)}e^{-y}\,dy\\
&=e^{-t}.
\end{aligned}
\]

Also, the hypothesis and nonnegativity imply \(0\le f\le1\), so all expectations exist.

Taking expectations gives
\[
3\mathbb E[f(X)]\le1.
\]
Therefore
\[
\boxed{\int_0^\infty f(x)e^{-x}\,dx\le\frac13}.
\]

Equality is attained by the constant function \(f(x)=1/3\), so the bound is sharp.

---

## B1

Let \(H\) denote the number of heads.

For every integer \(h\),
\[
\mathbf1_{4\mid h}
=\frac14\left(1+i^h+(-1)^h+(-i)^h\right).
\]

Since \(H\) has the binomial distribution with parameters \(n\) and \(1/2\),
\[
\mathbb E[z^H]=\left(\frac{1+z}{2}\right)^n.
\]

For \(n\ge1\), it follows that
\[
\begin{aligned}
P_n
&=\frac14\left[
1+\left(\frac{1+i}{2}\right)^n
+\left(\frac{1-i}{2}\right)^n
\right]\\
&=\frac14\left[
1+2^{1-n/2}\cos\left(\frac{n\pi}{4}\right)
\right].
\end{aligned}
\]

Thus
\[
P_n=\frac14
\iff
\cos\left(\frac{n\pi}{4}\right)=0.
\]

This occurs precisely when \(n=4j+2\) for some nonnegative integer \(j\).

Hence
\[
\boxed{n\equiv2\pmod4}.
\]

---

## B2

Expanding the recurrences gives
\[
a_n=\sum_{j=0}^{n-1}r^{2j},
\qquad
b_n=\sum_{j=0}^{n-1}(rs)^j.
\]

### Necessity

Suppose \(b_n\mid a_n\) for some \(n\ge2\).

If \(r<s\), then \(r^2<rs\), so
\[
0<a_n<b_n,
\]
which is impossible.

We may therefore assume \(r\ge s\).

The case \(r=s\) is immediate. Suppose henceforth that \(r>s\).

Since
\[
(r^2-1)a_n=r^{2n}-1,
\]
we have
\[
r^{2n}\equiv1\pmod{b_n}.
\]

Similarly,
\[
(rs)^n\equiv1\pmod{b_n}.
\]
Squaring the latter congruence yields
\[
r^{2n}s^{2n}\equiv1\pmod{b_n}.
\]
Consequently,
\[
s^{2n}\equiv1\pmod{b_n}.
\]

If \(s>1\), this implies
\[
b_n\le s^{2n}-1.
\]

We can obtain a stronger restriction by using the original divisibility. Multiplying \(a_n\) by \(s^{2n-2}\), we get
\[
\begin{aligned}
s^{2n-2}a_n
&=\sum_{j=0}^{n-1}r^{2j}s^{2n-2}\\
&=\sum_{j=0}^{n-1}(rs)^{2j}s^{2(n-1-j)}.
\end{aligned}
\]

A more direct way to finish is to factor the congruences above. Since \((rs)^n\equiv1\) and \(r^{2n}\equiv1\), we obtain
\[
r^n\equiv s^n\pmod{b_n}.
\]
Indeed,
\[
r^n-s^n\equiv r^n-r^{2n}s^n
=r^n(1-(rs)^n)\equiv0.
\]

Therefore \(b_n\) divides both \(r^n-s^n\) and \(s^{2n}-1\).

In particular, using
\[
(rs)^n-1=(rs-1)b_n,
\]
we see that
\[
\frac{r^n-s^n}{b_n}
=
\frac{(rs-1)(r^n-s^n)}{r^ns^n-1}
\]
is a positive integer. Denote it by \(t\).

Rearranging,
\[
t s^n
=rs-1-\frac{(rs-1)(s^{2n}-1)}{r^ns^n-1}.
\]

Since \(b_n\mid s^{2n}-1\), write
\[
u=\frac{s^{2n}-1}{b_n}.
\]
Then
\[
ts^n+u=rs-1.
\]

If \(s>1\), both \(t,u\) are positive. Consequently
\[
s^n<rs,
\]
so
\[
r>s^{n-1}.
\]

But now
\[
b_n>(rs)^{n-1}
>s^{n(n-1)}.
\]

For \(n\ge3\), we have \(n(n-1)\ge2n\), contradicting
\[
b_n\le s^{2n}-1.
\]

It remains to exclude \(n=2\). In this case
\[
rs+1\mid r^2+1.
\]
Multiplying by \(s^2\) and reducing modulo \(rs+1\) gives
\[
rs+1\mid s^2+1.
\]
This is impossible because \(r>s\) implies
\[
rs+1>s^2+1.
\]

Thus \(r>s\) forces \(s=1\).

### Sufficiency

If \(r=s\), then \(a_n=b_n\) for every \(n\).

If \(s=1\), choose \(n=3\). We have
\[
\begin{aligned}
a_3&=r^4+r^2+1\\
&=(r^2+r+1)(r^2-r+1),\\
b_3&=r^2+r+1.
\end{aligned}
\]
Hence \(b_3\mid a_3\).

The complete answer is
\[
\boxed{r=s\quad\text{or}\quad s=1}.
\]

---

## B3

Write
\[
F=\{S_1,\ldots,S_n\},\qquad s_i=|S_i|.
\]

For each \(i\), define a vector \(v_i\in\mathbb R^n\) by
\[
(v_i)_j=
\begin{cases}
1/s_i,&j\in S_i,\\
0,&j\notin S_i.
\end{cases}
\]

Then
\[
\|v_i\|^2=\frac1{s_i},
\qquad
\langle v_i,v_j\rangle\le\frac7{9n}
\quad(i\ne j).
\]

Every \(v_i\) has coordinate sum \(1\). Therefore \(v=\sum_i v_i\) has coordinate sum \(n\), and Cauchy–Schwarz gives
\[
\|v\|^2\ge n.
\]

On the other hand,
\[
\begin{aligned}
\|v\|^2
&=\sum_i\frac1{s_i}
+\sum_{i\ne j}\langle v_i,v_j\rangle\\
&\le\sum_i\frac1{s_i}+\frac{7(n-1)}9.
\end{aligned}
\]
Consequently,
\[
\boxed{\sum_{i=1}^n\frac1{s_i}\ge\frac{2n+7}{9}}.
\tag{1}
\]

Suppose for contradiction that every \(s_i\ge4\).

Then (1) implies
\[
\frac n4\ge\frac{2n+7}{9},
\]
so \(n\ge28\).

Let \(m\) denote the number of sets of size exactly \(4\). Every other set has size at least \(5\), so
\[
\frac{2n+7}{9}
\le\frac m4+\frac{n-m}{5}.
\]
Rearranging gives
\[
m\ge\frac{4n+140}{9}>\frac n4.
\tag{2}
\]

However, two distinct sets of size \(4\) satisfy
\[
|S_i\cap S_j|
\le\frac{112}{9n}<1,
\]
because \(n\ge28\).

Thus all the sets of size \(4\) are pairwise disjoint, forcing
\[
4m\le n.
\]
This contradicts (2).

Therefore
\[
\boxed{\text{some }S\in F\text{ satisfies }|S|\le3}.
\]

---

## C1

The relevant prime factorizations are
\[
\begin{aligned}
2!&=2,\\
3!&=2\cdot3,\\
4!&=2^3\cdot3,\\
5!&=2^3\cdot3\cdot5,\\
6!&=2^4\cdot3^2\cdot5.
\end{aligned}
\]

Equating the exponents of \(2,3,5\) to zero gives
\[
\begin{aligned}
a+b+3c+3d+4e&=0,\\
b+c+d+2e&=0,\\
d+e&=0.
\end{aligned}
\]

Solving,
\[
d=-e,\qquad b=-c-e,\qquad a=-2c.
\]

Thus the free variables are \(c,e\), subject to
\[
|c|\le50,\qquad |e|\le100,\qquad |c+e|\le100.
\]

For a fixed integer \(c\in[-50,50]\), the allowed integers \(e\) lie in
\[
[-100,100]\cap[-100-c,100-c].
\]
There are exactly \(201-|c|\) such integers.

Hence the required number is
\[
\begin{aligned}
\sum_{c=-50}^{50}(201-|c|)
&=101\cdot201-2\sum_{c=1}^{50}c\\
&=20301-2550\\
&=\boxed{17751}.
\end{aligned}
\]

---

## C2

We prove a stronger statement.

**Lemma.** Given distinct positive numbers \(r_1,\ldots,r_n\) and nonempty open intervals \(J_1,\ldots,J_n\subset(-1,1)\), there exist arbitrarily large \(x\) such that
\[
\sin(e^{r_i x})\in J_i
\qquad(1\le i\le n).
\]

**Proof.** Relabel the pairs \((r_i,J_i)\) so that
\[
0<r_1<r_2<\cdots<r_n.
\]

For each \(i\), choose a closed interval
\[
[\alpha_i,\beta_i]\subset(0,2\pi)
\]
of positive length on which \(\sin t\in J_i\).

For every sufficiently large integer \(m\), define
\[
I_{i,m}
=
\left[
\frac{\log(2\pi m+\alpha_i)}{r_i},
\frac{\log(2\pi m+\beta_i)}{r_i}
\right].
\]
Throughout \(I_{i,m}\), the \(i\)-th desired condition holds.

We claim that for each \(i<n\), every sufficiently far-right interval \(I_{i,m}\) contains some interval \(I_{i+1,\ell}\).

To see this, write \(I_{i,m}=[a,b]\) and put
\[
p=\frac{r_{i+1}}{r_i}>1.
\]
Under the increasing map \(x\mapsto e^{r_{i+1}x}\), its image has length
\[
(2\pi m+\beta_i)^p-(2\pi m+\alpha_i)^p.
\]
By the mean value theorem, this is at least
\[
p(\beta_i-\alpha_i)(2\pi m+\alpha_i)^{p-1},
\]
which tends to infinity as \(m\to\infty\).

Every sufficiently long interval contains a complete translate
\[
[2\pi\ell+\alpha_{i+1},\,2\pi\ell+\beta_{i+1}].
\]
Taking logarithms proves the claim.

Starting sufficiently far to the right, we can therefore construct nested intervals
\[
I_{1,m_1}\supseteq I_{2,m_2}
\supseteq\cdots\supseteq I_{n,m_n}.
\]

Every \(x\) in the final interval satisfies all the conditions simultaneously. The starting point can be arbitrarily large. \(\square\)

Now return to the original indexing. Choose open intervals \(J_i\subset(-1,1)\) satisfying
\[
\sup J_i<\inf J_{i+1}
\qquad(1\le i<n).
\]

Applying the lemma gives a positive real number \(x\) for which
\[
\boxed{\sin(e^{r_1x})<\sin(e^{r_2x})<\cdots<\sin(e^{r_nx})}.
\]

---

## C3

We first establish that some monochromatic connected component meets all three sides of the large triangle.

### Step 1. A component meeting all three sides

Label the three sides \(1,2,3\), with side \(i\) opposite corner \(i\).

Suppose no monochromatic connected component meets all three sides.

For every monochromatic connected component, choose a side it fails to meet and assign that side's label to every vertex in the component.

A vertex on side \(i\) cannot receive label \(i\). In particular, corner \(i\) must receive label \(i\).

These are precisely the boundary conditions for Sperner's lemma. Therefore some elementary triangle must have three distinct labels.

For completeness, this follows by counting edges whose endpoint labels are \(1,2\). Along the side connecting corners \(1\) and \(2\), the labels alternate between runs of \(1\)'s and \(2\)'s, with an odd number of changes. Neither other side contains a \(1,2\) edge. Counting these edges over all elementary triangles, interior edges contribute twice and boundary edges contribute an odd total. Some elementary triangle must therefore have an odd number of \(1,2\) edges, which is possible only when its three labels are distinct.

But an elementary triangle has three vertices and only two colors. Two of its vertices have the same color, and they are adjacent. They belong to the same monochromatic component and consequently have the same label.

This contradiction proves the claim.

### Step 2. Extracting a sufficiently long path

Choose a monochromatic component meeting all three sides and select vertices \(A,B,C\) in it, one on each side. These vertices need not be distinct.

Take a tree inside the component connecting \(A,B,C\), and remove unnecessary branches. The remaining tree consists of three paths from a common vertex \(O\) to \(A,B,C\), with disjoint interiors. Some paths may have length zero.

Let their lengths in edges be \(a,b,c\).

Use the standard integer triangular coordinates
\[
(u,v,w),\qquad u,v,w\ge0,\qquad u+v+w=n,
\]
where the three sides are respectively \(u=0,v=0,w=0\).

Every edge changes each coordinate by at most \(1\).

If \(O\) has coordinates \((u,v,w)\), then, after matching \(A,B,C\) with their respective sides,
\[
a\ge u,\qquad b\ge v,\qquad c\ge w.
\]
Consequently
\[
a+b+c\ge n.
\]

The three paths between pairs of selected vertices have lengths
\[
a+b,\qquad b+c,\qquad c+a.
\]
Their average is
\[
\frac{2(a+b+c)}3\ge\frac{2n}{3}.
\]

At least one of them therefore has at least
\[
\left\lceil\frac{2n}{3}\right\rceil
\]
edges.

Because it is a path in a tree, it visits no vertex twice. Its vertices all belong to the same monochromatic component.

Thus it contains at least
\[
\boxed{\left\lceil\frac{2n}{3}\right\rceil+1}
\]
vertices, as required.

---

## D1

Let \(x_i\) be the horizontal coordinate of the right edge of \(Q_i\), with \(x_0=0\).

From the configuration,
\[
x_i-x_{i-1}=s_i.
\]
Since the upper-right corner of \(Q_i\) lies on \(xy=1\),
\[
x_is_i=1.
\]
Thus
\[
x_i=\frac1{s_i}.
\]

In particular,
\[
s_1=1.
\]

For consecutive squares,
\[
\frac1{s_{i+1}}-\frac1{s_i}=s_{i+1}.
\]
Multiplying by \(s_is_{i+1}\) gives the crucial identity
\[
\boxed{s_i-s_{i+1}=s_is_{i+1}^2}.
\]

The sequence \(s_i\) is positive and decreasing, so it converges to some \(L\ge0\).

Taking limits in the identity yields
\[
0=L^3,
\]
and hence \(L=0\).

The series now telescopes:
\[
\begin{aligned}
\sum_{i=1}^N s_is_{i+1}^2
&=\sum_{i=1}^N(s_i-s_{i+1})\\
&=s_1-s_{N+1}\\
&=1-s_{N+1}.
\end{aligned}
\]

Letting \(N\to\infty\) proves convergence and gives
\[
\boxed{\sum_{i=1}^\infty s_is_{i+1}^2=1}.
\]

---

## D2

We determine the gcd exactly.

Write
\[
k=2^a m,\qquad m\text{ odd}.
\]

We will show that
\[
\boxed{d=2^{a+1}}.
\]

### Step 1. Every representation number is divisible by \(2^{a+1}\)

Work with formal power series over the integers. Define
\[
\Theta(q)=\sum_{j\in\mathbb Z}q^{j^2}
=1+2\sum_{j=1}^\infty q^{j^2}.
\]

By multiplication of formal power series,
\[
\Theta(q)^k
=1+\sum_{n=1}^\infty S_k(n)q^n.
\]

We use the elementary observation that if
\[
F(q)=1+2^tG(q),\qquad t\ge1,
\]
with integer coefficients, then
\[
F(q)^2
=1+2^{t+1}\bigl(G(q)+2^{t-1}G(q)^2\bigr).
\]

Thus each squaring increases the guaranteed power of \(2\) dividing every nonconstant coefficient by at least one.

Starting with \(\Theta(q)\equiv1\pmod2\) and squaring \(a\) times, we obtain
\[
\Theta(q)^{2^a}\equiv1\pmod{2^{a+1}}.
\]

Raising to the \(m\)-th power gives
\[
\Theta(q)^k\equiv1\pmod{2^{a+1}}.
\]
Hence
\[
2^{a+1}\mid d.
\]

Moreover,
\[
S_k(1)=2k=2^{a+1}m,
\]
so the exact power of \(2\) dividing \(d\) is \(2^{a+1}\).

### Step 2. No odd prime divides \(d\)

Suppose an odd prime \(p\) divides \(d\).

Then, as formal power series over \(\mathbb F_p\),
\[
\Theta(q)^k=1.
\]

Write \(k=p^b u\), where \(p\nmid u\).

By the Frobenius identity,
\[
\Theta(q)^{p^b}=\Theta(q^{p^b})
\quad\text{in }\mathbb F_p[[q]].
\]
Consequently
\[
\Theta(q^{p^b})^u=1.
\]

However,
\[
\Theta(q^{p^b})=1+2q^{p^b}+\text{terms of higher degree}.
\]
The coefficient of \(q^{p^b}\) in its \(u\)-th power is \(2u\), which is nonzero modulo \(p\).

This is a contradiction.

Therefore \(d\) has no odd prime divisor, proving
\[
d=2^{a+1}.
\]

### Step 3. The requested divisibility

Every positive divisor of \(k=2^am\) is uniquely of the form \(2^je\), where
\[
0\le j\le a,\qquad e\mid m.
\]

Therefore
\[
\begin{aligned}
\sum_{\ell\mid k}\ell
&=(1+2+\cdots+2^a)\sum_{e\mid m}e\\
&=(2^{a+1}-1)\sum_{e\mid m}e\\
&=(d-1)\sum_{e\mid m}e.
\end{aligned}
\]

It follows that
\[
\boxed{d-1\mid\sum_{\ell\mid k}\ell}.
\]

---

## D3

Call a position *losing* if the player whose turn it is has no winning strategy from that position. Otherwise call it *winning*.

Because every arrow points to a smaller label, the game always terminates. A position is losing exactly when none of its outgoing arrows leads to a losing position.

Set
\[
q=1-\frac1n=\frac{n-1}{n}.
\]

For \(0\le i\le n\), let \(L_i\) denote the number of losing positions among \(1,\ldots,i\), with \(L_0=0\).

### Step 1. The conditional probability

Suppose the arrows among positions \(1,\ldots,i\) have already been exposed.

Their winning and losing statuses are now determined.

The arrows originating at \(i+1\) are independent of this information. Position \(i+1\) is losing precisely when all arrows from it to the \(L_i\) losing positions are absent.

Therefore
\[
\Pr(i+1\text{ is losing}\mid L_i)=q^{L_i}.
\]

In particular, the probability that the initial position \(n\) is losing equals
\[
\mathbb E[q^{L_{n-1}}].
\tag{1}
\]

### Step 2. An exact expectation

Consider the random variable
\[
Z_i=q^{-L_i}.
\]

Conditionally on \(L_i\), the next value is
\[
Z_{i+1}=
\begin{cases}
q^{-L_i-1},&\text{with probability }q^{L_i},\\
q^{-L_i},&\text{with probability }1-q^{L_i}.
\end{cases}
\]

Consequently,
\[
\begin{aligned}
\mathbb E[Z_{i+1}\mid L_i]
&=q^{L_i}q^{-L_i-1}
 +(1-q^{L_i})q^{-L_i}\\
&=q^{-L_i}+q^{-1}-1\\
&=Z_i+\frac1{n-1}.
\end{aligned}
\]

Taking expectations and using \(Z_0=1\), we get
\[
\mathbb E[Z_i]=1+\frac{i}{n-1}.
\]

In particular,
\[
\boxed{\mathbb E[q^{-L_{n-1}}]=2}.
\tag{2}
\]

### Step 3. Bounding the winning probability

By Cauchy–Schwarz,
\[
\mathbb E[q^{L_{n-1}}]\,
\mathbb E[q^{-L_{n-1}}]\ge1.
\]

Combining this with (2) gives
\[
\mathbb E[q^{L_{n-1}}]\ge\frac12.
\]

By (1), the initial position is losing with probability at least \(1/2\).

Therefore
\[
\boxed{\Pr(\text{the first player has a winning strategy})\le\frac12}.
\]

Equality holds for \(n=2\). For every \(n\ge3\), the random variable \(L_{n-1}\) is nonconstant, so Cauchy–Schwarz is strict and the winning probability is strictly less than \(1/2\).