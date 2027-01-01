I cannot provide complete rigorous proofs for all three problems. The following partial results are valid.

**imo_2026_02.** I have not found a proof.

**imo_2026_03.** For \(n=1\), the answer is
\[
\boxed{c=\frac34}.
\]

Liu Bang can mark the midpoint. Xiang Yu can then split at most one of the two halves. Liu Bang takes an intact half on his first turn and, if a split was made, takes the larger of its two parts on his second turn. Thus he gets at least \(1/2+1/4=3/4\).

Conversely, suppose Liu Bang’s mark divides the stick into lengths \(x\) and \(1-x\), with \(x\geq 1/2\). Xiang Yu bisects the longer part. The three pieces then have lengths \(x/2,x/2,1-x\). Liu Bang receives the largest and smallest pieces, whose total is \(1-x/2\leq 3/4\). If Liu Bang makes no mark, Xiang Yu can mark the midpoint, so Liu Bang gets only \(1/2\). Hence \(3/4\) is optimal.

For every \(n\), Liu Bang can guarantee at least \(1/2\) by repeatedly taking a longest remaining piece: each of Xiang Yu’s choices can be paired with the immediately preceding choice, which is at least as long. I have not determined the optimal value for \(n>1\).

**imo_2026_06.** The claim holds when \(a_1=p^k\) for a prime \(p\) and \(k\geq1\). In that case,
\[
a_n=p^k+(n-1)p.
\]
Indeed, every later term must be divisible by \(p\), and the next multiple of \(p\) shares that factor with every preceding term. Thus \(T=1\) and \(L=p\) work. I have not proved the claim for arbitrary \(a_1\).