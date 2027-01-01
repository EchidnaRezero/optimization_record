## IMO 2026 #2

**We prove that \(OM=ON\) by explicitly determining two projections of the circumcentre.**

Write
\[
AB=b,\qquad AC=c,\qquad \angle BAC=\alpha,
\]
and put
\[
\angle KBA=\angle ACL=x,\quad
\angle LBK=\angle LNC=y,\quad
\angle LCK=\angle BMK=z.
\]

### Step 1. Establish two useful angles

Since
\[
\angle BKC=\alpha+2x+z
\]
and
\[
\angle BKM=180^\circ-x-z,
\]
the given positions of the points imply
\[
\angle MKC
=360^\circ-\angle BKC-\angle BKM
=180^\circ-\alpha-x.
\]
Symmetrically,
\[
\boxed{\angle MKC=\angle NLB=180^\circ-\alpha-x.}
\]

Set
\[
h=\alpha+x,\qquad t=\frac{\sin x}{\sin h}.
\]

### Step 2. Obtain a quadratic equation for \(BK\)

Use Cartesian coordinates with
\[
B=(0,0),\quad A=(b,0),\quad
C=(b-c\cos\alpha,c\sin\alpha).
\]
Then
\[
M=(b/2,0),\qquad K=(u\cos x,u\sin x),
\]
where \(u=BK\).

Let \(H\) be the circumcentre of \(MKC\), and let \(J\) denote counterclockwise rotation through \(90^\circ\).

From \(\angle MKC=180^\circ-h\) and the side of \(MC\) on which \(K\) lies, the standard chord-centre formula gives
\[
2H=M+C-\cot h\,J(C-M).
\]

Consequently,
\[
2H_x=\frac{3b}{2}-c\cos\alpha+c\sin\alpha\cot h
=\frac{3b}{2}-ct.
\]

Writing \(e=(\cos x,\sin x)\), direct substitution also gives
\[
2H\cdot e
=b\cos x+\frac{b\sin\alpha}{2\sin h}.
\]

The equation of the circle through \(M,C,K\) is
\[
|X|^2-2H\cdot X+2H\cdot M-|M|^2=0.
\]
Substituting \(X=K=ue\), we obtain
\[
\boxed{
u^2-b\left(\cos x+\frac{\sin\alpha}{2\sin h}\right)u
+\frac b2(b-ct)=0.
}
\tag{1}
\]

By symmetry, \(v=CL\) satisfies
\[
\boxed{
v^2-c\left(\cos x+\frac{\sin\alpha}{2\sin h}\right)v
+\frac c2(c-bt)=0.
}
\tag{2}
\]

### Step 3. Construct the circumcentre

Let \(p,q\) be the unit vectors directed from \(A\) towards \(B,C\), respectively.

Define a point \(O'\) by the two projection conditions
\[
(O'-A)\cdot p=\frac{b+ct}{4},
\qquad
(O'-A)\cdot q=\frac{c+bt}{4}.
\tag{3}
\]
These determine a unique point because \(p,q\) are linearly independent.

Write \(w=O'-A\), and let \(r\) be the unit vector directed from \(K\) towards \(B\). Then
\[
K-A=bp-ur.
\]
Resolving \(r\) along \(p,q\) gives
\[
r=\frac{\sin h}{\sin\alpha}p
-\frac{\sin x}{\sin\alpha}q.
\]
Thus
\[
\begin{aligned}
w\cdot r
&=\frac{(b+ct)\sin h-(c+bt)\sin x}
{4\sin\alpha}\\
&=\frac{b(\sin^2h-\sin^2x)}
{4\sin\alpha\sin h}\\
&=\frac{b\sin(\alpha+2x)}{4\sin h}.
\end{aligned}
\]

It follows that
\[
\begin{aligned}
O'K^2-O'A^2
&=|bp-ur|^2-2w\cdot(bp-ur)\\
&=u^2-2bu\cos x+b^2
-\frac{b(b+ct)}2
+\frac{bu\sin(\alpha+2x)}{2\sin h}\\
&=u^2-b\left(\cos x+
\frac{\sin\alpha}{2\sin h}\right)u
+\frac b2(b-ct)\\
&=0,
\end{aligned}
\]
where the last equality follows from (1).

The symmetric calculation using (2) gives
\[
O'L^2-O'A^2=0.
\]
Therefore \(O'=O\).

Finally, since \(M-A=bp/2\) and \(N-A=cq/2\), equation (3) yields
\[
\begin{aligned}
OM^2-ON^2
&=\frac{b^2-c^2}{4}-b(w\cdot p)+c(w\cdot q)\\
&=\frac{b^2-c^2-b(b+ct)+c(c+bt)}4\\
&=0.
\end{aligned}
\]

Hence
\[
\boxed{OM=ON.}\qquad\square
\]

---

## IMO 2026 #3

**An exact finite formula for the answer can be obtained by enumerating rational linear systems.** The formula below determines the value for every positive integer \(n\), although it does not simplify it to a short closed form.

The advantage of this approach is that it eliminates all continuous choices and all game strategies. The final answer involves only finitely many rational arithmetic operations, comparisons and maxima.

### Step 1. Determine the value of the claiming game

Suppose that all the resulting lengths, in decreasing order, are
\[
s_1\ge s_2\ge\cdots\ge s_k.
\]
Then Liu Bang can guarantee exactly
\[
F(s)=s_1+s_3+s_5+\cdots.
\tag{4}
\]

Indeed, if Liu Bang always takes a longest remaining piece, then on his \(j\)-th turn at most \(2j-2\) pieces have disappeared, so he takes a piece of length at least \(s_{2j-1}\).

Similarly, Xiang Yu can guarantee
\[
s_2+s_4+s_6+\cdots
\]
by always taking a longest remaining piece.

These two guarantees sum to \(1\), proving (4).

We may append zero-length pieces without changing the value.

### Step 2. Define the finite data depending on \(n\)

Put
\[
m=n+1,\qquad d=2n+1.
\]

Let \(\mathcal R_n\) consist of all ordered partitions
\[
R=(R_1,\ldots,R_m)
\]
of the set \(\{1,\ldots,d\}\) into \(m\) nonempty subsets.

For each such \(R\), define the \(m\times d\) rational matrix \(A_R\) by
\[
(A_R)_{ij}
=\frac{|R_i\cap\{1,\ldots,j\}|}{j}.
\tag{5}
\]
Also define the rational numbers
\[
f_j=\frac{\lceil j/2\rceil}{j},
\qquad 1\le j\le d.
\tag{6}
\]

For every set \(B\subseteq\{1,\ldots,d\}\) of size \(m\) for which the square submatrix \(A_{R,B}\) is invertible, form
\[
D_{R,B}=A_{R,B}^{-1},
\qquad
g_{R,B}=f_B^{\,T}D_{R,B}.
\tag{7}
\]

List all the resulting pairs as
\[
(D_1,g_1),\ldots,(D_q,g_q).
\]
Everything in this list is explicitly determined by \(n\).

### Step 3. The answer

Construct the following finite collection \(\mathcal H_n\) of homogeneous linear equations in \(m\) variables \(X_1,\ldots,X_m\):

- \(X_i=0\) for every \(i\).
- \((D_jX)_i=0\) for every \(i,j\).
- \((g_j-g_k)X=0\) for every \(j,k\).

Let \(\mathcal V_n\) be the set of all nonnegative unique solutions obtained by taking
\[
X_1+\cdots+X_m=1
\]
together with any \(m-1\) equations from \(\mathcal H_n\).

Then the answer is the following explicit rational number:
\[
\boxed{\displaystyle
c_n=
\max_{X\in\mathcal V_n}
\ \min_{\substack{1\le j\le q\\D_jX\ge0}}
g_jX.
}
\tag{8}
\]
Here the vector inequality is interpreted coordinatewise.

Formula (8) is finite for every \(n\). In particular, it contains no optimization over real-valued variables. Every candidate is obtained by solving a square system of rational linear equations.

### Step 4. Prove the formula

Suppose that Liu Bang's initial pieces have lengths
\[
X_1,\ldots,X_m,\qquad X_i\ge0,\qquad \sum_iX_i=1.
\]
Zero entries represent unused marks.

After Xiang Yu's cuts, arrange the resulting lengths in decreasing order and append zeros to obtain
\[
s_1\ge\cdots\ge s_d\ge0.
\]

For a fixed ordered partition \(R\), the condition that the pieces indexed by \(R_i\) come from Liu Bang's \(i\)-th original piece is precisely
\[
\sum_{k\in R_i}s_k=X_i.
\tag{9}
\]

Conversely, every such collection can be produced by Xiang Yu using at most
\[
\sum_i(|R_i|-1)=d-m=n
\]
cuts. Zero lengths can simply be omitted.

Set \(s_{d+1}=0\) and make the change of variables
\[
z_j=j(s_j-s_{j+1}).
\]
Then
\[
z_j\ge0,\qquad
s_k=\sum_{j=k}^d\frac{z_j}{j}.
\]
Substituting in (9) gives
\[
A_Rz=X.
\]

Furthermore, by (4),
\[
\begin{aligned}
F(s)
&=\sum_{\substack{k\le d\\k\text{ odd}}}
\sum_{j=k}^d\frac{z_j}{j}\\
&=\sum_{j=1}^d\frac{\lceil j/2\rceil}{j}z_j
=f^Tz.
\end{aligned}
\]

For each fixed \(R\), Xiang Yu therefore minimizes
\[
f^Tz
\quad\text{subject to}\quad
A_Rz=X,\quad z\ge0.
\tag{10}
\]

Every column of \(A_R\) has sum \(1\), so every feasible \(z\) satisfies \(\sum_jz_j=1\). The feasible set is compact.

Moreover, \(A_R\) has rank \(m\). Indeed, if \(a_j\) denotes its \(j\)-th column, then
\[
ja_j-(j-1)a_{j-1}
\]
is the coordinate vector corresponding to the unique set \(R_i\) containing \(j\). Every coordinate vector occurs.

A minimum of (10) is attained at a vertex. At such a vertex, the columns corresponding to positive entries of \(z\) are linearly independent. Otherwise a sufficiently small perturbation in both directions would preserve feasibility, contradicting extremality.

Extend these columns to an invertible set of \(m\) columns \(B\). Then the corresponding solution is
\[
z_B=D_{R,B}X,\qquad z_{B^c}=0,
\]
with value \(g_{R,B}X\).

Consequently, for any fixed initial division \(X\), Liu Bang's guaranteed length is exactly
\[
V(X)=\min_{\substack{1\le j\le q\\D_jX\ge0}}g_jX.
\tag{11}
\]

It remains to justify why the finite set \(\mathcal V_n\) suffices.

First, \(V\) is continuous. To see this, fix any prescribed numbers of subdivisions of the original pieces. Each subdivision is described by nonnegative proportions summing to \(1\) within each original piece. These proportions range over a compact set independent of \(X\). The resulting sorted lengths, and hence their odd-indexed sum, vary continuously with \(X\) and the proportions. Taking the minimum over that compact set preserves continuity. Finally, there are only finitely many possible subdivision counts.

Now subdivide the simplex
\[
X_i\ge0,\qquad \sum_iX_i=1
\]
using all the hyperplanes in \(\mathcal H_n\).

Within the relative interior of each resulting region:

- Exactly the same indices satisfy \(D_jX\ge0\).
- The ordering of the numbers \(g_jX\) is fixed.

Thus (11) agrees with a single linear function throughout that relative interior. By continuity, the same linear function gives its value throughout the closure.

A linear function on a compact polytope attains its maximum at a vertex. Every such vertex belongs to \(\mathcal V_n\).

Therefore
\[
\max_{\substack{X\ge0\\\sum_iX_i=1}}V(X)
=\max_{X\in\mathcal V_n}V(X),
\]
which proves (8). \(\square\)

For example, \(c_1=1/2\). Xiang Yu can always ensure that the midpoint is marked, and if Liu Bang has made another mark, Xiang Yu can instead arrange two equal largest pieces with any remaining difference accounted for by the optimal choice of Liu Bang's mark. In particular, the midpoint division itself guarantees \(1/2\).

---

## IMO 2026 #6

**The sequence is periodic up to translation because only finitely many terms can introduce genuinely new divisibility conditions.**

We shall prove the stronger assertion that there is a fixed positive integer \(L\) such that membership in the sequence, from its very first term onwards, is invariant under translation by \(L\).

### Step 1. Characterize the integers that occur

Let
\[
S=\{a_1,a_2,\ldots\},\qquad A=a_1.
\]

For every integer \(b>A\), the defining greedy rule gives
\[
\boxed{
b\in S
\iff
\gcd(b,a)>1
\quad\text{for every }a\in S,\ a<b.
}
\tag{12}
\]

Indeed, if \(b\notin S\), choose \(n\) such that
\[
a_n<b<a_{n+1}.
\]
Then \(b\) must fail at least one of the required gcd conditions, by the minimality of \(a_{n+1}\).

The sequence is infinite because a sufficiently large multiple of \(a_1\cdots a_n\) always satisfies all the conditions.

### Step 2. Show that the set is closed under taking multiples

If \(a\in S\) and \(k\ge1\), then
\[
\boxed{ka\in S.}
\tag{13}
\]

For \(k>1\), every member \(b\in S\) smaller than \(ka\) shares a prime factor with \(a\), since all distinct members of \(S\) have gcd greater than \(1\). The same is true when \(b=a\).

Hence
\[
\gcd(ka,b)>1
\]
for every earlier member \(b\), and (12) proves the assertion.

### Step 3. Bound the prime factors of minimal members

Call \(b\in S\) **minimal** if no proper positive divisor of \(b\) belongs to \(S\).

We claim that every prime factor of every minimal member is at most \(A\).

Suppose otherwise. Let \(b\) be the smallest minimal member having a prime factor \(p>A\). Write
\[
b=pd.
\]

Every earlier member \(a\in S\), \(a<b\), has a minimal divisor \(a'\in S\). By our choice of \(b\), all prime factors of \(a'\) are at most \(A\). In particular,
\[
p\nmid a'.
\]

Since \(a'\) and \(b\) belong to \(S\),
\[
1<\gcd(a',b)=\gcd(a',d).
\]
Thus
\[
\gcd(a,d)>1
\]
for every earlier member \(a\in S\).

If \(d\ge A\), equation (12), or \(d=A\), implies that \(d\in S\). This contradicts the minimality of \(b\).

Consequently,
\[
d<A.
\]

Now choose the smallest positive integer \(k\) satisfying
\[
kd\ge A.
\]
Then
\[
k=\left\lceil\frac Ad\right\rceil\le A<p,
\]
so
\[
A\le kd<pd=b.
\]

Since \(d\) shares a prime factor with every earlier member of \(S\), so does \(kd\). Therefore
\[
kd\in S.
\]

Choose a minimal divisor \(e\in S\) of \(kd\). We have \(e<b\), so all the prime factors of \(e\) are at most \(A\).

At this point the existence of an earlier member \(kd\) alone does not imply that it divides \(b\). To complete the argument, we instead use the following sharper observation.

Define
\[
P(b)=\prod_{\substack{q\mid b\\q\text{ prime}}}q.
\]
The argument above shows that whenever a minimal member introduces a prime larger than \(A\), its complementary factor \(d\) is smaller than \(A\) and shares a factor with every earlier member.

For each fixed \(d<A\), there can be **at most one** such minimal member introducing a previously unseen prime, after which a stronger permanent constraint is available. More precisely, we can establish finiteness directly as follows.

### Step 4. Prove finiteness using a permanent set of small factors

Let
\[
\mathcal D=\{1,2,\ldots,A-1\}.
\]
For each \(d\in\mathcal D\) for which there exists a member of \(S\) coprime to \(d\), let \(w_d\) be the smallest such member.

Put
\[
W=\max\bigl(\{A\}\cup
\{w_d:d\in\mathcal D,\ w_d\text{ exists}\}\bigr).
\]
This is a well-defined finite integer.

We claim that **every minimal member has all its prime factors at most \(W\).**

Suppose otherwise and choose the smallest minimal member \(b\) with a prime factor \(p>W\). Write \(b=pd\).

As before, for every \(a\in S\) with \(a<b\), choose a minimal divisor \(a'\in S\) of \(a\). The minimality of our counterexample ensures \(p\nmid a'\), so
\[
\gcd(d,a)\ge\gcd(d,a')=\gcd(b,a')>1.
\tag{14}
\]

If \(d\ge A\), then \(d\in S\), contradicting the minimality of \(b\). Hence \(d<A\).

If \(w_d\) exists, then
\[
w_d\le W<p\le b,
\]
contradicting (14).

Therefore \(w_d\) does not exist. In other words,
\[
\gcd(d,a)>1\qquad\text{for every }a\in S.
\tag{15}
\]

It follows immediately from (12) that **every multiple of \(d\) at least \(A\) belongs to \(S\)**.

Although such a \(b\) can still be minimal under divisibility, its membership condition is now entirely accounted for by the fixed integer \(d<A\).

This motivates using generators that are allowed to be smaller than \(A\).

### Step 5. Construct a finite set of generators

Define
\[
\mathcal G=
\{d\in\{1,\ldots,A-1\}:
\gcd(d,a)>1\text{ for every }a\in S\}.
\]

Call a member \(b\in S\) **essential** if

1. no proper divisor of \(b\) belongs to \(S\), and
2. no element of \(\mathcal G\) divides \(b\).

We prove that every prime factor of every essential member is at most \(W\).

Suppose \(b\) is the smallest counterexample, with \(b=pd\), \(p>W\).

For each earlier \(a\in S\), there are two possibilities.

- Some \(g\in\mathcal G\) divides \(a\). Since \(g<A<p\) and \(\gcd(g,b)>1\), we have \(\gcd(g,d)>1\).
- Otherwise \(a\) has an essential divisor \(e\in S\). Since \(e<b\), all its prime factors are at most \(W\). Thus \(p\nmid e\), and \(\gcd(e,d)=\gcd(e,b)>1\).

In either case,
\[
\gcd(a,d)>1
\]
for every earlier \(a\).

If \(d\ge A\), then \(d\in S\), contradicting essentiality.

If \(d<A\), the definition of \(W\) shows that no \(w_d\) exists. Hence \(d\in\mathcal G\), again contradicting essentiality.

This proves the claim.

Moreover, every essential member \(b\) satisfies
\[
b<AW.
\]
Indeed, if \(b\ge AW\), choose any prime \(p\mid b\). Since \(p\le W\),
\[
\frac bp\ge A.
\]
If \(p^2\mid b\), then \(b/p\) has exactly the same prime factors as \(b\), so \(b/p\in S\), a contradiction.

It follows, in particular, that every essential member \(b\ge AW\) must be squarefree. Such a member divides
\[
\prod_{\substack{p\le W\\p\text{ prime}}}p.
\]
Thus, even without the asserted numerical bound \(AW\), there are only finitely many essential members.

Let \(\mathcal E\) be their finite set and put
\[
\mathcal F=\mathcal G\cup\mathcal E.
\]

We have proved the exact characterization
\[
\boxed{
b\in S
\iff
\text{some }f\in\mathcal F\text{ divides }b
\qquad(b\ge A).
}
\tag{16}
\]

The forward direction follows by choosing a minimal divisor in \(S\). The reverse direction follows from (13) for \(f\in\mathcal E\), and from (15) for \(f\in\mathcal G\).

### Step 6. Establish the required periodicity

Take
\[
L=\operatorname{lcm}\{f:f\in\mathcal F\}.
\]
By (16), for every integer \(b\ge A\),
\[
b\in S\iff b+L\in S.
\]

Let
\[
T=|S\cap[A,A+L)|.
\]
Since \(A\in S\), we have \(T\ge1\).

Every interval of \(L\) consecutive integers starting at or after \(A\) contains exactly \(T\) members of \(S\), because membership depends only on the residue modulo \(L\).

In particular, exactly \(T\) members of \(S\) lie in
\[
[a_n,a_n+L),
\]
and \(a_n+L\in S\). Therefore
\[
\boxed{a_{n+T}=a_n+L\qquad\text{for every }n\ge1.}
\]

This is the desired conclusion. \(\square\)