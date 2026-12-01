# From Watrous to an assisted SWAP measurement

A lab that holds two data registers can measure SWAP directly. Here the registers arrive at different labs. The labs share an entangled pair, which can be smaller than either data register. They can use that pair to teleport a compressed residual register and compare it with a matching part of the second input.

## Read the relevant sections

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018, is the educational anchor. The section and example numbers refer to the author's standard-layout manuscript. [Book and manuscript](https://cs.uwaterloo.ca/~watrous/TQI/) · [Edition DOI](https://doi.org/10.1017/9781316848142)

| Read | Bring to this project |
| --- | --- |
| §§2.1 and 2.3.1–2.3.2 | Identify the registers and read a POVM effect as an outcome probability. The window operation also specifies which residual quantum state Alice keeps. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| Example 6.10 and §§6.1.2–6.1.3 | Identify the symmetric and antisymmetric states. Connect local operations and classical communication to separable measurement effects. [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) |
| §§6.2.3 and 6.3.1 | Use partial transpose as a necessary positivity condition for separable positive operators. Follow Scenario 6.46 for teleportation using a shared entangled pair of arbitrary dimension. [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) |
| §7.1.2, Theorem 7.15, and §7.2.2, Example 7.25 | Apply the two-copy commutant theorem and the Werner twirl. Averaging a common unitary on both data registers preserves the SWAP-sector weights. [Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) |

Watrous uses $`W`$ for the exchange of two registers, corresponding to $`S_d`$ on the data here. His $`\Pi_0`$ and $`\Pi_1`$ are the projections $`P_+`$ and $`P_-`$. On $`\mathbb C^r\otimes\mathbb C^r`$, write $`\Phi_r`$ for the projection onto the normalized maximally entangled vector. The project transposes Bob's data and his half of the resource when testing a complete effect. In expressions involving just the data or the resource, the transpose acts on Bob's part of that subsystem.

## Work through two compressed qutrits

Let the data dimension be $`d=3`$ and give the labs one rank-two maximally entangled pair. Each lab has a qutrit. Alice uses the windows $`\{0,1\},\{1,2\},\{2,0\}`$, with projections $`P_0,P_1,P_2`$. Each basis vector belongs to two windows, so $`\sum_j P_j/2=I`$. Alice applies the window operation $`P_j/\sqrt{2}`$ and retains the two-dimensional output. She sends the window label and the outcomes of teleporting the retained qubit. Teleportation preserves correlations between the compressed state and Bob's qutrit.

Bob checks for membership in Alice's window. A failure produces the inconclusive flag $`?`$. On a match, he measures SWAP between the two remaining qubits. A common projection $`P_j\otimes P_j`$ commutes with SWAP, so on a match the sign equals the input sign for either extremal Werner state.

The symmetric qutrit subspace has dimension six and the antisymmetric subspace has dimension three. Within each rank-two window the corresponding dimensions are three and one. Summing three window contributions, each weighted by one half, gives the complete response.

| Input | $`+`$ | $`-`$ | $`?`$ |
| --- | --- | --- | --- |
| Symmetric | $`3/4`$ | $`0`$ | $`1/4`$ |
| Antisymmetric | $`0`$ | $`1/2`$ | $`1/2`$ |

With equal priors, the inconclusive outcome is twice as likely on the antisymmetric input. Guessing antisymmetric on that outcome and following the sign on all conclusive outcomes gives average accuracy $`7/8`$. The same record can simulate other measurements. For example, the local strategy that compares computational-basis labels flags symmetric with probability $`1/2`$ on the symmetric qutrit input and zero on the antisymmetric input. Reporting symmetric on two thirds of the $`+`$ outcomes and reporting inconclusive otherwise reproduces that strategy.

For general $`d,k`$, the same count divides the dimensions of the retained sectors by those of the input sectors, with a factor $`d/k`$ from the window instrument. The resulting conclusive rates are $`(k+1)/(d+1)`$ and $`(k-1)/(d-1)`$. [Circuit and proof](../science/ideal-measurement.md)

## Reconstruct the upper bound

The Werner twirl confines an arbitrary competing effect's data part to two blocks. The operators inside those blocks can still act on the full resource. If the probabilities for outcome $`j`$ on the extremal Werner states are $`\alpha_j,\beta_j`$, the crucial contrast is

```math
A_j=\frac{(d+1)\alpha_j-(d-1)\beta_j}{2}.
```

The coefficients come from the maximally entangled data block of the partial transpose. In matrix units, partially transposing SWAP gives $`S_d^\Gamma=d\Phi_d`$. The restrictions of the transposed effects to this block are positive and sum to the identity. They form a POVM on the resource space. Pairing those effects with the signed operator $`\Phi_k^\Gamma`$ yields the contrasts. Positivity and completeness imply $`\sum_j|A_j|\leq\|\Phi_k^\Gamma\|_1=k`$.

The project turns that bound into a simulation. For each target outcome, find how much probability the inconclusive branch can supply without exceeding either target response. The smaller of the two capacities sets the ceiling. The sum of those ceilings is at least one by the contrast bound, so a single probability rule can distribute the inconclusive branch. The positive and negative flags then fill the respective remaining probabilities. This gives an input-independent stochastic map for every finite output alphabet of the competing measurement. [Complete converse](../science/converse.md)

## Use the full outcome record

On independent unknown inputs $`\rho,\sigma`$, a common-unitary twirl leaves $`f=\mathrm{Tr}(\rho\sigma)`$ invariant. The resulting Werner sector weights are $`(1+f)/2`$ and $`(1-f)/2`$. The three outcomes define a one-parameter family with probabilities affine in $`f`$. An unbiased estimator can treat all three records separately because the inconclusive outcome also carries information about the overlap.

The exact minimum bound on the absolute score is $`d/k`$. To minimize worst-case variance, the project chooses a score that attains the reciprocal Fisher information at a least informative overlap and remains unbiased for all overlaps. These objectives give different rules for processing the same measurement. [Estimation proof](../science/estimation.md)

## Change the shared resource

The contrast argument also bounds an arbitrary shared state $`\omega`$ using $`\|\omega^\Gamma\|_1`$. The perfect sign argument relies on ideal teleportation. With a full-rank entangled isotropic resource, the project compares one-way local measurement with the PPT benchmark for unambiguous symmetric detection. For the qutrit example with resource fidelity $`F=3/4`$, the one-way conclusive optimum is $`1/2`$ and the PPT optimum is $`5/8`$ under the same zero-false-positive constraint. [Noisy-resource proof](../science/noisy-resource.md)

## Predict with two past specimens

Use Watrous §3.1.1 to turn each compressed signal-minus-background contrast into a decision. Sections 7.1–7.2 organize the two past registers into symmetric and antisymmetric sectors and give the Haar moments through order three. Section 6.3.1 then lets Alice transfer a two-dimensional residual system to Bob with one Bell pair. Compare this with the one-pair circuit above. Alice's sector outcome comes from her two past specimens and can serve as the earlier prediction before Bob receives the current specimen. [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Three-specimen application](../science/drift-prediction.md)

Use the [30-milestone map](MILESTONES.md) to trace these steps from the background objects to the full measurement frontier.
