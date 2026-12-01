# Shared resources with imperfect entanglement

Suppose the one-pair [model](model.md) supplies a known resource state $`\eta`$ in place of the maximally entangled pair. Write $`\Gamma`$ for partial transpose on Bob's side and $`c_\eta=\|\eta^\Gamma\|_1`$. The data systems still have local dimension $`d`$. This section derives an exact score range for several imperfect resources and separates one-way LOCC from PPT for a particular decision task.

## A bound for any resource

Use the [PPT converse](converse.md) to define $`H_j`$ from the partial transpose of the assisted measurement. If $`\alpha_j,\beta_j`$ are the two endpoint probabilities, then
```math
A_j=\frac{(d+1)\alpha_j-(d-1)\beta_j}{2}
=\operatorname{Tr}(H_j\eta^\Gamma),
\qquad
\sum_j|A_j|\le c_\eta.
```
As in the [ideal range converse](estimation.md#smallest-symmetric-score-range), any exactly unbiased score supported in $`[-B,B]`$ satisfies $`d\le Bc_\eta`$.

For the Werner endpoint discrimination problem with priors $`(d+1)/(2d)`$ on the symmetric state and $`(d-1)/(2d)`$ on the antisymmetric state, the best decision from a fixed record assigns the outcome to the sign of $`A_j`$. Its success probability is $`1/2+\sum_j|A_j|/(2d)`$. The same inequality therefore bounds it by $`1/2+c_\eta/(2d)`$.

## Attaining the bound through teleportation

Use the [same-window measurement](ideal-measurement.md) with window dimension $`k`$, where $`2\le k\le d`$. Conditional on a match, teleport the compressed register using $`\eta`$, and test the resulting pair for symmetry. Allow local changes of basis on the resource before the protocol starts. If $`\Lambda`$ is the induced teleportation channel and $`F_e`$ its entanglement fidelity on the maximally mixed state, set $`c=kF_e`$. For standard teleportation $`F_e=\operatorname{Tr}(\Phi_k\eta)`$, since the generalized Bell-basis probabilities are the weights of the generalized Pauli errors, including the identity. [Bowen and Bose, 2001](https://doi.org/10.1103/PhysRevLett.87.267901)

Conditional on matching, either data endpoint restricts to the corresponding normalized SWAP sector in dimension $`k`$. Denote the SWAP in that dimension by $`S_k`$. The two trace identities used in the local test are
```math
\begin{aligned}
\operatorname{Tr}\big[S_k(\Lambda\otimes\mathrm{id})(I)\big]&=k,\\
\operatorname{Tr}\big[S_k(\Lambda\otimes\mathrm{id})(S_k)\big]&=k^2 F_e.
\end{aligned}
```
The first follows from trace preservation and the SWAP trace identity. The second follows by expanding $`S_k=\sum_{i,j}|i\rangle\langle j|\otimes|j\rangle\langle i|`$. The resulting two endpoint probabilities for a reported symmetric test, including the chance of a match, are
```math
a_+=\frac{k+2+c}{2(d+1)},\qquad
a_-=\frac{k-c}{2(d-1)}.
```
Indeed the match probabilities are $`(k+1)/(d+1)`$ and $`(k-1)/(d-1)`$, and the normalized sector states are $`(I\pm S_k)/(k(k\pm1))`$. The three records, symmetric, antisymmetric and mismatch, have weighted differences $`(1+c)/2,(1-c)/2,0`$, respectively. Consequently, if $`c=c_\eta\ge1`$, the measurement attains the bound for the weighted-prior decision problem, including when $`d=k`$.

When $`d>k`$, declare a mismatch symmetric with probability
```math
r=\frac{d(d-k-1)+c}{2d(d-k)}.
```
The inequality $`1\le c\le k`$ ensures $`0\le r\le1`$. This makes the two total symmetric-report probabilities sum to one, and the weighted difference remains $`(1+c)/2`$. The resulting binary outcome has symmetric-report probability $`(1+cf/d)/2`$. Scores $`\pm d/c`$ are exactly unbiased, with the smallest possible symmetric range even under PPT. The mismatch correction requires $`d>k`$. At $`d=k`$, the full-rank noisy examples below still attain the weighted-prior optimum. The optimal one-way LOCC score range in that regime is a separate question.

The condition $`c=c_\eta`$ holds in the following cases.

- For a pure resource of Schmidt rank $`k`$, write it in aligned Schmidt bases with weights $`\lambda_i`$. Its maximally entangled fidelity is $`(\sum_i\sqrt{\lambda_i})^2/k`$. The partial transpose has eigenvalues $`\lambda_i`$ and $`\pm\sqrt{\lambda_i\lambda_j}`$ for each unordered pair $`i<j`$. Thus $`c_\eta=(\sum_i\sqrt{\lambda_i})^2`$.
- For the isotropic state $`\eta_F=F\Phi_k+(1-F)(I-\Phi_k)/(k^2-1)`$ with $`F\ge1/k`$, the two partial-transpose eigenvalues are $`(1+kF)/(k(k+1))`$ and $`(1-kF)/(k(k-1))`$ on the symmetric and antisymmetric resource sectors. Their multiplicities give $`c_{\eta_F}=kF`$. For $`F<1/k`$, the trace norm is one and the rank-one circuit, ignoring the resource, attains the same scalar bounds.

## A full-rank resource separates one-way LOCC from PPT

Suppose $`2\le k\le d`$ and $`1/k<F<1`$. A symmetric announcement must have zero probability on the antisymmetric Werner endpoint. Maximize its probability on the symmetric endpoint. In this task the exact PPT success is $`(1+kF)/(d+1)`$, and the exact one-way LOCC success is $`2/(d+1)`$. One-way communication may run in either direction.

For the PPT bound, take any full-rank $`\eta`$. Its positivity implies $`C_-=0`$ in the twirled accepting effect $`P_+\otimes C_++P_-\otimes C_-`$, since $`\operatorname{Tr}(\eta C_-)=0`$ and $`C_-\ge0`$. The accepting effect and its complement are both PPT. Their blocks on the data line $`\Phi_d`$ give
```math
0\le C_+^\Gamma\le\frac{2I}{d+1}.
```
Taking the trace against $`\eta^\Gamma`$ bounds the success by $`(1+c_\eta)/(d+1)`$. For the entangled isotropic state, choose $`C_+=(I+k\Phi_k)/(d+1)`$. It is an effect since $`k\le d`$, and $`C_+^\Gamma=(I+S_k)/(d+1)`$ saturates the upper bound on the positive spectral subspace of $`\eta_F^\Gamma`$. The PPT condition also holds on the orthogonal complement of the data line because $`P_+^\Gamma`$ is one half there. This achieves the claimed optimum.

For the one-way bound, take Alice as the first sender. Refine her local measurement on data and resource into rank-one effects $`\lambda_a|a\rangle\langle a|`$ with normalized vectors. Bob has an accepting effect $`0\le T_a\le I`$ in each branch. Full rank of $`\eta`$ and zero false-positive probability imply that each positive accepting term is supported on the symmetric data sector tensored with the resource. In particular, for each nonzero eigenvector $`|b\rangle`$ of $`T_a`$, the product $`|a\rangle|b\rangle`$ must have symmetric data.

To check the restriction this imposes, expand $`|a\rangle=\sum_u|a_u\rangle|u\rangle`$ and $`|b\rangle=\sum_v|b_v\rangle|v\rangle`$ in resource bases. Symmetry requires $`|a_u\rangle|b_v\rangle=|b_v\rangle|a_u\rangle`$ for each pair of labels. All nonzero data components must therefore be collinear with one shared unit vector $`|w\rangle`$. In an accepting branch, Alice's vector factors as $`|a\rangle=|w\rangle|u_a\rangle`$, and $`T_a\le |w\rangle\langle w|\otimes I`$.

The symmetric endpoint assigns probability $`2/[d(d+1)]`$ to $`|ww\rangle\langle ww|`$. Thus the branch contributes at most
```math
\frac{2\lambda_a}{d(d+1)}
\operatorname{Tr}\big(\eta_{A'}|u_a\rangle\langle u_a|\big).
```
The weighted sum of Alice's accepting rank-one effects is bounded by identity, and its trace against $`I_A\otimes\eta_{A'}`$ is at most $`d`$. Thus the total success over accepting branches is at most $`2/(d+1)`$. The rank-one windows attain this probability without using $`\eta`$. Refinements or classical randomness with continuous labels satisfy the same positive-integral argument.

The best two-way LOCC performance for this task remains open.

For the opposite unambiguous announcement, a full-rank resource forces the symmetric block of its accepting effect to vanish. The resulting effect is $`P_-\otimes C_-`$. Partial transpose on the data line $`\Phi_d`$ requires $`C_-^\Gamma\le0`$, and on its orthogonal complement it requires $`C_-^\Gamma\ge0`$. Hence the effect is zero. The ideal experiment's antisymmetric flag is therefore sensitive to even a small full-rank perturbation of the resource.

## PPT score range at full resource dimension

For an entangled isotropic resource with $`d=k`$, the PPT relaxation still attains the optimal symmetric score range $`[-d/c,d/c]`$, where $`c=kF`$. Two different accepting effects attain the weighted contrast $`A_+=(1+c)/2`$. Direct teleportation followed by SWAP has endpoint accepting probabilities whose sum is $`1+(d-c)/(d^2-1)`$. The unambiguous symmetric PPT effect has sum $`(1+c)/(d+1)`$. Randomly choose between these two binary measurements so that the endpoint probabilities sum to one. With unchanged contrast, their difference is $`c/d`$. The scores $`\pm d/c`$ are then unbiased after the common-unitary twirl.
