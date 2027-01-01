# IMO 2026 — Problem 2

**Proof.** We use complex coordinates, with \(A=0\), \(B=1\), and \(C=z\), where \(\operatorname{Im}z>0\). Write
\[
x=\angle KBA=\angle ACL,\qquad
y=\angle BMK=\angle LCK,\qquad
u=\angle LNC=\angle LBK.
\]
Set
\[
w=e^{ix},\qquad t=\cos x,\qquad
r=\frac{\sin y}{\sin(x+y)},\qquad
h=\frac{\sin u}{\sin(x+u)}.
\]

Let \(k,l,o\) denote the complex coordinates of \(K,L,O\), respectively.

### 1. Expressing the angle conditions

By the sine rule in triangles \(BMK\) and \(CNL\),
\[
BK=\frac r2,\qquad CL=\frac{h|z|}{2}.
\]
Consequently,
\[
k=\frac{2-r\overline w}{2},
\qquad
l=\frac{z(2-hw)}2. \tag{1}
\]

Define
\[
U=\frac{\operatorname{Im}(zw)}{\sin x},
\qquad
V=\frac{\operatorname{Im}z}{\sin x},
\qquad R=|z|^2.
\]
Since \(\operatorname{Re}z=U-tV\), we have
\[
R=U^2-2tUV+V^2. \tag{2}
\]

The identity
\[
\overline w-h
=\frac{\sin x}{\sin(x+u)}e^{-i(x+u)}
\]
shows that \(BL\) is parallel to the complex vector \(\overline w-h\). Similarly, \(CK\) is parallel to \(z(w-r)\). Hence
\[
\operatorname{Im}((l-1)(w-h))=0,
\qquad
\operatorname{Im}((k-z)\overline z(\overline w-r))=0.
\]

Using (1) and \(w^2=2tw-1\), these become
\[
(2-2ht+h^2)U-hV=2, \tag{3}
\]
\[
(2-2rt+r^2)U-rV=2R. \tag{4}
\]

In particular, (3) gives \(U>0\).

### 2. Expressing the circumcentre condition

For complex numbers \(a,b\), write
\[
[a,b]=\frac{\operatorname{Im}(\overline a b)}{\sin x},
\qquad
a\cdot b=\operatorname{Re}(\overline a b).
\]
Because \(O\) is the circumcentre of \(AKL\),
\[
2o\cdot k=|k|^2,\qquad 2o\cdot l=|l|^2.
\]

Since \(M=1/2\) and \(N=z/2\), we want to prove
\[
2o\cdot(1-z)=\frac{1-R}{2}.
\]
By expressing \(1-z\) as a linear combination of \(k,l\), this is equivalent to
\[
\frac{1-R}{2}[k,l]
=|k|^2[1-z,l]-|l|^2[1-z,k]. \tag{5}
\]

Put
\[
P=4-4rt+r^2,\qquad Q=4-4ht+h^2.
\]
Directly from (1),
\[
\begin{aligned}
4|k|^2&=P,&4|l|^2&=RQ,\\
2[1-z,l]&=2V-hU+Rh,\\
2[1-z,k]&=r+2V-rU,\\
4[k,l]&=4V-2(r+h)U+rh(2tU-V).
\end{aligned}
\]
Thus (5) becomes
\[
\begin{aligned}
&(1-R)\bigl(4V-2(r+h)U+rh(2tU-V)\bigr)\\
&\qquad=P(2V-hU+Rh)-RQ(r+2V-rU).
\end{aligned}\tag{6}
\]

### 3. Verifying the identity

We prove (6) using (2)–(4). Introduce
\[
v=\frac VU,\qquad j=2t+v,
\qquad g=2-jr+r^2,\qquad f=2-jh+h^2.
\]
Equations (3) and (4) yield
\[
fU=2,\qquad gU=2R.
\]
Together with (2), these give the useful identity
\[
fg=4(1-2tv+v^2). \tag{7}
\]

Let
\[
s=r+h,\quad p=rh,\quad
a=2-p,\quad b=4-p,\quad
d=s-j,\quad e=s-4t.
\]
Then
\[
g=a+dr,\quad f=a+dh,\quad
P=b+er,\quad Q=b+eh.
\]
Also set
\[
W=4v-2s+p(2t-v).
\]

Multiplying (6) by \(f/U\) and substituting \(R=g/f\) and \(1/U=f/2\), we need to establish
\[
(f-g)W
=Pf(2v-h)-Qg(2v-r)+\frac{fg}{2}(Ph-Qr). \tag{8}
\]

The following identities follow by expansion:
\[
\begin{aligned}
f-g&=(h-r)d,\\
Pf-Qg&=(h-r)(bd-ea),\\
Phf-Qrg&=(h-r)\bigl(b(a+ds)+edp\bigr),\\
Ph-Qr&=(h-r)b.
\end{aligned}
\]

Therefore the right-hand side of (8) minus its left-hand side equals \(h-r\) times
\[
\begin{aligned}
E
&=2v(bd-ea)-b(a+ds)-edp+\frac b2fg-dW\\
&=d(pv-2s+2pt)-2va(v-2t)-ba+\frac b2fg\\
&=-2d^2-ajd-2va(v-2t)-ba+\frac b2fg.
\end{aligned}
\]
Here we used \(s=d+j\) and \(e=d+v-2t\).

But
\[
fg=(a+dr)(a+dh)=a^2+ajd+2d^2.
\]
Consequently,
\[
\begin{aligned}
E
&=a^2-fg-2va(v-2t)-ba+\frac b2fg\\
&=\frac a2\bigl(fg-4(1-2tv+v^2)\bigr)\\
&=0
\end{aligned}
\]
by (7).

This proves (8), hence (6) and (5). We conclude that
\[
\boxed{OM=ON}.
\]
\(\square\)

---

# IMO 2026 — Problem 3

**Answer.**
\[
\boxed{\displaystyle c=\frac{2^n}{2^{n+1}-1}}.
\]

We shall prove a more general result describing the exact value of the game after Liu Bang has made his marks.

### 1. The claiming stage

Suppose the final piece lengths, in decreasing order, are
\[
b_1\ge b_2\ge\cdots\ge b_k.
\]
Taking a largest remaining piece is an optimal strategy for each player. Indeed, taking a smaller piece instead cannot improve the outcome, by exchanging the roles of that piece and a largest remaining piece in the subsequent play.

Thus Liu Bang's advantage over Xiang Yu is
\[
D=b_1-b_2+b_3-b_4+\cdots.
\]
His total length is therefore
\[
\frac{1+D}{2}.
\]

We use the following observation.

**Lemma.** The quantity \(D\) is the minimum possible sum of the absolute differences of paired piece lengths, with one piece left unpaired and contributing its entire length if \(k\) is odd.

**Proof.** If \(k\) is odd, append a piece of length zero. It suffices to consider an even number of lengths.

An optimal pairing can always pair the two largest lengths. Indeed, suppose they are paired with \(x,y\), respectively. Then
\[
(b_1-x)+(b_2-y)
\ge (b_1-b_2)+|x-y|.
\]
Replacing the two pairs accordingly does not increase the sum. Induction now gives the consecutive pairing
\[
(b_1,b_2),(b_3,b_4),\ldots,
\]
whose cost is exactly \(D\). \(\square\)

### 2. The exact value after Liu Bang's marks

Suppose Liu Bang has divided the stick into \(m\le n+1\) intervals of lengths
\[
x_1,\ldots,x_m.
\]
Define
\[
\delta=\min_{\substack{\varepsilon_i\in\{-1,0,1\}\\
(\varepsilon_1,\ldots,\varepsilon_m)\ne(0,\ldots,0)}}
\left|\sum_{i=1}^m\varepsilon_i x_i\right|.
\]

We first show that Xiang Yu can ensure
\[
D\le\delta.
\]

Choose disjoint subsets \(I,J\subseteq\{1,\ldots,m\}\), with nonempty union, such that
\[
\delta=\left|\sum_{i\in I}x_i-\sum_{j\in J}x_j\right|.
\]
Write \(s=|I|+|J|\).

Imagine placing the intervals indexed by \(I\) consecutively in one row and those indexed by \(J\) consecutively in another, aligning their left endpoints.

Cut the intervals wherever an endpoint of the opposite row lies strictly inside them. This produces matching pieces of equal length throughout the common portion of the two rows. The remaining unmatched pieces have total length \(\delta\).

This requires at most \(s-1\) cuts. Indeed, the internal endpoints of the two rows account for at most \(s-2\) cuts, and the endpoint of the shorter row accounts for at most one more. If one row is empty, no such cuts are needed.

For each of the other \(m-s\) original intervals, make one cut at its midpoint, producing an equal pair.

The total number of cuts is at most
\[
(s-1)+(m-s)=m-1\le n.
\]
All the matching pieces can be paired at zero cost. The remaining pieces can be paired arbitrarily, with cost at most their total length \(\delta\). By the lemma,
\[
D\le\delta. \tag{9}
\]

We next show that when \(m=n+1\), Liu Bang can guarantee
\[
D\ge\delta.
\]

Consider any cuts made by Xiang Yu and use the optimal pairing from the lemma. Construct a multigraph with the \(m\) original intervals as vertices. Each pair of final pieces gives an edge between the original intervals containing the two pieces. Loops and multiple edges are permitted.

There are at most
\[
m+n=2m-1
\]
final pieces, so the graph has at most \(m-1\) edges.

Consequently, some connected component is a tree. Otherwise every component would have at least as many edges as vertices.

Choose such a tree component and assign signs \(+1,-1\) to its vertices according to its bipartition. Assign sign zero to all vertices outside the component.

Consider the resulting signed sum
\[
S=\sum_{i=1}^m\varepsilon_i x_i.
\]
Every paired piece belonging to the tree is paired with a piece of opposite sign. Its pair therefore contributes a signed difference of lengths to \(S\). Any unpaired piece in the component contributes its signed length.

By the triangle inequality,
\[
|S|\le D.
\]
The sign assignment is nonzero, so the definition of \(\delta\) gives
\[
D\ge |S|\ge\delta. \tag{10}
\]

Together, (9) and (10) establish the exact advantage \(\delta\) when Liu Bang makes \(n\) marks.

### 3. Optimizing the original lengths

For the upper bound, we may assume Liu Bang makes exactly \(n\) marks. To justify this, if he makes fewer, Xiang Yu can use one additional cut beyond the construction in (9) to split the unmatched remainder into equal matching pieces, as follows.

In the two-row construction, align the shorter row with the **middle** of the longer row, leaving two tails of equal total length. Match these tails against each other by the same endpoint-refinement procedure. Equivalently, concatenate all \(m\) intervals in their original order and fold the resulting unit interval at its midpoint. Cut at the midpoint and at the reflections of all existing internal endpoints. This requires at most \(m\le n\) new marks and produces equal pairs throughout. Thus \(D=0\) is achievable whenever \(m\le n\).

Now let \(m=n+1\). Consider the \(2^m\) subset sums
\[
\sum_{i\in I}x_i,\qquad I\subseteq\{1,\ldots,m\}.
\]
All lie in \([0,1]\). Two of them must differ by at most
\[
\frac1{2^m-1}.
\]
Their difference is a nonzero choice of coefficients from \(\{-1,0,1\}\), so
\[
\delta\le\frac1{2^m-1}.
\]

Equality is attained by choosing
\[
x_i=\frac{2^{i-1}}{2^m-1},
\qquad i=1,\ldots,m.
\]
Indeed, their subset sums are precisely
\[
0,\frac1{2^m-1},\frac2{2^m-1},\ldots,1,
\]
each occurring exactly once.

Hence the largest guaranteed advantage is
\[
D=\frac1{2^{n+1}-1}.
\]
Liu Bang's largest guaranteed total length is
\[
\boxed{\displaystyle
c=\frac12\left(1+\frac1{2^{n+1}-1}\right)
=\frac{2^n}{2^{n+1}-1}}.
\]
\(\square\)

---

# IMO 2026 — Problem 6

**Proof.** The key is to show that a finite set of primes suffices to witness every required common divisor.

Let
\[
A=a_1,\qquad \mathcal S=\{a_1,a_2,\ldots\}.
\]

Every multiple of \(A\) greater than \(A\) belongs to \(\mathcal S\), since it shares a divisor greater than \(1\) with every sequence term. In particular, the sequence is well-defined and unbounded.

We shall repeatedly use the following consequence of the greedy rule:

> An integer \(m>A\) belongs to \(\mathcal S\) if and only if it has a common divisor greater than \(1\) with every member of \(\mathcal S\) smaller than \(m\).

### 1. Constructing a finite set of primes

For each integer \(b\) with \(1\le b\le A\), consider whether some term of the sequence is coprime to \(b\).

If such a term exists, let \(c_b\) be the first one.

Choose an integer \(B>A\) larger than every defined \(c_b\). This is possible because there are only finitely many choices of \(b\).

Let
\[
\mathcal P=\{p:p\text{ is prime and }p\le B\}.
\]

We claim that **any two members of \(\mathcal S\) have a common prime factor belonging to \(\mathcal P\)**.

Suppose otherwise. Choose a counterexample \(x<y\) with \(x\) as small as possible.

Since \(x,y\in\mathcal S\), they have a common prime factor \(p\). By assumption,
\[
p>B.
\]
Write
\[
x=pb.
\]

We distinguish two cases.

**Case 1. \(b>A\).**

Every sequence term \(a_i<b\) is also smaller than \(x\), so
\[
\gcd(a_i,x)>1.
\]

If \(\gcd(a_i,b)=1\), then \(p\mid a_i\), and the pair \(a_i,x\) would have no common prime factor at most \(B\). Indeed, any common prime factor other than \(p\) would divide \(b\).

This contradicts the minimality of \(x\), because \(a_i<x\).

Therefore every sequence term smaller than \(b\) has a common divisor greater than \(1\) with \(b\). The greedy rule implies
\[
b\in\mathcal S.
\]

But \(b<x<y\). By the minimality of \(x\), the pair \(b,y\) has a common prime factor at most \(B\). That prime also divides \(x=pb\), contradicting our choice of \(x,y\).

**Case 2. \(b\le A\).**

Every prime factor of \(b\) is at most \(A<B\). Since \(x,y\) have no common prime factor at most \(B\), we have
\[
\gcd(b,y)=1.
\]
Thus \(c_b\) is defined, and
\[
c_b<B<p<x.
\]

By its definition,
\[
\gcd(c_b,b)=1.
\]
Also \(p>c_b\), so \(p\nmid c_b\). Hence
\[
\gcd(c_b,x)=\gcd(c_b,pb)=1.
\]
This is impossible because \(c_b,x\in\mathcal S\).

Both cases lead to contradictions, proving the claim.

### 2. Characterizing all sequence terms by finitely many primes

For each positive integer \(m\), define
\[
F(m)=\{p\in\mathcal P:p\mid m\}.
\]

We now prove that for every \(m\ge A\),
\[
m\in\mathcal S
\quad\Longleftrightarrow\quad
F(m)\cap F(a_i)\ne\varnothing
\quad\text{for every }i\ge1. \tag{1}
\]

The forward implication follows from the claim. Each sequence term also has a prime factor in \(\mathcal P\), since it shares one with \(A\).

Conversely, suppose the right-hand side holds. Then \(m\) has a common divisor greater than \(1\) with every sequence term, in particular with every sequence term smaller than \(m\). If \(m>A\), the greedy rule implies \(m\in\mathcal S\). The case \(m=A\) is immediate.

This proves (1).

### 3. Establishing periodicity from the first term

Set
\[
L=\prod_{p\in\mathcal P}p.
\]
For every positive integer \(m\) and every \(p\in\mathcal P\),
\[
p\mid m\quad\Longleftrightarrow\quad p\mid m+L.
\]
Thus
\[
F(m)=F(m+L).
\]
By (1), for every \(m\ge A\),
\[
m\in\mathcal S\quad\Longleftrightarrow\quad m+L\in\mathcal S. \tag{2}
\]

Let
\[
T=\bigl|\mathcal S\cap[A,A+L)\bigr|.
\]
Clearly \(T\ge1\).

By (2), each successive interval
\[
[A+kL,A+(k+1)L),\qquad k=0,1,2,\ldots,
\]
contains exactly the translate by \(kL\) of the sequence terms in \([A,A+L)\).

Since the sequence is strictly increasing, corresponding terms in successive intervals have indices differing by exactly \(T\). Therefore
\[
\boxed{a_{n+T}=a_n+L\qquad\text{for every }n\ge1}.
\]
\(\square\)