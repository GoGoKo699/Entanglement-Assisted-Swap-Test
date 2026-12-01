# Verify the distributed SWAP experiment

Run from the repository root with Python 3 and NumPy and SciPy installed.

```bash
python -m pip install numpy scipy
python verification/verify.py
```

The default sweep covers data dimensions 2 through 12 and every allowed rank. For a smaller sweep, use `python verification/verify.py --max-dimension 5 --directions 16`.

| Check | Direct calculation |
| --- | --- |
| Cyclic-window protocol | Assemble the three data effects from the window Kraus matrices and reduced SWAP projectors through dimension 8. Check positivity, completeness, and the probabilities on both Werner sectors. |
| Ideal binary PPT frontier | Optimize the two outcome probabilities over the partial-transpose blocks of a binary POVM and its complement. Compare 32 support directions to the support function of the three-flag experiment for every dimension and rank. |
| Noisy isotropic resource | At four fidelities and through dimension 8, optimize each unambiguous flag and the balanced score bias under the same PPT constraints. Check the explicit symmetric-effect certificates, the weighted-prior optimum, and selected support directions for the direct noisy-teleportation protocol. |
| Overlap estimation | Optimize the single-shot worst-case variance over all unbiased scores on the three flags. Compare with the maximum inverse Fisher information, and solve a separate range-minimization LP. |
| Nonmaximally entangled pure resource | For ranks 2 through 5, form the partial-transpose matrix and the teleportation Kraus operators directly. Compare the observed SWAP means with those predicted by the partial-transpose trace norm. |

The binary support sweep checks finitely many directions. The analytic all-outcome proof covers arbitrary POVM outcome sets. The noisy computation tests the PPT benchmark and the stated teleportation protocol. It gives no upper bound specifically adapted to noisy LOCC.

## Prediction under drift

The [three-specimen application](../science/drift-prediction.md) uses the ideal qutrit experiment as its one-specimen benchmark. The [partner proof and verification guide](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/main/science/assisted_qutrit_prediction.md) records the three-specimen checks, the certified hybrid enclosure, and the all-deadline score calculation.
