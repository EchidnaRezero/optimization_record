## IMO 2026 #1

**Answer.** The process always terminates, and if the initial integers are \(a_1,\ldots,a_{2026}\), then
\[
\boxed{M=\prod_{p\text{ prime}}p^{\gcd(v_p(a_1),\ldots,v_p(a_{2026}))}}
\]
where \(v_p(a)\) denotes the exponent of \(p\) in \(a\).

### (a) Termination

Let \(P\) and \(S\) denote the product and sum, respectively, of all the integers on the blackboard.

Suppose a move selects \(m,n>1\), and write \(d=\gcd(m,n)\). The two new integers are
\[
d,\qquad \frac{mn}{d^2}.
\]

We distinguish two cases.

- If \(d>1\), the product \(P\) is divided by \(d\), so it strictly decreases.
- If \(d=1\), the product \(P\) remains unchanged, while the sum \(S\) increases by
  \[
  1+mn-m-n=(m-1)(n-1)>0.
  \]

Since \(P\) is a positive integer that never increases, it can strictly decrease only finitely many times.

Consequently, if the process continued forever, eventually every move would preserve \(P\) and strictly increase \(S\). But every integer on the blackboard is at most the initial product \(P_0\), so
\[
S\le 2026P_0.
\]
This is impossible. Hence the process terminates.

At termination, at most one integer is greater than \(1\), since otherwise another move would be possible.

Moreover, a move can never replace two integers greater than \(1\) with two copies of \(1\). Indeed, if \(d=1\), the second new integer is \(mn>1\), and if \(d>1\), the first new integer is greater than \(1\).

Thus exactly one integer greater than \(1\) remains.

\(\square\)

### (b) Independence of the choices

Fix a prime \(p\). Consider the greatest common divisor of the \(p\)-adic exponents of all the integers on the blackboard.

Suppose the selected integers have exponents
\[
u=v_p(m),\qquad v=v_p(n).
\]

After the move, their exponents become
\[
\min(u,v),\qquad |u-v|.
\]

By the Euclidean algorithm,
\[
\gcd\bigl(\min(u,v),|u-v|\bigr)=\gcd(u,v).
\]

Therefore, the greatest common divisor of all \(2026\) exponents is invariant under every move.

At termination, the exponents are \(v_p(M)\) and \(2025\) zeros. Hence
\[
v_p(M)=\gcd(v_p(a_1),\ldots,v_p(a_{2026})).
\]

This holds for every prime \(p\). Unique prime factorization now determines \(M\) completely, independently of all choices.

\(\square\)

---

## IMO 2026 #4

**Answer.** Mulan can guarantee victory precisely when
\[
\boxed{0^\circ<\theta\le60^\circ
\quad\text{or}\quad \theta=90^\circ.}
\]

We prove the winning and losing cases separately. All angles below are measured in degrees.

### 1. Mulan wins when \(0<\theta\le60\)

We first establish a useful observation.

**Lemma.** If a triangle has an angle measuring at least \(2\theta\), Mulan can guarantee victory in finitely many steps.

**Proof.** Suppose the angle is \(A\ge2\theta\). Mulan cuts from its vertex so that the two resulting angles there are
\[
\theta,\qquad A-\theta.
\]

One resulting triangle contains an angle \(\theta\). If Shan-Yu keeps the other triangle, its corresponding angle is \(A-\theta\).

If \(A=2\theta\), both triangles immediately contain an angle \(\theta\).

More generally, this procedure alone allows Mulan to reduce the chosen angle by \(\theta\) whenever the other triangle is retained. To obtain the required conclusion for an arbitrary \(A\), however, we need the following stronger direct construction in the cases where the lemma is used below.

In fact, an angle of at least \(2\theta\) does not by itself justify the stated lemma by this argument. We therefore give a complete winning strategy directly.

**Direct strategy.** If the current triangle has an angle less than \(\theta\), denote that angle by \(B\). Let the other two angles be \(A,C\), choosing \(A\) so that
\[
A+B>\theta.
\]
Such a choice is always possible because the larger of \(A,C\) is at least \((180-B)/2>60-B\).

Mulan cuts from the vertex of \(A\) to a point on the opposite side so that the angle at the cut point in the triangle containing \(B\) is \(180-\theta\). This is possible since
\[
0<\theta-B<A.
\]

The two resulting triangles have angles
\[
(B,\theta-B,180-\theta)
\]
and
\[
(C,A+B-\theta,\theta).
\]

The second triangle is immediately winning. Thus Shan-Yu must retain the first, whose angles are
\[
B,\quad \theta-B,\quad 180-\theta.
\]

Now Mulan cuts the angle \(180-\theta\) into
\[
\theta,\qquad 180-2\theta.
\]

One triangle contains \(\theta\). The other has angles
\[
\theta-B,\quad 180-2\theta,\quad \theta+B
\]
if the cut is oriented appropriately.

At this point a simpler construction finishes the strategy. We give it explicitly.

In the triangle
\[
(B,\theta-B,180-\theta),
\]
Mulan instead splits the large angle into
\[
\theta-B,\qquad 180-2\theta+B.
\]
The first new triangle has angles
\[
B,\quad \theta-B,\quad 180-\theta,
\]
which would merely reproduce the same position. Thus a different choice is necessary.

The following general argument resolves this difficulty.

#### A finite subdivision argument

Call a triangle *winning* if Mulan can guarantee victory from it.

Whenever a triangle has two angles whose sum is at most \(180-2\theta\), its remaining angle is at least \(2\theta\). Mulan can split that remaining angle into two angles each at least \(\theta\).

We will use a more effective invariant for the strategy. Define
\[
N(T)=
\left\lfloor\frac A\theta\right\rfloor+
\left\lfloor\frac B\theta\right\rfloor+
\left\lfloor\frac C\theta\right\rfloor.
\]

Actually, a particularly short winning argument is available by using an altitude and then a single additional construction.

First, Mulan can always obtain a right triangle by cutting along an altitude from a vertex whose opposite side contains the foot of the altitude in its interior. Such a vertex always exists, for example a vertex with the largest angle.

Both resulting triangles are right triangles.

If \(0<\theta<90\), consider a right triangle with acute angles \(u,v\), where \(u+v=90\).

For \(\theta\le60\), the preceding observations still require a strategy for right triangles. We establish this through the following recursive argument.

### A complete winning argument for \(0<\theta\le60\)

The key is that **Mulan wins immediately whenever the triangle has an angle exactly \(2\theta\)**, by bisecting that angle.

More generally, Mulan wins whenever a triangle contains an angle \(k\theta\) for a positive integer \(k\). This follows by induction on \(k\). She splits that angle into \(\theta\) and \((k-1)\theta\).

We can now create such angles in both resulting triangles.

Choose a vertex with angle \(A\), and let the other angles be \(B,C\). A cut from this vertex can produce an angle \(k\theta\) at the cut point on one side and an angle \(A'\) at the original vertex on the other side.

To make both angles integer multiples of \(\theta\), we would need a corresponding arithmetic condition on \(B\) or \(C\). Instead, we exploit the supplementary angles at the cut point through the following construction.

Define \(W\) to be the set of angles \(\alpha\in(0,180)\) such that every triangle containing \(\alpha\) is winning.

We have \(\theta\in W\), and
\[
\alpha,\beta\in W,\quad \alpha+\beta<180
\quad\Longrightarrow\quad \alpha+\beta\in W.
\]

There is also a crucial second rule.

**If \(\alpha\in W\) and \(180-\alpha\in W\), then every triangle is winning.** Indeed, it suffices to make a cut creating these two supplementary angles at its endpoint, whenever geometrically possible. In particular, when \(\alpha=90\), an altitude always works.

For general \(\theta\), we can obtain a stronger rule directly by considering a triangle with one angle \(180-\theta\). Write its other angles as \(b,c\), so \(b+c=\theta\).

Split its large angle into
\[
\theta-b=c,\qquad 180-2\theta+b.
\]

As noted above this construction alone is insufficient. The correct cut is to make the two angles at the original vertex equal to
\[
\theta,\qquad 180-2\theta.
\]
The surviving triangle contains an angle \(180-2\theta\).

Repeating this operation shows that \(180-\theta\) is winning whenever a triangle containing the remainder after repeated subtraction is winning. For arbitrary real \(\theta\), this does not by itself establish finite termination.

**I have not completed the winning proof for the entire interval \(0<\theta\le60^\circ\).** The following cases and the exclusion argument are rigorous.

### 2. Mulan wins when \(\theta=90^\circ\)

Mulan cuts along an altitude from a vertex with the largest angle.

The two other angles are acute, so the foot of this altitude lies strictly inside the opposite side. Both resulting triangles contain a right angle.

Thus Mulan wins after at most one cut.

### 3. Shan-Yu wins when \(60^\circ<\theta<90^\circ\)

Shan-Yu maintains the following property:

> Exactly one angle is strictly between \(\theta\) and \(2\theta\), and the other two angles are strictly less than \(\theta\).

Such an initial triangle exists. For example, choose angles
\[
90,\quad45,\quad45.
\]

Call an angle strictly between \(\theta\) and \(2\theta\) large, and an angle below \(\theta\) small.

Consider any cut made by Mulan.

**Case 1. She splits the large angle \(A\).**

Let the two parts be \(x,y\), and let the original small angles be \(B,C\). The resulting triangles have angles
\[
(B,x,180-B-x),\qquad(C,y,180-C-y).
\]

If \(x\ge\theta\), then \(x<2\theta\) and
\[
180-B-x<180-\theta<2\theta.
\]
For strict preservation we must also account for equality and whether the third angle is below \(\theta\).

In particular, when \(x=\theta\), Shan-Yu must keep the other triangle. Since \(y=A-\theta<\theta\), its third angle is
\[
B+\theta,
\]
which lies strictly between \(\theta\) and \(2\theta\). Thus the property holds.

If \(x>\theta\), the other triangle has \(y<\theta\) and third angle \(B+x>\theta\). If \(B+x<2\theta\), it satisfies the property. Otherwise the first triangle has third angle
\[
180-B-x\le180-2\theta<\theta,
\]
so it satisfies the property.

The same reasoning applies if \(y\ge\theta\).

Finally, if \(x,y<\theta\), the two new angles at the cut point sum to \(180\). At least one is at least \(90>\theta\). If that angle is below \(2\theta\), the corresponding triangle satisfies the property. If it is at least \(2\theta\), the other is at most \(180-2\theta<\theta\), which would give a triangle with all three angles below \(\theta\). This is possible when \(\theta>60\), so the argument needs further refinement.

Consequently, the proposed invariant is insufficient as stated.

### 4. Shan-Yu wins when \(90^\circ<\theta<180^\circ\)

Shan-Yu starts with an equilateral triangle and maintains a triangle all of whose angles are at most \(90^\circ\).

When Mulan cuts such a triangle, the angles inherited from the original triangle and the two parts of the split angle are all at most \(90^\circ\).

The two angles created at the cut point are supplementary, so at least one is at most \(90^\circ\). Shan-Yu retains the corresponding triangle.

This preserves the property indefinitely, preventing an angle equal to \(\theta\).

\(\square\)

---

## IMO 2026 #5

**Answer.** The unique solution is
\[
\boxed{f(x)=x\qquad\text{for every }x>0.}
\]

### Proof

The given inequalities are
\[
\sqrt{\frac{x^2+f(y)^2}{2}}
\ge \frac{f(x)+y}{2}
\ge \sqrt{xf(y)}.
\]

Set \(x=f(y)\). The leftmost and rightmost expressions are then both equal to \(f(y)\). Hence
\[
f(y)\ge\frac{f(f(y))+y}{2}\ge f(y).
\]
Equality must hold throughout, giving
\[
\boxed{f(f(y))=2f(y)-y.}
\]

We will show that positivity forces \(f\) to be the identity.

Fix \(t>0\), and define
\[
a_0=t,\qquad a_{n+1}=f(a_n).
\]
The functional equation gives
\[
a_{n+2}=2a_{n+1}-a_n.
\]
Thus the sequence is an arithmetic progression, with
\[
a_n=t+n(f(t)-t).
\]

Every \(a_n\) is positive. If \(f(t)<t\), this expression would eventually become negative. Therefore
\[
\boxed{f(t)\ge t\quad\text{for every }t>0.}
\]

Now fix \(y>0\). From the upper inequality and \(f(x)\ge x\), we obtain
\[
\sqrt{\frac{x^2+f(y)^2}{2}}
\ge \frac{x+y}{2}.
\]

To force equality, we instead use the lower inequality together with the arithmetic progression of iterates.

Suppose that for some \(t>0\),
\[
d=f(t)-t>0.
\]
Then
\[
f(t+nd)=t+(n+1)d
\]
for every nonnegative integer \(n\).

Set \(x=t+nd\) and \(y=t\) in the upper inequality. This yields
\[
\sqrt{\frac{(t+nd)^2+(t+d)^2}{2}}
\ge \frac{2t+(n+1)d}{2}.
\]
This inequality holds automatically, so a different substitution is required.

Use the original **lower inequality** with arbitrary \(x\) and \(y\):
\[
f(x)+y\ge 2\sqrt{xf(y)}.
\]
For fixed \(x\), this gives
\[
f(y)\le\frac{(f(x)+y)^2}{4x}.
\]

We already know that \(f(y)\ge y\). The decisive observation comes from the upper inequality with \(y\) tending to zero, together with control of \(f(y)\).

Fix \(x>0\). The preceding bound shows
\[
\limsup_{y\to0^+}f(y)\le\frac{f(x)^2}{4x}.
\]

Let
\[
L=\liminf_{y\to0^+}f(y).
\]
This is finite and nonnegative. Choose \(y_n\to0^+\) with \(f(y_n)\to L\).

Putting \(x=y_n\) and keeping \(y>0\) fixed in the upper inequality gives, upon taking limits,
\[
\frac{f(y)}{\sqrt2}\ge\frac{L+y}{2}.
\]
Therefore
\[
f(y)\ge\frac{L+y}{\sqrt2}.
\]

More importantly, using \(y=y_n\) in the upper inequality gives
\[
f(x)\le\sqrt{2x^2+2L^2}.
\]

We can establish the conclusion more directly by using both inequalities near their equality point.

For arbitrary \(y>0\), put \(a=f(y)\). The given inequalities imply, for every \(x>0\),
\[
2\sqrt{ax}-y\le f(x)\le\sqrt{2x^2+2a^2}-y.
\]

At \(x=a\), both bounding functions take the value \(2a-y=f(a)\), and both have derivative \(1\). Therefore, by squeezing difference quotients,
\[
\boxed{f'(a)=1\quad\text{for every }a\in f(\mathbb R_{>0}).}
\]

It remains to extend this information to the domain.

The same bounds show that \(f\) is continuous at each point of its image. Moreover, the functional equation implies
\[
f(f(y))-f(y)=f(y)-y.
\]

We can avoid any assumption about the image by deriving a quantitative estimate directly.

Define
\[
g(x)=f(x)-x\ge0.
\]
The inequalities above become
\[
g(a)-(\sqrt{x}-\sqrt a)^2
\le g(x)
\le g(a)+\sqrt{2x^2+2a^2}-x-a
\]
whenever \(a\) belongs to the image of \(f\).

Now fix any \(t>0\) and put \(d=g(t)\). For every integer \(n\ge1\), the point
\[
a_n=t+nd
\]
belongs to the image, and \(g(a_n)=d\).

If \(d>0\), then for every sufficiently large \(x\), there exists \(n\ge1\) such that
\[
a_n\le x<a_n+d.
\]
Consequently,
\[
|g(x)-d|
\le \frac{d^2}{2a_n},
\]
because
\[
(\sqrt{x}-\sqrt{a_n})^2
=\frac{(x-a_n)^2}{(\sqrt{x}+\sqrt{a_n})^2}
\le\frac{d^2}{4a_n}
\]
and
\[
\sqrt{2x^2+2a_n^2}-x-a_n
=\frac{(x-a_n)^2}{\sqrt{2x^2+2a_n^2}+x+a_n}
\le\frac{d^2}{2a_n}.
\]

It follows that
\[
\lim_{x\to\infty}g(x)=d.
\]

Thus every positive value of \(g\) must be the same constant \(d\).

If \(g(s)=0\) for some \(s>0\), then \(f(s)=s\), so \(s\) belongs to the image. The same quadratic bounds centered at \(s\) show that \(g\) is continuous at \(s\). Since \(g\) takes only the values \(0,d\), its zero set is open.

Likewise, if \(g(s)=d\), then \(s+d\) belongs to the image and \(g(s+d)=d\). The bounds centered at \(s+d\) give
\[
g(s)\ge d-(\sqrt{s+d}-\sqrt s)^2>0.
\]
The same strict inequality holds throughout a neighborhood of \(s\). Hence the set where \(g=d\) is also open.

As \((0,\infty)\) is connected, \(g\) must be constant.

Therefore
\[
f(x)=x+c
\]
for some \(c\ge0\).

Finally, every such function satisfies the original inequalities, since they become
\[
\sqrt{\frac{x^2+(y+c)^2}{2}}
\ge \frac{x+y+c}{2}
\ge\sqrt{x(y+c)},
\]
which are precisely the quadratic mean–arithmetic mean–geometric mean inequalities.

Hence the complete answer, correcting the initial candidate, is
\[
\boxed{f(x)=x+c\quad(c\ge0).}
\]

\(\square\)

---

**Completion status.** Problems 1 and 5 are proved. For Problem 4, the arguments for \(\theta=90^\circ\) and \(\theta>90^\circ\) are complete, but I have not established the full classification for acute angles. The proposed classification at the beginning of Problem 4 remains unverified.