# How fast can a qubit read a Fock-state superposition?

A cavity contains $`(|0\rangle\pm|N\rangle)/\sqrt2`$. Both signs have the same photon counts. Can a separate qubit learn the sign before escaping photons destroy the coherence?

**Reversing the force on just one branch divides the loss exponent by three at the shortest asymptotic readout time.** The advantage comes from what the emitted light reveals while the oscillator moves. A final phase correction can make the oscillator states coincide, but it cannot recall the light.

## The limit

A drive of strength $`g`$ can couple successive levels with matrix element at most $`g\sqrt{j+1}`$ on the edge above level $`j`$. Write $`\kappa`$ for the photon loss rate and $`B=2P_{\mathrm{correct}}-1`$ for the readout bias with equal priors. Consider

```math
\frac{\kappa N^{3/2}}{g}\to x,\qquad
T=\left(\frac12+o(1)\right)\frac{\sqrt N}{g}.
```

| Control | Best limiting bias | Success at $`x=12\log 2`$ |
| --- | ---: | ---: |
| Independent nearest-neighbor blocks | $`e^{-x/12}`$ | 75% |
| One prescribed displacement drive | $`e^{-x/4}`$ | 56.25% |

Any fixed fractional reduction in this time gives vanishing bias. With independent blocks, even waiting longer cannot improve the limiting bias. For positive $`x`$, a shared drive would need **at least three times the leading duration** to match the controlled bias. Whether that longer duration suffices remains open.

The theorem uses levels zero through $`2N`$, unobserved vacuum loss, noiseless memory and arbitrarily fast number-diagonal gates. Only memory is measured. The time includes subleading preparation costs. The table gives attainable asymptotic limits at finite $`x`$, with no claim of equal performance at a fixed finite deadline.

## One qubit suffices

1. Tag the two occupations coherently. Shape the high branch into a packet near photon number $`N`$.
2. With a controlled force, move the two field amplitudes toward each other on the same ray. With a shared force, start them on opposite sides of the origin and use conditional parity at the end.
3. Once the oscillator states agree, measure the tag in the superposition basis. The overlap of the emitted fields sets the remaining contrast.

## Follow the argument

| Question | Account |
| --- | --- |
| What is supplied and which limits are sharp? | [Model and theorem](science/model.md) |
| Can a nonclassical controller move the sign faster? | [Propagation and loss](science/front.md) |
| Why is a classical drive subject to a phase-reference bound? | [Shared drive](science/reference.md) |
| How do preparation, switching and truncation affect the result? | [Explicit pulses](science/pulses.md) |

## Study the result

Start with the [circuit QED bridge](learning/BRIDGE.md) for a worked example of why the phase of a lost photon matters. The [30 milestones](learning/MILESTONES.md) connect the oscillator basics to the proof. [Related work](references/related-work.md) and the [bibliography](references/references.bib) separate the ingredients from the two limits. The [reading guide](llms.txt) maps each question to the relevant files.

## Reproduce the finite checks

With NumPy and SciPy installed, run

```sh
OPENBLAS_NUM_THREADS=1 python3 -B verification/check.py
```

At $`N=48`$ and $`x_N=3`$, narrowing the preparation window from 27 to 3 levels on either side raises the simulated block bias from 0.045 to 0.347 while cutting preparation time. The [verification guide](verification/README.md) separates this finite-size effect from the proof and gives the dependency versions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
