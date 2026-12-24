# From circuit QED to a sign hidden in a cavity

[30 milestones](MILESTONES.md) · [Model and theorem](../science/model.md) · [Overview](../README.md)

Use one review throughout this route. Alexandre Blais, Arne L. Grimsmo, S. M. Girvin and Andreas Wallraff, [*Circuit Quantum Electrodynamics*, arXiv:2005.12667v1](https://arxiv.org/abs/2005.12667v1), 26 May 2020. Page and equation numbers below refer to that version. It connects a microscopic ladder, a drive at a port, and a measurement record. Here the record that escapes through the port is **unavailable**. This turns the usual aim of making two emitted signals easy to distinguish into a reason to keep them close.

## A short reading route

| In the review | Bring to this problem |
| --- | --- |
| [II.A, p. 4](https://arxiv.org/pdf/2005.12667v1#page=4) | The LC oscillator and its number states. Our ladder ends at twice the upper input occupation. |
| [IV.B, p. 21, Eq. (72)](https://arxiv.org/pdf/2005.12667v1#page=21) | The change in the travelling field is proportional to the cavity amplitude. The output flux measures how much can leak. |
| [IV.F, pp. 24–25, Eq. (85)](https://arxiv.org/pdf/2005.12667v1#page=24) | A drive displaces vacuum. Squaring the coherent-state coefficients gives a Poisson distribution. |
| [V.C.1–3, pp. 29–34](https://arxiv.org/pdf/2005.12667v1#page=29) | Conditional cavity fields act as pointers. A longitudinal coupling can exert opposite forces on the two qubit states. |
| [VI.B.2, pp. 39–40](https://arxiv.org/pdf/2005.12667v1#page=39) | Measurement-induced dephasing relates pointer separation to loss of phase. |
| [VII.C, p. 51](https://arxiv.org/pdf/2005.12667v1#page=51) | An oscillator can hold a logical qubit. Our two basis states are supplied and cannot be replaced by a better code. |

## Translate the rates

The review's cavity annihilator becomes $`a`$, with its upper edge removed. The energy decay rate is $`\kappa`$. In an undriven cavity the mean number decays as $`e^{-\kappa t}`$ while field amplitude decays as $`e^{-\kappa t/2}`$. Here $`g`$ bounds displacement speed in a rotating frame. It need not equal the qubit–resonator exchange parameter often denoted by that letter. Choose the input phase so a positive real drive increases real amplitude.

For a small bin of duration $`h`$, two coherent cavity amplitudes $`\alpha,\beta`$ give outgoing amplitudes differing by $`\sqrt{\kappa h}(\alpha-\beta)`$ to leading order. Expanding the coherent kets of Eq. (85) and summing the exponential series gives

```math
|\langle z|w\rangle|
  = e^{-|z-w|^2/2}.
```

The overlap of independent bins multiplies. Thus their negative log overlap accumulates at rate $`\kappa|\alpha-\beta|^2/2`$. This argument uses the **field emitted so far**. The oscillator's remaining overlap also matters if the packets have not met. The [pulse proof](../science/pulses.md) derives the evolving cross term directly, avoiding an extrapolation from a steady-state readout formula.

## A sign that a photon counter misses

Take two coherent states of real amplitude $`r`$ and $`-r`$. Both emit photons at rate $`\kappa r^2`$. Their photon counts are identically distributed. Their fields have opposite phases, so the loss rate of the interference amplitude is $`2\kappa r^2`$. If both amplitudes were $`r`$, the same counts would accompany zero loss of interference from this channel.

This explains a tempting control error. Let $`P=(-1)^n`$ and apply parity only when the memory tag is high. Conjugation by that gate changes $`a`$ to $`a\otimes Z`$, since $`PaP=-a`$. The resulting drive can point in opposite directions. But the cross term between the tags now has a **minus** in front of the jump contribution $`aXa^\dagger`$. A global sign on the jump cancels in the dissipator. A relative sign between the tags survives. This is the physical distinction behind the [shared-drive bound](../science/reference.md).

## From a packet picture to a theorem

Move along the real axis in units of $`\sqrt N`$ and use time $`s=gt/\sqrt N`$. For intuition neglect the small fractional damping of each amplitude over this interval. With a controlled force, the positions are $`s`$ and $`1-s`$. With the same drive on both tags, use $`s`$ and $`s-1`$ and reflect the second packet when the magnitudes match.

| Scaled time | Controlled separation | Shared separation before reflection |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1/4 | 1/2 | 1 |
| 1/2 | 0 | 1 |

The integrals of the squared separations are one sixth and one half. The overlap rate supplies a further factor of one half. Fractional damping is small because $`\kappa T=O(1/N)`$, yet dephasing can be order one because squared separation is order $`N`$.

The review supplies the physical language. Three further steps complete this argument.

- The [front estimate](../science/front.md) rules out faster readout for *any* packets by propagating exponential moments of square-root occupation.
- The [reference argument](../science/reference.md) converts a prescribed drive into a finite coherent input and bounds what a memory can learn without observing that field.
- The [construction](../science/pulses.md) starts with a number eigenstate, pays for making a packet and proves that the finite upper edge is harmless in the limit. The [finite checks](../verification/README.md) show why preparation cannot simply be ignored at moderate size.
