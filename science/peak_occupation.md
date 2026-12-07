# Peak occupation during a parallel gate layer

A closed geometric gate can leave the bus in vacuum after driving it far from vacuum along the way. Suppose the hardware allows at most $`R`$ quanta of conditional mean occupation at any instant, summed across all modes. A single lossless mode at fixed $`R`$ then needs time proportional to the number of disjoint pair gates. Under a cap averaged over spin strings, the same mode can implement the layer in square-root time.

## Model and duration

Use the [independently controlled harmonic modes](model.md) and [mode-specific vacuum loss](mode_dependent_loss.md). The target is a layer of $`K`$ disjoint $`\exp(i\pi Z_aZ_b/4)`$ gates. Mode $`\ell`$ has a known number-decay rate $`\kappa_\ell\ge0`$. Modes and input fields start in vacuum. Each qubit's physical force vector satisfies $`\lVert u_j(t)\rVert_2\le g`$. All actual trajectories close exactly. The error $`\epsilon`$ is the complete spin channel's half-diamond distance to the target, allowing final local $`Z`$ corrections.

Write $`D(t)`$ for the $`m\times 2K`$ matrix of displacements. For spin string $`z\in\{-1,1\}^{2K}`$ the bus is in a coherent state with conditional **mean total occupation** $`\lVert D(t)z\rVert_2^2`$. Define two resource budgets,

```math
\begin{aligned}
R_{\rm peak}&=\max_{t,z}\lVert D(t)z\rVert_2^2,\\
R_{\rm av}&=\max_t\mathbb E_z\lVert D(t)z\rVert_2^2\\
&=\max_t\lVert D(t)\rVert_F^2,
\end{aligned}
```

where the average is uniform on strings. The first cap bounds the mean for every spin input, since the occupation expectation is an average with the input's computational-basis probabilities. A coherent state can still have nonzero probability of more than $`R`$ quanta in a number measurement.

Sort the rates in increasing order, let $`s=\min(m,K)`$, and define three times for $`1\le q\le s`$,

```math
\begin{aligned}
t_{\rm geom}(q)&=\sqrt{1+K/q}/g,\\
t_{\rm loss}(q)&=\kappa_{(q)}K/(g^2\epsilon),\\
t_{\rm peak}(q)&=K/(g\sqrt{qR}).
\end{aligned}
```

**Theorem.** For $`R>0`$, $`g>0`$ and $`0\lt\epsilon\le 1/4`$, the minimum-duration order under $`R_{\rm peak}\le R`$ is

```math
\begin{aligned}
t(q)&=\max\{t_{\rm geom}(q),t_{\rm loss}(q),t_{\rm peak}(q)\},\\
T_{\rm peak}&=\Theta\!\left(\min_{1\le q\le s}t(q)\right).
\end{aligned}
```

The constants are independent of all parameters. When the only occupation constraint is $`R_{\rm av}\le R`$, replace $`t_{\rm peak}(q)`$ by $`\sqrt K/(g\sqrt R)`$. Both statements also hold for an **exact lossless** gate with the loss term omitted. A lossless gate at fixed unitary error below $`1/\sqrt2`$ has the same orders with constants depending on that error.

## Why lossy modes cannot hide a large collective excursion

Write $`C`$ for the block of the geometric phase matrix between the two sides of the matching. The [noisy phase extraction and exposure bound](mode_dependent_loss.md#2-paid-force-and-the-complete-channel) give

```math
\begin{aligned}
C&=\tfrac\pi8(I+2M)+E,\quad M\in\mathbb Z^{K\times K},\\
\lVert E\rVert_F&\le\tfrac12\arcsin(2\epsilon)\le\tfrac\pi{12},\\
\sum_\ell\kappa_\ell X_\ell&\le 2\epsilon.
\end{aligned}
```

Here $`X_\ell`$ is the time integral of the sum of squared displacement coefficients in mode $`\ell`$. Every matched diagonal therefore has magnitude at least $`a=\pi/24`$, regardless of which equivalent phase representatives contribute. The [area spectrum bound](mode_dependent_loss.md#4-from-the-spectrum-to-low-loss-mode-counts) gives $`gT\gtrsim1`$ and $`K\lesssim g^2T^2`$ times the number of rates below $`c_0 g^2T\epsilon/K`$ for a universal constant $`c_0`$.

Choose $`C_0\ge c_0`$ large enough that $`1/\sqrt{C_0}\le a/2`$. Split the modes into $`L`$ with rates at most $`\kappa_*=C_0g^2T\epsilon/K`$ and the remaining modes $`H`$. The exposure bound gives $`X_H=\sum_{\ell\in H} X_\ell\le 2\epsilon/\kappa_*`$. For any subset $`S`$ of modes, let $`C_{ii}^{S}`$ be its contribution to the matched phase entry, and use subscripts $`j,S`$ for the projected columns of $`D`$ and $`u`$. Endpoint closure makes the area symmetric by integration by parts. Substituting $`\dot D=u-\operatorname{diag}(\kappa_\ell)D/2`$ into its two orientations gives

```math
C_{ii}^S=\frac12\operatorname{Im}\int_0^T
(D_{A_i,S}^{\dagger}u_{B_i,S}+D_{B_i,S}^{\dagger}u_{A_i,S})\,dt .
```

The two damping terms have a real sum, including when the rates differ. Cauchy–Schwarz over time and qubits, with total physical fluence at most $`2Kg^2T`$, yields

```math
\sum_i|C_{ii}^H|\le\tfrac12\sqrt{2Kg^2T X_H}\le K/\sqrt{C_0}.
```

Even arbitrarily many such modes can supply at most half the required absolute matched phase. Thus $`L`$ is nonempty and $`\sum_i|C_{ii}^L|\ge aK/2`$.

At a fixed time regard the vectors $`v_j=D_{j,L}`$ as real vectors in their span of dimension $`d\le2q`$, where $`q=\min(K,|L|)`$. Projection onto $`L`$ preserves the upper bound $`\lVert\sum_j z_jv_j\rVert\le\sqrt R`$ for every choice of signs. For any real unit vector $`w`$ choose the signs to align their projections on $`w`$. Then $`\sum_j|\langle w,v_j\rangle|\le\sqrt R`$. For $`d\ge1`$ average over the unit sphere. Its mean absolute projection onto a fixed unit vector is

```math
\frac{\Gamma(d/2)}{\sqrt\pi\,\Gamma((d+1)/2)}
\ge \sqrt{\frac{2}{\pi d}}\ge\frac{1}{\sqrt{2d}}.
```

The first inequality follows from Cauchy–Schwarz in the Gamma integral. Hence $`\sum_j\lVert D_{j,L}\rVert\le\sqrt{2dR}\le2\sqrt{qR}`$. This also holds when all the columns vanish. Integration of the symmetric phase identity under the per-qubit force bound gives

```math
aK/2\le\sum_i|C_{ii}^L|\le gT\sqrt{qR}.
```

For this same $`q`$, $`\kappa_{(q)}\le\kappa_*`$ and the area-spectrum bound gives $`\sqrt{1+K/q}\lesssim gT`$ (use $`gT\gtrsim1`$ when $`|L|\ge K`$). This proves all three necessary duration terms for a single mode count, even when the controls mix all available modes.

Under the averaged cap, Cauchy–Schwarz gives $`\sum_j\lVert D_j\rVert\le\sqrt{2KR}`$ on the full mode set. Applying the symmetric phase identity to all modes gives $`T\gtrsim\sqrt K/(g\sqrt R)`$. Combine it with the unconstrained [unequal-loss duration law](mode_dependent_loss.md), whose minimizing mode count may be clipped at $`K`$ within a constant factor. For zero loss, exact or approximate, the [unitary phase extraction](gate_layer_bounds.md) and lossless force converse give the corresponding lower bounds directly with all modes available. In those cases the projection argument uses the full mode set and the same per-qubit force bound. The exact diagonal magnitude is at least $`\pi/8`$; at fixed lossless error it is at least $`\pi/8-\arcsin(\epsilon)/2`$.

## A schedule that attains the bounds

Fix any $`q\le s`$. Assign the pairs round-robin to the $`q`$ least lossy modes. If mode $`\ell`$ receives $`b_\ell`$ pairs and $`b=\lceil K/q\rceil`$, take the [closed three-tone schedule](noisy_matching.md#2-a-smooth-closed-construction) with

```math
\begin{aligned}
N_{\rm loss}&=4\bigl(\kappa_{(q)}K/(g\epsilon)\bigr)^2,\\
N_{\rm peak}&=\frac{2}{3R}\sum_\ell b_\ell^2,\\
N&=\lceil\max\{b,N_{\rm loss},N_{\rm peak}\}\rceil,\\
T&=6\sqrt N/g.
\end{aligned}
```

For exact lossless gates set $`N_{\rm loss}=0`$. At winding $`n_r=N+3\lfloor(r-1)/q\rfloor`$ pair $`r`$ has coefficient $`a_r=[96(n_r+1)]^{-1/2}`$ and path

```math
f_r(t)=a_r e^{2\pi i n_rt/T}(1-e^{2\pi it/T})^2 .
```

Drive both qubits of this pair with $`u_r=\dot f_r+\kappa_\ell f_r/2`$ on the assigned mode. Each area is $`\pi/8`$ and distinct pairs on one mode have disjoint three-tone supports. Thus the force bound, exact damped closure, phase and whole-layer channel error follow from the three-tone calculation. Its highest angular envelope frequency is at most $`8\pi N/T`$. The duration law allows this control bandwidth to grow.

Each pair contributes at most $`8a_r`$ to its mode's displacement. At $`t=T/2`$ all the envelopes have maximum magnitude and their phases are real signs. Choosing each pair's two spin signs to align its displacement attains the upper bound on every mode at once. The exact peak and average for this schedule are

```math
\begin{aligned}
R_{\rm peak}&=\sum_\ell\left(8\sum_{r\text{ on }\ell}a_r\right)^2,\\
R_{\rm av}&=32\sum_r a_r^2.
\end{aligned}
```

Consequently $`R_{\rm peak}\le 2\sum_\ell b_\ell^2/[3(N+1)]\le R`$. As $`\sum_\ell b_\ell^2\le bK\le2K^2/q`$, minimizing over $`q`$ gives the claimed order. Under the averaged cap choose $`K/(3R)`$ in place of $`2\sum_\ell b_\ell^2/(3R)`$ in $`N`$. The same proof and the exact expression for $`R_{\rm av}`$ establish attainment.

## When a peak budget changes which modes are worth using

Take $`m=K`$, one lossless mode and $`K-1`$ modes of rate $`g\epsilon K^{-1/4}`$. Without a peak cap, the clean mode alone attains the optimal $`\Theta(\sqrt K/g)`$. Under $`R_{\rm peak}\le1`$, that mode alone needs $`\Theta(K/g)`$. Using all $`K`$ modes gives $`\Theta(K^{3/4}/g)`$, which is optimal since every choice of at least two modes incurs the same loss term. The cap gives the lossy modes a role despite the bath records they generate.

With a single clean mode and $`R=1`$, the weaker averaged cap permits $`\Theta(\sqrt K/g)`$, whereas controlling every branch takes $`\Theta(K/g)`$. The gap arises because many displacements within one oscillator can add coherently on a single spin branch. Calibrating independent complex forces and sustaining the necessary tone frequencies remain hardware requirements. The [finite checks](../verification/README.md) compare the two exact peak formulas to enumeration and test the unequal-loss crossover.
