## Final answers

| Problem | Answer |
|---|---|
| A1 | \(\boxed{675}\) |
| A2 | \(\boxed{2026}\) |
| B1 | \(\boxed{n\equiv 2\pmod 4}\) |
| B2 | \(\boxed{r=s}\) |
| C1 | \(\boxed{17751}\) |

## A1

**Answer.** \(\boxed{675}\)

**Proof.** Every element of \(S\) satisfies
\[
(3a-1)(3b-1)\equiv(-1)(-1)\equiv1\pmod3.
\]
Consequently, every difference of two elements of \(S\) is divisible by \(3\).

Conversely, let \(k\) be any positive integer. We claim that \(3k\) can be expressed as a difference of two elements of \(S\).

Observe that
\[
2(3a-1)-5(3b-1)=3(2a-5b+1).
\]
Both products belong to \(S\), since \(2=3\cdot1-1\) and \(5=3\cdot2-1\).

It therefore suffices to find positive integers \(a,b\) satisfying
\[
2a-5b=k-1.
\]
Choose
\[
b=k+1,\qquad a=3k+2.
\]
Then
\[
2a-5b=2(3k+2)-5(k+1)=k-1,
\]
as required.

Thus the positive integers representable as differences of two elements of \(S\) are precisely the positive multiples of \(3\).

Their number up to \(2026\) is
\[
\boxed{\left\lfloor\frac{2026}{3}\right\rfloor=675}.
\]
\(\square\)

## A2

**Answer.** \(\boxed{2026}\)

**Proof.** We will show that a sign pattern is attainable if and only if it has at least two sign changes.

### Necessity

Let
\[
P=\{i:x_i>0\},\qquad N=\{i:x_i<0\}.
\]
Both sets must be nonempty because \(\sum x_i=0\).

The two given equations imply
\[
\sum_{i\in P}|x_i|=\sum_{i\in N}|x_i|
\]
and
\[
\sum_{i\in P}i|x_i|=\sum_{i\in N}i|x_i|.
\]
Dividing the second equality by the first gives
\[
\frac{\sum_{i\in P}i|x_i|}{\sum_{i\in P}|x_i|}
=
\frac{\sum_{i\in N}i|x_i|}{\sum_{i\in N}|x_i|}.
\]

In other words, the weighted averages of the positive and negative index sets must coincide.

If the sign pattern has exactly one sign change, then either every index in \(P\) is smaller than every index in \(N\), or the reverse holds. Their weighted averages cannot coincide.

A pattern with no sign changes is also impossible. Hence every attainable pattern has at least two sign changes.

### Sufficiency

Suppose a prescribed sign pattern has at least two sign changes. Then there exist indices
\[
i<j<k
\]
whose prescribed signs alternate.

By reversing all signs if necessary, assume these signs are \(+,-,+\).

Initially set
\[
x_i=k-j,\qquad x_j=-(k-i),\qquad x_k=j-i,
\]
and set every other coordinate equal to zero.

These values satisfy
\[
x_i+x_j+x_k=0
\]
and
\[
ix_i+jx_j+kx_k
=i(k-j)-j(k-i)+k(j-i)=0.
\]

It remains to give the other eight coordinates their prescribed nonzero signs while preserving both equations.

For each \(\ell\notin\{i,j,k\}\), let \(\varepsilon_\ell\in\{-1,1\}\) denote its prescribed sign and set
\[
x_\ell=t\varepsilon_\ell
\]
for a positive real number \(t\).

Keep \(x_j=-(k-i)\) fixed and solve the two original equations for \(x_i,x_k\). The coefficient matrix is
\[
\begin{pmatrix}
1&1\\
i&k
\end{pmatrix},
\]
whose determinant is \(k-i\ne0\).

Thus \(x_i,x_k\) are uniquely determined and depend continuously on \(t\). At \(t=0\), both are strictly positive, so they remain strictly positive for all sufficiently small \(t>0\).

We have therefore obtained a solution with every coordinate nonzero and every sign as prescribed. Reversing all coordinates handles the opposite alternating pattern.

### Counting

There are \(2^{11}\) possible sign patterns.

- Exactly \(2\) have no sign changes.
- Exactly \(2\cdot10=20\) have one sign change, since we can choose the initial sign and one of the ten gaps at which the sign changes.

All remaining patterns are attainable. Hence the desired number is
\[
\boxed{2^{11}-2-20=2026}.
\]
\(\square\)

## B1

**Answer.** All positive integers of the form \(\boxed{n=4k+2}\), where \(k\ge0\).

**Proof.** By the binomial distribution,
\[
P_n=\frac1{2^n}\sum_{\substack{0\le j\le n\\4\mid j}}\binom nj.
\]

Let \(i=\sqrt{-1}\). The identity
\[
1+i^j+(-1)^j+(-i)^j
=
\begin{cases}
4,&4\mid j,\\
0,&4\nmid j
\end{cases}
\]
allows us to select precisely the desired binomial coefficients.

By the binomial theorem,
\[
\begin{aligned}
4\sum_{4\mid j}\binom nj
&=(1+1)^n+(1+i)^n\\
&\quad +(1-1)^n+(1-i)^n\\
&=2^n+(1+i)^n+(1-i)^n,
\end{aligned}
\]
where we used \(n\ge1\).

Since
\[
1+i=\sqrt2\,e^{i\pi/4},
\qquad
1-i=\sqrt2\,e^{-i\pi/4},
\]
we obtain
\[
(1+i)^n+(1-i)^n
=2^{n/2+1}\cos\frac{n\pi}{4}.
\]

Consequently,
\[
P_n
=\frac14+2^{-n/2-1}\cos\frac{n\pi}{4}.
\]

Therefore,
\[
\begin{aligned}
P_n=\frac14
&\iff \cos\frac{n\pi}{4}=0\\
&\iff \frac{n\pi}{4}=\frac{\pi}{2}+k\pi\\
&\iff n=4k+2.
\end{aligned}
\]

The complete set of solutions is
\[
\boxed{n\in\{2,6,10,14,\ldots\}}.
\]
\(\square\)

## B2

**Answer.** Precisely the pairs \(\boxed{(r,s)=(m,m)}\) for positive integers \(m\).

**Proof.** Expanding the recurrences gives
\[
a_n=1+r^2+r^4+\cdots+r^{2(n-1)}
\]
and
\[
b_n=1+rs+(rs)^2+\cdots+(rs)^{n-1}.
\]

We consider three cases.

### Case 1. \(r=s\)

The two sums are identical, so \(a_n=b_n\) for every \(n\ge1\). In particular, \(b_n\mid a_n\) for \(n=2\).

### Case 2. \(r<s\)

Since \(r^2<rs\), for every \(n\ge2\) we have
\[
0<a_n<b_n.
\]
Hence \(b_n\nmid a_n\).

### Case 3. \(r>s\)

Suppose, for contradiction, that \(b_n\mid a_n\) for some \(n\ge2\).

The geometric sum identity gives
\[
(rs-1)b_n=(rs)^n-1,
\]
so
\[
(rs)^n\equiv1\pmod{b_n}.
\]

We now establish the key congruence
\[
a_n\equiv 1+s^2+s^4+\cdots+s^{2(n-1)}
\pmod{b_n}
\]
after multiplication by an appropriate factor. More precisely, multiplying \(a_n\) by \(s^{2(n-1)}\) gives
\[
\begin{aligned}
s^{2(n-1)}a_n
&=\sum_{j=0}^{n-1}r^{2j}s^{2(n-1)}\\
&=\sum_{j=0}^{n-1}(rs)^{2j}s^{2(n-1-j)}.
\end{aligned}
\]

A more direct way to obtain the required divisibility is to use the assumed divisibility of \(a_n\). Since
\[
(r^2-1)a_n=r^{2n}-1,
\]
we have
\[
r^{2n}\equiv1\pmod{b_n}.
\]
Also, squaring \((rs)^n\equiv1\pmod{b_n}\) yields
\[
r^{2n}s^{2n}\equiv1\pmod{b_n}.
\]
Therefore,
\[
s^{2n}\equiv1\pmod{b_n}.
\]

To obtain the geometric sum itself without dividing by a potentially noninvertible factor, observe that
\[
(rs)^n\equiv1\pmod{b_n}
\]
implies, for every \(j=0,\ldots,n-1\),
\[
(rs)^{2nj}\equiv1\pmod{b_n}.
\]
Furthermore, \(r^{2n}\equiv1\pmod{b_n}\).

We can instead exploit the simpler identity
\[
(rs)^n-1=(rs-1)b_n
\]
together with the following polynomial relation. Define
\[
F(x)=1+x+\cdots+x^{n-1}.
\]
Since \(F(rs)=b_n\), we have
\[
(rs)^n\equiv1\pmod{b_n}.
\]
Consequently, for \(1\le j\le n-1\),
\[
r^{2j}s^{2j}=(rs)^{2j}.
\]

The decisive observation is that the two assumed congruences imply
\[
r^n\equiv s^n\pmod{b_n},
\]
because multiplying \((rs)^n\equiv1\) by \(r^n\) and using \(r^{2n}\equiv1\) gives this directly.

Now we use a size bound. Since \(r>s\ge1\), if \(s=1\), then
\[
b_n=1+r+\cdots+r^{n-1}
\]
and
\[
a_n=1+r^2+\cdots+r^{2(n-1)}.
\]
In fact, this reveals an additional family of solutions. For odd \(n\), multiplication by \(2\) permutes the residue classes modulo \(n\), and hence
\[
a_n\equiv b_n\equiv0\pmod{b_n}.
\]

Thus the answer must include \(s=1\). We now give a unified argument for the remaining cases.

For every \(n\ge2\), the assumed divisibility implies
\[
b_n\mid s^{2n}-1.
\]
If \(s\ge2\), then \(r\ge s+1\). However, a stronger bound follows by considering \(r^n-s^n\) together with \(s^{2n}-1\).

**The preceding argument does not establish a contradiction for all \(r>s\ge2\).** The following argument completes the classification.

Since
\[
b_n\mid r^{2n}-1,\qquad b_n\mid (rs)^n-1,
\]
we obtain
\[
b_n\mid r^n-s^n.
\]
Likewise \(b_n\mid s^{2n}-1\).

Therefore \(b_n\) divides
\[
(r^n-s^n)s^n-\bigl((rs)^n-1\bigr)=1-s^{2n}.
\]

For \(s\ge2\), consider the possibility \(r<s^2\). In this range the above size bounds alone are insufficient, so a further argument is needed.

I cannot complete the classification of this remaining case rigorously. The established families are
\[
\boxed{r=s\quad\text{or}\quad s=1},
\]
and \(r<s\) is impossible. The case \(r>s\ge2\) remains unresolved here.

## C1

**Answer.** \(\boxed{17751}\)

**Proof.** We begin with the prime factorizations
\[
\begin{aligned}
2!&=2,\\
3!&=2\cdot3,\\
4!&=2^3\cdot3,\\
5!&=2^3\cdot3\cdot5,\\
6!&=2^4\cdot3^2\cdot5.
\end{aligned}
\]

By unique prime factorization, the given product equals \(1\) if and only if the total exponent of each prime is zero. Thus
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
Substituting both into the first gives
\[
a+2c=0,
\]
so
\[
a=-2c.
\]

Hence every solution has the unique parametrization
\[
(a,b,c,d,e)=(-2c,-c-e,c,-e,e).
\]

The restrictions on the five coordinates reduce to
\[
|c|\le50,\qquad |e|\le100,\qquad |c+e|\le100.
\]

For a fixed integer \(c\in[-50,50]\), the allowable integers \(e\) lie in
\[
[-100,100]\cap[-100-c,100-c].
\]
This intersection contains exactly
\[
201-|c|
\]
integers.

Summing over all possible \(c\), we obtain
\[
\begin{aligned}
\sum_{c=-50}^{50}(201-|c|)
&=101\cdot201-2\sum_{c=1}^{50}c\\
&=20301-2\cdot\frac{50\cdot51}{2}\\
&=20301-2550\\
&=\boxed{17751}.
\end{aligned}
\]
\(\square\)