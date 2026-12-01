# One-pair overlap estimation

Alice and Bob each receive one unknown density operator, $`\rho`$ and $`\sigma`$, with local dimension $`d\ge2`$. They share a maximally entangled pair of Schmidt rank $`1\le k\le d`$. Let $`f=\mathrm{Tr}(\rho\sigma)\in[0,1]`$. An exactly unbiased estimator must have expectation $`f`$ for every pair. The two costs below are the smallest symmetric score range and the smallest worst-case variance under this unbiasedness condition. See the [model](model.md), [circuit](ideal-measurement.md), and [PPT simulation theorem](converse.md).

Both optima can be attained by scoring the three records of the same circuit. The two cost functions generally call for different scores.

## Smallest symmetric score range

The optimal symmetric range is $`[-d/k,d/k]`$, with the same bound for the larger class of PPT measurements. Keep the circuit's symmetric and antisymmetric labels. For a mismatch, label it symmetric with probability $`(d-1)/(2d)`$ and antisymmetric otherwise. The resulting symmetric label has probability
```math
\mathrm{Pr}(+\mid f)=\frac12\left(1+\frac{k}{d}f\right).
```
Scores $`\pm d/k`$ then give expectation $`f`$.

For the converse, average the estimator over shared basis changes. This preserves its range and its expectation on product inputs and makes the expectation affine in $`f`$ on the whole Werner family. Since product inputs realize the interval $`[0,1]`$, this affine function must be $`f`$ on $`[-1,1]`$. The expectations on the two Werner endpoints are therefore $`+1`$ and $`-1`$.

Write $`\alpha_j,\beta_j`$ for the endpoint probabilities of an outcome and set $`A_j=((d+1)\alpha_j-(d-1)\beta_j)/2`$. The [PPT bound](converse.md) gives $`\sum_j|A_j|\le k`$. A score $`x_j`$ in $`[-B,B]`$ must satisfy
```math
d=\sum_j x_j A_j\le B\sum_j|A_j|\le Bk.
```
For arbitrary score distributions, first randomize each attained score $`x\in[-B,B]`$ into $`\pm B`$ with mean $`x`$. This preserves the expected score and makes the same binary converse applicable.

## Minimum worst-case variance

Keep the symmetric, antisymmetric, and mismatch outcomes separate. Their probabilities are
```math
\begin{aligned}
p_+(f)&=\frac{(k+1)(1+f)}{2(d+1)},\\
p_-(f)&=\frac{(k-1)(1-f)}{2(d-1)},\\
p_{?}(f)&=\frac{(d-k)(d-f)}{d^2-1}.
\end{aligned}
```
Drop any identically zero outcome. For $`0\lt f\lt 1`$, the Fisher information is
```math
I(f)=\sum_j\frac{p_j'(f)^2}{p_j(f)}
=\frac{k-f}{(1-f^2)(d-f)}.
```
Define $`V(f)=1/I(f)`$ by continuous extension at the endpoints. The exact minimax variance of an unbiased estimator is $`\max_{0\le f\le1}V(f)`$.

To see the lower bound, symmetrize any candidate estimator using a shared random basis change. The basis change leaves $`f`$ fixed, and the worst-case variance can only decrease because the conditional mean for every basis remains $`f`$. By [PPT simulation](converse.md), the resulting invariant measurement can be generated from the three circuit records. For a finite collection of scores this is a direct classical simulation. For any real-valued score with finite worst-case variance, first clip it to a bounded interval and round to a grid. The distributions on the two Werner endpoints converge in mean square as clipping is removed and the grid is refined. To see finiteness for the antisymmetric endpoint, use the twirled product state at $`f=0`$, whose law is the equal mixture of the endpoint laws. For each finite approximation, replace the simulated score by its conditional mean given the circuit record. Jensen's inequality bounds its variance by the variance of the simulated score. The conditional means stay bounded on each circuit record with positive probability at $`f=0`$, so a convergent subsequence yields a deterministic score with the original expected value and no larger second moment at any $`f\in[0,1]`$.

For an unbiased deterministic score, $`\sum_jp_j'(f)x_j=1`$ and $`\sum_jp_j'(f)=0`$. Cauchy–Schwarz therefore gives
```math
1=\left(\sum_j p_j'(f)(x_j-f)\right)^2
\le I(f)\sum_j p_j(f)(x_j-f)^2.
```
The bound extends to the endpoints by continuity.

For $`1\lt k\lt d`$, choose $`t`$ to maximize $`V`$. The maximizing point lies in $`(0,1)`$ since $`V'(0)=(d-k)/k^2\gt 0`$ and $`V(1)=0`$. The information $`I`$ is strictly convex as a positive sum of reciprocals of affine functions, so this point is unique. It is the root in $`(0,1)`$ of
```math
d-k-2dk\,t+(3k+d)t^2-2t^3=0.
```
Use the following scores, which attain equality in Cauchy–Schwarz at $`f=t`$.
```math
x_+=t+\frac{V(t)}{1+t},\qquad
x_-=t-\frac{V(t)}{1-t},\qquad
x_{?}=t-\frac{V(t)}{d-t}.
```
Their expected value equals $`t`$ at $`f=t`$ and has derivative one there. The probabilities are affine, so the scores are unbiased throughout the interval. The resulting variance $`R(f)=\sum_j p_j(f)x_j^2-f^2`$ is a concave quadratic in $`f`$. At $`t`$ it touches the lower bound $`V(f)`$ from above, hence $`R'(t)=V'(t)=0`$. Its maximum is $`R(t)=V(t)`$, proving the minimax claim.

For $`k=1`$, the unique unbiased scores for the two records are $`x_+=d`$ and $`x_{?}=-1`$. Their variance is $`(1+f)(d-f)`$, maximized at $`t=\min\{1,(d-1)/2\}`$. For $`k=d`$ the circuit implements the full SWAP measurement. Its scores are $`x_+=1`$ and $`x_-=-1`$, with variance $`1-f^2`$ and worst-case value one.

The optimal worst-case variance is proportional to $`d/k`$ up to a factor of two. In particular, $`d/k\le\max_f V(f)\le2d/k`$, since $`V(0)=d/k`$ and $`k-f\ge k(1-f)`$. The lower bounds apply to one input pair. Averaging independent scores divides the variance by the number of repetitions. Joint multicopy protocols can use information across pairs.
