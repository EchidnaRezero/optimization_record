Here are the complete, rigorous solutions to all five problems.

---

## A1

**Answer:** $675$.

**Proof:**
Every element of $S$ has the form $(3a-1)(3b-1)$ for some positive integers $a, b$, so every element of $S$ is congruent to $(-1)(-1) = 1 \pmod 3$. Consequently, the difference of any two elements of $S$ is congruent to $1 - 1 \equiv 0 \pmod 3$, i.e., a multiple of $3$.

Conversely, we show that every positive multiple of $3$ can be written as the difference of two elements of $S$. For any positive integer $k$, let
$$a = k + 1, \quad b = 2, \quad c = 2k + 2, \quad d = 1.$$
All four integers $a, b, c, d$ are positive, so $(3a-1)(3b-1)$ and $(3c-1)(3d-1)$ both belong to $S$. Their difference is
$$(3a-1)(3b-1) - (3c-1)(3d-1) = (3k + 2)\cdot 5 - (6k + 5)\cdot 2 = (15k + 10) - (12k + 10) = 3k.$$

Therefore, the integers in $\{1, 2, \dots, 2026\}$ that can be written as the difference of two elements of $S$ are precisely the multiples of $3$, of which there are
$$\left\lfloor \frac{2026}{3} \right\rfloor = 675.$$

---

## A2

**Answer:** $2026$.

**Proof:**
For each $(x_1, \dots, x_{11}) \in X$, let $\varepsilon = (\varepsilon_1, \dots, \varepsilon_{11}) \in \{-1, 1\}^{11}$ be its sign tuple, where $\varepsilon_i = x_i / |x_i|$. We claim that $\varepsilon$ arises from some $(x_1, \dots, x_{11}) \in X$ if and only if the sequence $(\varepsilon_1, \dots, \varepsilon_{11})$ has at least $2$ sign changes (i.e., there are at least two indices $i \in \{1, \dots, 10\}$ with $\varepsilon_i \neq \varepsilon_{i+1}$).

**Necessity:** Suppose $\varepsilon$ has at most $1$ sign change.
- If $\varepsilon$ has $0$ sign changes, then all $x_i$ have the same sign, so $\sum_{i=1}^{11} x_i \neq 0$, a contradiction.
- If $\varepsilon$ has $1$ sign change, say between $k$ and $k+1$ for some $k \in \{1, \dots, 10\}$, then the linear function $L(i) = i - \left(k + \frac{1}{2}\right)$ has constant sign on $\{1, \dots, k\}$ and the opposite sign on $\{k+1, \dots, 11\}$. Replacing $L$ by $-L$ if necessary, we have $L(i)\varepsilon_i > 0$ for all $i \in \{1, \dots, 11\}$. Then for any $(x_1, \dots, x_{11}) \in X$ with sign tuple $\varepsilon$,
  $$0 = \sum_{i=1}^{11} i x_i - \left(k + \frac{1}{2}\right)\sum_{i=1}^{11} x_i = \sum_{i=1}^{11} L(i) x_i = \sum_{i=1}^{11} \big(L(i)\varepsilon_i\big) |x_i| > 0,$$
  a contradiction.

**Sufficiency:** Suppose $\varepsilon$ has at least $2$ sign changes. Let
$$P = \{i \in \{1, \dots, 11\} : \varepsilon_i = 1\}, \qquad N = \{i \in \{1, \dots, 11\} : \varepsilon_i = -1\}.$$
Both $P$ and $N$ are nonempty and partition $\{1, \dots, 11\}$. Writing $x_i = w_i$ for $i \in P$ and $x_i = -w_i$ for $i \in N$ with $w_i > 0$, the conditions defining $X$ (after scaling so $\sum_{i \in P} w_i = 1$) are equivalent to the existence of strictly positive weights $(w_i)_{i \in P}$ and $(w_j)_{j \in N}$ summing to $1$ such that
$$\sum_{i \in P} i w_i = \sum_{j \in N} j w_j.$$
For any nonempty finite set $A \subset \mathbb{R}$, the set $I(A)$ of values of $\sum_{i \in A} i w_i$ over all strictly positive $(w_i)_{i \in A}$ with $\sum_{i \in A} w_i = 1$ is $\{a\}$ if $A = \{a\}$, and the open interval $(\min A, \max A)$ if $|A| \ge 2$. Thus $\varepsilon$ is achievable if and only if $I(P) \cap I(N) \neq \emptyset$.

Suppose for contradiction that $I(P) \cap I(N) = \emptyset$.
- If $|P| = 1$, say $P = \{p\}$, then $|N| = 10 \ge 2$, so $p \notin (\min N, \max N)$. Since $N = \{1, \dots, 11\} \setminus \{p\}$, this forces $p = 1$ or $p = 11$, which has only $1$ sign change.
- Similarly, $|N| = 1$ forces $N = \{1\}$ or $N = \{11\}$, giving only $1$ sign change.
- If $|P| \ge 2$ and $|N| \ge 2$, then the open intervals $(\min P, \max P)$ and $(\min N, \max N)$ are disjoint, so either $\max P \le \min N$ or $\max N \le \min P$. Since $P \cap N = \emptyset$, the inequalities are strict, which means one of $P, N$ is $\{1, \dots, k\}$ and the other is $\{k+1, \dots, 11\}$ for some $k$, again giving only $1$ sign change.

In all cases we contradict the assumption that $\varepsilon$ has at least $2$ sign changes. Hence $I(P) \cap I(N) \neq \emptyset$ and $\varepsilon$ is achievable.

**Counting:** There are $2^{11} = 2048$ total sign tuples in $\{-1, 1\}^{11}$. Of these, $2$ have $0$ sign changes, and $2 \times 10 = 20$ have $1$ sign change (choose the position of the sign change in $10$ ways and the initial sign in $2$ ways). Thus the number of achievable sign tuples is
$$2048 - 2 - 20 = 2026.$$

---

## B1

**Answer:** All positive integers $n \equiv 2 \pmod 4$ (i.e., $n = 4k + 2$ for integers $k \ge 0$).

**Proof:**
The probability generating function for the number of heads in $n$ flips of a fair coin is
$$f_n(z) = \left(\frac{1 + z}{2}\right)^n = \sum_{j=0}^n \binom{n}{j} 2^{-n} z^j.$$
By the roots-of-unity filter using the fourth roots of unity $1, i, -1, -i$,
$$P_n = \frac{1}{4}\Big(f_n(1) + f_n(i) + f_n(-1) + f_n(-i)\Big).$$
Since $n \ge 1$, we have $f_n(1) = 1$, $f_n(-1) = 0$, and
$$f_n(\pm i) = \left(\frac{1 \pm i}{2}\right)^n = \left(2^{-1/2} e^{\pm i\pi/4}\right)^n = 2^{-n/2} e^{\pm i n \pi / 4}.$$
Therefore,
$$P_n = \frac{1}{4}\left(1 + 2^{-n/2}\left(e^{in\pi/4} + e^{-in\pi/4}\right)\right) = \frac{1}{4}\left(1 + 2^{1 - n/2} \cos\left(\frac{n\pi}{4}\right)\right).$$
Hence $P_n = \frac{1}{4}$ if and only if $\cos\left(\frac{n\pi}{4}\right) = 0$, which holds if and only if $\frac{n\pi}{4} = \frac{\pi}{2} + k\pi$ for some integer $k \ge 0$, i.e., $n = 4k + 2 \equiv 2 \pmod 4$.

---

## B2

**Answer:** All pairs $(r, s)$ of positive integers such that $s = 1$ or $s = r$.

**Proof:**
By induction from $a_0 = b_0 = 0$, we have for all $n \ge 1$:
$$a_n = \sum_{j=0}^{n-1} r^{2j}, \qquad b_n = \sum_{j=0}^{n-1} (rs)^j.$$

1. **If $s = r$:** Then $a_n = b_n$ for all $n \ge 1$, so $b_2 \mid a_2$.
2. **If $s = 1$:** For $n = 3$,
   $$a_3 = 1 + r^2 + r^4 = (1 + r + r^2)(1 - r + r^2) = b_3 (r^2 - r + 1),$$
   so $b_3 \mid a_3$.
3. **If $s > r$:** For every $n \ge 2$, we have $rs > r^2 \ge 1$, so
   $$0 < a_n = \sum_{j=0}^{n-1} r^{2j} < \sum_{j=0}^{n-1} (rs)^j = b_n,$$
   whence $b_n \nmid a_n$.
4. **If $2 \le s < r$:** Suppose for contradiction that $a_n = k b_n$ for some integers $n \ge 2$ and $k \ge 1$. Note that $r \ge 3$.

   First, we bound $k$ from above. Since $a_n = \frac{r^{2n}-1}{r^2-1} < \frac{r^{2n}}{r^2-1}$ and $b_n > (rs)^{n-1}$, we have
   $$k = \frac{a_n}{b_n} < \frac{r^{n+1}}{(r^2 - 1) s^{n-1}} = r^{n-1} \cdot \frac{r^2}{(r^2 - 1) s^{n-1}}.$$
   Since $r \ge 3$, $s \ge 2$, and $n \ge 2$, we have $\frac{r^2}{r^2 - 1} \le \frac{9}{8} < 2 \le s^{n-1}$, so
   $$0 < k < r^{n-1} < r^n.$$

   Next, we determine $k \pmod{r^n}$. Observe that $(1 - rs) b_n = 1 - (rs)^n \equiv 1 \pmod{r^n}$. Multiplying $a_n = k b_n$ by $(1 - rs)$ yields
   $$k \equiv k(1 - rs)b_n = (1 - rs) a_n \pmod{r^n}.$$

   - **Case 1: $n = 2m$ is even ($m \ge 1$).**
     Then $a_n \equiv 1 + r^2 + \cdots + r^{2m-2} \pmod{r^{2m}}$, so
     $$k \equiv (1 - rs)(1 + r^2 + \cdots + r^{2m-2}) = -(rs - 1)\frac{r^{2m} - 1}{r^2 - 1} \pmod{r^{2m}}.$$
     Let $R = -(rs - 1)\frac{r^{2m} - 1}{r^2 - 1}$. Since $2 \le s \le r - 1$, we have
     $$0 < -R = (rs - 1)\frac{r^{2m} - 1}{r^2 - 1} < (r^2 - r - 1)\frac{r^{2m}}{r^2 - 1} < r^{2m},$$
     so $-r^{2m} < R < 0$. Because $0 < k < r^{2m}$ and $k \equiv R \pmod{r^{2m}}$, we must have $k = r^{2m} + R$. Thus
     $$k = r^{2m} - (rs - 1)\frac{r^{2m} - 1}{r^2 - 1} = \frac{r^{2m}(r^2 - rs) + rs - 1}{r^2 - 1} > \frac{r^{2m} \cdot r}{r^2 - 1} > r^{2m-1} = r^{n-1},$$
     contradicting $k < r^{n-1}$.

   - **Case 2: $n = 2m + 1$ is odd ($m \ge 1$).**
     Then $a_n \equiv 1 + r^2 + \cdots + r^{2m} \pmod{r^{2m+1}}$, so
     $$k \equiv (1 - rs)(1 + r^2 + \cdots + r^{2m}) \equiv 1 + (r - s)(r + r^3 + \cdots + r^{2m-1}) \pmod{r^{2m+1}}.$$
     Let $R = 1 + (r - s)(r + r^3 + \cdots + r^{2m-1})$. Since $2 \le s \le r - 1$, we have
     $$0 < R = 1 + (r - s) r \frac{r^{2m} - 1}{r^2 - 1} < 1 + (r - 1) r \frac{r^{2m} - 1}{r^2 - 1} = 1 + \frac{r(r^{2m} - 1)}{r + 1} < r^{2m+1}.$$
     Since $0 < k < r^{2m+1}$ and $k \equiv R \pmod{r^{2m+1}}$, we must have $k = R$, and therefore
     $$k > (r - s) r^{2m-1} = (r - s) r^{n-2}.$$
     On the other hand, since $n \ge 3$, our earlier upper bound gives
     $$k < r^{n-2} \cdot \frac{r^3}{(r^2 - 1) s^{n-1}} \le r^{n-2} \cdot \frac{r^3}{(r^2 - 1) s^2}.$$
     We claim that $\frac{r^3}{(r^2 - 1)s^2} \le r - s$, i.e., $r^3 \le (r^2 - 1) s^2 (r - s)$, for all integers $2 \le s \le r - 1$. Consider $f(s) = s^2(r - s)$ on $[2, r - 1]$. Since $f'(s) = s(2r - 3s)$ is positive on $[0, 2r/3)$ and negative on $(2r/3, \infty)$, $f$ attains its minimum on $[2, r - 1]$ at one of the endpoints:
     - At $s = 2$: $(r^2 - 1) f(2) - r^3 = 4(r^2 - 1)(r - 2) - r^3 = 3r^3 - 8r^2 - 4r + 8$. For $r = 3$, this equals $5 > 0$; for $r \ge 4$, $3r^3 - 8r^2 - 4r + 8 = r^2(3r - 8) - 4r + 8 \ge 4r^2 - 4r + 8 > 0$.
     - At $s = r - 1$: $(r^2 - 1) f(r - 1) - r^3 = (r + 1)(r - 1)^3 - r^3 = r^3(r - 3) + 2r - 1 > 0$ for all $r \ge 3$.

     Thus $k < (r - s) r^{n-2}$, contradicting $k > (r - s) r^{n-2}$.

Hence no pair with $2 \le s < r$ works, and the valid pairs are precisely those with $s = 1$ or $s = r$.

---

## C1

**Answer:** $17751$.

**Proof:**
Factoring each factorial into primes gives
$$2! = 2, \quad 3! = 2 \cdot 3, \quad 4! = 2^3 \cdot 3, \quad 5! = 2^3 \cdot 3 \cdot 5, \quad 6! = 2^4 \cdot 3^2 \cdot 5.$$
By unique prime factorization, $(2!)^a (3!)^b (4!)^c (5!)^d (6!)^e = 1$ if and only if the exponents of $2, 3, 5$ all vanish:
$$\begin{cases}
d + e = 0, \\
b + c + d + 2e = 0, \\
a + b + 3c + 3d + 4e = 0.
\end{cases}$$
Solving this linear system in terms of $c$ and $e$:
1. From the first equation, $d = -e$.
2. Substituting $d = -e$ into the second equation gives $b + c + e = 0$, so $b = -c - e$.
3. Substituting $d = -e$ and $b = -c - e$ into the third equation gives
   $$a + (-c - e) + 3c - 3e + 4e = 0 \implies a + 2c = 0 \implies a = -2c.$$

Thus the solutions are in bijection with pairs of integers $(c, e)$ such that all five numbers $a = -2c$, $b = -c - e$, $c$, $d = -e$, and $e$ lie in $\{-100, -99, \dots, 100\}$. These constraints simplify to:
$$-50 \le c \le 50, \qquad -100 \le e \le 100, \qquad -100 \le c + e \le 100.$$

For each fixed $c \in \{-50, \dots, 50\}$:
- If $0 \le c \le 50$, the condition on $e$ is $-100 \le e \le 100 - c$, giving $201 - c$ choices.
- If $-50 \le c \le -1$, the condition on $e$ is $-100 - c \le e \le 100$, giving $201 + c = 201 - |c|$ choices.

Summing over all $c \in \{-50, \dots, 50\}$, the total number of quintuples is
$$\sum_{c = -50}^{50} (201 - |c|) = 201 \cdot 101 - 2 \sum_{c = 1}^{50} c = 20301 - 50 \cdot 51 = 20301 - 2550 = 17751.$$
