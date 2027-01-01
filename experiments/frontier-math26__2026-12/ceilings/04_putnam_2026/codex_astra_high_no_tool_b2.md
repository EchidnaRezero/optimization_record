The answer is **all positive integer pairs \((r,s)\) such that \(r=s\) or \(s=1\)**.

## Proof

By the recurrences,
\[
a_n=\sum_{k=0}^{n-1}r^{2k},
\qquad
b_n=\sum_{k=0}^{n-1}(rs)^k.
\]

### 1. Sufficiency

If \(r=s\), then \(a_n=b_n\) for every \(n\).

If \(s=1\), take \(n=3\). We have
\[
a_3=r^4+r^2+1
=(r^2+r+1)(r^2-r+1)
=b_3(r^2-r+1).
\]
Thus \(b_3\mid a_3\).

### 2. Necessity

Suppose \(b_n\mid a_n\) for some \(n\ge2\).

If \(r<s\), then \(0<a_n<b_n\), which is impossible. Since the case \(r=s\) is settled, assume henceforth that
\[
r>s\ge2.
\]
We will derive a contradiction.

**Case 1. \(n=2\).**

We have
\[
rs+1\mid r^2+1.
\]
Subtracting \(rs+1\) gives
\[
rs+1\mid r(r-s).
\]
Since \(\gcd(r,rs+1)=1\), it follows that
\[
rs+1\mid r-s,
\]
contradicting \(0<r-s<rs+1\).

**Case 2. \(n\ge3\).**

The geometric sum identities give
\[
(r^2-1)a_n=r^{2n}-1,
\qquad
(rs-1)b_n=(rs)^n-1.
\]
Since \(b_n\mid a_n\), we obtain
\[
r^{2n}\equiv (rs)^n\equiv1\pmod{b_n}.
\]
Consequently,
\[
r^n(r^n-s^n)\equiv0\pmod{b_n}.
\]
As \(b_n\equiv1\pmod r\), we have \(\gcd(r,b_n)=1\), so
\[
\boxed{b_n\mid r^n-s^n}.
\]
It follows also that
\[
s^{2n}\equiv r^{2n}\equiv1\pmod{b_n},
\]
and hence
\[
\boxed{b_n\mid s^{2n}-1}.
\]

The first divisibility yields
\[
(rs)^{n-1}<b_n\le r^n-s^n<r^n.
\]
Dividing by \(r^{n-1}\), we obtain
\[
s^{n-1}<r,
\]
so \(s^n<rs\).

But now, since \(n\ge3\), the second divisibility yields
\[
s^{2n}-1
\ge b_n
>(rs)^{n-1}
\ge(rs)^2
>s^{2n},
\]
a contradiction.

Thus no pair with \(r>s\ge2\) can satisfy the condition. Together with the constructions above, this proves that the complete set of solutions is
\[
\boxed{\{(r,r):r\ge1\}\ \cup\ \{(r,1):r\ge1\}.}
\qquad\square
\]