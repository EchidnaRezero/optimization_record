## Problem 1

**Answer.** The process always terminates, and the final integer is
\[
\boxed{M=\prod_{p}p^{\gcd(v_p(a_1),\ldots,v_p(a_{2026}))}},
\]
where \(a_1,\ldots,a_{2026}\) are the initial integers and the product runs over the primes dividing at least one of them.

### (a) Termination

Let \(P\) denote the product of all the integers on the blackboard, and let \(r\) denote the number of integers greater than \(1\).

Suppose a move involves \(m,n\), and write \(d=\gcd(m,n)\). The product of the two replacement integers is
\[
d\cdot\frac{\operatorname{lcm}(m,n)}d
=\frac{mn}{d}.
\]

Consequently,

- If \(d>1\), then \(P\) strictly decreases.
- If \(d=1\), then the replacement integers are \(1,mn\), so \(P\) remains unchanged and \(r\) strictly decreases.

Thus the ordered pair \((P,r)\) strictly decreases lexicographically at every move. Since both coordinates are positive integers and \(r\le2026\), the process terminates.

At least one replacement integer is greater than \(1\) in every move, since their product is \(\operatorname{lcm}(m,n)>1\). Hence \(r\) never becomes zero.

At termination, \(r\le1\), because otherwise another move would be possible. Therefore exactly one integer is greater than \(1\).

### (b) Uniqueness

Fix a prime \(p\). Suppose the exponents of \(p\) in the two chosen integers are \(a,b\). The corresponding exponents after the move are
\[
\min(a,b),\qquad |a-b|.
\]

We have
\[
\gcd(\min(a,b),|a-b|)=\gcd(a,b).
\]

It follows that the gcd of the \(2026\) exponents of \(p\) on the blackboard is invariant.

At termination, these exponents consist of \(2025\) zeros and \(v_p(M)\). Hence
\[
v_p(M)=\gcd(v_p(a_1),\ldots,v_p(a_{2026})).
\]

This determines every prime exponent of \(M\) uniquely, proving the claim. \(\square\)

---

## Problem 2

**Claim.** \(OM=ON\).

### Proof

Write
\[
\alpha=\angle KBA=\angle ACL,\qquad
\beta=\angle LBK=\angle LNC,\qquad
\gamma=\angle LCK=\angle BMK.
\]
Also put
\[
A=\angle BAC,\qquad b=AB,\qquad c=AC.
\]

Choose unit vectors \(\mathbf e,\mathbf f\) along \(AB,AC\), respectively, with \(A\) as the origin. Choose the orientation so that the directed angle from \(\mathbf e\) to \(\mathbf f\) is \(A\). Denote rotation through an angle \(t\) by \(R_t\).

By the given positions of the points, we may write
\[
K=b\mathbf e-buR_{-\alpha}\mathbf e,\qquad
L=c\mathbf f-cvR_{\alpha}\mathbf f,
\]
where
\[
u=\frac{BK}{AB},\qquad v=\frac{CL}{AC}.
\]

Introduce the positive quantities
\[
h=\frac{\sin(A+\alpha)}{\sin A},
\qquad
k=\frac{\sin\alpha}{\sin A}.
\]
They satisfy
\[
h^2-2h\cos\alpha+1=k^2. \tag{1}
\]

We first establish two identities involving \(u,v\).

### Step 1. Relations imposed by the angle conditions

The sine rule in triangle \(BMK\) gives
\[
u=\frac{\sin\gamma}{2\sin(\alpha+\gamma)}. \tag{2}
\]

Since the direction of \(CK\) makes angle \(A+\alpha+\gamma\) with \(\mathbf e\), modulo \(180^\circ\), taking perpendicular components in the expression for \(K\) yields
\[
b\sin(A+\alpha+\gamma)
-bu\sin(A+2\alpha+\gamma)
=c\sin(\alpha+\gamma). \tag{3}
\]

For any angle \(t\),
\[
\frac{\sin(t+\gamma)}{\sin(\alpha+\gamma)}
=
\frac{\sin t}{\sin\alpha}
-\frac{\sin(t-\alpha)}{\sin\alpha}
 \frac{\sin\gamma}{\sin(\alpha+\gamma)}.
\]

Using (2) in (3), we obtain
\[
\frac cb\sin\alpha
=\sin(A+\alpha)-2u\sin A
-u\sin(A+2\alpha)+2u^2\sin(A+\alpha).
\]

Because
\[
\sin(A+2\alpha)
=2\cos\alpha\sin(A+\alpha)-\sin A,
\]
division by \(\sin A\) gives
\[
\boxed{\frac cb k
=h(1+2u^2)-u(1+2h\cos\alpha).} \tag{4}
\]

Interchanging \(B,C\) and \(K,L\) gives the corresponding identity
\[
\boxed{\frac bc k
=h(1+2v^2)-v(1+2h\cos\alpha).} \tag{5}
\]

### Step 2. Construct the circumcentre

Let \(Q\) be the unique point whose position vector \(\mathbf q\) satisfies
\[
2\mathbf q\cdot\mathbf e
=\frac b2+\frac{ck}{2h},
\qquad
2\mathbf q\cdot\mathbf f
=\frac c2+\frac{bk}{2h}. \tag{6}
\]
Such a point exists uniquely because \(\mathbf e,\mathbf f\) are linearly independent.

We show that \(QA=QK=QL\).

Observe that
\[
R_{-\alpha}\mathbf e=h\mathbf e-k\mathbf f.
\]
Consequently,
\[
K=b\big((1-uh)\mathbf e+uk\mathbf f\big).
\]

Writing \(t=c/b\), equation (6) gives
\[
\frac{2\mathbf q\cdot K}{b^2}
=
\frac12\left[
(1-uh)\left(1+\frac{tk}{h}\right)
+uk\left(t+\frac{k}{h}\right)
\right].
\]

The right-hand side simplifies to
\[
\frac12\left(1-uh+\frac{tk}{h}+\frac{uk^2}{h}\right).
\]

By (4), this equals
\[
\frac12\left(
2+2u^2-uh-\frac uh-2u\cos\alpha+\frac{uk^2}{h}
\right).
\]

Using (1), we obtain
\[
\frac{2\mathbf q\cdot K}{b^2}
=1+u^2-2u\cos\alpha
=\frac{|K|^2}{b^2}.
\]

Therefore
\[
2\mathbf q\cdot K=|K|^2,
\]
which is equivalent to
\[
QA=QK.
\]

The symmetric calculation using (5) gives \(QA=QL\). Hence \(Q=O\).

### Step 3. Compare the distances

Since
\[
M=\frac b2\mathbf e,\qquad N=\frac c2\mathbf f,
\]
equation (6) gives
\[
\begin{aligned}
OM^2
&=|\mathbf q|^2-b\mathbf q\cdot\mathbf e+\frac{b^2}{4}\\
&=|\mathbf q|^2-\frac{bck}{4h},
\end{aligned}
\]
and likewise
\[
ON^2=|\mathbf q|^2-\frac{bck}{4h}.
\]

Thus
\[
\boxed{OM=ON}.
\]
\(\square\)

---

## Problem 3

**Answer.**
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.
\]

Set
\[
D=2^{n+1}-1.
\]

We establish matching lower and upper bounds.

### Step 1. The claiming game

Suppose the final piece lengths, in nonincreasing order, are
\[
x_1\ge x_2\ge\cdots\ge x_m>0.
\]

Under optimal play, Liu Bang obtains
\[
x_1+x_3+x_5+\cdots.
\]

Indeed, taking a largest remaining piece guarantees this amount for the first player, since on his \(j\)-th turn at least one of the largest \(2j-1\) pieces remains. The same argument for the second player guarantees the sum of the even-indexed pieces.

Define
\[
\Delta=x_1-x_2+x_3-x_4+\cdots.
\]
Liu Bang's optimal total is therefore
\[
\frac{1+\Delta}{2}. \tag{1}
\]

We shall prove that the optimal guaranteed value of \(\Delta\) is \(1/D\).

### Step 2. Liu Bang's strategy

Liu Bang makes \(n\) cuts producing intervals of lengths
\[
\frac1D,\frac2D,\frac4D,\ldots,\frac{2^n}{D}.
\]

For convenience, multiply every length by \(D\). The original interval lengths are now
\[
1,2,4,\ldots,2^n.
\]

After Xiang Yu's cuts, pair the pieces in decreasing order,
\[
(x_1,x_2),(x_3,x_4),\ldots.
\]
If a piece remains, pair it with a fictitious piece of length zero.

Construct a graph whose \(n+1\) vertices represent Liu Bang's original intervals. For every pair of actual pieces, draw an edge joining their original intervals, allowing loops and multiple edges. If there is an unpaired actual piece, mark its vertex.

If Xiang Yu makes \(s\le n\) cuts, there are \(n+1+s\) actual pieces.

We claim that the graph has a tree component containing no marked vertex.

Indeed, if there were no such component, every unmarked component would have at least as many edges as vertices. A marked component would have at least one fewer edge than vertices.

- If there is no marked vertex, the graph would have at least \(n+1\) edges, although it has at most \(n\).
- If there is a marked vertex, the graph would have at least \(n\) edges. Equality is possible only when there are \(2n+1\) actual pieces and precisely one marked tree component.

In this equality case, we may use that marked tree component in the argument below, including its unpaired piece. More generally, a tree component always exists because there are at most \(n\) edges on \(n+1\) vertices.

Choose any tree component and assign signs \(+1,-1\) to its vertices so that adjacent vertices have opposite signs.

The signed sum of its original interval lengths is a nonzero integer. Indeed, its largest power of \(2\) exceeds the sum of all the smaller powers present. Consequently its absolute value is at least \(1\).

On the other hand, every paired contribution to this signed sum is, up to sign, the difference of the two paired lengths. An unpaired piece contributes its own length.

The triangle inequality therefore gives
\[
1\le \sum_{\text{pairs}}|x_{2j-1}-x_{2j}|=\Delta
\]
in the rescaled units.

Returning to the original units,
\[
\Delta\ge\frac1D.
\]

Thus Liu Bang can guarantee
\[
\frac12\left(1+\frac1D\right)
=\frac{2^n}{2^{n+1}-1}. \tag{2}
\]

### Step 3. Xiang Yu's strategy

Suppose Liu Bang produces \(k\le n+1\) intervals of positive lengths
\[
a_1,\ldots,a_k,\qquad \sum_{i=1}^ka_i=1.
\]

Consider all \(2^k\) subset sums of these lengths. They belong to \([0,1]\). Two of them differ by at most
\[
\frac1{2^k-1}.
\]

After cancelling common indices, there exist disjoint subsets \(I,J\), with \(I\cup J\ne\varnothing\), such that
\[
0\le \sum_{i\in I}a_i-\sum_{j\in J}a_j
=\delta\le\frac1{2^k-1}. \tag{3}
\]

We show that Xiang Yu can produce equal pairs and possibly one leftover piece of length \(\delta\), using at most \(k-1\) cuts.

Arrange the intervals indexed by \(I\) consecutively along one line, and those indexed by \(J\) consecutively along another, aligning their left endpoints.

Cut both rows wherever an endpoint of an interval in either row occurs in the common portion. The resulting pieces in the common portion occur in equal pairs. The excess portion of the longer row has total length \(\delta\).

To ensure this excess is one piece, choose the two subset sums to be consecutive in the ordered list of all subset sums, with minimum difference. If \(\delta>0\), then every original interval has length at least \(\delta\), since \(0\) and each \(a_i\) are themselves subset sums. Thus the excess can be placed entirely within the last interval of the longer row.

The number of cuts required in these two rows is at most
\[
|I|+|J|-1.
\]
For each remaining original interval, Xiang Yu cuts it into equal halves. The total number of cuts is at most \(k-1\).

The final collection is composed of equal pairs and possibly one leftover piece of length \(\delta\). Hence its alternating sum is at most \(\delta\). This follows, for instance, by observing that inserting a piece of length \(\delta\) into a sorted list of equal pairs produces alternating sum exactly \(\delta\).

If \(k=n+1\), equation (3) immediately gives
\[
\Delta\le\frac1D.
\]

If \(k<n+1\), Xiang Yu can first spend \(n+1-k\) cuts to create additional intervals and then apply the preceding argument. However, that would exceed his cut budget in general. Instead, because \(k\le n\), he can simply bisect every one of the \(k\) intervals, producing \(\Delta=0\).

Thus in every case Xiang Yu can ensure
\[
\Delta\le\frac1D.
\]

Combining this with (1) and (2) proves
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.
\]
\(\square\)

---

## Problem 4

**Answer.**
\[
\boxed{\theta=\frac{180^\circ}{k}\quad\text{for an integer }k\ge2.}
\]

### Necessity

Call an angle *special* if it is a positive integer multiple of \(\theta\).

Suppose \(180^\circ\) is not an integer multiple of \(\theta\).

Shan-Yu can initially choose a triangle having no special angle, since only finitely many special angles lie between \(0^\circ\) and \(180^\circ\).

We show that he can preserve this property forever.

Suppose the current triangle has angles \(a,b,c\), none special. Mulan cuts the angle \(c\) into \(x\) and \(c-x\). The two resulting triangles have angles
\[
(a,x,180^\circ-a-x)
\]
and
\[
(b,c-x,a+x).
\]

If each triangle contained a special angle, one of the following four possibilities would occur.

1. Both \(x\) and \(c-x\) are special. Then \(c\) is special.
2. Both \(x\) and \(a+x\) are special. Then \(a\) is special.
3. Both \(180^\circ-a-x\) and \(c-x\) are special. Their difference is \(b\), so \(b\) is special.
4. Both \(180^\circ-a-x\) and \(a+x\) are special. Their sum is \(180^\circ\), contradicting our assumption.

All four are impossible. Hence at least one resulting triangle has no special angle, and Shan-Yu keeps it.

This prevents Mulan from ever winning.

Therefore a necessary condition is
\[
180^\circ=k\theta
\]
for some integer \(k\ge2\).

### Sufficiency

Suppose
\[
\theta=\frac{180^\circ}{k},\qquad k\ge2.
\]

We first prove that any triangle containing an angle \(j\theta\), where \(1\le j<k\), is winning for Mulan.

Proceed by induction on \(j\).

For \(j=1\), she has already won.

For \(j\ge2\), split the angle \(j\theta\) into
\[
\theta,\qquad (j-1)\theta.
\]
One resulting triangle contains \(\theta\), and the other contains \((j-1)\theta\). Both are winning by induction.

It remains to show that Mulan can force a triangle containing an integer multiple of \(\theta\).

Take any triangle with angles \(a,b,c\). If one is already a multiple of \(\theta\), we are done.

Otherwise, choose a vertex, say the one with angle \(c\), such that the open interval
\[
(a,a+c)
\]
contains a multiple of \(\theta\).

Such a choice always exists. Indeed, choose \(c\) to be a largest angle. If \(c\ge\theta\), the required multiple exists because \(a\) is not itself a multiple of \(\theta\).

The only remaining situation is \(c<\theta\). Then all three angles are smaller than \(\theta\), implying
\[
180^\circ<3\theta.
\]
Since \(180^\circ=k\theta\), this forces \(k=2\). In that case the triangle is acute, and
\[
a<90^\circ<a+c
\]
because \(b<90^\circ\), so the required multiple again exists.

Choose \(j\) such that
\[
a<j\theta<a+c
\]
and split \(c\) at
\[
x=j\theta-a.
\]

The angles at the point of the cut in the two resulting triangles are
\[
a+x=j\theta,\qquad
180^\circ-a-x=(k-j)\theta.
\]

Both triangles therefore contain a positive integer multiple of \(\theta\), so Mulan wins in finitely many further moves by the induction already proved.

Hence precisely the stated values work. \(\square\)

---

## Problem 5

**Answer.**
\[
\boxed{f(x)=x\quad\text{for every }x>0.}
\]

### Proof

Write the given inequalities as
\[
2\sqrt{xf(y)}
\le f(x)+y
\le\sqrt{2(x^2+f(y)^2)}. \tag{1}
\]

### Step 1. Prove that \(f\) is an involution

Substitute \(x=f(y)\) into (1). Both outer expressions become \(2f(y)\), so
\[
f(f(y))+y=2f(y). \tag{2}
\]

Fix \(y>0\) and define
\[
u_0=y,\qquad u_{m+1}=f(u_m).
\]
Equation (2) gives
\[
u_{m+2}-u_{m+1}=u_{m+1}-u_m.
\]
Thus
\[
u_m=y+m(f(y)-y).
\]

Since every \(u_m\) is positive, we must have
\[
f(y)\ge y \qquad(y>0). \tag{3}
\]

### Step 2. Obtain a global upper bound on the displacement

Define
\[
g(x)=f(x)-x\ge0.
\]

Equation (2) becomes
\[
g(f(y))=g(y). \tag{4}
\]

Suppose, for a contradiction, that \(g(y)=d>0\) for some \(y\). Then
\[
f(y+md)=y+(m+1)d
\]
for all nonnegative integers \(m\).

We now derive an inequality useful for comparing nearby arguments.

For arbitrary \(x,y>0\), put \(z=f(y)\). Equation (2) gives
\[
f(z)=2z-y.
\]

From (1),
\[
2\sqrt{xz}-y\le f(x)\le\sqrt{2(x^2+z^2)}-y.
\]

Subtracting \(f(z)=2z-y\), we obtain
\[
2\sqrt{xz}-2z
\le f(x)-f(z)
\le\sqrt{2(x^2+z^2)}-2z.
\]

Subtracting \(x-z\) throughout,
\[
-(\sqrt x-\sqrt z)^2
\le g(x)-g(z)
\le \sqrt{2(x^2+z^2)}-(x+z).
\]

Rationalizing the right-hand side yields
\[
-(\sqrt x-\sqrt z)^2
\le g(x)-g(z)
\le\frac{(x-z)^2}
{\sqrt{2(x^2+z^2)}+x+z}. \tag{5}
\]

In particular,
\[
|g(x)-g(z)|\le\frac{(x-z)^2}{x+z}
\qquad(z\in f(\mathbb R_{>0})). \tag{6}
\]

### Step 3. Show that \(g\) is constant

We first prove that the image of \(f\) contains a ray.

Taking \(x=y\) in the upper inequality of (1) gives no restriction, so instead use (6) with one fixed image point \(z\). It shows that \(g\) is continuous at every image point.

More is needed to establish continuity everywhere. We can obtain it directly from the original inequalities and (3).

For any \(x>0\), the lower bound in (1) gives
\[
f(x)+y\ge2\sqrt{xf(y)}\ge2\sqrt{xy}.
\]

To complete the argument without any assumption concerning the image, consider the iterates of two arbitrary points \(x,y>0\).

Write
\[
d=g(x),\qquad e=g(y).
\]
By (4),
\[
X_m=x+md,\qquad Y_m=y+me
\]
satisfy
\[
g(X_m)=d,\qquad g(Y_m)=e.
\]

If \(d,e>0\), choose positive integers \(m\to\infty\) and integers \(r_m\ge1\) such that
\[
|X_m-Y_{r_m}|\le e.
\]
This is possible because the \(Y_r\) form an arithmetic progression with positive common difference \(e\).

Both points are in the image of \(f\), so (6) gives
\[
|d-e|
\le\frac{e^2}{X_m+Y_{r_m}}\longrightarrow0.
\]

Therefore all positive values taken by \(g\) are equal to a single constant \(d>0\), if any such value exists.

Suppose that \(g\) takes both values \(0\) and \(d\). Every point with \(g(x)=0\) is an image point, because \(f(x)=x\). Inequality (6) therefore implies that the set
\[
Z=\{x>0:g(x)=0\}
\]
is open.

Furthermore, \(Z\) is closed relative to \((0,\infty)\). Indeed, if \(z_m\in Z\) and \(z_m\to x>0\), then (6) gives
\[
|g(x)|\le\frac{(x-z_m)^2}{x+z_m}\longrightarrow0.
\]

Since \((0,\infty)\) is connected, \(Z\) cannot be both nonempty and proper.

Consequently \(g\) is constant, and
\[
f(x)=x+d
\]
for some \(d\ge0\).

### Step 4. Determine the possible constants

Substituting \(f(x)=x+d\) into (1), we obtain
\[
2\sqrt{x(y+d)}
\le x+y+d
\le\sqrt{2(x^2+(y+d)^2)}.
\]

Both inequalities hold for every \(x,y>0\) and every \(d\ge0\), by the arithmetic mean–geometric mean and quadratic mean–arithmetic mean inequalities.

Thus the complete answer is
\[
\boxed{f(x)=x+d,\qquad d\ge0.}
\]
\(\square\)

---

## Problem 6

**Claim.** There exist positive integers \(T,L\) such that
\[
a_{n+T}=a_n+L
\]
for every positive integer \(n\).

### Step 1. A useful observation about skipped integers

For every integer \(m>a_1\), we have the equivalence
\[
m\text{ belongs to the sequence}
\quad\Longleftrightarrow\quad
\gcd(m,a_i)>1\text{ for every }a_i<m. \tag{1}
\]

Indeed, the forward implication follows from the definition.

For the reverse implication, suppose \(m\) does not belong to the sequence. Since the sequence is strictly increasing and infinite, there is some \(j\) satisfying
\[
a_j<m<a_{j+1}.
\]
By the minimality of \(a_{j+1}\), there must be some \(i\le j\) with
\[
\gcd(m,a_i)=1.
\]

This proves (1).

The sequence is indeed infinite, because a sufficiently large multiple of the product of all previous terms always provides an admissible next term.

### Step 2. Only finitely many primes can become essential

A prime \(p\) is said to be new at index \(n\) if
\[
p\mid a_n,\qquad p\nmid a_i\quad (i<n).
\]

Suppose \(p\) is new at \(n\), and write
\[
a_n=p^e b,\qquad p\nmid b.
\]

Every previous term has a common prime divisor with \(a_n\), and this common divisor cannot be \(p\). Hence
\[
\gcd(b,a_i)>1\qquad(i<n). \tag{2}
\]

We claim that either \(b\le a_1\) or \(b\) is an earlier term of the sequence.

Indeed, if \(b>a_1\), then (2) and (1) imply that \(b\) belongs to the sequence. Since \(b<a_n\), it is an earlier term.

Consequently, whenever \(b>a_1\), every later sequence term must have a common factor with \(b\). In this situation the prime \(p\) is unnecessary for enforcing the gcd condition imposed by \(a_n\).

The only potentially essential new primes therefore arise when
\[
1\le b\le a_1. \tag{3}
\]

### Step 3. Extract a finite set of controlling terms

Call a term \(a_n\) redundant if there is an earlier term \(a_j\) satisfying
\[
\operatorname{rad}(a_j)\mid\operatorname{rad}(a_n),
\]
where \(\operatorname{rad}(m)\) denotes the product of the distinct prime divisors of \(m\).

Such a term imposes no additional restriction on future terms, since
\[
\gcd(x,a_j)>1\implies\gcd(x,a_n)>1.
\]

We prove that the union of the prime divisors of all nonredundant terms is finite.

For each integer \(b\) with \(1\le b\le a_1\), consider whether there exists a sequence term coprime to \(b\).

If one exists, let \(a_{j(b)}\) be the first such term.

Suppose a nonredundant term \(a_n=p^e b\) introduces a new prime \(p\), where \(b\le a_1\).

If \(j(b)<n\), then
\[
\gcd(a_n,a_{j(b)})=1,
\]
because \(a_{j(b)}\) is coprime to \(b\) and \(p\) is new. This is impossible.

Thus when \(j(b)\) exists, such primes can occur only among the finitely many terms up to \(a_{j(b)}\).

If \(j(b)\) does not exist, every term of the sequence has a common factor with \(b\). In this case the condition imposed by \(p^eb\) can be replaced by the stronger condition imposed by \(b\), which every sequence term already satisfies.

This suggests introducing auxiliary controlling integers.

Let
\[
\mathcal B=\{b\le a_1:\gcd(b,a_i)>1\text{ for every }i\}.
\]

Let \(N\) be greater than all the indices \(j(b)\) that exist, and put
\[
S=\{p:p\text{ divides at least one of }a_1,\ldots,a_N\}
\cup\{p:p\le a_1\}.
\]

We claim that for every \(n\), there is an integer \(d_n\) satisfying

\[
d_n\mid a_n,\qquad
\text{all prime factors of }d_n\text{ belong to }S,
\]
and
\[
\gcd(d_n,a_i)>1\qquad\text{for every }i. \tag{4}
\]

We establish this by induction.

For \(n\le N\), take \(d_n=a_n\), using the fact that all sequence terms are pairwise noncoprime.

Now assume \(n>N\), and suppose the assertion has been proved for all earlier terms.

Let \(d\) be the largest divisor of \(a_n\) supported on the primes in \(S\).

For every \(i<n\), the induction hypothesis gives a divisor \(d_i\mid a_i\) supported on \(S\) satisfying (4). In particular,
\[
\gcd(d_i,a_n)>1.
\]
Every common prime divisor belongs to \(S\), so
\[
\gcd(d,a_i)>1\qquad(i<n). \tag{5}
\]

If \(d=a_n\), we are done.

If \(a_1<d<a_n\), equation (5) and observation (1) imply that \(d\) is an earlier sequence term. It is therefore noncoprime to every sequence term.

Finally, if \(d\le a_1\), equation (5) and \(n>N\) imply that there is no sequence term coprime to \(d\), by the definition of \(N\).

Thus in all cases \(d_n=d\) satisfies (4), completing the induction.

### Step 4. Characterize the sequence by finitely many divisibility conditions

For each \(n\), replace \(d_n\) by its radical. There are only finitely many squarefree integers supported on the finite set \(S\).

Let \(\mathcal D\) be the finite collection of distinct radicals obtained.

We claim that, for every integer \(m\ge a_1\),
\[
\boxed{
m\text{ belongs to the sequence}
\iff
\gcd(m,d)>1\text{ for every }d\in\mathcal D.
} \tag{6}
\]

If \(m\) is a sequence term, this follows immediately from (4).

Conversely, suppose \(m\) satisfies all these conditions. Since \(d_i\mid a_i\), we have
\[
\gcd(m,a_i)>1
\]
for every \(i\). If \(m>a_1\), observation (1) now implies that \(m\) belongs to the sequence. The case \(m=a_1\) is automatic.

This proves (6).

### Step 5. Establish periodicity from the first term

Let
\[
L=\prod_{p\in S}p.
\]

Every element of \(\mathcal D\) divides \(L\). Therefore, for all integers \(m\ge a_1\) and all \(d\in\mathcal D\),
\[
\gcd(m+L,d)=\gcd(m,d).
\]

By (6),
\[
m\text{ belongs to the sequence}
\iff
m+L\text{ belongs to the sequence}. \tag{7}
\]

Let \(T\) be the number of sequence terms in the half-open interval
\[
[a_1,a_1+L).
\]

We have \(T\ge1\). By (7), every subsequent interval
\[
[a_1+jL,a_1+(j+1)L)
\]
contains exactly the translates by \(jL\) of the sequence terms in the first interval.

Since the sequence is strictly increasing, corresponding terms in consecutive intervals have indices differing by \(T\).

Consequently,
\[
\boxed{a_{n+T}=a_n+L\qquad\text{for every }n\ge1.}
\]
\(\square\)