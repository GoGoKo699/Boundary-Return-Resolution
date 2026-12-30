# Why endpoint control cannot accelerate the test

A nearly degenerate doublet explains the slow passive signal. Ruling out active spectroscopy requires a bound for **every bath frequency**, including the high-energy bands.

## A cut for each band

Remove the driven spin. Write B for the one-excitation matrix on sites 2 through n, with terminal value u. Its spectrum lies inside the disjoint radius-two neighborhoods of the three diagonal values u, 20 and 40. For one such value v, let P be the spectral projector obtained by integrating the resolvent around the radius-three circle centered at v, with the usual factor $`1/(2\pi i)`$.

On that circle the diagonal resolvent has norm at most 1/3 and the hopping norm is at most two. The Neumann series term with k hops has norm at most $`(2/3)^k/3`$. Two useful facts follow.

1. An entry of P decays at least geometrically in the distance between its sites. Shorter walks cannot reach the other site.
2. The entire row at a site distance r from the nearest v site has norm at most $`3(2/3)^r`$. Before r hops, every denominator in that row has its pole outside the circle, hence its integral vanishes. This is a row norm bound by the operator-norm tail.

For v=20 choose a cut halfway through the 40 plateau. For v=40 or u choose one halfway through the first 20 plateau. In every case the cut is order m away from site 2 and its adjacent sites are order m away from the selected band locations. Bounded small m can be absorbed into constants.

Let Q project onto sites right of this cut and $`\psi(t)=e^{-itB}P|2\rangle`$. The initial norm of $`Q\psi`$ is exponentially small by the first fact and a geometric sum. Its equation of motion has self-adjoint free part QBQ and a source through the single crossing edge. Because $`\psi=P\psi`$, the source norm stays exponentially small by the second fact. Integrate in the interaction picture and sum the three bands. For constants C,c independent of m and t,

```math
|\langle n|e^{-itB}|2\rangle|
\le C(1+t)e^{-cm},\qquad t\ge0.
```

## A bound for every intervention history

Use the Jordan–Wigner transform **on the bath alone**, starting at site 2. Its annihilators are $`b_j=(\prod_{2\le r\lt j} Z_r)a_j`$. The strings give canonical anticommutation by the single overlapping sign and cancel on adjacent hopping terms. In particular $`b_2=a_2`$. The bath Hamiltonian is $`b^\dagger B b`$. In its interaction picture the laboratory couples to just

```math
a_1^\dagger b_2(t)+b_2(t)^\dagger a_1,\qquad
b_2(t)=\sum_j(e^{-itB})_{2j} b_j .
```

This identity follows from the linear Heisenberg equation. It acts on every bath occupation sector. For any coefficients the annihilator norm is at most their Euclidean norm by anticommutation.

Compare the two bath propagators by Duhamel's formula. Their generators differ by $`8|n\rangle\langle n|`$. Taking row 2 bounds its difference in Euclidean norm by

```math
8\int_0^t |(e^{-isB_0})_{2n}|\,ds
\le C'(t+t^2)e^{-cm}.
```

We used the symmetry of $`B_0`$. The same bound up to a factor two now holds for the interaction Hamiltonians. Bath picture changes disappear at the partial trace and leave each local intervention unchanged. A second Duhamel estimate, or integration of the commutator bound on density matrices, gives half trace distance at most $`C''(T^2+T^3)e^{-cm}`$ between laboratory outputs.

For clarity about feedback, keep all classical outcomes as orthogonal flags. At an intervention the same instrument on each flag contracts the total trace norm, including the probabilities of rare outcomes. Between interventions each active branch has elapsed bath age at most the elapsed total time, and its difference source is bounded by the Hamiltonian estimate times its probability. Summing probabilities costs at most one. Pad stopped branches with a frozen record and start new runs at age zero. Refining the time grid to contain each branch event proves the bound for finite adaptive trees, and trace-norm limits preserve it. Common laboratory Hamiltonians cancel in the difference estimate, even for strong drives.

A constant distinguishing advantage therefore requires at least exponential T. Access to the last site would remove this restriction. The proof uses neither weak laboratory control nor exponentially weak couplings.

[Model and theorem](results.md) · [Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
