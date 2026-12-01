# Entanglement-Assisted SWAP Test

How much of a joint SWAP measurement can two laboratories reproduce with a shared entangled pair and classical messages? Alice and Bob each receive one register of dimension $`d`$. Their resource is one maximally entangled pair of Schmidt rank $`k`$, with $`1\le k\le d`$.

A one-way protocol outputs **symmetric**, **antisymmetric**, or **inconclusive**. On the two extremal Werner states, a conclusive outcome always reports the correct sector. Its probability is

```math
q_+=\frac{k+1}{d+1},
\qquad
q_-=\frac{k-1}{d-1}.
```

Classical postprocessing of these three outcomes reproduces the outcome distributions of every measurement allowed by the positive-partial-transpose (PPT) relaxation with the same entangled pair. This single protocol therefore attains the full one-pair decision tradeoff. For example, with $`d=8`$ and one shared Bell pair, a symmetric state is identified with probability $`1/3`$, and an antisymmetric state with probability $`1/7`$.

| Input sector | Correct flag | Inconclusive |
| --- | --- | --- |
| Symmetric | $`(k+1)/(d+1)`$ | $`(d-k)/(d+1)`$ |
| Antisymmetric | $`(k-1)/(d-1)`$ | $`(d-k)/(d-1)`$ |

## Run the measurement

1. **Compress Alice’s register.** Use a complete measurement with overlapping rank-$`k`$ coordinate windows. Alice sends the chosen window index and retains its $`k`$-dimensional state.
2. **Test the same window at Bob.** Bob projects his register onto Alice’s window. If it falls outside, the outcome is inconclusive.
3. **Compare on a match.** Alice teleports her compressed state using the shared pair, and Bob measures SWAP on the two compressed registers. The one-way version teleports before Bob reports his window test. With one feedback bit, a mismatch can save the pair.

No quantum system travels between the labs. Count all input pairs, including inconclusive trials. For the Werner inputs the windows can be fixed. To measure the overlap of two independently prepared states, first apply a common random basis from an exact unitary 2-design. Keeping the inconclusive outcome gives an exactly unbiased estimator with optimal worst-case single-pair variance between $`d/k`$ and $`2d/k`$.

A noisy shared pair changes which conclusions can be made without error. With qutrit inputs and a noisy Bell pair of isotropic fidelity $`3/4`$, the largest probability of unambiguously reporting the symmetric sector is $`1/2`$ for one-way local protocols and $`5/8`$ for PPT measurements.

## Read the science

- [Model and resources](science/model.md) defines the input family and what the two laboratories can use.
- [The three-outcome circuit](science/ideal-measurement.md) derives the two conclusive rates and gives the window circuit.
- [The PPT converse](science/converse.md) turns an operator bound into an explicit classical simulation.
- [Overlap estimation](science/estimation.md) gives the optimal unbiased range and variance from one pair of inputs.
- [Noisy shared pairs](science/noisy-resource.md) analyzes what persists for nonideal resources and where the one-way protocol and the PPT relaxation differ.
- [Two past qutrits and one prediction specimen](science/drift-prediction.md) applies the one-Bell comparison to [Quantum-Learning-Under-Drift](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/main/science/assisted_qutrit_prediction.md).
- [Related work](references/RELATED_WORK.md) credits the compressed SWAP construction and compares the scope of the different measurements.

## Learn and reproduce

Use the [30 milestones](learning/MILESTONES.md) with [the bridge to Watrous’s *The Theory of Quantum Information*](learning/WATROUS_BRIDGE.md). The [reading guide](llms.txt) maps questions to the proofs. The [verification instructions](verification/README.md) document finite checks of the measurement and converse.

The optimality statement concerns one pair of inputs. Collective measurements that act across many independently prepared pairs have a different resource model.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
