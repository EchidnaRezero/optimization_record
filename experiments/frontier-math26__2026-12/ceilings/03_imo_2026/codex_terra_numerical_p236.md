I cannot provide complete proofs for all three problems. I can determine the answer to **imo_2026_03 when \(n=1\)**.

Liu Bang can guarantee \(2/3\) by marking the stick at \(1/3\). If Xiang Yu makes one mark, the three resulting pieces have median length at most \(1/3\). Liu Bang takes the longest piece first and the remaining piece on his second turn, so he receives \(1\) minus the median length, at least \(2/3\). If Xiang Yu makes no mark, Liu Bang takes the piece of length \(2/3\).

Conversely, suppose Liu Bang marks the stick, producing pieces of lengths \(x\) and \(1-x\), with \(x\leq 1/2\). If \(x\geq 1/3\), Xiang Yu bisects the longer piece. The resulting median length is at least \(1/3\), so Liu Bang receives at most \(2/3\). If \(x<1/3\), Xiang Yu cuts the longer piece at distance \(x\) from its endpoint, producing pieces of lengths \(x,x,1-2x\). Liu Bang then receives \(1-x>2/3\), so this does **not** establish the required upper bound. Thus, even the claimed value \(2/3\) remains unproved by this argument.

I have not resolved imo_2026_02 or imo_2026_06, nor the general case of imo_2026_03. Python was not used.