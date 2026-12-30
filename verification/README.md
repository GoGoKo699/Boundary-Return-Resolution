# Reproducing the finite checks

Python 3.10 or later with `mpmath==1.3.0`. Run from the project root.

```sh
python3 verification/check.py
```

The rows give m, terminal field, lowest splitting and time-averaged return. At m=3 the doublet is finer than ordinary floating-point resolution at the matrix scale. Direct diagonalization with 80 decimal digits checks the contrast. The bound for controlled experiments is analytical.

Expected output, allowing rounding in the last digits where applicable

```text
1 0 3.103643e-6 0.497517072
1 8 7.966962 0.995034075
3 0 7.558128e-18 0.497504296
3 8 7.966667 0.995008592
5 0 1.840637e-29 0.497503906
5 8 7.966667 0.995007812
```

[Read the argument](../science/driven-end.md) · [Overview](../README.md)
