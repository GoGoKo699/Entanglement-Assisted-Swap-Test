# Project understanding map

The first 12 milestones connect the two-lab experiment to the symmetry and statistics used in its analysis. The remaining 18 follow the protocol, converse, estimation and resource-noise results. Each phase starts with the individual operations and ends by combining them into an operational statement.

John Watrous’s *The Theory of Quantum Information* supplies the common background. The [Watrous bridge](WATROUS_BRIDGE.md) identifies the relevant sections and works through a compressed qutrit example.

| Milestones | Focus |
| --- | --- |
| [M01–M06](#m01-registers-on-the-lab-cut) | Data, SWAP sectors, outcomes |
| [M07–M12](#m07-the-entangled-pair-as-a-resource) | Entanglement, locality, symmetry, experimental sufficiency |
| [M13–M17](#m13-compression-by-cyclic-windows) | The one-way quantum circuit |
| [M18–M22](#m18-twirl-an-arbitrary-competing-povm) | Converse and classical simulation |
| [M23–M26](#m23-from-werner-signs-to-state-overlap) | One-pair estimation and verification |
| [M27–M30](#m27-a-shared-pair-with-noise) | Noisy resources, scope and synthesis |

## Background and preliminaries

### M01 Registers on the lab cut

**Question.** What enters the labs in one trial?

**Understanding target.** Identify the data registers $`A,B`$, the two halves $`A',B'`$ of the shared resource, and the overall laboratory split $`AA':BB'`$. An arbitrary bipartite data state and an independent product data state are both valid operators on the data registers.

**Dependencies and role.** Start with the systems on which later measurements act.

**Connection.** The partial transpose in the converse acts on Bob’s two registers, while SWAP acts only on the data registers.

**Sources.** [Model](../science/model.md), [Watrous §2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M02 The laboratory meaning of SWAP

**Question.** Why does exchanging the data registers reveal overlap?

**Understanding target.** Compute $`\mathrm{Tr}[S_d(\rho\otimes\sigma)]=\mathrm{Tr}(\rho\sigma)`$ by expanding SWAP in matrix units. Relate the eigenvalue of an involution to a signed measurement outcome.

**Dependencies and role.** M01. Introduce the global observable.

**Connection.** For pure product inputs the mean SWAP sign is the squared inner product. The distribution of the sign also makes sense for entangled data.

**Sources.** [Model](../science/model.md).

### M03 Two eigenspaces of the exchange

**Question.** How large are the two SWAP sectors?

**Understanding target.** Build symmetric and antisymmetric vectors from each distinct basis pair, and count the diagonal vectors separately. Derive dimensions $`d(d+1)/2`$ and $`d(d-1)/2`$.

**Dependencies and role.** M02. Identify the geometry of the observable.

**Connection.** The same count in a $`k`$-dimensional subspace supplies the conclusive rates later.

**Sources.** [Model](../science/model.md), [Watrous Example 6.10](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf).

### M04 Werner mixtures

**Question.** Which data states are identified by their SWAP-sector weights?

**Understanding target.** Normalize the projectors $`P_+`$ and $`P_-`$, then describe a Werner state as a mixture of the two normalized projectors. Relate the sector weights to the mean SWAP sign.

**Dependencies and role.** M02–M03. Turn the eigenspaces into the two statistical inputs.

**Connection.** Any effect on the whole Werner family has a distribution determined by its responses at these two inputs.

**Sources.** [Model](../science/model.md), [Watrous Example 6.10](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf).

### M05 Effects and state updates

**Question.** What must be specified when an early measurement leaves a quantum register?

**Understanding target.** Distinguish a POVM effect, which gives a probability, from the Kraus operation that updates the state and keeps an outcome-dependent residual register.

**Dependencies and role.** M01. Supply the measurement language for compression.

**Connection.** Alice’s window outcome leaves a state that still carries the within-window coherence needed for SWAP.

**Sources.** [Ideal measurement](../science/ideal-measurement.md), [Watrous §2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M06 The complete experimental record

**Question.** How does an inconclusive flag enter a likelihood or loss calculation?

**Understanding target.** Represent a conditional law by one probability row for each potential input. Apply a stochastic map to all outcomes, including an erasure, and explain why conditioning on success changes the prior odds when the two conclusive rates differ.

**Dependencies and role.** M04–M05. Introduce the statistics associated with effects.

**Connection.** The three-outcome comparison retains each supplied pair in the measurement budget.

**Sources.** [Model](../science/model.md), [Estimation](../science/estimation.md).

### M07 The entangled pair as a resource

**Question.** What does a Schmidt-rank budget buy each lab?

**Understanding target.** Write the normalized maximally entangled vector of rank $`k`$ and identify its two marginal states, each maximally mixed on dimension $`k`$. Explain the resource amount $`\log_2 k`$ ebits.

**Dependencies and role.** M01. Separate the shared pair from the data.

**Connection.** The supplied resource determines what residual system Alice can teleport and how large the partial-transpose norm can be.

**Sources.** [Model](../science/model.md), [Watrous §§6.1.1 and 6.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf).

### M08 Teleportation and external coherence

**Question.** What can Alice transfer using only a classical message and a shared pair?

**Understanding target.** Explain what the generalized Bell measurement and Bob’s conditional correction accomplish. Treat perfect teleportation as an identity channel even when Alice’s residual is correlated with Bob’s data register.

**Dependencies and role.** M05 and M07. Supply the transfer step of the construction.

**Connection.** The circuit moves quantum information across the lab cut by using a shared pair of dimension matched to the residual register.

**Sources.** [Ideal measurement](../science/ideal-measurement.md), [Watrous §6.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf).

### M09 One-way local measurements

**Question.** How does a sequence of local operations define a bipartite measurement?

**Understanding target.** Track what Alice can observe, what she can communicate, and what Bob can choose after the message. Relate the sequential implementation to POVM effects on the original complete labs.

**Dependencies and role.** M01, M05 and M08. Connect the allowed protocol to its operator description.

**Connection.** The implementation belongs to one-way local operations and classical communication even though Alice’s data becomes coherent with Bob’s local registers after teleportation.

**Sources.** [Model](../science/model.md), [Watrous §§6.1.2–6.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf).

### M10 Partial transpose on the labs

**Question.** Why does positivity under partial transpose give a valid upper benchmark?

**Understanding target.** Apply transposition to Bob’s factor of each product effect in a separable decomposition. Explain why the partially transposed effects of a separable POVM form a POVM and why every LOCC protocol satisfies this constraint.

**Dependencies and role.** M01 and M09. Obtain a testable necessary condition.

**Connection.** Transposing Bob’s data register and his share of the resource together gives the bound used in the converse.

**Sources.** [Converse](../science/converse.md), [Watrous §§6.1.3 and 6.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf).

### M11 Common changes of basis

**Question.** What survives averaging over the same unitary on both data registers?

**Understanding target.** Use the invariant SWAP operator and the two-copy commutant to explain why only the symmetric and antisymmetric blocks survive a common-unitary twirl. Track the identity action on the resource registers.

**Dependencies and role.** M02–M04. Reduce the data degrees of freedom.

**Connection.** Werner input statistics survive the twirl. Twirling an unknown product input preserves its overlap and replaces the pair by a Werner mixture.

**Sources.** [Model](../science/model.md), [Watrous Theorem 7.15 and Example 7.25](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M12 The single-pair comparison

**Question.** What does it mean for one local protocol to attain the whole measurement frontier?

**Understanding target.** Combine the complete record, shared resource, and lab cut into one operational question. Recognize that a single protocol is sufficient if input-independent processing of its outcomes yields every allowed conditional law.

**Dependencies and role.** M04 and M06–M11. Integrate the backgrounds into the research question.

**Connection.** A particular prior selects one point on the frontier. The scientific result concerns all finite-output measurement laws at the same resource budget.

**Sources.** [Model](../science/model.md), [Converse](../science/converse.md).

## Narrative and innovation

### M13 Compression by cyclic windows

**Question.** How can every basis component have the same chance to survive a rank-$`k`$ operation?

**Understanding target.** Construct $`d`$ cyclic windows of length $`k`$ and count the $`k`$ windows per basis component. Show that rescaling the associated projections gives a complete POVM even when $`k`$ does not divide $`d`$.

**Dependencies and role.** M03 and M05. Begin the construction with Alice’s instrument.

**Connection.** Overlapping windows provide a general-dimension implementation while retaining quantum coherence within each window.

**Sources.** [Ideal measurement](../science/ideal-measurement.md).

### M14 A one-way implementation

**Question.** Where does the shared entangled pair enter the circuit?

**Understanding target.** Follow Alice’s window projection and label, the teleportation outcome and correction, Bob’s conditional projection, and the local SWAP measurement. Count one input pair and one supplied rank-$`k`$ resource per trial.

**Dependencies and role.** M08–M09 and M13. Assemble the complete physical protocol.

**Connection.** Bob tests only the compressed data against the teleported residual, with an explicit erasure for a failed projection.

**Sources.** [Ideal measurement](../science/ideal-measurement.md).

### M15 Correct signs on a match

**Question.** Why can the ideal protocol report a sector without error?

**Understanding target.** Show that the joint same-window projector commutes with SWAP. Use perfect teleportation to carry the resulting state unchanged into Bob’s local SWAP measurement.

**Dependencies and role.** M02–M03 and M14. Explain the zero-error flags.

**Connection.** Same-window projection changes the chance of a conclusive outcome and preserves the input sector on its support.

**Sources.** [Ideal measurement](../science/ideal-measurement.md).

### M16 The conclusive rates

**Question.** Why does the symmetric sector have a different success probability?

**Understanding target.** Compute traces of the projected sector projectors and divide by their input-sector dimensions. Work through $`d=3,k=2`$, which gives $`q_+=3/4`$ and $`q_-=1/2`$.

**Dependencies and role.** M03 and M13–M15. Find the full conditional law of the circuit.

**Connection.** The erasure itself is informative because it is more likely on antisymmetric than symmetric input when $`k\lt d`$.

**Sources.** [Ideal measurement](../science/ideal-measurement.md), [worked example](WATROUS_BRIDGE.md#work-through-two-compressed-qutrits).

### M17 Resource endpoints

**Question.** What do the two extreme resource budgets expose?

**Understanding target.** At $`k=1`$, match a classical basis label to obtain the symmetric flag. At $`k=d`$, transfer the whole state and read the SWAP sign exactly. Identify how each limiting conditional law appears in the same protocol.

**Dependencies and role.** M14–M16. Check the construction across the resource range.

**Connection.** Only a fully sized pair closes the erasure branch on both sectors.

**Sources.** [Ideal measurement](../science/ideal-measurement.md), [Converse](../science/converse.md).

### M18 Twirl an arbitrary competing POVM

**Question.** How can many unknown operators be replaced by two blocks per outcome?

**Understanding target.** Average jointly over the two data registers of the candidate measurement and leave the resource unchanged. Explain why the two response probabilities and each partial-transpose positivity constraint survive.

**Dependencies and role.** M04, M10–M11 and M17. Begin the converse with a symmetry reduction.

**Connection.** The competitor may use arbitrary allowed effects on the complete labs, including correlations between data and resource.

**Sources.** [Converse](../science/converse.md), [Watrous Theorem 7.15](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M19 The maximally entangled block

**Question.** Which part of the partially transposed effect retains the response difference?

**Understanding target.** Expand SWAP in matrix units and derive $`S_d^\Gamma=d\Phi_d`$. Project the transposed effect onto the maximally entangled data direction and read its coefficients $`(d+1)/2`$ and $`-(d-1)/2`$.

**Dependencies and role.** M02, M10 and M18. Extract a resource operator for each outcome.

**Connection.** Projecting onto this block turns the relevant contrast of data probabilities into a signed trace on the shared resource.

**Sources.** [Converse](../science/converse.md).

### M20 A bound on the total contrast

**Question.** Why do all outcome contrasts share one budget?

**Understanding target.** Use the completeness of the projected effects and the positive and negative parts of the transposed resource to bound the sum of absolute contrasts by its trace norm. For a rank-$`k`$ maximally entangled pair compute that norm as $`k`$.

**Dependencies and role.** M07 and M19. Obtain a bound for a complete outcome distribution.

**Connection.** The resource constraint couples outcomes through one sum even if the competing apparatus has many outputs.

**Sources.** [Converse](../science/converse.md).

### M21 Allocate the erasure branch

**Question.** How can one simulation use the same erasure rule for both inputs?

**Understanding target.** For each target output, explain why the erasure allocation has a ceiling set by the smaller of the two normalized response probabilities. Use the contrast bound to show those ceilings sum to at least one.

**Dependencies and role.** M06, M16 and M20. Convert an inequality into a stochastic construction.

**Connection.** The conclusive branches can supply the remaining mass independently once the same erasure rule has been assigned to both inputs.

**Sources.** [Converse](../science/converse.md).

### M22 One experiment for all decision rules

**Question.** What does the simulation imply about state discrimination with arbitrary priors?

**Understanding target.** Complete the simulation with normalized sign-conditional rules and handle vanishing branches at the resource endpoints. Use this representation to explain why changing the prior or loss changes the classical decision rule, while the quantum measurement can stay fixed.

**Dependencies and role.** M17–M21. Integrate the construction and converse.

**Connection.** The ideal local measurement realizes the full same-resource PPT response set on the Werner family.

**Sources.** [Converse](../science/converse.md).

### M23 From Werner signs to state overlap

**Question.** How can the same quantum protocol estimate overlap for unknown product inputs?

**Understanding target.** Express the Werner sector weights of a twirled product pair in terms of $`f=\mathrm{Tr}(\rho\sigma)`$. Explain why a common twirl keeps the overlap and why averaging a procedure cannot increase its worst-case loss.

**Dependencies and role.** M02, M06, M11 and M22. Transfer the frontier to an estimation model.

**Connection.** Finite exact unitary designs can supply the required averaging. The unrandomized circuit already has the claimed law on Werner inputs.

**Sources.** [Estimation](../science/estimation.md), [Watrous Example 7.25](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M24 Unbiased scores and their range

**Question.** What score can be assigned to one pair without systematic error?

**Understanding target.** Extend the linear unbiasedness conditions to the two extremal Werner states. Use the outcome contrast to bound the worst absolute score and explain how a classical coin on the erasure attains that bound.

**Dependencies and role.** M20–M23. Convert the measurement characterization to a sharp score tradeoff.

**Connection.** A bound for individual scores is a different risk criterion from variance. Retaining three outcomes allows different scores at a fixed overlap.

**Sources.** [Estimation](../science/estimation.md).

### M25 Worst-case one-shot variance

**Question.** Why does the least informative overlap determine an attainable variance bound?

**Understanding target.** Compute the Fisher information of the affine three-outcome law. Explain how an unbiased score efficient at a chosen overlap has concave variance in the true overlap, making it minimax when constructed at the least informative point.

**Dependencies and role.** M06, M22–M24. Derive the exact unbiased one-pair risk.

**Connection.** The scale $`d/k`$ applies to the single-pair variance. A collective estimator across multiple pairs has a different resource model.

**Sources.** [Estimation](../science/estimation.md).

### M26 Check the response region

**Question.** What can a numerical optimization independently test?

**Understanding target.** Compare the binary PPT support function in finite dimensions with the support function of the three-outcome experiment. Identify which parameters are swept and how a discrepancy could diagnose the effect or normalization formulas.

**Dependencies and role.** M16, M18–M22. Corroborate the two-dimensional response geometry.

**Connection.** The finite binary checks complement the proof, which supplies exactness and arbitrary finite outcome sets.

**Sources.** [Verification](../verification/README.md), [Converse](../science/converse.md).

### M27 A shared pair with noise

**Question.** Which parts of the ideal argument survive an imperfect resource?

**Understanding target.** Replace the supplied state by a mixed resource and retain the partial-transpose trace-norm bound. Explain why the projected and teleported residual may now give the wrong sign and why this changes the available outcome law.

**Dependencies and role.** M08, M15 and M18–M20. Separate the robust bound from the ideal implementation.

**Connection.** The resource’s partial transpose supplies a quantitative hypothesis to compare exact noisy constraints with a realizable circuit.

**Sources.** [Noisy resource](../science/noisy-resource.md).

### M28 An unambiguous flag under isotropic noise

**Question.** Why does the no-error requirement make small resource noise consequential?

**Understanding target.** Explain how full-rank isotropic noise forces every accepting product branch of a one-way local protocol to use matching rank-one data directions. Compare the resulting conclusive rate $`2/(d+1)`$ with the PPT rate $`(1+kF)/(d+1)`$, where $`F`$ is the resource’s entanglement fidelity.

**Dependencies and role.** M10, M15, M20 and M27. Inspect a concrete noisy discrimination question.

**Connection.** Unambiguous detection tests support as well as probabilities. The gap concerns one-way local measurements. The noisy analysis also identifies an exact bounded-score result when the resource dimension is strictly smaller than the data dimension.

**Sources.** [Noisy resource](../science/noisy-resource.md).

### M29 Attribution and model boundaries

**Question.** Which physical ingredients transfer from related work, and where does a comparison need a new proof?

**Understanding target.** Recognize subspace projection before a SWAP test as an existing mechanism. State the distinguishing conditions of the frontier here: one data pair, a shared resource, and simulation of the complete assisted outcome law.

**Dependencies and role.** M14, M22–M23 and M26–M28. Put the scientific and numerical claims in context.

**Connection.** Probe-ancilla channel discrimination, repeated-copy overlap estimation, and noisy assisted detection impose different access or accuracy requirements.

**Sources.** [Model](../science/model.md), [Converse](../science/converse.md), [Estimation](../science/estimation.md).

### M30 The complete resource story

**Question.** How do construction, converse, and application fit together?

**Understanding target.** Reconstruct the argument from coherent compression and teleportation, through the partial-transpose bound and erasure allocation, to the exact single-pair decision and estimation laws. State which results require an ideal shared pair and which use a weaker resource assumption.

**Dependencies and role.** M12–M29. Synthesize the scientific contribution and its scope.

**Connection.** The experiment’s simple classical output is sufficient because the limits on the complete competing measurements control its erasure simulation. For the [prediction application](../science/drift-prediction.md), work out why two past specimens call for a sector measurement on Alice’s memories before she compresses a qubit for teleportation.

**Sources.** [Ideal measurement](../science/ideal-measurement.md), [Converse](../science/converse.md), [Estimation](../science/estimation.md), [Noisy resource](../science/noisy-resource.md).
