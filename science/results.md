# A boundary signal with an exponential observation time

Let n=4m+2, m positive. Write $`a_j=|0\rangle\langle 1|_j`$ for a spin lowering operator. In units with ℏ=1 take

```math
H_u=\sum_j v_j a_j^\dagger a_j+
\sum_{j=1}^{n-1}(a_j^\dagger a_{j+1}+a_{j+1}^\dagger a_j).
```

From left to right the field list is 0, m entries of 20, 2m entries of 40, m entries of 20, then u, either 0 or 8. The one-excitation restriction h is tridiagonal with unit off-diagonal. For the excitation at site 1 define

```math
R_u=\lim_{T\to\infty}\frac1T\int_0^T
|\langle 1|e^{-iht}|1\rangle|^2\,dt .
```

**Theorem.** $`R_0\le1/2`$ and $`R_8\ge(48/49)^2`$. At equal priors the evolution time for 90% success in identifying u by first-spin experiments is $`\exp(\Theta(n))`$.

The laboratory can use arbitrary local operations on spin 1, ancillas, feedback and intermediate measurement. The rest starts in vacuum, and remains inaccessible. A fresh vacuum run is allowed. We sum evolution times across runs with a hard bound on each transcript. Control operations may be instantaneous. Only the uncontrolled experiment defining R has to stay in the one-excitation sector.

## Long-time contrast

The eigenvalues are simple because the first coordinate of an eigenvector fixes all others by recurrence. Thus averaging the phases gives $`R_u=\sum_\lambda p_\lambda^2`$, where $`p_\lambda`$ is the squared first coordinate of the normalized eigenvector.

At u=0 reflection makes every eigenvector even or odd. Each endpoint has the same weight and hence at most 1/2, proving the first bound. At u=8 the first Gershgorin disk is isolated. Exactly one eigenvalue lies there, as seen by continuously turning on the hopping. The others are at least 7. Since $`\sum p_\lambda\lambda^2=\|h|1\rangle\|^2=1`$, the isolated mode carries at least 48/49 of the weight.

## An observation protocol

Every eigenvalue separation is at least $`84^{-(n-2)}`$. Indeed the corner cofactor of $`zI-h`$ has modulus one. At a simple root the adjugate equals the normalized eigenprojector times the derivative of the characteristic polynomial. Thus the derivative has modulus at least one. It is the product of the separations from that root and each factor is at most 84.

Choose the readout time uniformly in [0,T]. The deviation of mean return from R is at most $`2/(T\,\mathrm{gap})`$ by integrating each off-diagonal phase and summing the weights. With $`T=100\cdot84^{n-2}`$, comparing the mean of 100 independent return bits with 0.72 gives error below 10% by Hoeffding's inequality. This clock budget includes the waits. It establishes an exponential upper bound without demanding multiple access points.

**Continue with [Why endpoint control cannot accelerate the test](driven-end.md).**

[Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
