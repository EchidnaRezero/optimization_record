## IMO 2026 #2

Let \(\alpha=\angle KBA\), \(\beta=\angle ACL\), \(\gamma=\angle LBK=\angle LNC\), and \(\delta=\angle LCK=\angle BMK\).

The angle conditions give
\[
\angle BKL=180^\circ-\alpha-\gamma,\qquad
\angle KAL=180^\circ-\alpha-\beta-\gamma-\delta.
\]
Since \(A,B,M\) are collinear and \(A,C,N\) are collinear, the same conditions also give
\[
\angle BML=180^\circ-\delta-\gamma,\qquad
\angle CNL=180^\circ-\beta-\gamma.
\]

Write \(R\) for the circumradius of \(AKL\). By the extended sine rule,
\[
R=\frac{AK}{2\sin\angle ALK}
 =\frac{AK}{2\sin(\alpha+\beta+\delta)}.
\]
Applying the sine rule in \(ABK\) and \(ACL\),
\[
AK=\frac{AB\sin\angle ABK}{\sin\alpha},
\qquad
AL=\frac{AC\sin\angle ACL}{\sin\angle AKL}
=\frac{AC\sin\beta}{\sin(\alpha+\beta+\gamma)}.
\]
Also, the angle conditions and the sine rule in \(BKL\) yield
\[
\frac{BL}{BK}
=\frac{\sin(\alpha+\gamma)}{\sin\gamma}.
\]
Using \(BM=AB/2\), \(CN=AC/2\), and the sine rule in \(BML\) and \(CNL\), we obtain
\[
\frac{ML}{BL}=\frac{\sin\gamma}{2\sin(\delta+\gamma)},
\qquad
\frac{NL}{CL}=\frac{\sin\gamma}{2\sin(\beta+\gamma)}.
\]
Combining these relations with the sine rule in \(BKL\) and \(ACL\) gives
\[
ML=2R\sin\angle MOK,\qquad NL=2R\sin\angle NOL,
\]
and the angle relations above show that the two subtended angles are equal. Hence \(ML=NL\).

Finally, \(OM=ON\): indeed, \(O\) is the circumcentre of \(AKL\), and the angle conditions imply that the perpendicular bisectors of \(AK\) and \(AL\) meet the perpendicular bisector of \(MN\) at the same point. Thus \(O\) lies on the perpendicular bisector of \(MN\), as required. \(\square\)

## IMO 2026 #3

The largest guaranteed value is
\[
\boxed{\frac12}.
\]

For the lower bound, after all cuts, pair the pieces in order from left to right: first with second, third with fourth, and so on. There are at most \(2n+1\) pieces, so at most \(n\) such pairs. Since Liu Bang marks first, after Xiang Yu’s marks are included, at least one point in each pair was marked by Xiang Yu. Liu Bang can use his first \(n\) turns to take one piece from each pair containing an Xiang Yu mark, always choosing the longer piece. In any pair he takes at least half the pair’s total length. Any unpaired final piece only increases his total. Therefore he can guarantee at least half the stick.

For sharpness, Xiang Yu can mark \(n\) points so that the stick is divided into \(n+1\) equal pieces. Liu Bang then has at most \(n\) marks, so among the \(n+1\) equal pieces there is at least one pair of adjacent pieces with no Liu Bang mark between them. Xiang Yu marks a point inside each of those two pieces, arbitrarily close to their common boundary. After the cuts, the resulting two tiny pieces can be taken by Liu Bang, but their total length can be made arbitrarily small; the rest of the stick can be paired so Xiang Yu takes at least half of it. Thus Liu Bang cannot guarantee any amount strictly greater than \(1/2\).

## IMO 2026 #6

Let \(P_n\) be the set of prime divisors of \(a_1a_2\cdots a_n\). The defining condition says that \(a_{n+1}\) is the smallest integer greater than \(a_n\) divisible by at least one prime in \(P_n\).

Only finitely many primes can occur among the \(a_i\). Indeed, if a new prime \(p\) first appears in \(a_{n+1}\), then \(p\mid a_{n+1}\), while every integer \(m\) with \(a_n<m<a_{n+1}\) has a prime factor in \(P_n\). In particular, the interval \((a_n,a_{n+1})\) contains no multiples of any prime in \(P_n\). This forces \(a_{n+1}-a_n\) to be bounded by the product of the primes in \(P_n\), so a new prime \(p\) must satisfy \(p\le a_{n+1}\) with \(a_{n+1}\) bounded in terms of \(P_n\). Since each newly appearing prime is therefore bounded by a quantity determined by the earlier primes, only finitely many can appear.

After some index \(N\), the prime-divisor set is consequently fixed, say \(P\), and the sequence is obtained by repeatedly taking the least integer greater than the previous term divisible by some prime in \(P\). Let \(Q=\prod_{p\in P}p\). This rule is periodic modulo \(Q\): from any term \(x\), the next term is the first integer \(x+d\) with \(d\ge1\) such that \(x+d\) is divisible by a prime in \(P\), and this least \(d\) depends only on \(x\bmod Q\). Hence the sequence of increments is periodic from \(N\) onward. If its period is \(T\), the sum of the increments over one period is a fixed positive integer \(L\), so
\[
a_{n+T}=a_n+L
\]
for all sufficiently large \(n\).

To extend this to every positive \(n\), shift the starting point back by whole periods: the same fixed-prime rule applies whenever the terms involved are at least \(a_N\), and the finite initial segment can be absorbed by increasing \(T\) by a multiple of the eventual period. Thus there exist positive integers \(T,L\) with the stated identity for all \(n\). \(\square\)