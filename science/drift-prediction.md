# One Bell pair for prediction under drift

Alice receives two consecutive qutrit specimens, one at a time. Bob receives the third and predicts its label. The source emits a hidden pure signal or maximally mixed background with equal probability. The pure state is Haar distributed and independently refreshes between arrivals with probability $`r`$. Labels and refreshes are hidden. Alice and Bob share one Bell pair for the three arrivals and use only Alice-to-Bob classical messages. The score includes every required prediction, including the first one and every teleportation branch.

[Quantum-Learning-Under-Drift](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/main/science/assisted_qutrit_prediction.md) derives the three-specimen hypothesis contrasts, optimizes the hybrid, and gives the deadline proof and verifier. The [one-pair SWAP result](ideal-measurement.md) supplies the most recent specimen benchmark and the compression and teleportation step.

## Fixed age

Fix the age so that all three arrivals are in the same epoch. Earlier labels are still unknown. The table reports terminal advantage above a fair guess.

| Receiver | Advantage |
| --- | --- |
| Use the newer specimen alone with the optimal assisted SWAP | $`1/16`$ |
| Measure the older specimen immediately and retain only the newer one quantum | $`(57+\sqrt{2539})/1440\approx 0.07457534`$ (optimum) |
| Keep both specimens, use equal weights in each compressed sector | $`223/2880`$ |
| Keep both specimens, use unequal weights in the symmetric sector | Approximately $`0.08005696`$ |

The newer-only experiment compares two Werner hypotheses. Their symmetric outcome probabilities differ by $`1/6`$, and the symmetric flag in the assisted SWAP experiment retains $`3/4`$ of that difference. Guess signal on the symmetric flag and background on the other two flags. This gives advantage $`(3/4)(1/6)/2=1/16`$. In the two-specimen coherent receiver, Alice first resolves the symmetric and antisymmetric sectors of her *two* qutrits. In the symmetric sector, a covariant rank-two instrument compresses the span of $`|00\rangle`$ and $`(|01\rangle+|10\rangle)/\sqrt{2}`$. In the antisymmetric sector, it compresses the span of $`(|01\rangle-|10\rangle)/\sqrt{2}`$ and $`(|02\rangle-|20\rangle)/\sqrt{2}`$. Alice sends the sector, the chosen basis, and the teleportation outcomes. Bob uses the resulting qubit with his qutrit for a conditional discrimination. The improved receiver uses squared weights $`p=(37+9\sqrt{2})/71`$ and $`1-p`$ for the two symmetric rows. The group average still resolves the sector identity.

## Predict at each arrival

The first prediction can be a fair guess. At the second arrival, Alice uses the sign of her local SWAP to predict and keeps the two postmeasurement registers for the sector compression. This gives second-round advantage $`q/12`$ for persistence probability $`q=1-r`$. An older-measured hybrid has second-round advantage at most $`q/24`$.

For the equal-weight receiver the third-round advantage is $`23q/576+3q^2/80`$. The hybrid's third-round advantage is at most $`q(1-q)/16+q^2(3/80+\sqrt{146}/240)`$. The first summand grants the fixed-age optimum on the newer-only branch. The second grants unrestricted joint discrimination of the newer and current qutrits conditional on the classical older outcome. This upper bound yields a gap in mean accuracy over the three deadlines.

```math
\frac13\left[\frac{11q}{576}+
\left(\frac1{16}-\frac{\sqrt{146}}{240}\right)q^2\right]>0
\qquad (0\lt q\le1).
```

The fixed-age table concerns the terminal prediction. The hidden-refresh guarantee concerns mean accuracy over all three predictions. The comparison is per three-arrival block with the shared pair charged once. See the [complete derivation and verification](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/main/science/assisted_qutrit_prediction.md).

## Related work

Arunachalam and Schatzki use matched compressed subspaces for distributed overlap estimation. Spencer-Wood, Jeffers, and Croke study the disturbance that an earlier classification creates for a later classification of three qubits. Their problem clusters unknown pure qubit signals. The present prediction labels distinguish the hidden signal from mixed background and the measurement uses the one-way Bell-assisted split above. [Compressed overlap estimation](https://doi.org/10.4230/LIPIcs.STACS.2025.11) · [Three-qubit classification](https://doi.org/10.1103/PhysRevA.105.062447)
