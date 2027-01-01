# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Use the 2018 text, equation (1.164) for the Schmidt decomposition and Chapter 6 for bipartite entanglement. The proof uses coefficients squared as probabilities.

A Bell pair has two equal Schmidt probabilities. A pair with probabilities 3/4 and 1/4 has unequal ones. Over many copies, every basis string has its own surprisal, the negative logarithm of its probability. The average surprisal gives the familiar entropy cost. Fluctuations around that average determine what extra coordination buys.

A finite example explains permutation balancing. Start from four equal coefficients and aim at 1/2, 1/4, 1/8 and 1/8. One row would put the largest burden on a single input component. A second permuted row sends its largest probability to a light column, reducing the worst overload. The [protocol](../science/windows.md) turns that elementary balancing step into diagonal measurement operators.

The reverse direction is subtler. Even if a laboratory discards a local system, keep its purification for the proof. The discarded part can shift the information window but cannot concentrate more probability in it.
