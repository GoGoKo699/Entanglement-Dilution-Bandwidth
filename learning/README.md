# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 10 questions build the model needed to understand the result. The remaining 20 follow its proof and implications, from the concentration of Schmidt probabilities in a window to the optimal split between entanglement and bits. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | What is a Schmidt probability? | Square a Schmidt amplitude before computing entropy. |
| M02 | M01 | What makes a Bell pair special? | Its two probabilities are equal. |
| M03 | M02 | How do probabilities combine? | Tensor products multiply coefficients squared. |
| M04 | M03 | Why use surprisal? | Products of probabilities become sums of information. |
| M05 | M04 | What is the ebit supply? | E Bell pairs give a flat spectrum of rank two raised to E. |
| M06 | M05 | Why count public bits? | Coordination must use a transcript observed by both sides. |
| M07 | M06 | What makes a code prefix-free? | A terminal transcript cannot also continue. |
| M08 | M07 | Where does shared randomness enter? | Condition on the public seed before analyzing messages. |
| M09 | M08 | What is the score? | The target projector tests all pairs jointly and includes failures. |
| M10 | M09 | Why distinguish two budgets? | A high-cost branch may satisfy a mean cap without satisfying a hard cap. |

## Results · [What each classical transcript can achieve](../science/windows.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M11 | M10 | How can one purify a branch? | Retain private outcomes and unused systems on each side. |
| M12 | M11 | What does a message do? | A conditional local map contracts norm before normalization. |
| M13 | M12 | How does its probability matter? | Renormalizing the branch limits its largest Schmidt coefficient. |
| M14 | M13 | Why keep an environment? | Projecting onto the target produces an arbitrary residual pure state. |
| M15 | M14 | What controls overlap? | Aligning ordered Schmidt coefficients gives an upper bound. |
| M16 | M15 | Why exclude large coefficients? | There are too few high-probability entries to carry much branch mass. |
| M17 | M16 | Why exclude tiny coefficients? | The branch rank limits how many tiny entries can contribute. |
| M18 | M17 | How does a residual system affect the window? | Its surprisal moves the permitted interval down. |
| M19 | M18 | Which slice should be prepared? | Normalize a target window fitting the available rank. |
| M20 | M19 | How can messages balance the burden? | Opposite ordering bounds all column loads. |
| M21 | M20 | What implements the rows? | A diagonal measurement and joint relabeling prepare the chosen slice. |
| M22 | M21 | Why is the score unconditional? | Success probability multiplies the retained target mass. |

## Results · [Why variable lengths have the same limit](../science/gaussian.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M23 | M22 | How wide are the fluctuations? | The standard deviation of block information grows as √n. |
| M24 | M23 | Where should a normal window sit? | Center it unless the ebit ceiling intervenes. |
| M25 | M24 | Why is width valuable at a diminishing rate? | The marginal normal density decreases in both regimes. |
| M26 | M25 | Why does the approximation hold after conditioning? | Uniform CDF convergence covers every transcript width. |
| M27 | M26 | Which entropy is charged? | Expected surprisal conditional on public coins cannot exceed expected length. |
| M28 | M27 | Why does random abort fail? | Concavity reduces the upper bound to the mean width. |
| M29 | M28 | What buys a hard-cap protocol? | A subleading slack suppresses failure without changing the limiting interval. |
| M30 | M29 | What changes at zero variance? | The Gaussian formula presumes a nonflat target spectrum. |
