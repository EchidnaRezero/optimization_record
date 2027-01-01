## C2

**Proof.** Choose pairwise disjoint open intervals \(I_1,\ldots,I_n\) in \((-1,1)\) such that
\[
\sup I_i<\inf I_{i+1}\qquad(1\le i<n).
\]
It suffices to find \(x>0\) satisfying
\[
\sin(e^{r_i x})\in I_i\qquad(1\le i\le n).
\]

Let \(\pi\) be a permutation such that
\[
r_{\pi(1)}<r_{\pi(2)}<\cdots<r_{\pi(n)}.
\]
Write \(a_j=r_{\pi(j)}\). For each \(j\), choose a closed interval
\[
[u_j,v_j]\subset(0,2\pi),\qquad u_j<v_j,
\]
such that
\[
\sin t\in I_{\pi(j)}
\quad\text{whenever }t\in[u_j,v_j].
\]

For positive integers \(m\), define
\[
J_{j,m}=
\left[
\frac{\log(2\pi m+u_j)}{a_j},
\frac{\log(2\pi m+v_j)}{a_j}
\right].
\]
By periodicity, every \(x\in J_{j,m}\) satisfies the desired condition for index \(\pi(j)\).

We claim that, for each \(j<n\), every sufficiently far-out interval \(J_{j,m}\) contains some interval \(J_{j+1,\ell}\).

Indeed, put \(p=a_{j+1}/a_j>1\). The image of \(J_{j,m}\) under \(x\mapsto e^{a_{j+1}x}\) is
\[
[(2\pi m+u_j)^p,(2\pi m+v_j)^p].
\]
By the mean value theorem, its length is at least
\[
p(v_j-u_j)(2\pi m+u_j)^{p-1},
\]
which tends to infinity as \(m\to\infty\). Consequently, for sufficiently large \(m\), this image contains an entire interval
\[
[2\pi\ell+u_{j+1},2\pi\ell+v_{j+1}]
\]
for some positive integer \(\ell\). This proves the claim.

Since there are only finitely many indices, we may choose the first interval sufficiently far to the right that the claim can be applied successively, obtaining
\[
J_{1,m_1}\supseteq J_{2,m_2}\supseteq\cdots
\supseteq J_{n,m_n}.
\]
More explicitly, choose a common threshold \(X>0\) beyond which the claim holds for every \(j<n\), and begin with \(J_{1,m_1}\subset(X,\infty)\).

Any \(x\in J_{n,m_n}\) now satisfies all \(n\) conditions simultaneously. Hence
\[
\boxed{\sin(e^{r_1x})<\sin(e^{r_2x})<\cdots<\sin(e^{r_nx}).}
\]
\(\square\)

---

## C3

**Proof.** We first establish the following lemma.

**Lemma.** Some connected monochromatic component of the tiling meets all three sides of the large triangle.

**Proof of the lemma.** Denote the three sides by \(L_1,L_2,L_3\). Suppose, for contradiction, that every connected monochromatic component misses at least one side.

Assign to each component a label \(i\in\{1,2,3\}\) for which it misses \(L_i\), and give every vertex of that component the same label.

Every vertex on \(L_i\) has a label different from \(i\). In particular, the corner opposite \(L_i\) must have label \(i\). Thus the labeling satisfies the hypotheses of Sperner's lemma.

For completeness, the relevant conclusion follows by counting edges whose endpoint labels are \(1\) and \(2\).

On \(L_3\), every label is either \(1\) or \(2\), and the two endpoints have different labels. Hence the number of such edges on \(L_3\) is odd. Neither of the other two sides contains such an edge.

Counting incidences of these edges with small triangles, every interior edge is counted twice and every boundary edge once. The total is therefore odd. Some small triangle must have an odd number of edges with endpoint labels \(1\) and \(2\). This is possible only if its three labels are \(1,2,3\).

However, among the three vertices of this small triangle, two must have the same color. They are adjacent, so they belong to the same monochromatic component and must have the same label. This contradiction proves the lemma. \(\square\)

Now choose a monochromatic component meeting all three sides, and choose vertices \(A_i\) in that component with
\[
A_i\in L_i\qquad(i=1,2,3).
\]
The chosen vertices need not be distinct.

Take a tree in the component connecting these three vertices, and discard unnecessary branches. The resulting tree consists of three paths from a common vertex \(P\) to \(A_1,A_2,A_3\), pairwise disjoint except at \(P\). A path of length zero is allowed.

Let their lengths in edges be \(a,b,c\), respectively.

To bound their sum, assign to each tiling vertex its three nonnegative integer barycentric coordinates
\[
(i,j,k),\qquad i+j+k=n,
\]
where the three sides are given by \(i=0,j=0,k=0\), respectively.

Each step along a tiling edge increases one coordinate by \(1\), decreases another by \(1\), and leaves the third unchanged.

If \(P\) has coordinates \((i,j,k)\), reaching the three respective sides requires at least \(i,j,k\) steps. Consequently,
\[
a+b+c\ge i+j+k=n.
\]

The three paths joining pairs of the chosen vertices through \(P\) have lengths
\[
a+b,\qquad b+c,\qquad c+a.
\]
Their average is
\[
\frac{(a+b)+(b+c)+(c+a)}3
=\frac{2(a+b+c)}3
\ge\frac{2n}{3}.
\]
At least one of them therefore has length at least
\[
\left\lceil\frac{2n}{3}\right\rceil.
\]

Because this path lies in a tree, it never visits a vertex twice. All its vertices have the same color, and their number is at least
\[
\boxed{\left\lceil\frac{2n}{3}\right\rceil+1}.
\]
If necessary, truncate the path to obtain exactly this many vertices. \(\square\)

---

## D1

**Answer.**
\[
\boxed{\displaystyle\sum_{i=1}^{\infty}s_i s_{i+1}^2=1.}
\]

**Proof.** Let
\[
t_i=s_1+s_2+\cdots+s_i
\]
be the horizontal coordinate of the right edge of \(Q_i\).

The upper-right corner of \(Q_i\) is \((t_i,s_i)\). Since it lies on the hyperbola \(xy=1\),
\[
t_i s_i=1.
\]
In particular,
\[
s_1^2=1,
\]
so \(s_1=1\).

Furthermore,
\[
t_{i+1}-t_i=s_{i+1}.
\]
Substituting \(t_i=1/s_i\) gives
\[
\frac1{s_{i+1}}-\frac1{s_i}=s_{i+1}.
\]
Multiplying by \(s_i s_{i+1}\), we obtain the crucial identity
\[
\boxed{s_i-s_{i+1}=s_i s_{i+1}^2.}
\]

Since the right-hand side is positive, the sequence \((s_i)\) is strictly decreasing and bounded below by zero. It therefore converges to some \(L\ge0\).

Taking limits in the identity above yields
\[
L-L=L^3,
\]
and hence \(L=0\).

Finally, the partial sums telescope:
\[
\begin{aligned}
\sum_{i=1}^{N}s_i s_{i+1}^2
&=\sum_{i=1}^{N}(s_i-s_{i+1})\\
&=s_1-s_{N+1}\\
&=1-s_{N+1}.
\end{aligned}
\]
Letting \(N\to\infty\) proves both convergence and the claimed sum. \(\square\)

---

## D2

**Answer.** In fact, we have the stronger identity
\[
\boxed{d=2^{v_2(k)+1}},
\]
where \(v_2(k)\) is the exponent of \(2\) in \(k\).

**Proof.** Write
\[
k=2^a m,\qquad m\text{ odd}.
\]
We will prove that \(d=2^{a+1}\).

Consider the formal power series
\[
\Theta(q)=\sum_{z\in\mathbb Z}q^{z^2}
=1+2\sum_{j=1}^{\infty}q^{j^2}.
\]
By multiplying \(k\) copies of this series, we obtain
\[
\Theta(q)^k=1+\sum_{n=1}^{\infty}S_k(n)q^n.
\]
All subsequent power-series congruences are coefficientwise.

### Step 1. Every \(S_k(n)\) is divisible by \(2^{a+1}\)

We claim that for every integer \(b\ge0\),
\[
\Theta(q)^{2^b}\equiv1\pmod{2^{b+1}}.
\]

For \(b=0\), this follows immediately from
\[
\Theta(q)=1+2\sum_{j\ge1}q^{j^2}.
\]

Suppose the claim holds for \(b\). Then, for some \(F(q)\in\mathbb Z[[q]]\),
\[
\Theta(q)^{2^b}=1+2^{b+1}F(q).
\]
Squaring gives
\[
\Theta(q)^{2^{b+1}}
=1+2^{b+2}F(q)+2^{2b+2}F(q)^2.
\]
Since \(2b+2\ge b+2\), this is congruent to \(1\) modulo \(2^{b+2}\). The induction is complete.

Taking \(b=a\) and raising to the \(m\)-th power yields
\[
\Theta(q)^k
=\left(\Theta(q)^{2^a}\right)^m
\equiv1\pmod{2^{a+1}}.
\]
Therefore
\[
2^{a+1}\mid S_k(n)\qquad(n\ge1),
\]
so
\[
2^{a+1}\mid d.
\]

### Step 2. No higher power of \(2\) divides \(d\)

A representation of \(1\) has exactly one nonzero coordinate, equal to \(1\) or \(-1\). Thus
\[
S_k(1)=2k=2^{a+1}m.
\]
Since \(m\) is odd and \(d\mid S_k(1)\), we conclude that
\[
v_2(d)=a+1.
\]

### Step 3. No odd prime divides \(d\)

Suppose an odd prime \(p\) divides \(d\). Then
\[
\Theta(q)^k\equiv1\pmod p.
\]

Write
\[
k=p^b u,\qquad p\nmid u.
\]
Over the formal power-series ring \(\mathbb F_p[[q]]\), the Frobenius identity gives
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
Hence the coefficient of \(q^{p^b}\) in its \(u\)-th power is exactly \(2u\).

Since \(p\) is odd and \(p\nmid u\),
\[
2u\not\equiv0\pmod p.
\]
This contradicts \(\Theta(q)^k\equiv1\pmod p\). Therefore \(d\) has no odd prime divisor.

Combining the three steps gives
\[
\boxed{d=2^{a+1}}.
\]

### Step 4. Establish the required divisibility

Let
\[
\sigma(k)=\sum_{t\mid k}t.
\]
Since \(k=2^a m\) with \(m\) odd, every positive divisor of \(k\) has a unique expression \(2^j t\), where \(0\le j\le a\) and \(t\mid m\). Thus
\[
\begin{aligned}
\sigma(k)
&=(1+2+\cdots+2^a)\sigma(m)\\
&=(2^{a+1}-1)\sigma(m)\\
&=(d-1)\sigma(m).
\end{aligned}
\]
It follows immediately that
\[
\boxed{d-1\mid\sum_{t\mid k}t}.
\]
\(\square\)