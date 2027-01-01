Problems 2 and 3 are proved below. I could not complete the proof of Problem 6; the observations given there do not establish the required periodicity.

## imo_2026_02

Write \([X,Y]\) for the determinant of two vectors and \(X\cdot Y\) for their dot product. Choose coordinates
\[
A=(0,0),\qquad B=(1,0),\qquad C=(u,v),
\]
where \(v>0\).

Write
\[
K=(1-x,-y).
\]
The equality \(\angle KBA=\angle ACL\) gives, for some \(t>0\),
\[
L=\bigl(u-t(ux+vy),\ v-t(vx-uy)\bigr).
\]

Define
\[
\begin{aligned}
F&=\frac{4}{u^2+v^2}
\left(
[K-B,L-B]\,(C-N)\cdot(L-N)
-(K-B)\cdot(L-B)\,[C-N,L-N]
\right),\\
G&=\frac4t
\left(
[L-C,K-C]\,(B-M)\cdot(K-M)
-(L-C)\cdot(K-C)\,[B-M,K-M]
\right).
\end{aligned}
\]
The two remaining angle equalities imply \(F=G=0\). Indeed, the directed angles represented by the two determinant-and-dot-product pairs in \(F\) agree, as do those in \(G\). The cross-multiplied equations remain valid even when one of the angles is a right angle.

Now put
\[
H=\det
\begin{pmatrix}
K_x&K_y&K\cdot K\\
L_x&L_y&L\cdot L\\
1-u&-v&(1-u^2-v^2)/2
\end{pmatrix}.
\]
Substitution of the coordinates above and direct expansion give the identity
\[
\begin{aligned}
2(vx-uy)H={}&(u^2+v^2)(-uy+vx-v+y)F\\
&+\bigl(tu^2y-tuy+tv^2y+tvx-v\bigr)G.
\end{aligned}
\]
Thus \((vx-uy)H=0\).

Moreover, \(vx-uy\ne0\). Otherwise \(BK\) would be parallel to \(AC\), which is impossible because \(K\) is strictly inside \(ABC\): in barycentric coordinates,
\[
K-B=-(\lambda+\mu)B+\mu C
\]
for some \(\lambda,\mu>0\). Hence \(H=0\).

Let \(O=(p,q)\). Since \(O\) is the circumcentre of \(AKL\),
\[
2O\cdot K=K\cdot K,\qquad 2O\cdot L=L\cdot L.
\]
As \(A,K,L\) are noncollinear, \(H=0\) therefore gives
\[
2O\cdot(B-C)=\frac{1-u^2-v^2}{2}.
\]
Using \(M=B/2\) and \(N=C/2\), this is precisely
\[
|O-M|^2=|O-N|^2.
\]
Consequently, \(OM=ON\).

*Python helped discover and verify the displayed algebraic identity; the proof follows by expansion.*

## imo_2026_03

The answer is
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.
\]

For a fixed collection of pieces, sort their lengths as
\[
p_1\ge p_2\ge\cdots.
\]
Taking the largest available piece is optimal for each player, so Liu Bang receives \(p_1+p_3+\cdots\).

Set
\[
d=\frac1{2^{n+1}-1}.
\]

**Lower bound.** Liu Bang makes \(n\) marks so that the initial interval lengths are
\[
d,\,2d,\,4d,\ldots,\,2^nd.
\]
After Xiang Yu makes \(k\le n\) marks, sort all resulting pieces by length and pair consecutive pieces:
\[
(p_1,p_2),\ (p_3,p_4),\ldots.
\]
There may be one unpaired piece.

Form a multigraph with one vertex for each initial interval. For each pair of pieces, draw an edge joining the vertices of the intervals containing them; loops are allowed. There are \(n+1\) vertices and at most \(n\) edges, so some connected component is a tree.

Assign opposite signs to adjacent vertices of that tree. The signed sum of its initial interval lengths is nonzero, because they are distinct powers of \(2\) times \(d\). Its absolute value is therefore at least \(d\).

Each paired contribution to this signed sum has absolute value equal to the difference of the two piece lengths. An unpaired piece contributes at most its own length. Thus
\[
d\le (p_1-p_2)+(p_3-p_4)+\cdots,
\]
where an unpaired final piece is included as the last term. It follows that Liu Bang receives at least
\[
\frac{1+d}{2}=\frac{2^n}{2^{n+1}-1}.
\]

**Upper bound.** If Liu Bang makes fewer than \(n\) marks, there are at most \(n\) initial intervals. Xiang Yu can bisect each one, producing equal pairs and giving each player \(1/2\).

Otherwise, let the \(n+1\) initial lengths be \(x_1,\ldots,x_{n+1}\). Their \(2^{n+1}\) subset sums lie in \([0,1]\). Two are therefore at distance at most \(d\). After cancelling terms common to those two sums, we obtain signs \(\varepsilon_i\in\{-1,0,1\}\), not all zero, such that
\[
\left|\sum_i\varepsilon_i x_i\right|\le d.
\]
Let \(\delta\) be the smallest absolute value of such a nonzero signed expression.

Suppose first that \(\delta>0\), and choose signs attaining it. Xiang Yu bisects every interval whose sign is \(0\). Among the remaining intervals, repeatedly take one positive-signed and one negative-signed interval, cut the longer so that part of it equals the shorter, and pair those two equal pieces. Retain the difference with the sign of the longer interval.

Every retained length is the absolute value of a nonzero signed sum of distinct initial lengths, so it is at least \(\delta\). The signed total stays equal in absolute value to \(\delta\). Once no opposite signs remain, there is consequently exactly one retained interval, of length \(\delta\).

This uses \(n\) cuts and produces equal pairs plus one piece of length \(\delta\). Liu Bang’s total is therefore
\[
\frac{1+\delta}{2}\le\frac{1+d}{2}.
\]

If \(\delta=0\), perturb the initial lengths slightly so that no nonzero signed sum vanishes, and use the construction above. Transfer its cuts to the corresponding original intervals at the same relative positions. As the perturbation tends to zero, the piece lengths, and hence Liu Bang’s optimal total, vary continuously. Xiang Yu can therefore make that total arbitrarily close to \(1/2\), which suffices for the upper bound.

*Python was not used.*

## imo_2026_06

I could not prove the required periodicity.

One observation is that **every positive multiple of every sequence term also occurs in the sequence**. Indeed, if \(m\) is a multiple of \(a_i\), then \(m\) shares a factor greater than \(1\) with every sequence term, because \(a_i\) does. The sequence is strictly increasing and unbounded, so the greedy rule cannot skip \(m\) after \(a_i\).

In particular, every positive multiple of \(a_1\) occurs, giving a uniform bound on the gaps between consecutive terms. I could not establish from this that a single period works for every term.

*Python was not used for this partial result.*