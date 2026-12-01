# The PPT converse and classical simulation

For an arbitrary assisted PPT POVM with a fixed shared resource $`\eta`$, write its output probabilities on the two extremal Werner states as $`\alpha_j,\beta_j`$. A common-unitary twirl on $`AB`$ preserves these probabilities and preserves PPT. The commutant of $`U\otimes U`$ is spanned by the two SWAP projectors. Therefore a twirled measurement effect has the form

```math
E_j=P_+\otimes X_{j,+}+P_-\otimes X_{j,-},
\quad
\alpha_j=\operatorname{Tr}(X_{j,+}\eta),
\quad
\beta_j=\operatorname{Tr}(X_{j,-}\eta).
```

Let $`\Gamma`$ denote the transpose on Bob’s share, on the data and auxiliary registers as applicable. Transposing Bob’s data gives $`S_d^\Gamma=d\Phi_d`$. Restrict $`E_j^\Gamma`$ to the normalized maximally entangled vector on the data. The resulting operators on the resource are

```math
H_j = \frac{d+1}{2}X_{j,+}^\Gamma-
       \frac{d-1}{2}X_{j,-}^\Gamma .
```

They form a POVM because $`E_j^\Gamma`$ is positive and the original effects sum to identity. In particular,

```math
A_j:=\frac{(d+1)\alpha_j-(d-1)\beta_j}{2}
    =\operatorname{Tr}(H_j\eta^\Gamma),
\qquad
\sum_j|A_j|\le \|\eta^\Gamma\|_1.
```

The inequality follows by taking the positive and negative parts of the Hermitian operator $`\eta^\Gamma`$ and summing the resulting nonnegative traces over the POVM. With $`\eta=\Phi_k`$, its partial transpose is $`S_k/k`$ and its trace norm is $`k`$.

## An explicit classical channel

Suppose first that $`1\le k<d`$. The compressed measurement’s inconclusive outcome has positive probability on both inputs. Assign that outcome to $`j`$ with probability $`r_j`$, choosing a distribution subject to

```math
0\le r_j\le
\min\left\{\frac{\alpha_j}{1-q_+},\frac{\beta_j}{1-q_-}\right\}.
```

The sum of the upper bounds is at least one:

```math
\sum_j \min\left\{\frac{\alpha_j}{1-q_+},\frac{\beta_j}{1-q_-}\right\}
=\frac{d-\sum_j|A_j|}{d-k}\ge1.
```

One choice is to divide each upper bound by their sum. The remaining nonnegative masses $`\alpha_j-(1-q_+)r_j`$ and $`\beta_j-(1-q_-)r_j`$ sum to $`q_+`$ and $`q_-`$, respectively. Normalize by the respective flag probabilities to define the conditional rules given a conclusive output. When $`q_-=0`$, every antisymmetric residual is zero and its unused rule is arbitrary. When $`k=d`$, directly sample the target row given the exact SWAP outcome.

This proves that the single inequality and valid row probability distributions characterize all same-resource PPT outcome tables on this family. The compressed circuit implements them using one-way LOCC. By linearity the simulation is also valid on every Werner mixture.

For instance, with prior $`p`$ on the symmetric state, choose the correct sector whenever the flag is conclusive, and choose the larger posterior weight on an inconclusive flag. The exact success probability is

```math
p q_+ +(1-p)q_-+
\max\{p(1-q_+),(1-p)(1-q_-)\}.
```

The same probability table solves costs and constraints other than the equal-prior guessing game. For an imperfect resource, the partial-transpose inequality still holds. The classical simulation argument requires a physical realization of the corresponding conclusive probabilities, which is the issue studied in [the noisy case](noisy-resource.md).
