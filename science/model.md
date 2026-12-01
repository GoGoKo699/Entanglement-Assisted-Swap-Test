# Inputs, measurements, and charged resources

Alice and Bob each receive one register with Hilbert space $`\mathbb C^d`$, where $`d\ge2`$. Write $`S_d|i,j\rangle=|j,i\rangle`$ for SWAP. Its two projectors and their normalized states are

```math
P_\pm=\frac{I\pm S_d}{2},
\qquad D_\pm=\operatorname{Tr}P_\pm=\frac{d(d\pm1)}2,
\qquad \rho_\pm=P_\pm/D_\pm.
```

A Werner input is a mixture of the two states $`\rho_\pm`$. An experiment is completely specified on this family by its two rows of outcome probabilities on $`\rho_+`$ and $`\rho_-`$. The constant $`s\in\{+1,-1\}`$ labels the sector, while the reported flag may also be inconclusive.

The labs share one auxiliary state $`\eta`$ across $`A':B'`$, independent of the input. In the ideal model $`\eta=\Phi_k`$ is the projector onto $`k^{-1/2}\sum_{j=0}^{k-1}|j,j\rangle`$ and $`1\le k\le d`$. The resource costs $`\log_2 k`$ ebits per supplied pair. Local ancillary systems, classical randomness, and classical messages are free in the comparison. The [circuit](ideal-measurement.md) specifies its actual messages. The labs send zero qubits and count every input, including an inconclusive trial.

## Measurement classes

Local operations and classical communication (LOCC) permit local instruments conditioned on earlier classical outcomes. One-way LOCC restricts the classical messages to Alice-to-Bob. In the upper bound, each effect $`E_j`$ and its partial transpose across Bob’s complete lab $`BB'`$ are positive. The effects sum to identity. This PPT relaxation contains LOCC because a product positive effect remains positive under a transpose of one factor, and positive sums preserve that property.

Two experiments on the Werner family can be compared operationally. If a fixed classical channel on the recorded outcomes of one experiment produces the probability table of the other, the first can implement every decision rule for the second. The channel may depend on the desired measurement and the resource parameters. It is independent of the input sector and mixture weight.

## Independent product states

For $`\rho\otimes\sigma`$, the target is the Hilbert–Schmidt overlap $`f=\operatorname{Tr}(\rho\sigma)\in[0,1]`$. Applying a common random unitary to both registers converts the pair to the Werner mixture with weights $`(1+f)/2`$ and $`(1-f)/2`$ after averaging. The mean SWAP value is $`f`$ before and after this twirl. The unitary can be Haar random or drawn from an exact unitary 2-design. Discard its label to realize the induced three-outcome experiment. Every $`f\in[0,1]`$ is realizable by pure inputs.

The [estimation result](estimation.md) minimizes the worst-case variance over all product pairs among estimators exactly unbiased on every pair. The covariance argument also applies to randomized protocols with arbitrary local computations. It gives a single-pair statement.
