# The communication budget for entanglement dilution

Can two laboratories prepare more accurate copies of a partially entangled pure state by saving their classical messages for rare branches?

**With a fixed supply of Bell pairs, the optimal limiting squared fidelity is the largest Gaussian mass that fits under the supply ceiling in a window as wide as the communication budget. Allowing only an average bit cap gives the same limit.**

| Normalized ebit surplus a and bit budget b | Limiting global squared fidelity |
| --- | --- |
| a ≥ b/2 | 2Φ(b/2) − 1 |
| a < b/2 | Φ(a) − Φ(a−b) |
| b = 0 | Zero for every finite a |

Here Φ is the standard normal CDF. The target consists of independent copies of a known finite-dimensional pure pair with nonzero entropy variance. Both budgets use units of the standard deviation of the block information. Interactive classical messages are charged as binary transcripts with no free timing channel.

## Reading routes

- [Scientific account](science/README.md) · [What each classical transcript can achieve](science/windows.md) · [Why variable lengths have the same limit](science/gaussian.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. Exact rational loads check the balancing rule. A direct endpoint search compares Gaussian intervals and a random stopping strategy.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
