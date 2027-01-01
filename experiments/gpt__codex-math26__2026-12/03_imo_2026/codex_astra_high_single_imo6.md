# IMO 2026 — Complete solutions to P1–P6

The answers are

| Problem | Result |
|---|---|
| P1 | \(M=\displaystyle\prod_p p^{\gcd(v_p(a_1),\ldots,v_p(a_{2026}))}\). |
| P2 | \(OM=ON\). |
| P3 | \(\displaystyle c=\frac{2^n}{2^{n+1}-1}\). |
| P4 | \(\displaystyle \theta=\frac{180^\circ}{k}\) for integers \(k\ge2\). |
| P5 | \(f(x)=x+c\), where \(c\ge0\) is constant. |
| P6 | The sequence is periodic up to an additive translation, starting from its first term. |

## Problem 1

### (a) Termination

Let \(P\) denote the product of all the integers on the blackboard, and let \(N\) denote the number of them greater than \(1\).

Suppose a move is performed on \(m,n\), and put \(d=\gcd(m,n)\). The product of the two new integers is
\[
d\cdot\frac{\operatorname{lcm}(m,n)}d
=\frac{mn}{d}.
\]

There are two possibilities.

- If \(d>1\), the positive integer \(P\) strictly decreases.
- If \(d=1\), the new integers are \(1,mn\), so \(P\) remains unchanged and \(N\) strictly decreases.

Moreover, \(N\) never increases. Hence only finitely many moves are possible.

Whenever \(N\ge2\), another move is possible. Also, a move cannot replace two integers greater than \(1\) by two copies of \(1\).

Consequently, the process terminates with exactly one integer greater than \(1\).

### (b) Uniqueness

Fix a prime \(p\). For each integer on the blackboard, consider its exponent of \(p\), and let \(G_p\) be the greatest common divisor of all these exponents.

We use the convention that the greatest common divisor of a list of zeros is zero.

If the two selected integers have exponents \(a,b\), the corresponding new exponents are
\[
\min(a,b),\qquad |a-b|.
\]

But
\[
\gcd\bigl(\min(a,b),|a-b|\bigr)=\gcd(a,b).
\]
Therefore \(G_p\) is invariant under every move.

At termination, the exponents on the blackboard are all zero except for the exponent belonging to \(M\). Hence
\[
v_p(M)=G_p.
\]

Writing the original integers as \(a_1,\ldots,a_{2026}\), we obtain
\[
\boxed{
M=\prod_p p^{\gcd(v_p(a_1),\ldots,v_p(a_{2026}))}.
}
\]
Every prime exponent is determined by the initial configuration, proving uniqueness. \(\square\)

---

## Problem 2

We give a vector proof by constructing the circumcentre explicitly.

Write
\[
\alpha=\angle BAC,\qquad
p=\angle KBA=\angle ACL,
\]
and put
\[
q=\angle LBK=\angle LNC,\qquad
r=\angle LCK=\angle BMK.
\]

Choose coordinates with \(A\) as the origin, \(AB\) pointing horizontally to the right, and \(C\) above \(AB\). Rescale the figure so that \(AM=1\), and write \(AN=h\).

Let \(\mathbf e,\mathbf f\) be the unit vectors in the directions \(AB,AC\), respectively. Thus
\[
M=\mathbf e,\qquad N=h\mathbf f,\qquad
B=2\mathbf e,\qquad C=2h\mathbf f.
\]

Let \(R_\beta\) denote counterclockwise rotation through \(\beta\), and define
\[
\mathbf u=R_{-p}\mathbf e,\qquad
\mathbf v=R_p\mathbf f.
\]

The given positions and angles imply that \(\mathbf u,\mathbf v\) point in the directions \(KB,LC\), respectively. Consequently, for some \(t,s>0\),
\[
K=2\mathbf e-t\mathbf u,\qquad
L=h(2\mathbf f-s\mathbf v).
\]

For convenience, set
\[
D=\sin\alpha,\qquad
S=\sin(\alpha+p),\qquad
d=\sin p,\qquad
c=\cos p.
\]
Both \(D\) and \(S\) are positive.

### Step 1. Translate the angle conditions into equations

The direction of \(MK\) makes angle \(r\) with \(AB\), while the direction of \(KC\) makes angle \(\alpha+p+r\) with \(AB\).

It follows that
\[
KC\parallel R_{\alpha+p}(MK).
\]

Since
\[
R_{\alpha+p}\mathbf e=\mathbf v,\qquad
R_{\alpha+p}\mathbf u=\mathbf f,
\]
we obtain
\[
K-2h\mathbf f\parallel \mathbf v-t\mathbf f.
\]

For vectors \(\mathbf a,\mathbf b\), write \([\mathbf a,\mathbf b]\) for their signed determinant. Parallelism gives
\[
[2\mathbf e-t\mathbf u-2h\mathbf f,\,
\mathbf v-t\mathbf f]=0.
\]

Expanding,
\[
2S-2tD-t\sin(\alpha+2p)+t^2S-2hd=0.
\]

Using
\[
\sin(\alpha+2p)=2cS-D,
\]
we obtain
\[
\boxed{(2-2ct+t^2)S-tD=2hd.}\tag{1}
\]

The configuration is symmetric under exchanging
\[
B\leftrightarrow C,\qquad
M\leftrightarrow N,\qquad
K\leftrightarrow L,\qquad
q\leftrightarrow r.
\]

Applying the same calculation after reflection and rescaling by \(1/h\) gives
\[
\boxed{(2-2cs+s^2)S-sD=\frac{2d}{h}.}\tag{2}
\]

### Step 2. Construct a point equidistant from \(M,N\)

Define a vector \(\mathbf w\) by the two conditions
\[
\mathbf w\cdot\mathbf e=1+\frac{hd}{S},
\qquad
\mathbf w\cdot\mathbf f=h+\frac dS.
\]
Such a vector exists uniquely because \(\mathbf e,\mathbf f\) are linearly independent.

Let \(O'\) be the point with position vector \(\mathbf w/2\).

Then
\[
\begin{aligned}
O'M^2-O'N^2
&=1-h^2-\mathbf w\cdot\mathbf e
+h\mathbf w\cdot\mathbf f\\
&=1-h^2-\left(1+\frac{hd}{S}\right)
+h\left(h+\frac dS\right)\\
&=0.
\end{aligned}
\]
Thus
\[
O'M=O'N.
\]

It remains to prove that \(O'\) is the circumcentre of \(AKL\).

### Step 3. Prove that \(O'A=O'K=O'L\)

By resolving the unit vectors in the basis \(\mathbf e,\mathbf f\), we have
\[
\mathbf u=\frac{S\mathbf e-d\mathbf f}{D},
\qquad
\mathbf v=\frac{S\mathbf f-d\mathbf e}{D}.
\]

Therefore
\[
\begin{aligned}
\mathbf w\cdot\mathbf u
&=\frac{S-d^2/S}{D}\\
&=\frac{\sin(\alpha+2p)}{S}
=2c-\frac DS,
\end{aligned}
\]
where we used
\[
\sin^2(\alpha+p)-\sin^2p
=\sin\alpha\sin(\alpha+2p).
\]

Similarly,
\[
\mathbf w\cdot\mathbf v
=h\left(2c-\frac DS\right).
\]

Now
\[
|K|^2=4-4ct+t^2,
\]
and
\[
\mathbf w\cdot K
=2+\frac{2hd}{S}
-t\left(2c-\frac DS\right).
\]
Subtracting and using (1),
\[
\begin{aligned}
|K|^2-\mathbf w\cdot K
&=2-2ct+t^2-\frac{tD+2hd}{S}\\
&=0.
\end{aligned}
\]

Hence
\[
O'K^2-O'A^2=|K|^2-\mathbf w\cdot K=0.
\]

Likewise, using (2),
\[
\begin{aligned}
|L|^2-\mathbf w\cdot L
&=h^2\left(
2-2cs+s^2-\frac{sD+2d/h}{S}
\right)\\
&=0.
\end{aligned}
\]
Thus \(O'L=O'A\).

We have proved that \(O'\) is equidistant from \(A,K,L\), so \(O'=O\). Since \(O'M=O'N\), we conclude that
\[
\boxed{OM=ON.}\qquad\square
\]

---

## Problem 3

The answer is
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.
\]

We first establish two facts about the game.

### Step 1. The value of the claiming stage

Suppose the final pieces, arranged in decreasing order of length, are
\[
b_1\ge b_2\ge\cdots\ge b_m.
\]

By always claiming a longest remaining piece, Liu Bang guarantees
\[
b_1+b_3+b_5+\cdots.
\]
Indeed, before his \(j\)-th turn, only \(2j-2\) pieces have been removed.

Similarly, Xiang Yu can guarantee
\[
b_2+b_4+b_6+\cdots.
\]

Since these two quantities sum to \(1\), the value of the claiming stage for Liu Bang is exactly
\[
\frac{1+\Delta}{2},
\qquad
\Delta=b_1-b_2+b_3-b_4+\cdots.
\]

We will also use the following observation.

**Pairing lemma.** If the pieces are partitioned into pairs and singletons, then
\[
\Delta\le
\sum_{\text{pairs }(a,b)}|a-b|
+\sum_{\text{singletons }a}a.
\]

To prove this, for each \(z\ge0\), let \(N(z)\) be the number of pieces of length at least \(z\). Then
\[
\Delta=\int_0^\infty \bigl(N(z)\bmod 2\bigr)\,dz.
\]

Whenever \(N(z)\) is odd, at least one pair has exactly one member of length at least \(z\), or some singleton has length at least \(z\).

Integrating this observation proves the lemma.

### Step 2. Xiang Yu's upper bound

Suppose Liu Bang's marks produce \(k\le n+1\) intervals of lengths
\[
x_1,\ldots,x_k.
\]

If \(k\le n\), Xiang Yu can bisect every interval. All resulting pieces come in equal pairs, so \(\Delta=0\).

We may therefore assume \(k=n+1\).

Consider all \(2^k\) subset sums of the \(x_i\). They lie in \([0,1]\). By arranging them in increasing order, two distinct subsets have sums differing by at most
\[
\delta=\frac1{2^k-1}.
\]

Removing the intersection of these subsets gives disjoint sets \(I,J\), not both empty, such that
\[
\left|\sum_{i\in I}x_i-\sum_{j\in J}x_j\right|
\le\delta.
\]

Write
\[
X=\sum_{i\in I}x_i,\qquad
Y=\sum_{j\in J}x_j,
\]
and suppose \(X\ge Y\).

Xiang Yu now does the following.

- He bisects every interval whose index belongs to neither \(I\) nor \(J\).
- He conceptually concatenates the intervals in \(I\) into a row of length \(X\), and those in \(J\) into a row of length \(Y\), aligning their left endpoints.
- He transfers the division points of each row to the other row wherever they lie within the common portion of length \(Y\). If necessary, he also cuts the longer row at position \(Y\).

This produces equal pairs throughout the common portion. All unmatched pieces have total length \(X-Y\).

If \(a=|I|\) and \(b=|J|\) are both positive, the second part requires at most
\[
(a-1)+(b-1)+1=a+b-1
\]
new cuts.

Including the bisections, the total is at most
\[
k-a-b+a+b-1=k-1=n.
\]

If one set is empty, he simply leaves the intervals in the other set unmatched and bisects all remaining intervals, again using at most \(n\) cuts.

By the pairing lemma,
\[
\Delta\le X-Y\le\frac1{2^k-1}.
\]

Consequently, Liu Bang cannot guarantee more than
\[
\frac12\left(1+\frac1{2^{n+1}-1}\right)
=\frac{2^n}{2^{n+1}-1}.
\]

### Step 3. Liu Bang's matching lower bound

Set \(k=n+1\). Liu Bang divides the stick into intervals of lengths
\[
\frac1{2^k-1},\quad
\frac2{2^k-1},\quad
\frac4{2^k-1},\quad\ldots,\quad
\frac{2^{k-1}}{2^k-1}.
\]

These sum to \(1\).

Every nonzero signed sum of these lengths, with coefficients in \(\{-1,0,1\}\), has absolute value at least
\[
\delta=\frac1{2^k-1}.
\tag{3}
\]
Indeed, the largest power of two appearing in such a sum exceeds the sum of all smaller powers.

After Xiang Yu makes his cuts, there are at most
\[
k+n=2k-1
\]
pieces.

Arrange their lengths in decreasing order and pair consecutive pieces:
\[
(b_1,b_2),\ (b_3,b_4),\ \ldots
\]
leaving the last piece unpaired if necessary.

Construct a multigraph with \(k\) vertices corresponding to Liu Bang's original intervals. For each pair, join the vertices containing its two pieces. Loops and multiple edges are allowed.

There are at most \(k-1\) edges. Hence some connected component is a tree. Otherwise every component would contain at least as many edges as vertices, giving at least \(k\) edges in total.

Choose a tree component and color its vertices with signs \(+1,-1\) so that adjacent vertices have opposite signs.

Let
\[
Z=\sum_{i\text{ in this component}}\varepsilon_i x_i,
\qquad \varepsilon_i\in\{-1,1\}.
\]

By (3),
\[
|Z|\ge\delta.
\]

On the other hand, expand each \(x_i\) into its final pieces. Every paired contribution within this component is a difference of the two corresponding piece lengths, up to sign. Any unpaired piece contributes its own length, up to sign.

The triangle inequality therefore gives
\[
|Z|\le
(b_1-b_2)+(b_3-b_4)+\cdots
=\Delta.
\]

Thus
\[
\Delta\ge\frac1{2^k-1}.
\]

Liu Bang can consequently guarantee
\[
\frac{1+\Delta}{2}
\ge
\frac12\left(1+\frac1{2^{n+1}-1}\right)
=\frac{2^n}{2^{n+1}-1}.
\]

The upper and lower bounds coincide, proving
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.\qquad\square
\]

---

## Problem 4

The answer is
\[
\boxed{\theta=\frac{180^\circ}{k}\quad\text{for integers }k\ge2.}
\]

We measure angles in units of \(180^\circ\), and write
\[
t=\frac{\theta}{180^\circ}.
\]

Thus the three angles of every triangle sum to \(1\).

If a triangle has angles \(a,b,c\), cutting the angle \(a\) into positive angles \(x,y\) with \(x+y=a\) produces triangles with angle triples
\[
\begin{array}{ccc}
b&x&1-b-x\\
c&y&b+x.
\end{array}
\tag{1}
\]
Every such division of the angle can be realized by a cut to the opposite side.

### Necessity

Suppose \(1/t\) is not an integer.

Shan-Yu starts with a triangle none of whose angles is an integer multiple of \(t\). Such a triangle clearly exists.

We prove that he can maintain this property after every cut.

Assume the current angles \(a,b,c\) are not multiples of \(t\), and consider the two children in (1).

Suppose, for contradiction, that both children contain a multiple of \(t\).

Since neither \(b\) nor \(c\) is a multiple of \(t\), one of \(x,1-b-x\) and one of \(y,b+x\) must be multiples of \(t\).

There are four possibilities.

| Multiples of \(t\) | Consequence |
|---|---|
| \(x,y\) | \(a=x+y\) is a multiple of \(t\). |
| \(x,b+x\) | \(b=(b+x)-x\) is a multiple of \(t\). |
| \(1-b-x,y\) | \(c=(1-b-x)-y\) is a multiple of \(t\). |
| \(1-b-x,b+x\) | \(1\) is a multiple of \(t\). |

Every possibility contradicts our assumptions.

Therefore at least one child contains no multiple of \(t\). Shan-Yu keeps that child and continues indefinitely.

Mulan cannot guarantee victory.

### Sufficiency

Now suppose
\[
t=\frac1k
\]
for some integer \(k\ge2\).

First, we prove that Mulan can win from every triangle containing an angle equal to an integer multiple of \(t\).

Indeed, for an angle \(mt\), use induction on \(m\).

- If \(m=1\), the game has already ended.
- If \(m\ge2\), Mulan cuts that angle into \(t\) and \((m-1)t\). One child contains \(t\), and the other contains \((m-1)t\).

Whichever child Shan-Yu keeps, induction guarantees victory.

It remains to show that Mulan can force an integer multiple of \(t\).

Suppose the initial triangle contains no such angle. Choose its largest angle \(a\), and denote the other two by \(b,c\).

We claim that there is an integer \(j\) satisfying
\[
b<jt<b+a.
\tag{2}
\]

If \(k\ge3\), then
\[
a\ge\frac13\ge t.
\]
An interval of length at least \(t\) whose endpoints are not multiples of \(t\) contains a multiple of \(t\). Here neither endpoint is a multiple, because
\[
b+a=1-c
\]
and \(1\) is a multiple of \(t\).

If \(k=2\), both smaller angles satisfy \(b,c<1/2\), so
\[
b<\frac12<1-c=b+a.
\]
Thus (2) holds in this case as well.

Mulan now chooses
\[
x=jt-b,\qquad y=a-x.
\]
Both are positive by (2).

The two new angles at the cutting point are
\[
b+x=jt,\qquad
1-b-x=(k-j)t.
\]

Therefore both resulting triangles contain an integer multiple of \(t\). By the induction already proved, Mulan wins in finitely many steps.

Hence precisely the following angles work:
\[
\boxed{\theta=\frac{180^\circ}{k},\quad k=2,3,4,\ldots.}\qquad\square
\]

---

## Problem 5

The complete family of solutions is
\[
\boxed{f(x)=x+c\quad(c\ge0).}
\]

### Step 1. Determine the iterates of \(f\)

Substitute \(x=f(y)\) into the given inequalities. Both outer expressions become \(f(y)\), so
\[
f(f(y))+y=2f(y).
\tag{1}
\]

Define
\[
g(x)=f(x)-x.
\]

Equation (1) becomes
\[
g(f(y))=g(y).
\tag{2}
\]

Consequently, induction gives
\[
f^{\,m}(y)=y+mg(y)
\qquad(m=0,1,2,\ldots).
\tag{3}
\]

All these iterates are positive. Therefore \(g(y)\) cannot be negative, and hence
\[
\boxed{g(y)\ge0\quad\text{for all }y>0.}
\tag{4}
\]

### Step 2. Derive a quantitative bound

Observe that
\[
f(x)+y=x+f(y)+g(x)-g(y).
\]

The original inequalities thus imply
\[
2\sqrt{xf(y)}-x-f(y)
\le g(x)-g(y)
\le \sqrt{2(x^2+f(y)^2)}-x-f(y).
\]

The lower bound is
\[
-\frac{(x-f(y))^2}{(\sqrt x+\sqrt{f(y)})^2},
\]
while the upper bound is
\[
\frac{(x-f(y))^2}
{\sqrt{2(x^2+f(y)^2)}+x+f(y)}.
\]

Both denominators are at least \(x+f(y)\). Therefore
\[
\boxed{
|g(x)-g(y)|
\le\frac{(x-f(y))^2}{x+f(y)}
}
\qquad(x,y>0).
\tag{5}
\]

### Step 3. All positive values of \(g\) coincide

Suppose
\[
g(a)=u>0,\qquad g(b)=v>0.
\]

By (2) and (3),
\[
g(a+mu)=u,\qquad g(b+nv)=v
\]
for all nonnegative integers \(m,n\).

For each sufficiently large \(n\), choose a nonnegative integer \(m\) such that
\[
|a+mu-(b+(n+1)v)|\le u.
\]
This is possible because the points \(a+mu\) form an arithmetic progression with common difference \(u\).

Apply (5) with
\[
x=a+mu,\qquad y=b+nv.
\]
Since \(f(y)=b+(n+1)v\), we get
\[
|u-v|
\le
\frac{u^2}{a+mu+b+(n+1)v}.
\]

Letting \(n\to\infty\), the right-hand side tends to zero. Thus
\[
u=v.
\]

It follows that either \(g\equiv0\), or there exists a constant \(c>0\) such that
\[
g(x)\in\{0,c\}
\qquad\text{for every }x>0.
\tag{6}
\]

### Step 4. Exclude a mixture of zero and positive values

Suppose that \(c>0\) exists as in (6), and that \(g(z)=0\) for some \(z>0\).

Then \(f(z)=z\). Applying (5) with \(y=z\) gives
\[
g(x)\le\frac{(x-z)^2}{x+z}\le |x-z|.
\]

In particular, whenever \(|x-z|<c\), we have \(g(x)<c\), so (6) forces
\[
g(x)=0.
\]

The same argument applies around every zero of \(g\).

For any \(w>0\), divide the segment from \(z\) to \(w\) into finitely many subintervals of length less than \(c\). Starting from \(g(z)=0\), repeated application of the preceding observation gives \(g(w)=0\).

Thus \(g\equiv0\), contradicting the existence of a positive value \(c\).

Therefore \(g\) is constant in every case, and
\[
f(x)=x+c,\qquad c\ge0.
\]

### Step 5. Verification

For \(f(x)=x+c\), the required inequalities become
\[
\sqrt{\frac{x^2+(y+c)^2}{2}}
\ge \frac{x+y+c}{2}
\ge \sqrt{x(y+c)}.
\]

These are exactly the quadratic mean–arithmetic mean–geometric mean inequalities for the positive numbers \(x\) and \(y+c\).

Every such function works. Hence
\[
\boxed{f(x)=x+c,\qquad c\ge0.}\qquad\square
\]

---

## Problem 6

We prove that only finitely many primes are needed to determine membership in the sequence.

Let
\[
\mathcal A=\{a_1,a_2,a_3,\ldots\}.
\]

The sequence is well-defined because a sufficiently large multiple of the product of the preceding terms is always an admissible candidate.

For an integer \(m>1\), let
\[
P(m)=\{p\text{ prime}:p\mid m\}
\]
be its set of prime divisors.

### Step 1. A characterization of membership

For every integer \(m>a_1\), the greedy rule gives
\[
\boxed{
m\in\mathcal A
\iff
\gcd(m,a_i)>1
\text{ for every }a_i<m.
}
\tag{1}
\]

Indeed, the forward implication follows from the construction.

Conversely, if \(m\notin\mathcal A\), take consecutive terms satisfying
\[
a_j<m<a_{j+1}.
\]
Since \(a_{j+1}\) was selected as the smallest admissible integer greater than \(a_j\), the integer \(m\) must be coprime to at least one of \(a_1,\ldots,a_j\).

This proves (1).

### Step 2. Identify the terms that impose new conditions

Call a term \(a_j\) **essential** if there is no earlier term \(a_i\) satisfying
\[
P(a_i)\subseteq P(a_j).
\]

In particular, \(a_1\) is essential.

Every term \(a_j\) contains the prime-divisor set of some essential term \(a_i\) with \(i\le j\).

To see this, if \(a_j\) is not essential, pass to an earlier term whose prime-divisor set is contained in its own. Repeat until an essential term is reached. The indices strictly decrease, so the process terminates.

Consequently, when testing whether an integer shares a prime divisor with every earlier term, it suffices to test the earlier essential terms.

Our main claim is that there are only finitely many essential terms.

### Step 3. Bound the primes occurring in essential terms

For each integer \(k\) with
\[
1\le k\le a_1,
\]
there are two possibilities.

**Case A.** Some term of the sequence is coprime to \(k\).

Choose one such term and denote it by \(b_k\).

**Case B.** Every term of the sequence has a common prime divisor with \(k\).

In this case \(k>1\). Choose a positive integer \(r_k\) sufficiently large that
\[
b_k=k^{r_k}>a_1.
\]

Because \(k\) shares a prime divisor with every term of the sequence, so does \(b_k\). By (1),
\[
b_k\in\mathcal A.
\]
Moreover,
\[
P(b_k)=P(k).
\]

There are only finitely many values of \(k\) under consideration. Hence we can choose an integer \(B\) larger than \(a_1\) and all the selected numbers \(b_k\).

We claim that **every prime divisor of every essential term is at most \(B\)**.

Suppose otherwise. Choose the earliest essential term \(a_j\) having a prime divisor \(p>B\), and write
\[
a_j=pk.
\]

By the minimality of \(j\), no earlier essential term is divisible by \(p\).

Since \(a_j\) shares a prime divisor with every earlier essential term, removing the factor \(p\) preserves that property. Thus \(k\) shares a prime divisor with every earlier essential term.

By Step 2, it follows that
\[
\gcd(k,a_i)>1
\qquad\text{for every }i<j.
\tag{2}
\]

We now distinguish two possibilities.

#### If \(k>a_1\)

Since \(k<a_j\), every sequence term smaller than \(k\) occurs before \(a_j\).

By (2) and the membership characterization (1),
\[
k\in\mathcal A.
\]

But \(k\) is an earlier term and
\[
P(k)\subseteq P(a_j),
\]
contradicting the essentiality of \(a_j\).

#### If \(k\le a_1\)

By construction,
\[
b_k<B<p\le a_j.
\]
Thus \(b_k\) is an earlier term of the sequence.

If \(k\) belongs to Case A, then
\[
\gcd(k,b_k)=1,
\]
contradicting (2).

If \(k\) belongs to Case B, then
\[
P(b_k)=P(k)\subseteq P(a_j),
\]
again contradicting the essentiality of \(a_j\).

Both possibilities are impossible. This proves the claim.

### Step 4. There are only finitely many essential terms

Every essential term has all its prime divisors among the finitely many primes at most \(B\).

Furthermore, two essential terms cannot have the same prime-divisor set, because the later one would fail the definition of essentiality.

There are only finitely many subsets of a finite set. Hence there are only finitely many essential terms.

Denote them by
\[
e_1,e_2,\ldots,e_r.
\]

### Step 5. Obtain periodicity from the first term

We claim that for every integer \(m\ge a_1\),
\[
\boxed{
m\in\mathcal A
\iff
\gcd(m,e_j)>1
\quad\text{for every }1\le j\le r.
}
\tag{3}
\]

The forward implication holds because any two sequence terms share a common prime divisor.

For the reverse implication, suppose \(m\) shares a prime divisor with every essential term. Every sequence term contains the prime-divisor set of some essential term, so \(m\) shares a prime divisor with every sequence term.

If \(m>a_1\), membership follows from (1). If \(m=a_1\), membership is automatic.

This proves (3), including for integers smaller than the last essential term. This point ensures that the desired translation law holds from the beginning of the sequence.

Now let
\[
L=\prod_{\substack{p\text{ prime}\\p\mid e_1e_2\cdots e_r}}p.
\]

For each essential term \(e_j\), divisibility by any prime factor of \(e_j\) is unchanged when \(L\) is added. Hence
\[
\gcd(m,e_j)>1
\iff
\gcd(m+L,e_j)>1.
\]

Using (3), we conclude that
\[
m\in\mathcal A
\iff
m+L\in\mathcal A
\qquad(m\ge a_1).
\tag{4}
\]

Finally, let \(T\) be the number of sequence terms in the half-open interval
\[
[a_1,a_1+L).
\]
Clearly \(T\ge1\).

By (4), every subsequent interval of length \(L\),
\[
[a_1+jL,\ a_1+(j+1)L),
\qquad j=0,1,2,\ldots,
\]
contains exactly the same pattern of \(T\) sequence terms, translated by \(jL\).

Since the sequence is strictly increasing, corresponding terms in consecutive intervals differ by exactly \(L\) and their indices differ by exactly \(T\).

Therefore
\[
\boxed{a_{n+T}=a_n+L\qquad\text{for every positive integer }n.}
\]
This completes the proof. \(\square\)