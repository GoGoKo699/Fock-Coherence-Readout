# Reading a phase through a lossy ladder

[Overview](../README.md) · [Propagation and loss](front.md) · [Shared drive](reference.md) · [Pulses](pulses.md)

Two cavity states have exactly the same photon counts. A reader gets one copy, with either sign equally likely.

```math
|\psi_\pm\rangle
 =\frac{|0\rangle\pm |N\rangle}{\sqrt2}.
```

What is the fastest way to tell them apart using a separate memory? This is a binary observable measurement on the span of two Fock states. Its signal lives in a matrix element spanning **all N steps** between them. A photon counter alone sees no signal, even with perfect time resolution if no control mixes the levels.

## What can the reader do?

Use units with $`\hbar=1`$. The oscillator has levels $`0,\ldots,2N`$ with $`N\ge1`$. The lowering operator obeys $`a|j\rangle=\sqrt j\,|j-1\rangle`$ for positive $`j`$ and annihilates the vacuum. Its adjoint stops at the top. Write $`n=a^\dagger a`$. Tensor factors of the identity on memory are implicit. The entire readout, including preparation of any intermediate wave packet, obeys

```math
\begin{aligned}
\dot\rho&=-i[H(t),\rho]+\kappa\mathcal D[a]\rho,\\
\mathcal D[a]\rho&=a\rho a^\dagger-\tfrac12\{n,\rho\}.
\end{aligned}
```

The input bath is in vacuum. The loss rate $`\kappa\ge0`$ is the population decay rate per photon. Radiation leaves permanently and cannot be monitored. Apart from this loss all components are ideal.

The memory starts in a fixed state independent of the sign, can have arbitrary finite dimension for each $`N`$, and is noiseless. At time $`T`$ a measurement on **memory alone** must give a sign. The absence of a free terminal oscillator measurement is essential. Such a measurement could distinguish the states immediately. We score every run and use

```math
B=2P_{\mathrm{correct}}-1 .
```

A random guess has zero bias. Perfect discrimination has unit bias. For a fixed evolution the best bias is half the trace norm of the difference of the two memory outputs, by the positive spectral projection of that difference.

### Two actuator models

Both models allow arbitrary Hamiltonian blocks diagonal in photon number and instantaneous gates of the form $`\sum_j |j\rangle\langle j|\otimes U_j`$. These may tag a number in memory, correct phases and implement parity. They cannot move amplitude between levels. Their ideal bandwidth is a resource.

1. **Block control.** Only nearest-neighbor terms can change number. All edges may act simultaneously, with independent memory operators subject to the spectral norm bound below, where $`g>0`$.

```math
\|H_{j+1,j}(t)\|\le g\sqrt{j+1}.
```

2. **Shared drive.** The entire number-changing Hamiltonian is a prescribed classical displacement drive times the memory identity.

```math
\begin{aligned}
H_{\rm drive}&=i(u a^\dagger-u^* a),\\
|u(t)|&\le g .
\end{aligned}
```

The drive schedule is independent of the branch and any measurement outcome. It may change phase or turn off. The block class includes a force that reverses on one tag, for example $`i g(a^\dagger-a)\otimes Z`$. The shared class does not supply this interaction directly.

Allow piecewise continuous controls, finite sequences of kicks and limits of their output states. The number of operations may grow with $`N`$. Measurements on memory and classical control of permitted operations can be represented coherently with record registers. In the block class the controlled direct sum has the same edge bound. In the shared class such control cannot switch the prescribed drive according to the record. No auxiliary multiphoton transitions, bath feedback or initial encoding of the unknown sign are supplied.

## Sharp limits

Use the dimensionless variables

```math
s=\frac{gt}{\sqrt N},\qquad
x_N=\frac{\kappa N^{3/2}}g .
```

Let $`N\to\infty`$ with $`x_N\to x`$ finite and nonnegative. Write $`s_T=gT/\sqrt N`$. The rate ratio can vary with $`N`$. All controls may use the known scales.

**Theorem.** For either class, a fixed positive deficit below $`s_T=1/2`$ forces the bias to zero uniformly. For every sequence with $`s_T\to1/2`$, the limit superior of the bias is bounded by the corresponding entry below. In each class a sequence with this leading time attains the stated limit.

| Allowed number-changing control | Best limiting bias |
| --- | ---: |
| Nearest-neighbor blocks | $`e^{-x/12}`$ |
| One shared drive | $`e^{-x/4}`$ |

The first bound holds even with unlimited time. In the second class, at a later fixed scaled time $`s_T\to s_0>1/2`$ we obtain the upper bound

```math
\limsup B\le
\min\{e^{-x/12},e^{-x/(8s_0)}\}.
```

**A necessary time penalty.** For $`x\gt0`$, matching the controlled optimum with a shared drive requires $`s_0\ge 3/2`$. Indeed, $`x/(8s_0)\le x/12`$ is necessary. This triples the earliest leading time. It gives no sufficiency statement at that later time.

The sharp value at later times for a shared drive remains open here. The attainment statement allows subleading time, including packet shaping. It gives no guarantee at an exact deadline of $`\sqrt N/(2g)`$ for each $`N`$. Holding both nonzero rates fixed as $`N`$ grows would send $`x_N`$ to infinity, outside this limit.

## Why two exponents?

A memory tag stores which number was present without measuring it. The two tagged oscillator packets then move towards the same **radius**. At the earliest time, a controlled force can keep their field amplitudes on the same ray. With a common drive the construction uses opposite rays, then corrects one phase at the end. Both protocols reach the same final oscillator state, but a final correction cannot change the radiation already gone.

For the two coherent trajectories, write $`d(s)`$ for their real amplitude difference divided by $`\sqrt N`$. The loss exponent tends to

```math
\frac{x}{2}\int_0^{1/2}d(s)^2\,ds .
```

The controlled path has $`d(s)=1-2s`$, whereas the shared path has $`|d(s)|=1`$. At $`x=12\log 2`$ the biases are one half and one eighth. Correct decisions therefore occur with limiting probabilities $`3/4`$ and $`9/16`$. All logarithms are natural.

These paths explain **how to attain** the numbers. Their optimality requires two separate arguments.

- [Propagation and loss](front.md) bounds the speed in square-root number and the trace norm of the cross term for arbitrary controls, even if the states never resemble coherent packets.
- [Shared-drive converse](reference.md) treats a prescribed force as a finite optical phase reference and bounds what any memory measurement can extract.
- [Pulse construction](pulses.md) includes packet preparation, switching, damping and the top of the finite ladder. [Finite checks](../verification/README.md) show why the asymptotic time and contrast need care at moderate photon number.

See [related work](../references/related-work.md) for the connection to direct oscillator measurements and the physical limits of this idealization.
