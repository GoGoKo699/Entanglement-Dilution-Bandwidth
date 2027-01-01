# What each classical transcript can achieve

[Science guide](README.md) · [Next](gaussian.md)

## Task and resource accounting

Two laboratories share E ordinary Bell pairs and no other initial entanglement. They can use local quantum operations, product ancillas, classical messages in either direction and free shared randomness independent of the entangled input. They want a specified bipartite pure state ψ on named outputs. The score is its squared fidelity with the unconditional output state, including any failure branches. For the pure target this is the mean of the branch overlaps with its projector.

Charge each transmitted bit on a binary communication tree, with the next speaker and terminal status fixed by the public transcript conditional on the shared seed. There is no information in silence, variable timing or who elects to speak. A finite or countable prefix-free set of completed transcripts is allowed, with almost sure termination. The hard model caps length in every branch. The expected model caps the average over the entire protocol. E is a hard supply in both models.

Write λᵢ for positive squared Schmidt coefficients of ψ. Draw i with probability λᵢ and put Z = −log₂ λᵢ. Let W(w,h) be the supremum over y ≤ h of the probability that Z lies in [y−w,y]. All logarithms in this account are base two.

## Upper bound before averaging

Condition on the shared seed. A complete transcript t of probability p > 0 has a purification with Schmidt rank at most d = 2^E and largest squared Schmidt coefficient at most 1/(dp). Indeed purify local operations, keeping all unreported outcomes and discarded systems locally. Along a fixed public branch, the maps at each side are contractions, since selecting one message of a local instrument cannot increase norm. Private outcomes can be retained coherently in orthogonal records and used as local controls. Multiplying these contractions gives A and B. The unnormalized coefficient matrix A Bᵀ/√d has rank at most d and operator norm at most 1/√d. Normalization divides by √p. The argument permits initially unused pairs and local disposal without assigning additional public transcript labels.

Let Fₜ be the branch squared fidelity on named outputs. Project its purification onto ψ and normalize the remaining vector ζ if nonzero. Then √Fₜ equals the corresponding pure-state overlap with ψ tensor ζ. Write qⱼ for the positive squared Schmidt coefficients of ζ. By the singular-value trace inequality, the overlap is at most the sum of paired square roots of the two lists of squared Schmidt coefficients sorted in decreasing order. The target list consists of λᵢ qⱼ. Split it at a slack s > 0.

- Above 2^s/(dp) there are at most dp 2^(−s) entries. The branch probability mass paired with them is at most 2^(−s) by the maximum coefficient bound.
- Below 2^(−s)/d only the at most d paired entries contribute. Their total target mass is at most 2^(−s).
- In between, the target information lies from E + log₂ p − s to E+s. Conditional on j this is a window of width −log₂ p + 2s for Z, with upper endpoint E+s + log₂ qⱼ ≤ E+s.

Cauchy–Schwarz on the three pieces gives

> `√Fₜ ≤ √W(−log₂ p + 2s, E+s) + 2 · 2^(−s/2).`

If the projection was zero the inequality is immediate. The environment can shift a window downward but cannot sharpen its concentration. It is essential to bound overlap with an arbitrary residual state because the output may have been mixed by discarding local registers.

## Achieving a window by a one-way message

Take a window [y−w,y] of mass M > 0 with 0 ≤ y ≤ E. Keep its target components, normalize them, and pad the squared Schmidt coefficients to dimension D = 2^ceil(y). This works since every retained weight is at least 2^(−y). The largest new coefficient λmax is at most 2^(w−y)/M. Use ceil(y) of the Bell pairs and discard the rest. Local embeddings for zero-padded basis states may use auxiliary dimensions.

With C ≥ 1 bits choose L = 2^C−1 success labels. Form L permuted copies of the normalized coefficient vector in rows. At each step order the columns by increasing current total and add the next row in decreasing order of its entries. The spread of column totals never exceeds λmax. For a pair of columns the old difference and the new difference have opposite signs, so the resulting absolute difference is bounded by the larger of the two previous magnitudes. Therefore the maximum column total T is at most L/D + λmax.

Alice uses diagonal POVM effects with the rows divided by T as their diagonals, filling the deficit by a single failure effect. Apply their positive square roots and send the resulting label. On success both parties undo the same permutation and adopt the target Schmidt bases. Each successful label has probability 1/(DT), and every successful state has squared overlap M. Thus the total score is at least

> `M L/(DT) ≥ M / (1 + D λmax/L) ≥ M / (1 + 2^(w+1)/(M L)).`

This construction uses only one message and places a hard cap on its length. Its dimension may be exponential. The [limiting tradeoff](gaussian.md) follows by matching the two window bounds.
