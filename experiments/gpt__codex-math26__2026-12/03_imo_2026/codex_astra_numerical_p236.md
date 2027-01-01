## IMO 2026 — Problem 2

**Proof.** We will construct a point equidistant from \(M,N\) and prove that it is the circumcentre of \(AKL\).

Write
\[
\begin{aligned}
AB&=a,\qquad AC=b,\qquad \angle BAC=\alpha,\\
\angle KBA&=\angle ACL=x,\\
\angle LBK&=\angle LNC=y,\\
\angle LCK&=\angle BMK=z.
\end{aligned}
\]

In particular,
\[
\angle ACK=x+z,\qquad \angle ABL=x+y.
\]

Put
\[
H=\sin\alpha,\qquad S=\sin(\alpha+x),\qquad h=\sin x.
\]
All three quantities are positive by the given interior conditions.

Choose coordinates such that
\[
A=(0,0),\qquad B=(a,0),\qquad
C=(b\cos\alpha,b\sin\alpha).
\]

Let
\[
\mathbf u=(1,0),\qquad
\mathbf v=(\cos\alpha,\sin\alpha).
\]

Define the point \(P\) by the two equations
\[
\boxed{
\begin{aligned}
2P\cdot\mathbf u&=\frac a2+\frac{bh}{2S},\\
2P\cdot\mathbf v&=\frac b2+\frac{ah}{2S}.
\end{aligned}}
\tag{1}
\]
Here and below, points are identified with their position vectors.

Since \(\mathbf u,\mathbf v\) are linearly independent, these equations determine a unique point.

### Step 1. Prove that \(PM=PN\)

As \(M=\frac a2\mathbf u\) and \(N=\frac b2\mathbf v\), equation (1) gives
\[
\begin{aligned}
PM^2
&=|P|^2-aP\cdot\mathbf u+\frac{a^2}{4}\\
&=|P|^2-\frac{abh}{4S}.
\end{aligned}
\]
Similarly,
\[
PN^2=|P|^2-\frac{abh}{4S}.
\]
Consequently,
\[
PM=PN.
\tag{2}
\]

### Step 2. Obtain an identity for \(BK\)

Let \(d=BK\) and \(w=x+z\).

In triangle \(BMK\), the sine rule gives
\[
d=\frac a2\frac{\sin z}{\sin(x+z)}
=\frac a2\frac{\sin(w-x)}{\sin w}.
\]
Therefore,
\[
h\cot w=\cos x-\frac{2d}{a}.
\tag{3}
\]

On the other hand,
\[
K=(a-d\cos x,d\sin x).
\]

Since \(\angle ACK=w\), the line \(CK\) has direction
\[
(\cos(\alpha+w),\sin(\alpha+w)).
\]
Taking determinants with this direction vector yields
\[
b\sin w
=a\sin(\alpha+w)-d\sin(\alpha+w+x).
\]
After division by \(\sin w\) and multiplication by \(h\), we obtain
\[
\begin{aligned}
bh={}&a\bigl(h\cos\alpha+Hh\cot w\bigr)\\
&-d\bigl(h\cos(\alpha+x)+Sh\cot w\bigr).
\end{aligned}
\]

Substituting (3) and using the sine addition formula gives
\[
\boxed{
bh=aS-2dH-d\sin(\alpha+2x)+\frac{2d^2S}{a}.
}
\tag{4}
\]

### Step 3. Prove that \(PA=PK\)

Put
\[
\mathbf e=(\cos x,-\sin x).
\]
Then
\[
K=a\mathbf u-d\mathbf e.
\]

Notice that
\[
\mathbf e=\frac{S\mathbf u-h\mathbf v}{H}.
\]
It follows from (1) that
\[
\begin{aligned}
2P\cdot\mathbf e
&=\frac{S(2P\cdot\mathbf u)-h(2P\cdot\mathbf v)}{H}\\
&=\frac{a(S^2-h^2)}{2SH}\\
&=\frac{a\sin(\alpha+2x)}{2S},
\end{aligned}
\tag{5}
\]
where the last equality follows from
\[
\sin^2(\alpha+x)-\sin^2x
=\sin\alpha\sin(\alpha+2x).
\]

We now calculate
\[
\begin{aligned}
PK^2-PA^2
&=|K|^2-2P\cdot K\\
&=a^2+d^2-2ad\cos x\\
&\quad-a\left(\frac a2+\frac{bh}{2S}\right)
+\frac{ad\sin(\alpha+2x)}{2S}\\
&=\frac{a^2}{2}+d^2-2ad\cos x
-\frac{abh}{2S}
+\frac{ad\sin(\alpha+2x)}{2S}.
\end{aligned}
\]

Using (4), this simplifies to
\[
PK^2-PA^2
=\frac{ad}{S}
\bigl(H+\sin(\alpha+2x)-2S\cos x\bigr).
\]

But
\[
\sin\alpha+\sin(\alpha+2x)
=2\sin(\alpha+x)\cos x.
\]
Hence
\[
PK=PA.
\tag{6}
\]

### Step 4. Finish by symmetry

The entire construction of \(P\) is symmetric under the interchange
\[
B\leftrightarrow C,\qquad
M\leftrightarrow N,\qquad
K\leftrightarrow L,\qquad
z\leftrightarrow y.
\]

Indeed, the corresponding angle conditions are
\[
\angle ACL=x,\qquad
\angle ABL=x+y,\qquad
\angle LNC=y.
\]

Thus the same argument gives
\[
PL=PA.
\tag{7}
\]

Equations (6) and (7) show that \(P\) is the circumcentre \(O\) of triangle \(AKL\). By (2),
\[
\boxed{OM=ON}.
\]
\(\square\)

**Python note.** Python was not needed. The proof was obtained through coordinate geometry and trigonometric identities.

---

## IMO 2026 — Problem 3

**Answer.** For every positive integer \(n\), the largest guaranteed value is
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.
\]

We prove matching lower and upper bounds.

### Preliminary observation

Suppose that the final pieces, arranged in nonincreasing order of length, are
\[
p_1\ge p_2\ge\cdots\ge p_k.
\]

Liu Bang can guarantee
\[
p_1+p_3+p_5+\cdots
\]
by always taking a longest remaining piece. Indeed, before his \(j\)-th turn, at most \(2j-2\) pieces have been taken, so a piece of length at least \(p_{2j-1}\) remains.

Similarly, Xiang Yu can guarantee
\[
p_2+p_4+p_6+\cdots
\]
by the same strategy.

Thus the value of the claiming game for these pieces is exactly
\[
\frac{1+D}{2},
\]
where
\[
D=p_1-p_2+p_3-p_4+\cdots.
\tag{1}
\]

We will also use the following fact.

**Pairing lemma.** Among all ways to pair the pieces, adding one zero-length piece if necessary, the minimum possible sum of the absolute differences within the pairs is \(D\).

**Proof.** Pairing consecutive pieces in sorted order gives exactly \(D\).

To prove minimality, consider any pairing. If \(p_1\) and \(p_2\) are paired with \(p_i\) and \(p_j\), respectively, where \(i,j>2\), replace these pairs by
\[
(p_1,p_2),\qquad(p_i,p_j).
\]
The cost does not increase, since
\[
(p_1-p_i)+(p_2-p_j)
\ge (p_1-p_2)+|p_i-p_j|.
\]
Repeating this argument proves the lemma. \(\square\)

### Part I. Liu Bang's lower bound

Let
\[
Q=2^{n+1}-1.
\]

Liu Bang makes \(n\) marks so that the resulting \(n+1\) intervals have lengths
\[
\frac1Q,\frac2Q,\frac4Q,\ldots,\frac{2^n}{Q}.
\tag{2}
\]

These lengths sum to \(1\).

After Xiang Yu makes his marks, pair the final pieces consecutively in nonincreasing order, adding a zero-length piece when necessary.

We construct a graph whose \(n+1\) vertices represent the original intervals in (2).

For every pair of positive-length pieces, join the vertices representing their original intervals. Loops and multiple edges are allowed.

If there is an unpaired positive-length piece, leave it aside for the moment.

Let \(r\le n\) be the number of marks made by Xiang Yu. There are \(n+1+r\le 2n+1\) final pieces. Hence the graph has at most \(n\) edges.

Since it has \(n+1\) vertices, at least one connected component is a tree. Here an isolated vertex also counts as a tree.

Choose such a component and two-colour its vertices red and blue. Let \(R\) and \(B\) be the sums of the original interval lengths at its red and blue vertices, respectively.

Because the original lengths are distinct powers of two divided by \(Q\), two different subsets cannot have equal sums. Therefore
\[
|R-B|\ge\frac1Q.
\tag{3}
\]

Every paired piece belonging to the chosen component is paired with a piece of the opposite colour in that component.

Consequently, \(R-B\) is a signed sum of the differences of those paired lengths, together with the signed length of the unpaired piece if it belongs to this component.

The triangle inequality now gives
\[
D\ge |R-B|\ge\frac1Q.
\]

Using (1), Liu Bang can guarantee
\[
\frac{1+D}{2}
\ge \frac12\left(1+\frac1Q\right)
=\frac{2^n}{2^{n+1}-1}.
\tag{4}
\]

### Part II. Xiang Yu's upper bound

Suppose that Liu Bang has divided the stick into \(m\le n+1\) intervals of positive lengths
\[
x_1,x_2,\ldots,x_m.
\]

If \(m\le n\), Xiang Yu can bisect every interval. All resulting pieces then occur in equal pairs, so \(D=0\). This is already sufficient.

It remains to consider \(m=n+1\).

There are \(2^m\) subset sums
\[
\sum_{i\in I}x_i,\qquad I\subseteq\{1,\ldots,m\},
\]
all lying in \([0,1]\).

Arrange them in nondecreasing order, counting multiplicities. Since the smallest is \(0\) and the largest is \(1\), two consecutive sums differ by at most
\[
\frac1{2^m-1}.
\]

Cancel the common indices of the corresponding subsets. We obtain disjoint subsets \(U,V\), not both empty, such that
\[
\delta=
\left|\sum_{i\in U}x_i-\sum_{i\in V}x_i\right|
\le\frac1{2^m-1}.
\tag{5}
\]

Write
\[
r=|U|+|V|.
\]

Xiang Yu first bisects each interval whose index belongs to neither \(U\) nor \(V\). This uses \(m-r\) marks and produces equal pairs.

We claim that the remaining \(r\) intervals can be cut using at most \(r-1\) additional marks so that all resulting pieces can be paired equally except for pieces of total length \(\delta\).

To prove this, suppose first that both \(U\) and \(V\) are nonempty. Lay out their intervals end to end in two separate rows, aligning the left endpoints. Let the row lengths be \(s\le t\), so that \(t-s=\delta\).

Within the common portion \([0,s]\), transfer each internal boundary of either row to the other row whenever it is missing. If \(s<t\), also cut the longer row at \(s\) whenever necessary.

The two rows now have identical subdivisions throughout their common portion. Thus all pieces there can be paired equally.

The number of additional marks is at most
\[
(|U|-1)+(|V|-1)+1=r-1.
\]
The unmatched remainder has total length \(\delta\).

If one of \(U,V\) is empty, all \(r\) intervals together already have total length \(\delta\), so no additional marks are needed.

In either case, the total number of marks made by Xiang Yu is at most
\[
(m-r)+(r-1)=m-1=n.
\]

Pair the equal pieces as constructed and pair the remaining pieces arbitrarily, adding a zero-length piece if necessary. Since the sum of the remaining lengths is \(\delta\), the total pairing cost is at most \(\delta\).

By the pairing lemma and (5),
\[
D\le\delta\le\frac1{2^m-1}
=\frac1{2^{n+1}-1}.
\]

Therefore Xiang Yu can ensure that Liu Bang receives at most
\[
\frac{1+D}{2}
\le\frac12\left(1+\frac1{2^{n+1}-1}\right)
=\frac{2^n}{2^{n+1}-1}.
\tag{6}
\]

Combining (4) and (6) proves that
\[
\boxed{c=\frac{2^n}{2^{n+1}-1}}.
\]
\(\square\)

**Python note.** Python was not needed. The lower bound follows from binary subset sums and a tree component argument, while the upper bound follows from the pigeonhole principle.

---

## IMO 2026 — Problem 6

**Proof.** Let
\[
A=a_1,\qquad \mathcal S=\{a_1,a_2,a_3,\ldots\}.
\]

The key is to prove that there is a finite set of primes such that every two members of \(\mathcal S\) have a common prime divisor from that finite set.

We will then show that translation by the product of these primes preserves membership in \(\mathcal S\).

### Step 1. Characterize the integers omitted by the sequence

The sequence is strictly increasing and therefore unbounded.

For every integer \(b>A\), we have
\[
\boxed{
b\in\mathcal S
\iff
\gcd(b,a_i)>1
\text{ for every }a_i<b.
}
\tag{1}
\]

The forward implication follows immediately from the defining condition.

For the converse, suppose \(b\notin\mathcal S\). Choose \(k\) such that
\[
a_k<b<a_{k+1}.
\]
By the minimality of \(a_{k+1}\), the integer \(b\) must be coprime to at least one of
\[
a_1,\ldots,a_k.
\]
This proves (1).

In particular, every omitted integer greater than \(A\) has an earlier member of the sequence coprime to it.

### Step 2. Identify the small divisors that meet every term

Call a positive integer \(d\) **universal** if
\[
\gcd(d,a_i)>1
\qquad\text{for every }i\ge1.
\]

For each non-universal integer \(d\) with \(1\le d\le A\), choose one term \(b_d\in\mathcal S\) satisfying
\[
\gcd(d,b_d)=1.
\]

There are only finitely many such \(d\). We may therefore choose an integer \(B\ge A\) such that
\[
b_d\le B
\]
for every non-universal \(d\le A\).

It follows that
\[
\boxed{
\begin{gathered}
1\le d\le A,\quad
\gcd(d,a_i)>1\text{ whenever }a_i\le B\\
\Longrightarrow d\text{ is universal}.
\end{gathered}}
\tag{2}
\]

### Step 3. Control the occurrence of large primes

We claim that for every prime \(p>B\),
\[
\boxed{
p\mid a_j
\Longrightarrow
a_j\text{ has a universal divisor }d\le A.
}
\tag{3}
\]

Fix a prime \(p>B\). Suppose for contradiction that (3) is false, and let \(a_j\) be the first counterexample for this prime.

Write
\[
a_j=pu.
\]

We first prove that
\[
\gcd(u,a_i)>1\qquad\text{for every }i<j.
\tag{4}
\]

Consider an earlier term \(a_i\).

- If \(p\nmid a_i\), then \(\gcd(pu,a_i)>1\) immediately implies \(\gcd(u,a_i)>1\).

- If \(p\mid a_i\), the minimality of \(j\) implies that \(a_i\) has a universal divisor \(d\le A\). Since \(d\) is universal,
  \[
  \gcd(d,pu)>1.
  \]
  But \(d\le A<p\), so \(p\nmid d\). Hence
  \[
  \gcd(d,u)>1.
  \]
  As \(d\mid a_i\), we again obtain \(\gcd(u,a_i)>1\).

This proves (4).

We now distinguish two cases.

**Case 1. \(u\le A\).**

Since
\[
a_j=pu\ge p>B,
\]
every sequence term at most \(B\) precedes \(a_j\). By (4), \(u\) has a common divisor greater than \(1\) with every such term.

Property (2) implies that \(u\) is universal.

But \(u\mid a_j\) and \(u\le A\), contradicting the choice of \(a_j\).

**Case 2. \(u>A\).**

Since \(u<a_j\), every sequence term smaller than \(u\) precedes \(a_j\). By (4) and (1), we have
\[
u\in\mathcal S.
\]

Every member of \(\mathcal S\) is universal, because the members are pairwise non-coprime.

At this point, \(u\) may be larger than \(A\), so we need a further argument. We show that it has a universal divisor at most \(A\), or else obtain the same contradiction by removing another factor \(p\) when possible.

In fact, the stronger conclusion needed in (3) can be replaced by the following statement:
\[
\boxed{
p\mid a_j
\Longrightarrow
a_j\text{ has a universal divisor not divisible by }p.
}
\tag{5}
\]

We prove (5) directly by repeating the preceding minimal-counterexample argument, now choosing \(a_j\) to be the first counterexample to (5).

For any earlier term divisible by \(p\), its universal divisor not divisible by \(p\) establishes (4) exactly as above.

If \(u\le A\), property (2) again makes \(u\) universal. Since \(u<p\), this contradicts the choice of \(a_j\).

If \(u>A\), then \(u\in\mathcal S\) as already proved. If \(p\nmid u\), the universal divisor \(u\) itself gives a contradiction. If \(p\mid u\), the minimality of \(a_j\), applied to the earlier term \(u\), gives a universal divisor of \(u\) not divisible by \(p\). This divisor also divides \(a_j\), again a contradiction.

Thus (5) holds.

### Step 4. Reduce all common divisors to finitely many primes

We now prove the stronger finite-prime conclusion directly, using a simultaneous argument that removes all large prime factors.

For a positive integer \(m\), define
\[
f(m)=\prod_{\substack{q\mid m\\q\le B\\q\ \mathrm{prime}}}q^{v_q(m)}.
\]
Thus \(f(m)\) is obtained from \(m\) by removing all prime factors greater than \(B\), with their multiplicities.

We claim that
\[
\boxed{f(a_j)\text{ is universal for every }j.}
\tag{6}
\]

We prove this by strong induction on \(j\).

For \(a_j\le B\), we have \(f(a_j)=a_j\), which is universal.

Suppose that \(a_j>B\) and that the claim holds for every preceding term. Put
\[
u=f(a_j).
\]

For every \(i<j\), the induction hypothesis says that \(f(a_i)\) is universal. Consequently,
\[
\gcd(f(a_i),a_j)>1.
\]
All prime divisors of \(f(a_i)\) are at most \(B\), so removing from \(a_j\) the prime factors greater than \(B\) preserves this inequality. We have
\[
\gcd(f(a_i),u)>1.
\]
In particular,
\[
\gcd(a_i,u)>1\qquad(i<j).
\tag{7}
\]

If \(u\le A\), then (7) and (2) show that \(u\) is universal, since all terms at most \(B\) precede \(a_j\).

If \(u>A\), there are two possibilities.

- If \(u=a_j\), then \(u\) is universal immediately.
- If \(u<a_j\), then (7) and (1) imply \(u\in\mathcal S\), so \(u\) is universal.

This completes the induction and proves (6).

In particular, for every \(i,j\),
\[
\gcd(f(a_i),a_j)>1.
\]
Since every prime divisor of \(f(a_i)\) is at most \(B\), we obtain
\[
\boxed{
\text{Every two sequence terms share a prime divisor at most }B.
}
\tag{8}
\]

The simultaneous induction in this step establishes the required finite-prime conclusion independently of Step 3.

### Step 5. Prove periodicity from the first term

Let
\[
L=\prod_{\substack{p\le B\\p\ \mathrm{prime}}}p.
\]

We prove that, for every integer \(m\ge A\),
\[
\boxed{m\in\mathcal S\iff m+L\in\mathcal S.}
\tag{9}
\]

**Forward implication.** Suppose \(m\in\mathcal S\).

For any \(a_i\in\mathcal S\), property (8) gives a prime \(p\le B\) such that
\[
p\mid m,\qquad p\mid a_i.
\]
Since \(p\mid L\), we also have \(p\mid m+L\).

Thus \(m+L\) has a common divisor greater than \(1\) with every sequence term. By (1),
\[
m+L\in\mathcal S.
\]

**Reverse implication.** Suppose \(m\notin\mathcal S\).

Then \(m>A\), and by (1) there exists \(a_i<m\) such that
\[
\gcd(m,a_i)=1.
\]

If \(m+L\in\mathcal S\), property (8) would give a prime \(p\le B\) dividing both \(m+L\) and \(a_i\).

But \(p\mid L\), so \(p\mid m\), contradicting
\[
\gcd(m,a_i)=1.
\]

This proves (9).

Finally, let
\[
T=\bigl|\mathcal S\cap[A,A+L)\bigr|.
\]
Since \(A\in\mathcal S\), we have \(T\ge1\).

By (9), every interval
\[
[A+kL,A+(k+1)L),\qquad k\ge0,
\]
contains exactly the same pattern of sequence terms, translated by \(kL\).

Each interval therefore contains exactly \(T\) terms, and the corresponding terms in successive intervals differ by \(L\).

Hence
\[
\boxed{a_{n+T}=a_n+L\qquad\text{for every positive integer }n.}
\]
\(\square\)

**Python note.** Python was not needed. The decisive argument is the simultaneous induction in Step 4, which proves that removing all sufficiently large prime factors preserves the universal-divisor property.