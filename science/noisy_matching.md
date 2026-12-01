# Optimal duration for a matching under vacuum loss

Fix $`K,m\ge 1`$, a per-qubit total force cap $`g>0`$, and a common vacuum Markov number-decay rate $`\kappa\ge0`$. The target is the layer of $`K`$ disjoint gates $`\exp(i\pi Z_a Z_b/4)`$. Use the [commuting independent-force model](model.md), with the [closed damped dynamics and phase convention](loss_and_frontier.md). The bus modes and the input fields start in vacuum. The complete spin channel is compared with the target in half-diamond distance and may use endpoint-local $`Z`$ corrections.

For $`0<\epsilon\le1/4`$, the infimum duration of an exactly closed implementation satisfies

```math
T_\epsilon(K,m,g,\kappa)
=\Theta\!\left(\max\left\{
\frac{\sqrt{1+K/m}}{g},\,
\frac{\kappa K}{g^2\epsilon}
\right\}\right).
```

The constants are uniform over the displayed error range. The second term comes from the bath record of the entire gate layer. Adding modes reduces the first term. An explicit construction attains the joint scaling and its bath records factor across pairs.

For independent unequal rates, see the [mode-dependent duration law](mode_dependent_loss.md). Its converse prices each mode separately, and its construction uses these same closed paths with mode-specific damping compensation.

## 1. Converse

The [direct noisy phase converse](gate_layer_bounds.md#10-direct-converse-for-the-vacuum-lossy-channel) applies to the actual Schur channel with its general imaginary bath Gram term. For $`\epsilon\le1/4`$ its parameter $`\eta=4\arcsin(2\epsilon)/\pi`$ is at most $`2/3`$. The uniform duration lower bound from that argument therefore gives the first term, with an absolute constant, under the cap $`g`$.

For the second term, let $`X=\int_0^T\lVert D\rVert_F^2dt`$ be the exposure and $`A`$ the real geometric phase matrix. The [noisy nuclear-norm lower bound](hardware_resources.md#8-a-global-accuracy-constraint-from-vacuum-loss) gives $`\lVert A\rVert_*\ge \pi K/12`$, since $`\arcsin(2\epsilon)\le\pi/6`$ and $`\sqrt K\le K`$. The environment's target-independent error floor gives $`X\le -\log(1-2\epsilon)/(2\kappa)\le 2\epsilon/\kappa`$ for $`\kappa>0`$. Together with $`\lVert A\rVert_*^2\le E_{\rm path}X`$ and $`E_{\rm path}\le\mathcal E\le 2Kg^2T`$, this yields $`T\ge \pi^2\kappa K/(576g^2\epsilon)`$. The force bound prices the compensated drive. At $`\kappa=0`$ the second term vanishes.

## 2. A smooth closed construction

Put $`b=\lceil K/m\rceil`$. Assign pair $`r\in\{1,\dots,K\}`$ to oscillator $`1+((r-1)\mathrm{mod} m)`$. For an integer $`N\ge b`$, set

```math
n_r=N+3\left\lfloor\frac{r-1}{m}\right\rfloor,
\qquad
a_r=\frac{1}{\sqrt{96(n_r+1)}},
\qquad
f_r(t)=a_r e^{2\pi i n_rt/T}(1-e^{2\pi it/T})^2.
```

Drive both qubits of pair $`r`$ on that oscillator with $`u_r=\dot f_r+\kappa f_r/2`$, and set their other mode coefficients to zero. The actual damped path is $`f_r`$. Both $`f_r`$ and its first derivative vanish at the endpoints. The physical forces vanish there as well. The order of operations is to initialize the modes in vacuum, apply these conditional forces throughout one interval, and leave the data in the resulting spin channel once the oscillator paths close. No measurements or auxiliary qubits are used.

The three tones of $`f_r`$ have coefficients $`a_r(1,-2,1)`$. Distinct pairs on the same bus have disjoint tone sets. Orthogonality and the normalization above give

```math
\mathrm{Im}\int_0^T f_r^*\dot f_r\,dt=\frac\pi8,
\qquad
\int_0^T|f_r|^2dt=\frac{T}{16(n_r+1)}.
```

Cross-pair area and bath overlaps vanish. Within a pair the area contributes $`\pi/4`$ to the $`Z_aZ_b`$ phase, with an irrelevant global phase, while the Gram block is real. The full channel relative to the target is therefore the independent product of $`\exp(x_r\mathcal D[Z_a+Z_b])`$, with $`x_r=\kappa T/[16(n_r+1)]`$.

In the low-error regime $`e^{-2x_r}\ge 3/4`$ for every pair, the exact whole-layer half-diamond error is

```math
\epsilon_D
=1-\prod_{r=1}^K\frac{1+e^{-8x_r}}2
\le 4\sum_{r=1}^K x_r
\le \frac{\kappa KT}{4N}.
```

The exact product formula follows from the Schur-channel calculation in [Section 4](#4-exact-whole-layer-error). The resource estimates follow directly from the three coefficients. Since $`n_r+1\le 4N`$, the physical force cap and highest angular frequency $`B_{\rm tone}`$ can be checked from

```math
\lVert u_r\rVert_\infty
\le \frac{16\pi}{\sqrt{96}}\frac{\sqrt N}{T}
   +\frac{2\kappa}{\sqrt{96N}},
\qquad
B_{\rm tone}\le\frac{8\pi N}{T}.
```

The maximum occupation on a bus over all computational strings and times is at most $`2b^2/(3N)`$, by summing $`2|f_r|\le 8a_r`$ over its at most $`b`$ pairs before squaring. The paid fluence is at most $`2Kg^2T`$. These are effective force and harmonic-mode resources.

For the duration upper bound choose

```math
N=\left\lceil\max\left\{b,\,4\left(\frac{\kappa K}{g\epsilon}\right)^2\right\}\right\rceil,
\qquad
T=\frac{6\sqrt N}{g}.
```

The peak force bound is smaller than $`g`$, using $`\kappa/\sqrt N\le g\epsilon/(2K)`$ if $`\kappa>0`$. The exposure estimate gives $`4\sum_r x_r\le 3\epsilon/4`$, so each $`e^{-2x_r}\ge 3/4`$ and the exact error formula applies. The duration has the stated order including at $`\kappa=0`$. In this schedule the highest angular frequency is bounded by $`(4\pi/3)g\sqrt N`$.

## 3. Finite Fourier-envelope bandwidth

Let $`\Omega>0`$ bound the angular frequencies of the paid force when it is a finite periodic Fourier series on its gate interval $`[0,T]`$. For $`\kappa>0`$, the closed path has the same allowed support: the Fourier solution divides the force coefficients by $`\kappa/2+2\pi i j/T`$, and periodicity eliminates any homogeneous transient. Parseval gives $`E_{\rm path}\le \Omega^2X`$. Combined with $`\lVert A\rVert_*^2\le E_{\rm path}X`$ and the converse estimates above, this gives the independent bandwidth requirement

```math
\Omega\ge \frac{\pi\kappa K}{24\epsilon}.
```

To attain this bandwidth scale, suppose $`\Omega\ge32\pi\kappa K/\epsilon`$. Use the same three-tone paths with

```math
T=\max\left\{
\frac{16\sqrt b}{g},\,
\frac{128\kappa K}{\epsilon g^2},\,
\frac{32\pi b}{\Omega}
\right\},
\qquad
N=\left\lceil\max\left\{b,\frac{\kappa KT}{\epsilon}\right\}\right\rceil.
```

Here $`N\le 2\max\{b,\kappa KT/\epsilon\}`$. Hence $`8\pi N/T\le\Omega`$ and $`\sqrt N/T\le g/8`$. At positive damping, $`\kappa/\sqrt N\le g\epsilon/(\sqrt{128}K)`$, so the force bound is smaller than $`g`$. The error bound is at most $`\epsilon/4`$. This attains the loss-imposed bandwidth scale, paying at most an additional time of order $`b/\Omega`$ within this construction. A matching converse for the extra duration at every intermediate bandwidth and error is open. The envelope cap describes tones inside the gate. The time-limited waveform can have spectral weight beyond those tones, and a laboratory actuator can restrict their amplitude and available phases.

## 4. Exact whole-layer error

For a Schur channel with real Gram matrix $`M`$ whose entries lie in $`[0,1]`$ and with unit diagonal, its half-diamond distance from the identity is

```math
1-\min_{q\in\Delta}q^\mathsf{T} M q,
```

where $`\Delta`$ is the probability simplex on computational strings. To see this, take a pure input on the spin and a reference. Write it as a sum of spin-basis strings with unnormalized reference components. The spin labels make the associated normalized joint terms orthogonal. If their squared norms are $`p_z`$, the output difference has the same nonzero eigenvalues as $`\sqrt p\,\sqrt p^{\mathsf T}-\mathrm{diag}(\sqrt p)M\mathrm{diag}(\sqrt p)`$. The difference is traceless and has at most one positive eigenvalue. Its entries are nonnegative, so a maximizing Rayleigh vector can be taken nonnegative. For such a unit vector $`v`$, put $`q_z=\sqrt{p_z}v_z`$. Cauchy–Schwarz gives $`\sum_z q_z\le1`$, bounding the Rayleigh quotient by the maximum of $`q^\mathsf{T}(\mathbf 1\mathbf 1^\mathsf{T}-M)q`$ over the simplex. Every simplex value can be attained by taking $`p=q`$ and $`v=\sqrt q`$ in that direction.

For one pair the two states with $`Z_a+Z_b=0`$ yield identical Gram rows. The remaining distinct labels are $`2,0,-2`$. Their adjacent Gram entries are $`c=e^{-2x_r}`$ and the two endpoint labels have overlap $`c^4`$. At $`c\ge3/4`$, $`c\ge (1+c^4)/2`$. Thus placing equal mass on the two endpoint labels gives constant potential $`(1+c^4)/2`$ on its support and at least that potential everywhere else. These are the simplex optimality conditions for the positive semidefinite quadratic form. Their product distribution satisfies the same conditions for the product Gram matrix, with minimum given by the product of these pair factors. This proves the stated diamond formula with a matching input attaining the channel distance.

## Scope and comparison

Damping compensation for one geometric gate is inherited from [Müller, Luoma and Strunz](https://doi.org/10.1103/PhysRevA.102.032611). [Louis et al.](https://arxiv.org/abs/0804.3240) use sequential interactions to control loss correlations. [Diaz et al.](https://arxiv.org/abs/2604.25993) demonstrate independently calibrated parallel gates and study power requirements in trapped ions. Here smooth orthogonal records for simultaneous pairs give an explicit complete-channel bound under a pointwise force cap, matching the existing converse at arbitrary common vacuum damping in the stated effective model. The mode and force resources exclude actuator restrictions, nonvacuum reservoirs, data decoherence, and preparation or control overhead outside the interaction interval. The [finite checks](../verification/README.md) test the waveform, error and bandwidth estimates.
