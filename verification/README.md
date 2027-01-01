# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Column loads and Gaussian windows verified`

Exact rational loads check the balancing rule. A direct endpoint search compares Gaussian intervals and a random stopping strategy. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.
