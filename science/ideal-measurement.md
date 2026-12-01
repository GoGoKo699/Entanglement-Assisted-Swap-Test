# A compressed SWAP measurement for every rank

Let indices run modulo $`d`$. For each $`j`$, let $`W_j`$ contain the coordinate states $`|j\rangle,\ldots,|j+k-1\rangle`$ and let $`P_j`$ project onto it. Every coordinate belongs to exactly $`k`$ windows, so $`\sum_j P_j=kI`$. Alice’s instrument has Kraus operators $`K_j=V_jP_j/\sqrt{k}`$, where $`V_j|j+t\rangle=|t\rangle`$ for $`0\le t<k`$. The effect of outcome $`j`$ is $`P_j/k`$ and the instrument is complete.

Alice sends $`j`$. Bob’s binary projection is $`P_j,I-P_j`$. On a match Bob uses $`V_j`$ to express his register in the same coordinates as Alice. Alice communicates her two teleportation dits, consuming one $`\Phi_k`$ pair. Bob applies the teleportation correction and measures the two compressed registers in the symmetric and antisymmetric subspaces. The operations on the two labs can be ordered so that Alice’s messages are all one-way. If Bob returns a single match bit, teleportation can be deferred until a match.

## Exact outcome probabilities

Matched projections commute with SWAP. On an input in sector $`s`$ they therefore remain in sector $`s`$ after compression. The probability of a match on $`\rho_s`$ follows from the dimension of the corresponding sector within one window:

```math
\begin{aligned}
q_s
&=\operatorname{Tr}\left[\rho_s\sum_{j=0}^{d-1}\frac{P_j\otimes P_j}{k}\right]
=\frac{d}{k}\frac{k(k+s)/2}{d(d+s)/2}
=\frac{k+s}{d+s}.
\end{aligned}
```

There is no other conclusive outcome. When $`k=1`$, this is a comparison of local coordinate outcomes and the antisymmetric state always gives an inconclusive flag. When $`k=d`$, one can teleport the full register and measure SWAP directly.

## Circuit and classical communication

Alice can realize the instrument without coherently enumerating the windows. Prepare a uniform auxiliary offset $`k^{-1/2}\sum_{t=0}^{k-1}|t\rangle`$ and reversibly subtract it from the data index modulo $`d`$. Measuring the new index $`j`$ leaves the offset register in the compressed state, with exactly the stated Kraus operator. Bob subtracts $`j`$ from his index and tests whether it is below $`k`$ with a binary flag that preserves coherence inside the window. One message carries an index in $`[0,d-1]`$ and the generalized teleportation measurement yields two indices in $`[0,k-1]`$. Bob can report the three-outcome answer locally.

For $`d=2^n`$ and $`k=2^m`$, a simpler implementation partitions coordinates into disjoint blocks of length $`k`$. These blocks have the same total trace in each Werner sector as the overlapping windows. Alice measures her upper $`n-m`$ bits and sends the result. Bob projects onto those bits, without measuring the retained $`m`$-qubit state. Alice teleports it using $`m`$ Bell pairs and $`2m`$ classical bits. Bob can destructively measure each pair of corresponding qubits in the Bell basis and compute the parity of the singlet flags. The tensor product of the pairwise SWAP observables is the register SWAP. The quantum comparison uses $`m`$ parallel local Bell measurements. A common Clifford basis, when used for general product inputs, is a separate cost.

The rate calculation uses no random basis on Werner inputs. The [converse](converse.md) uses both conclusive rates and the mismatch probabilities.
