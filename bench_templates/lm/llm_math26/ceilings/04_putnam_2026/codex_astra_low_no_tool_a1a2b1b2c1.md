## A1

**Answer: \(\boxed{675}\).**

Every element of \(S\) is congruent to \(1\pmod 3\), since
\[
(3a-1)(3b-1)\equiv(-1)(-1)=1\pmod 3.
\]
Consequently, every difference of two elements of \(S\) is divisible by \(3\).

Conversely, we show that every positive multiple of \(3\) is such a difference. For any positive integer \(k\),
\[
\begin{aligned}
5(3( k+1)-1)-2(3(2k+2)-1)
&=5(3k+2)-2(6k+5)\\
&=3k.
\end{aligned}
\]
Both products belong to \(S\), because \(5=3\cdot2-1\) and \(2=3\cdot1-1\).

Thus the desired integers are precisely the positive multiples of \(3\) at most \(2026\). Their number is
\[
\boxed{\left\lfloor\frac{2026}{3}\right\rfloor=675}.
\]

---

## A2

**Answer: \(\boxed{2026}\).**

We claim that a sign pattern is attainable if and only if it has at least two sign changes.

### Necessity

Let
\[
A=\{i:x_i>0\},\qquad B=\{i:x_i<0\}.
\]
The first equation implies that both sets are nonempty and that
\[
\sum_{i\in A}x_i=\sum_{i\in B}|x_i|=T>0.
\]
The second equation then gives
\[
\frac{\sum_{i\in A}i x_i}{T}
=
\frac{\sum_{i\in B}i|x_i|}{T}.
\]
Thus the indices in \(A\) and \(B\) must have equal weighted averages, with strictly positive weights.

If there is exactly one sign change, every index in one set is smaller than every index in the other. Their weighted averages therefore cannot be equal.

A pattern with no sign changes is already excluded by the first equation.

Hence every attainable pattern has at least two sign changes.

### Sufficiency

Suppose a sign pattern has at least two sign changes. There exist indices \(i<j<k\) whose signs are either
\[
(+,-,+)\qquad\text{or}\qquad(-,+,-).
\]
By reversing all signs if necessary, assume the former.

Initially, set
\[
x_i=k-j,\qquad x_j=-(k-i),\qquad x_k=j-i,
\]
and set all other coordinates to zero. These values satisfy
\[
x_i+x_j+x_k=0
\]
and
\[
ix_i+jx_j+kx_k=0.
\]

We now make every remaining coordinate nonzero while preserving both equations.

For each \(\ell\notin\{i,j,k\}\), let \(\sigma_\ell\) be its prescribed sign and set
\[
x_\ell=\varepsilon\sigma_\ell,
\]
where \(\varepsilon>0\). Keep \(x_j\) fixed and adjust \(x_i,x_k\) by amounts \(u,v\), respectively, satisfying
\[
\begin{cases}
u+v=-\varepsilon\displaystyle\sum_{\ell\notin\{i,j,k\}}\sigma_\ell,\\[4pt]
iu+kv=-\varepsilon\displaystyle\sum_{\ell\notin\{i,j,k\}}\ell\sigma_\ell.
\end{cases}
\]
The coefficient matrix has determinant \(k-i\ne0\). Therefore a unique solution exists, and both \(u\) and \(v\) tend to zero as \(\varepsilon\to0\).

For sufficiently small positive \(\varepsilon\), the adjusted \(x_i,x_k\) remain positive. Every coordinate then has its prescribed sign, and both equations hold.

This proves the claim.

### Counting

There are \(2^{11}\) total sign patterns.

- Exactly \(2\) have no sign changes.
- Exactly \(2\cdot10=20\) have one sign change, determined by the initial sign and the position of the change.

The desired number is therefore
\[
\boxed{2^{11}-2-20=2026}.
\]

---

## B1

**Answer: \(\boxed{n\equiv2\pmod4}\).**

Let
\[
N_n=\sum_{\substack{0\le k\le n\\4\mid k}}\binom nk.
\]
Then \(P_n=N_n/2^n\).

We use the fourth roots of unity. For every integer \(k\),
\[
1+i^k+(-1)^k+(-i)^k
=
\begin{cases}
4,&4\mid k,\\
0,&4\nmid k.
\end{cases}
\]
Consequently, the binomial theorem gives
\[
\begin{aligned}
4N_n
&=(1+1)^n+(1+i)^n+(1-1)^n+(1-i)^n\\
&=2^n+(1+i)^n+(1-i)^n,
\end{aligned}
\]
where we used \(n\ge1\).

Since
\[
1\pm i=\sqrt2\,e^{\pm i\pi/4},
\]
we obtain
\[
(1+i)^n+(1-i)^n
=2^{1+n/2}\cos\frac{n\pi}{4}.
\]
It follows that
\[
P_n=\frac14+2^{-1-n/2}\cos\frac{n\pi}{4}.
\]
Hence
\[
\begin{aligned}
P_n=\frac14
&\iff \cos\frac{n\pi}{4}=0\\
&\iff \frac{n\pi}{4}=\frac{\pi}{2}+m\pi
\end{aligned}
\]
for some integer \(m\).

Thus all solutions are
\[
\boxed{n=4m+2,\qquad m=0,1,2,\ldots}.
\]

---

## B2

**Answer: \(\boxed{r=s\ \text{or}\ s=1}\).**

Expanding the recurrences yields
\[
a_n=\sum_{j=0}^{n-1}r^{2j},
\qquad
b_n=\sum_{j=0}^{n-1}(rs)^j.
\]

We first prove necessity.

### Case 1. \(r<s\)

Since \(r^2<rs\), for every \(n\ge2\),
\[
0<a_n<b_n.
\]
Therefore \(b_n\nmid a_n\).

### Case 2. \(r=s\)

The two sequences are identical, so \(b_n\mid a_n\) for every \(n\ge2\).

### Case 3. \(r>s\ge2\)

Suppose, toward a contradiction, that \(b_n\mid a_n\) for some \(n\ge2\). Write \(B=b_n\).

The geometric-series identities give
\[
(r^2-1)a_n=r^{2n}-1
\]
and
\[
(rs-1)B=(rs)^n-1.
\]
Thus
\[
r^{2n}\equiv1\pmod B,
\qquad
(rs)^n\equiv1\pmod B.
\]
Squaring the second congruence and using the first, we obtain
\[
s^{2n}\equiv r^{2n}s^{2n}\equiv1\pmod B.
\]
Consequently, there is a positive integer \(q\) such that
\[
s^{2n}-1=qB.
\]

We will derive incompatible bounds on \(q\).

Because \(B>(rs)^{n-1}\) and \(r>s\),
\[
\begin{aligned}
q
&=\frac{s^{2n}-1}{B}\\
&<\frac{s^{2n}}{(rs)^{n-1}}\\
&=s^2\left(\frac sr\right)^{n-1}\\
&<s^2.
\end{aligned}
\]
On the other hand, reducing \(s^{2n}-1=qB\) modulo \(s\) gives
\[
q\equiv-1\pmod s,
\]
since \(B\equiv1\pmod s\).

For a stronger bound, observe that
\[
B=1+rs+(rs)^2+\cdots+(rs)^{n-1}
\equiv1+rs\pmod{s^2}.
\]
Hence
\[
q(1+rs)\equiv-1\pmod{s^2}.
\]
Multiplying by \(1-rs\), we find
\[
q\equiv rs-1\pmod{s^2}.
\]

To complete the contradiction, we use a sharper argument exploiting the original divisibility.

Since
\[
r^{2n}\equiv1\pmod B
\quad\text{and}\quad
r^ns^n\equiv1\pmod B,
\]
we have
\[
r^n\equiv s^n\pmod B.
\]
Thus
\[
B\mid r^n-s^n.
\]
In particular,
\[
r^n-s^n\ge B>(rs)^{n-1},
\]
so
\[
r>s^{n-1}.
\]
Substituting this into our upper bound for \(q\) gives
\[
q<
s^2\left(\frac{s}{r}\right)^{n-1}
<
s^{2-(n-2)(n-1)}.
\]
For \(n\ge3\), the exponent satisfies
\[
2-(n-2)(n-1)\le0.
\]
Therefore \(q<1\), contradicting the fact that \(q\) is a positive integer.

It remains to exclude \(n=2\). In that case,
\[
rs+1\mid r^2+1.
\]
Multiplying by \(s^2\), we get
\[
rs+1\mid r^2s^2+s^2.
\]
Since \(rs\equiv-1\pmod{rs+1}\), this implies
\[
rs+1\mid s^2+1.
\]
But \(r>s\) gives
\[
0<s^2+1<rs+1,
\]
which is impossible.

Hence there are no solutions with \(r>s\ge2\).

### Case 4. \(s=1\)

Take \(n=3\). Then
\[
a_3=r^4+r^2+1
\]
and
\[
b_3=r^2+r+1.
\]
The factorization
\[
r^4+r^2+1=(r^2+r+1)(r^2-r+1)
\]
shows that \(b_3\mid a_3\) for every positive integer \(r\).

Combining all cases, the complete set of pairs is
\[
\boxed{\{(r,s)\in\mathbb Z_{>0}^2:r=s\text{ or }s=1\}}.
\]

---

## C1

**Answer: \(\boxed{17751}\).**

The prime factorizations are
\[
\begin{aligned}
2!&=2,\\
3!&=2\cdot3,\\
4!&=2^3\cdot3,\\
5!&=2^3\cdot3\cdot5,\\
6!&=2^4\cdot3^2\cdot5.
\end{aligned}
\]

By uniqueness of prime factorization, the given equation is equivalent to requiring that the exponents of \(2,3,5\) all vanish. Thus
\[
\begin{cases}
a+b+3c+3d+4e=0,\\
b+c+d+2e=0,\\
d+e=0.
\end{cases}
\]
The third equation gives
\[
d=-e.
\]
Substituting into the second gives
\[
b=-c-e.
\]
Finally, substituting into the first gives
\[
a= -2c.
\]

Therefore every solution has the unique form
\[
(a,b,c,d,e)=(-2c,-c-e,c,-e,e).
\]

The bounds on the five coordinates reduce to
\[
|c|\le50,\qquad |e|\le100,\qquad |c+e|\le100.
\]

For a fixed integer \(c\in[-50,50]\), the possible integers \(e\) belong to
\[
[-100,100]\cap[-100-c,100-c].
\]
This intersection contains exactly
\[
201-|c|
\]
integers.

Summing over all possible \(c\), the total number of ordered quintuples is
\[
\begin{aligned}
\sum_{c=-50}^{50}(201-|c|)
&=101\cdot201-2\sum_{c=1}^{50}c\\
&=20301-50\cdot51\\
&=20301-2550\\
&=\boxed{17751}.
\end{aligned}
\]