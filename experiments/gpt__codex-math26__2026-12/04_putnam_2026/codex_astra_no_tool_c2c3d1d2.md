## C2

**Proof.** The key observation is that the functions with larger exponents oscillate sufficiently rapidly to satisfy additional constraints while preserving those already imposed.

Choose open intervals
\[
I_i=(a_i,b_i)\subset(-1,1),\qquad 1\le i\le n,
\]
such that
\[
b_i<a_{i+1}\qquad(1\le i<n).
\]
It suffices to find \(x>0\) for which
\[
\sin(e^{r_i x})\in I_i\qquad(1\le i\le n).
\]

Let \(\pi\) be a permutation satisfying
\[
r_{\pi(1)}<r_{\pi(2)}<\cdots<r_{\pi(n)},
\]
and write
\[
\lambda_j=r_{\pi(j)}.
\]

For each \(j\), choose a nondegenerate closed interval
\[
[\alpha_j,\beta_j]\subset(0,2\pi)
\]
such that
\[
\sin t\in I_{\pi(j)}
\quad\text{whenever}\quad
t\in[\alpha_j,\beta_j].
\]
By periodicity, the same holds on every translate of this interval by an integer multiple of \(2\pi\).

We will construct nested closed intervals
\[
J_1\supseteq J_2\supseteq\cdots\supseteq J_n
\]
such that
\[
e^{\lambda_j x}\in
[2\pi m_j+\alpha_j,\,2\pi m_j+\beta_j]
\qquad(x\in J_j)
\]
for suitable positive integers \(m_j\).

For \(j<n\), put
\[
p_j=\frac{\lambda_{j+1}}{\lambda_j}>1.
\]
By the mean value theorem,
\[
(2\pi m+\beta_j)^{p_j}
-(2\pi m+\alpha_j)^{p_j}
\longrightarrow\infty
\qquad(m\to\infty).
\]
Consequently, there exists a common integer \(M\) such that for every \(j<n\) and every \(m\ge M\), this difference exceeds \(4\pi\). Increase \(M\), if necessary, so that
\[
(2\pi m+\alpha_j)^{p_j}>2\pi M
\qquad(m\ge M,\ j<n).
\]

Start with \(m_1=M\) and define
\[
J_1=
\left[
\frac{\log(2\pi m_1+\alpha_1)}{\lambda_1},
\frac{\log(2\pi m_1+\beta_1)}{\lambda_1}
\right].
\]

Suppose \(J_j\) has been constructed in this form with \(m_j\ge M\). As \(x\) ranges over \(J_j\), the quantity \(e^{\lambda_{j+1}x}\) ranges over
\[
\left[
(2\pi m_j+\alpha_j)^{p_j},
(2\pi m_j+\beta_j)^{p_j}
\right].
\]
This interval has length greater than \(4\pi\), so it contains an entire interval of the form
\[
[2\pi m_{j+1}+\alpha_{j+1},
 2\pi m_{j+1}+\beta_{j+1}]
\]
with \(m_{j+1}\ge M\).

Taking its inverse image under \(x\mapsto e^{\lambda_{j+1}x}\) gives the desired interval \(J_{j+1}\subseteq J_j\).

The construction therefore succeeds through \(J_n\). Every \(x\in J_n\) is positive and satisfies all \(n\) constraints simultaneously. Hence
\[
\boxed{\sin(e^{r_1x})<\sin(e^{r_2x})<\cdots<\sin(e^{r_nx}).}
\]
\(\square\)

---

## C3

**Proof.** We first establish that a monochromatic connected component must meet all three sides of the large triangle.

### Step 1. A monochromatic component meeting all three sides

Denote the three corners by \(A,B,C\), and their opposite sides by \(a,b,c\), respectively.

Assume for contradiction that every monochromatic connected component misses at least one of the three sides.

Assign each component a label from \(\{A,B,C\}\) according to a side it misses. For example, a component missing side \(a\) may be assigned label \(A\). Give every vertex in that component the chosen label.

This labeling satisfies the boundary conditions of Sperner's lemma.

- A vertex on side \(a\) cannot receive label \(A\).
- A vertex on side \(b\) cannot receive label \(B\).
- A vertex on side \(c\) cannot receive label \(C\).

In particular, each corner receives its own label.

Sperner's lemma therefore guarantees a small triangle whose three vertices have distinct labels.

However, at least two of its vertices have the same color. Since those vertices are adjacent, they belong to the same monochromatic component and must have the same label. This is a contradiction.

Thus there exists a monochromatic connected component \(H\) meeting all three sides.

### Step 2. Extracting a sufficiently long simple path

Choose vertices
\[
P_a\in H\cap a,\qquad
P_b\in H\cap b,\qquad
P_c\in H\cap c.
\]

Take a spanning tree of \(H\), and within it consider the minimal subtree connecting these three vertices.

There is a vertex \(O\) at which the three paths to \(P_a,P_b,P_c\) branch. These paths are internally disjoint, and one or more may have length zero.

Let their respective lengths in edges be \(u,v,w\).

Assign to each grid vertex \(P\) its three integer barycentric coordinates
\[
(d_a(P),d_b(P),d_c(P)),
\]
where \(d_a(P)\) counts the number of grid layers between \(P\) and side \(a\), and similarly for the other two sides.

These coordinates satisfy
\[
d_a(P)+d_b(P)+d_c(P)=n.
\]
Moreover, traversing a single grid edge changes each coordinate by at most one.

Since \(P_a\) lies on side \(a\), we have
\[
u\ge d_a(O).
\]
Similarly,
\[
v\ge d_b(O),\qquad w\ge d_c(O).
\]
Adding gives
\[
u+v+w\ge n.
\]

The three paths between pairs of the selected vertices have lengths
\[
u+v,\qquad v+w,\qquad w+u.
\]
Their average is
\[
\frac{2(u+v+w)}3\ge\frac{2n}{3}.
\]
Consequently, at least one of them has at least
\[
\left\lceil\frac{2n}{3}\right\rceil
\]
edges.

Because this path lies in a tree, it never repeats a vertex. All its vertices belong to the same monochromatic component.

It therefore contains at least
\[
\boxed{\left\lceil\frac{2n}{3}\right\rceil+1}
\]
vertices of the same color. Taking an initial segment if necessary gives exactly the required number. \(\square\)

---

## D1

**Answer.**
\[
\boxed{1}
\]

**Proof.** Let
\[
x_i=s_1+s_2+\cdots+s_i
\]
be the horizontal coordinate of the right edge of \(Q_i\).

The upper-right corner of \(Q_i\) is \((x_i,s_i)\). Since it lies on the hyperbola \(xy=1\),
\[
x_i s_i=1.
\]
Thus
\[
x_i=\frac1{s_i}.
\]

In particular, \(x_1=s_1\), so
\[
s_1^2=1,
\qquad s_1=1.
\]

The consecutive squares satisfy
\[
x_{i+1}-x_i=s_{i+1}.
\]
Substituting the preceding expressions gives
\[
\frac1{s_{i+1}}-\frac1{s_i}=s_{i+1}.
\]
Multiplication by \(s_i s_{i+1}\) yields the crucial identity
\[
\boxed{s_i s_{i+1}^2=s_i-s_{i+1}.}
\]

Therefore the partial sums telescope:
\[
\begin{aligned}
\sum_{i=1}^{N}s_i s_{i+1}^2
&=\sum_{i=1}^{N}(s_i-s_{i+1})\\
&=s_1-s_{N+1}\\
&=1-s_{N+1}.
\end{aligned}
\]

It remains to prove that \(s_i\to0\).

Since \(x_i\) is strictly increasing, \(s_i=1/x_i\) is strictly decreasing and positive. Hence \(s_i\) has a limit \(L\ge0\).

Taking limits in
\[
s_i-s_{i+1}=s_i s_{i+1}^2
\]
gives
\[
0=L^3,
\]
so \(L=0\).

It follows that the series converges and
\[
\boxed{\displaystyle
\sum_{i=1}^{\infty}s_i s_{i+1}^2=1.}
\]
\(\square\)

---

## D2

**Proof.** We will prove the stronger statement
\[
\boxed{d=2^{v_2(k)+1}},
\]
where \(v_2(k)\) denotes the exponent of \(2\) in the prime factorization of \(k\).

Write
\[
k=2^a m,\qquad m\text{ odd}.
\]

### Step 1. Express the representation numbers as coefficients

Consider the formal power series
\[
\Theta(q)=\sum_{j\in\mathbb Z}q^{j^2}
=1+2\sum_{j=1}^{\infty}q^{j^2}.
\]
By multiplication of formal power series,
\[
\Theta(q)^k
=\sum_{(x_1,\ldots,x_k)\in\mathbb Z^k}
q^{x_1^2+\cdots+x_k^2}
=1+\sum_{n=1}^{\infty}S_k(n)q^n.
\]

Thus a positive integer \(D\) divides every \(S_k(n)\), \(n\ge1\), precisely when
\[
\Theta(q)^k\equiv1\pmod D
\]
coefficientwise.

### Step 2. Prove that \(2^{a+1}\mid d\)

We use the elementary observation that for any integer-coefficient formal power series \(F(q)\) and any \(b\ge1\),
\[
F(q)\equiv1\pmod{2^b}
\quad\Longrightarrow\quad
F(q)^2\equiv1\pmod{2^{b+1}}.
\]

Indeed, writing \(F(q)=1+2^bG(q)\), we obtain
\[
F(q)^2
=1+2^{b+1}G(q)+2^{2b}G(q)^2,
\]
and \(2b\ge b+1\).

Since
\[
\Theta(q)\equiv1\pmod2,
\]
repeated squaring gives
\[
\Theta(q)^{2^a}\equiv1\pmod{2^{a+1}}.
\]
Raising both sides to the \(m\)-th power yields
\[
\Theta(q)^k\equiv1\pmod{2^{a+1}}.
\]
Hence
\[
2^{a+1}\mid d.
\]

On the other hand, a representation of \(1\) has exactly one coordinate equal to \(1\) or \(-1\), with all other coordinates zero. Therefore
\[
S_k(1)=2k=2^{a+1}m.
\]
Since \(d\mid S_k(1)\), it follows that
\[
v_2(d)=a+1.
\]

### Step 3. Prove that \(d\) has no odd prime divisor

Suppose an odd prime \(p\) divides \(d\). Then
\[
\Theta(q)^k\equiv1\pmod p.
\]

Write
\[
k=p^b u,\qquad p\nmid u.
\]

Over the formal power series ring \(\mathbb F_p[[q]]\), the Frobenius identity gives
\[
\Theta(q)^{p^b}=\Theta(q^{p^b}).
\]
Consequently,
\[
\Theta(q)^k
\equiv\Theta(q^{p^b})^u\pmod p.
\]

But
\[
\Theta(q^{p^b})
=1+2q^{p^b}+2q^{4p^b}+\cdots.
\]
The coefficient of \(q^{p^b}\) in its \(u\)-th power is exactly \(2u\).

Since \(p\) is odd and \(p\nmid u\),
\[
2u\not\equiv0\pmod p.
\]
This contradicts
\[
\Theta(q)^k\equiv1\pmod p.
\]

Thus \(d\) has no odd prime divisor. Together with Step 2, this proves
\[
\boxed{d=2^{a+1}}.
\]

### Step 4. Deduce the requested divisibility

Let
\[
\sigma(k)=\sum_{t\mid k}t.
\]
Since \(k=2^a m\) with \(m\) odd, every positive divisor of \(k\) has a unique expression \(2^j t\), where \(0\le j\le a\) and \(t\mid m\). Hence
\[
\begin{aligned}
\sigma(k)
&=\sum_{j=0}^{a}\sum_{t\mid m}2^j t\\
&=(1+2+\cdots+2^a)\sigma(m)\\
&=(2^{a+1}-1)\sigma(m)\\
&=(d-1)\sigma(m).
\end{aligned}
\]

Therefore
\[
\boxed{d-1\mid\sum_{t\mid k}t.}
\]
\(\square\)