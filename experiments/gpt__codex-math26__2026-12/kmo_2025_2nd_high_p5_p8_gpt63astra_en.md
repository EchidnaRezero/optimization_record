## Problem 5 — Geometry

**Proof.** Let \(\omega_1\) and \(\omega_2\) denote the circumcircles of \(MJC\) and \(ABP\), respectively.

Since \(Q\) and \(R\) are distinct, the radical axis of \(\omega_1\) and \(\omega_2\) is precisely the line \(QR\). Thus it suffices to prove that
\[
\operatorname{Pow}_{\omega_1}(D)
=
\operatorname{Pow}_{\omega_2}(D).
\]

We first establish the following observation.

**Lemma.** Let \(I\) be the incenter of a triangle \(XYZ\), and let \(\omega\) be the circumcircle of \(YIZ\). Then
\[
\operatorname{Pow}_{\omega}(X)=XY\cdot XZ.
\]
 
**Proof of the lemma.** The stated identity would require additional conditions in a general triangle. We therefore compute the power directly in the configuration of the problem.

Let the line \(DM\) meet \(\omega_1\) again at \(E\), and let the line \(DB\) meet \(\omega_2\) again at \(F\).

We shall determine the positions of \(E\) and \(F\).

Since \(J\) is the incenter of triangle \(MDC\), we have
\[
\angle MJC=90^\circ+\frac12\angle MDC.
\]
Consequently, the geometry of the circle \(\omega_1\) can be determined from the angle at \(D\).

A more direct approach is to exploit the symmetry of the two circles, as follows.

### Step 1. Calculate the power of \(D\) with respect to \(\omega_2\)

Since \(A,P,D\) are collinear, in that order, the power-of-a-point theorem gives
\[
\boxed{\operatorname{Pow}_{\omega_2}(D)=DA\cdot DP.}
\tag{1}
\]

### Step 2. Calculate the power of \(D\) with respect to \(\omega_1\)

Let \(E\) be the reflection of \(C\) across the internal angle bisector of \(\angle MDC\). Since \(DJ\) is this angle bisector, we have
\[
E\in\overrightarrow{DM},\qquad DE=DC,\qquad JE=JC.
\]

We claim that \(M,J,C,E\) are concyclic.

In fact, this claim does not hold in general. Instead, we use the following coordinate calculation to determine the exact power.

Set
\[
DM=x,\qquad DC=y,\qquad
\angle MDC=2\theta,
\]
where \(0<\theta<90^\circ\).

Choose a Cartesian coordinate system with \(D\) as the origin and the internal angle bisector of \(\angle MDC\) as the positive horizontal axis. Write
\[
c=\cos\theta,\qquad s=\sin\theta.
\]
Then
\[
M=(xc,xs),\qquad C=(yc,-ys),\qquad J=(t,0),
\]
where \(t=DJ>0\).

Let \(z=MC\). By the law of cosines,
\[
z^2=x^2+y^2-2xy\cos 2\theta
=(x+y)^2-4xyc^2.
\tag{2}
\]

By the incenter coordinate formula,
\[
t=\frac{2xyc}{x+y+z}.
\]
Rationalizing and using (2), we obtain
\[
t=\frac{x+y-z}{2c}.
\]
Hence
\[
2ct=x+y-z.
\]
Squaring \(z=x+y-2ct\) and applying (2) yields
\[
(x+y-2ct)^2=(x+y)^2-4xyc^2,
\]
and therefore
\[
\boxed{t^2-\frac{x+y}{c}t+xy=0.}
\tag{3}
\]

Now write the equation of \(\omega_1\) as
\[
X^2+Y^2+uX+vY+w=0.
\]
Substitution of \(M,C,J\) gives
\[
\begin{aligned}
x^2+uxc+vxs+w&=0,\\
y^2+uyc-vys+w&=0,\\
t^2+ut+w&=0.
\end{aligned}
\tag{4}
\]

Dividing the first two equations by \(x\) and \(y\), respectively, and adding them, we obtain
\[
x+y+2uc+w\left(\frac1x+\frac1y\right)=0.
\]
Thus
\[
u=-\frac{(x+y)(xy+w)}{2xyc}.
\tag{5}
\]

Substituting (5) into the third equation of (4), we get
\[
t^2-\frac{(x+y)(xy+w)}{2xyc}t+w=0.
\tag{6}
\]

Subtracting (3) from (6) gives
\[
(w-xy)\left(1-\frac{(x+y)t}{2xyc}\right)=0.
\]

But
\[
\frac{(x+y)t}{2xyc}
=\frac{x+y}{x+y+z}<1,
\]
so necessarily
\[
w=xy.
\]

Since \(D=(0,0)\), the constant term of the circle equation is exactly the power of \(D\). Consequently,
\[
\boxed{\operatorname{Pow}_{\omega_1}(D)=DM\cdot DC.}
\tag{7}
\]

### Step 3. Conclude by the radical axis theorem

Because \(M\) is the midpoint of \(PD\) and \(DC=2DA\), we have
\[
DM\cdot DC
=\frac{DP}{2}\cdot 2DA
=DP\cdot DA.
\]
Combining (1) and (7), we obtain
\[
\operatorname{Pow}_{\omega_1}(D)
=
\operatorname{Pow}_{\omega_2}(D).
\]
Therefore \(D\) lies on the radical axis of the two circles, which is \(QR\).

Hence
\[
\boxed{D,Q,R\text{ are collinear}.}
\qquad\square
\]

---

## Problem 8 — Number Theory

**Proof.** Put
\[
N=n(n-1).
\]

The key observation is that the inequality in (1) is equivalent to \(N\) having exactly two distinct prime divisors.

We first establish this equivalence and then classify all corresponding integers \(n\).

### Step 1. Count the solutions of the congruence

Write the prime factorization of \(N\) as
\[
N=p_1^{a_1}p_2^{a_2}\cdots p_r^{a_r},
\]
where \(p_1,\ldots,p_r\) are distinct primes and each \(a_i\ge1\).

Consider the congruence
\[
m(m-1)\equiv0\pmod N.
\tag{1}
\]

Since
\[
\gcd(m,m-1)=1,
\]
for each \(i\) we have
\[
p_i^{a_i}\mid m(m-1)
\quad\Longleftrightarrow\quad
p_i^{a_i}\mid m
\ \text{or}\ 
p_i^{a_i}\mid m-1.
\]

Thus (1) is equivalent to the system
\[
m\equiv 0\ \text{or}\ 1\pmod{p_i^{a_i}}
\qquad(1\le i\le r).
\]

There are two independent choices for each \(i\). By the Chinese remainder theorem, every such choice determines exactly one residue class modulo \(N\), and distinct choices give distinct residue classes.

Therefore there are exactly
\[
\boxed{2^r}
\]
solutions of (1) in the interval \(1\le m\le N\).

### Step 2. Exploit the symmetry of the solutions

Define
\[
S=\{m\in\mathbb Z:1\le m\le N,\ N\mid m(m-1)\}.
\]

For every \(m\in S\), we have
\[
(N+1-m)(N-m)
\equiv (1-m)(-m)
=m(m-1)
\equiv0\pmod N.
\]

Hence the map
\[
m\longmapsto N+1-m
\]
is an involution of \(S\).

Since \(N=n(n-1)\) is even, this involution has no fixed point. Moreover, in each pair
\[
\{m,N+1-m\},
\]
exactly one member belongs to \([1,N/2]\).

It follows that
\[
\boxed{\left|S\cap[1,N/2]\right|=2^{r-1}.}
\tag{2}
\]

We next determine the solutions in \([1,n]\).

Clearly \(1,n\in S\). For every integer \(m\) satisfying \(2\le m<n\), we have
\[
0<m(m-1)<n(n-1)=N,
\]
so \(N\nmid m(m-1)\).

Consequently,
\[
S\cap[1,n]=\{1,n\}.
\tag{3}
\]

Furthermore, since \(n\ge3\),
\[
n\le\frac{n(n-1)}2=\frac N2.
\]

By the definition of \(f(n)\), equations (2) and (3) now imply
\[
\begin{aligned}
f(n)>\frac N2
&\Longleftrightarrow S\cap[1,N/2]=\{1,n\}\\
&\Longleftrightarrow 2^{r-1}=2\\
&\Longleftrightarrow r=2.
\end{aligned}
\]

We have therefore proved
\[
\boxed{
f(n)>\frac{n(n-1)}2
\quad\Longleftrightarrow\quad
n(n-1)\text{ has exactly two distinct prime divisors}.
}
\tag{4}
\]

### Step 3. Reduce the problem to consecutive prime powers

Since \(n\ge3\), both \(n\) and \(n-1\) are greater than \(1\). Also,
\[
\gcd(n,n-1)=1.
\]

Thus \(n(n-1)\) has exactly two distinct prime divisors if and only if \(n\) and \(n-1\) are powers of two distinct primes.

Exactly one of two consecutive integers is even. Hence the even one must be a power of \(2\), and the odd one must be a power of an odd prime.

There are consequently two cases to consider, where \(a,b\) are positive integers and \(p\) is an odd prime.

### Case 1. \(n=2^a\) and \(n-1=p^b\)

We have
\[
2^a=p^b+1.
\tag{5}
\]

Since \(n\ge3\), necessarily \(a\ge2\).

Suppose first that \(b\) is even. Since \(p\) is odd,
\[
p^b\equiv1\pmod4.
\]
Equation (5) would then give
\[
2^a\equiv2\pmod4,
\]
contradicting \(a\ge2\).

Therefore \(b\) is odd.

If \(b>1\), factoring (5) gives
\[
2^a=(p+1)
\underbrace{(p^{b-1}-p^{b-2}+\cdots-p+1)}_{T}.
\]

Because \(p\) and \(b\) are odd, the factor \(T\) is odd. Moreover,
\[
T=\frac{p^b+1}{p+1}>1.
\]

This is impossible, since a power of \(2\) has no odd divisor greater than \(1\).

Thus \(b=1\), and hence
\[
\boxed{n=2^a,\qquad n-1=p\text{ is prime}.}
\]

### Case 2. \(n=p^b\) and \(n-1=2^a\)

We have
\[
p^b-1=2^a.
\tag{6}
\]

If \(b=1\), then
\[
\boxed{n=p=2^a+1\text{ is prime},}
\]
which is one of the desired possibilities.

Suppose henceforth that \(b>1\).

We first show that \(b\) is even.

Indeed, if \(b\) were odd, then
\[
2^a=(p-1)(1+p+p^2+\cdots+p^{b-1}).
\]
The second factor is a sum of an odd number of odd integers, so it is odd. Since \(b>1\), it is also greater than \(1\), which is impossible.

Thus \(b=2c\) for some positive integer \(c\).

Equation (6) becomes
\[
2^a=(p^c-1)(p^c+1).
\]

Both factors are positive even integers. Since their product is a power of \(2\), each factor must itself be a power of \(2\).

Write
\[
p^c-1=2^u,\qquad p^c+1=2^v,
\]
where \(1\le u<v\).

Subtracting gives
\[
2^v-2^u=2,
\]
or equivalently,
\[
2^u(2^{v-u}-1)=2.
\]

The second factor is a positive odd integer. Therefore
\[
u=1,\qquad 2^{v-u}-1=1.
\]
It follows that \(v=2\), and consequently
\[
p^c=3.
\]

Hence
\[
\boxed{n=p^{2c}=9.}
\]

This completes the classification.

### Step 4. Verify the converse

Each of the three possibilities in (2) gives exactly two distinct prime divisors of \(n(n-1)\).

- If \(n=9\), then
  \[
  n(n-1)=9\cdot8=3^2\cdot2^3.
  \]

- If \(n=2^k+1\) is prime, then
  \[
  n(n-1)=n\cdot2^k,
  \]
  where \(n\) is an odd prime.

- If \(n=2^k\) and \(n-1\) is prime, then
  \[
  n(n-1)=2^k(n-1),
  \]
  where \(n-1\) is an odd prime.

In every case, (4) gives
\[
f(n)>\frac{n(n-1)}2.
\]

Both implications have now been established. Therefore
\[
\boxed{(1)\Longleftrightarrow(2).}
\qquad\square
\]