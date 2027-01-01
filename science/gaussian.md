# Why variable lengths have the same limit

[Science guide](README.md) · [Checks](../verification/README.md)

## Statement

Take n independent target copies. Let H be the mean and V > 0 the variance of −log₂ λᵢ for one copy, drawn according to the squared Schmidt probabilities. Take hard ebit supply Eₙ and either a hard or expected bit budget Cₙ with

> `(Eₙ − nH)/√(nV) → a,         Cₙ/√(nV) → b ≥ 0`

for finite a and b. In the [communication model](windows.md), the supremum of unconditional squared fidelity converges to

> `G(a,b) = max over y ≤ a of [Φ(y) − Φ(y−b)]`  
> `       = 2Φ(b/2)−1               if a ≥ b/2,`  
> `         Φ(a)−Φ(a−b)             if a < b/2.`

The optimal interval is centered at zero when possible. Otherwise its right endpoint is a. This follows by comparing the normal densities at the two endpoints under a shift. Here Φ is the standard normal CDF.

## Why stopping early cannot improve the limit

For fixed ceiling a the function b ↦ G(a,b) is nondecreasing and concave on b ≥ 0. In the centered part its derivative is the normal density at b/2. In the constrained part it is the density at a−b, which is nonpositive in argument there and moves farther left as b grows. The derivatives coincide at the join. This includes negative a, where only the constrained formula applies.

For the n-copy target the information variable is a sum of n independent copies. Berry–Esseen gives a uniform O(1/√n) approximation of its standardized CDF by Φ, since the positive spectrum is finite and V > 0. A left limit obeys the same bound by continuity of Φ. Thus the window probability is approximated uniformly for every width and endpoint, including windows chosen from a transcript and arbitrarily wide windows.

Apply the upper bound of [the window argument](windows.md) with s = n^(1/4), square it and average. The additive error tends to zero uniformly since the window mass is at most one. Put aₙ = (Eₙ+s−nH)/√(nV). For each seed and transcript the upper bound becomes

> `G(aₙ, (−log₂ p + 2s)/√(nV)) + o(1).`

The expected surprisal −log₂ p is the conditional transcript entropy averaged over public coins. For every seed it is at most the mean bit length by the prefix inequality. In detail, compare transcript probabilities to normalized weights proportional to two raised to minus the length, whose sum before normalization is at most one. Nonnegativity of relative entropy gives the bound. It extends to countably many leaves with finite expected length by the countable log-sum inequality. Jensen's inequality over both coins and leaves now bounds the score by G(aₙ,(Cₙ+2s)/√(nV)) + o(1). This proves the converse even for rare expensive transcripts. A protocol that aborts on some branches must still include those probabilities and outputs in the same average.

## Matching hard budgets

For b > 0, round the bit budget down to C and choose width w = C−2s, positive eventually. Set y to the smaller of Eₙ and nH+w/2. This is nonnegative eventually since H > 0. The window [y−w,y] has mass tending to G(a,b) > 0. In the one-way construction, 2^(w+1)/(M L) tends to zero. Thus the fidelity tends to the converse. When b = 0 nonnegativity and the converse suffice.

## Reading the two constraints

At a = −1 and b = 1 the interval is [−2,−1]. Its mass is about 0.1359. A fair mixture of abort and double-width communication gives at most half the mass of [−3,−1], about 0.0787. With a generous ebit supply, centering instead gives about 0.3829 for width one. This illustrates why the supply ceiling and average-bit constraint must be applied together.

A maximally entangled target has V = 0 and a deterministic rank criterion replaces this scaling. Additional nonmaximally entangled catalysts or a free transcript timing signal would also change the assumptions of the converse.
