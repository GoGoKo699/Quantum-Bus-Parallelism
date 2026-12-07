# Parallel gates with mode-dependent vacuum loss

A bus with many modes can still take as long as a much smaller bus if most of its modes lose information too quickly. A complete gate layer requires both geometric phase directions and sufficiently weak bath records. A mode that supplies one resource may be too expensive to supply the other.

## 1. Duration law

Use the [commuting independent-force model](model.md) for $`K`$ disjoint gates $`\exp(i\pi Z_aZ_b/4)`$ and $`m`$ oscillator modes. Each oscillator and its input field start in vacuum. The modes have independent Markov number-decay rates $`\kappa_1,\ldots,\kappa_m\ge0`$. The physical force satisfies $`\sum_\ell |u_{j\ell}(t)|^2\le g^2`$ for each qubit at almost every time. All actual damped trajectories close exactly. The complete spin channel must approximate the matching, up to final local $`Z`$ corrections, in half-diamond distance.

Write $`\kappa_{(q)}`$ for the $`q`$th smallest rate, with multiplicities included. For $`0\lt\epsilon\le1/4`$, the optimal duration has the uniform order

```math
T_\epsilon(K,g;\kappa_1,\ldots,\kappa_m)
=\Theta\!\left(
\min_{1\le q\le m}
\max\left\{
\frac{\sqrt{1+K/q}}{g},
\frac{\kappa_{(q)}K}{g^2\epsilon}
\right\}\right).
```

The constants are independent of the pair count, number and values of the rates, force budget and error tolerance. The converse applies to superpositions of arbitrary allowed waveforms and every integer phase wrap. A matching construction selects a low-loss subset and uses closed three-tone paths.

## 2. Paid force and the complete channel

Let $`D_\ell(t)`$ be the row of actual trajectory coefficients on mode $`\ell`$. The dynamics are $`\dot D_\ell=u_\ell-\kappa_\ell D_\ell/2`$, with $`D_\ell(0)=D_\ell(T)=0`$. Define the geometric phase matrix $`A`$, per-mode integrated mean occupation $`X_\ell`$, and bath-weighted Gram matrix $`F+iJ`$ by

```math
\begin{aligned}
A&=\mathrm{Im}\sum_\ell\int_0^T D_\ell^\dagger\dot D_\ell\,dt,&
X_\ell&=\int_0^T\|D_\ell(t)\|_2^2\,dt,\\
F+iJ&=\sum_\ell\kappa_\ell\int_0^T D_\ell^\dagger D_\ell\,dt,&
Y&=\mathrm{tr}F=\sum_\ell\kappa_\ell X_\ell.
\end{aligned}
```

The dimensionless $`Y`$ measures the mean number of emitted photons, averaged over uniform computational strings. Closure cancels the derivative–displacement cross term separately for every mode, so the actually paid fluence is

```math
\mathcal E
=\sum_\ell\int_0^T\|\dot D_\ell(t)\|_2^2\,dt
 +\sum_\ell\frac{\kappa_\ell^2}{4}X_\ell
\le 2K g^2 T.
```

The [vacuum dilation](loss_and_frontier.md#1-exact-channel-including-the-imaginary-trajectory-gram-matrix) applies separately to the independent output fields. Each computational string $`z`$ leaves the oscillators in vacuum and the field on mode $`\ell`$ in the coherent state with amplitude $`\sqrt{\kappa_\ell}D_\ell(t)z`$. The geometric phases add. Taking the field overlaps gives the exact spin coherence multiplier

```math
\lambda_{zz'}
=\exp\left[-\tfrac12(z-z')^{\mathsf T}F(z-z')\right]
 \exp\left[i\bigl(z^{\mathsf T}Az-z'^{\mathsf T}Az'
                        +z'^{\mathsf T}Jz\bigr)\right].
```

The imaginary Gram term is retained. First, input $`(\lvert z\rangle+\lvert-z\rangle)/\sqrt2`$. The largest eigenvalue of the output is $`(1+\exp(-2z^{\mathsf T}Fz))/2`$. The distance from the pure target output is at least one minus that eigenvalue. Averaging $`z^{\mathsf T}Fz`$ over the strings shows that some string gives at least $`Y`$. This yields

```math
Y\le-\tfrac12\log(1-2\epsilon)\le2\epsilon.
```

Next fix one reference string $`z'`$. In the coherence phase relative to the target, $`z'^{\mathsf T}Jz`$ is linear in $`z`$. This is exactly the condition used by the [noisy Boolean phase extraction](gate_layer_bounds.md#10-direct-converse-for-the-vacuum-lossy-channel). Its disk, unwrapping and Parseval arguments therefore apply to the mode-weighted Gram matrix. With one member of every pair on each side of the cross block $`C=A_{\mathsf A\mathsf B}`$, they give

```math
\begin{aligned}
C&=L+R,\qquad L=c(I+2M),\quad M\in\mathbb Z^{K\times K},\quad c=\pi/8,\\
\|R\|_F&\le\delta/2,\qquad \delta=\arcsin(2\epsilon)\le\pi/6.
\end{aligned}
```

The determinant of $`I+2M`$ is odd, so $`\lvert\det L\rvert\ge c^K`$ even for strongly ill-conditioned phase representatives.

## 3. A spectral cost for an arbitrary mix of modes

Set the exposure price to $`\mu=Kg^2T/\epsilon`$. It has inverse-time units. The force and error caps give

```math
Q=\mathcal E+\mu Y\le 4K g^2 T.
```

The price changes the path quadratic form of mode $`\ell`$ to $`\int(\|\dot D_\ell\|_2^2+(\kappa_\ell^2/4+\mu\kappa_\ell)\|D_\ell\|_2^2)\,dt`$. Apply the [Dirichlet area spectrum](loss_and_frontier.md#3-spectrum-of-the-closed-loop-area-operator) to each mode separately. For each integer $`h\ge1`$, the reciprocal absolute area eigenvalue is

```math
2\sqrt{(h\pi/T)^2+\kappa_\ell^2/4+\mu\kappa_\ell}.
```

There are four real directions at this cost, two for either area sign. List these costs in nondecreasing order $`w_1,w_2,\ldots`$, counting all four directions for each mode and harmonic. The area expansion writes $`A=\sum_j \sigma_j P_j`$, with $`\sigma_j\in\{-1,1\}`$, $`P_j`$ positive semidefinite of rank at most one and $`Q=\sum_j w_j\,\mathrm{tr}P_j`$.

For each $`j`$, the cross block of $`P_j=vv^{\mathsf T}`$ is $`v_{\mathsf A}v_{\mathsf B}^{\mathsf T}`$. Its nuclear norm is $`\|v_{\mathsf A}\|_2\|v_{\mathsf B}\|_2\le\mathrm{tr}P_j/2`$. The first $`p`$ directions thus approximate $`C`$ by a matrix of rank at most $`p`$. By the nuclear-norm best-rank bound,

```math
\sum_{j>p}s_j(C)\le\tfrac12\sum_{j>p}\mathrm{tr}P_j,\qquad p\ge0.
```

Here $`s_j(C)`$ are descending singular values, padded with zeros. Multiply the $`p=0`$ inequality by $`w_1`$ and each subsequent one by $`w_{p+1}-w_p`$, then sum:

```math
Q\ge 2\sum_{j=1}^K w_j s_j(C).
```

These sums converge because the lowest cost is positive and $`Q`$ is finite. The argument charges all modes simultaneously, including waveforms whose individual mode contributions are not themselves matching gates.

## 4. From the spectrum to low-loss mode counts

Let $`W=w_K`$. A lower bound of order $`KW`$ needs control of the cheapest costs as well as the $`K`$th cost. For $`0\lt t\lt1`$, suppose one mode contributes $`a\ge1`$ harmonics costing at most $`tW`$. Its $`a`$th harmonic obeys

```math
(a\pi/T)^2+\kappa_\ell^2/4+\mu\kappa_\ell\le (tW/2)^2.
```

For each positive integer $`h\lt a/t`$, replacing $`a`$ with $`h`$ makes the left-hand side strictly smaller than $`(W/2)^2`$. This uses nonnegativity of the terms independent of $`h`$. There are $`\lceil a/t\rceil-1\ge a/(2t)`$ such harmonics. After summing over modes and including the fourfold multiplicity, at most $`2t(K-1)`$ directions can cost at most $`tW`$, because fewer than $`K`$ directions cost strictly less than $`W`$. Consequently

```math
w_j\ge\frac{jW}{2K}\quad(1\le j\le K),\qquad
\left(\prod_{j=1}^K w_j\right)^{1/K}
\ge\frac{W(K!)^{1/K}}{2K}\ge\frac{W}{2e}.
```

The determinant bound for $`L`$ and the arithmetic–geometric mean inequality give $`\sum_{j=1}^K w_js_j(L)\ge cKW/(2e)`$. The singular-value perturbation inequality and Cauchy–Schwarz give

```math
\left|\sum_{j=1}^K w_j(s_j(C)-s_j(L))\right|
\le W\sqrt K\,\|R\|_F
\le W\sqrt K\,\delta/2.
```

For $`K\ge256`$ this is at most half the preceding lower bound. For $`K\lt256`$, take the harmonics on the mode attaining $`w_1`$ to see that $`W\le\lceil K/4\rceil w_1\le64w_1`$. Then $`\|C\|_*\ge cK-\sqrt K\,\delta/2\ge\pi K/24`$, so $`Q\ge2w_1\|C\|_*`$ is again bounded below by a universal constant times $`KW`$.

Thus $`W\lesssim g^2 T`$. Every one of the first $`K`$ directions obeys

```math
h\lesssim g^2T^2,\qquad
\kappa_\ell\lesssim \frac{g^2T\epsilon}{K}.
```

In particular $`T\gtrsim1/g`$. If $`q`$ is the number of modes below the rate threshold on the right, each contributes at most order $`g^2T^2`$ such directions, so $`qg^2T^2\gtrsim K`$. This gives $`T\gtrsim g^{-1}\sqrt{1+K/q}`$ and $`T\gtrsim\kappa_{(q)}K/(g^2\epsilon)`$ for the same $`q`$, proving the converse. Mode count and acceptable loss cannot be optimized independently.

## 5. Attaining pulses and architecture examples

Choose a minimizing $`q`$ in the duration law and keep those $`q`$ least lossy modes. Assign the $`K`$ pairs round-robin. Use the [closed three-tone paths](noisy_matching.md#2-a-smooth-closed-construction) with mode count $`q`$ and rate parameter $`\kappa_{(q)}`$ when computing the common duration and tone offset. For a pair assigned to mode $`\ell`$, both qubits use its path $`f_r`$, driven by the actual compensated force $`\dot f_r+\kappa_\ell f_r/2`$. The original peak-force bound is monotone in the rate and hence applies to each pair.

The chosen paths give the target phase exactly. Within each mode their tone supports are disjoint, and distinct modes have independent output fields. This leaves a product of real pairwise dephasing channels relative to the target, with exposure parameters

```math
x_r=\frac{\kappa_{\ell(r)}T}{16(n_r+1)}.
```

The [whole-layer formula](noisy_matching.md#4-exact-whole-layer-error) therefore gives $`1-\prod_r[(1+e^{-8x_r})/2]\le4\sum_r x_r\le\epsilon`$ in the low-error regime of the schedule. It uses the actual rate of each pair. The conservative duration and offset use the largest rate among the chosen modes. Exact damped closure holds separately on every mode.

Two limits help interpret the result:

| Rate profile | Duration up to universal factors |
|---|---|
| All rates equal to $`\kappa`$ | $`\max\{g^{-1}\sqrt{1+K/m},\,\kappa K/(g^2\epsilon)\}`$ |
| $`1\le q_0\lt m`$ lossless modes and $`m-q_0`$ modes of rate $`\kappa_{\rm h}\gt0`$ | $`\min\{g^{-1}\sqrt{1+K/q_0},\,\max\{g^{-1}\sqrt{1+K/m},\,\kappa_{\rm h}K/(g^2\epsilon)\}\}`$ |

The second profile compares the costs of relying on the clean modes alone and adding the lossy group. All intermediate counts within the lossy group have the same loss term and a weaker geometry term than using the whole group. Very lossy added modes therefore give no improvement in duration order even with arbitrary multimode synthesis.

The result assumes known, independent vacuum losses, exact closure, programmable independent complex forces and no separate bandwidth cap. Device participation factors, bounds on excursion and modulation, temperature, and other noise mechanisms can alter attainment. The [common-rate finite-bandwidth bounds](noisy_matching.md#3-finite-fourier-envelope-bandwidth) concern a separate constrained model. [Related work](../references/related_work.md#7-mode-dependent-loss-and-layer-duration) compares mode-specific noise analyses and parallel gate experiments with the duration theorem.

The [peak-occupation extension](peak_occupation.md) constrains the instantaneous conditional mean number summed over all modes. The attaining schedule raises its winding to reduce the largest simultaneous displacement. The same low-loss mode count must then supply enough matched phase under that additional cap.
