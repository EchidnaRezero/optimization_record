I can determine the value for every even \(n\), and for \(n=1\). I cannot complete problems 2 and 6 or determine the value for all odd \(n\).

For problem 3, the results are

\[
\boxed{c=\frac{k+1}{2k+1}\quad\text{when }n=2k,}
\qquad
\boxed{c=\frac23\quad\text{when }n=1.}
\]

### imo_2026_03: even \(n\)

Let \(n=2k\). Liu Bang divides the stick into \(2k+1\) equal intervals. Suppose Xiang Yu makes \(q\le 2k\) cuts, with \(r_i\) cuts in interval \(i\). At least one \(r_i\) is zero. Order them so that

\[
r_1\le r_2\le\cdots\le r_{2k+1}.
\]

Pairing \(r_2,\ldots,r_{k+1}\) with \(k\) of the larger values gives

\[
r_1+\cdots+r_{k+1}\le \left\lfloor\frac q2\right\rfloor.
\]

The pieces in those \(k+1\) intervals therefore have total length \((k+1)/(2k+1)\), and their number is at most

\[
k+1+\left\lfloor\frac q2\right\rfloor
=\left\lceil\frac{2k+q+1}{2}\right\rceil.
\]

On a turn, claiming a longest remaining piece is optimal: taking a shorter piece leaves a longer one available to the opponent. Thus Liu Bang obtains the largest, third-largest, fifth-largest, and so on. His total is at least the sum of the same number of smallest pieces, and hence at least the total of the \(k+1\) intervals above. This proves the lower bound.

For the upper bound, Xiang Yu places his \(2k\) marks arbitrarily close to the points that divide the stick into \(2k+1\) equal intervals, avoiding Liu Bang’s marks. Every resulting piece then has length at most \(1/(2k+1)+\varepsilon\), for arbitrarily small \(\varepsilon>0\).

Write the piece lengths in decreasing order as \(x_1\ge x_2\ge\cdots\). Under optimal play, the difference between the players’ totals is the alternating sum

\[
x_1-x_2+x_3-x_4+\cdots\le x_1.
\]

Consequently Liu Bang’s total is at most

\[
\frac{1+x_1}{2}
\le \frac{k+1}{2k+1}+\frac{\varepsilon}{2}.
\]

Letting \(\varepsilon\to0\) proves the stated value.

### imo_2026_03: \(n=1\)

Liu Bang marks the stick at distance \(1/3\) from an end. Whatever Xiang Yu does, one resulting piece has length either \(1/3\) or \(2/3\). Liu Bang receives the largest and smallest of the three pieces. The middle piece has length at most \(1/3\), so Liu Bang receives at least \(2/3\).

Conversely, let Liu Bang’s mark divide the stick into lengths \(x\) and \(1-x\), where \(x\le1/2\).

- If \(x\le1/3\), Xiang Yu bisects the longer piece. Liu Bang then receives \((1-x)/2+x=(1+x)/2\le2/3\).
- If \(x\ge1/3\), Xiang Yu marks arbitrarily close to Liu Bang’s mark. Liu Bang’s total approaches \(1-x\le2/3\).

Thus \(c=2/3\).

### imo_2026_02 and imo_2026_06

I do not have complete proofs for these problems. For problem 6, one partial observation is that the gaps are bounded: every positive multiple of \(a_1\) has a common divisor greater than \(1\) with every \(a_i\), because each \(a_i\) has such a divisor in common with \(a_1\). Therefore

\[
a_{n+1}-a_n\le a_1.
\]

This alone does not establish the required eventual periodicity.