# What the readout limit adds

[Model and theorem](../science/model.md) · [Bibliography](references.bib) · [Circuit QED bridge](../learning/BRIDGE.md)

Three established ideas come together here. A qubit can read an oscillator observable. Escaping radiation can distinguish qubit-conditioned oscillator trajectories. A coherent reference can resolve only a limited number gap. How much of a sign reaches memory when all three constraints act during the same readout?

## Measuring an oscillator observable

[Krisnanda et al.](https://arxiv.org/html/2503.10436v2) demonstrate a mapping from oscillator observables to an auxiliary transmon. Their Supplemental Material II and XI describe universality and optimized pulses. Section V studies imperfections. In the input subspace here, the observable exchanges the vacuum and level $`N`$. It is a particularly demanding test of how far coherence must travel.

Universal controllability does not determine the shortest leading time with nonzero contrast. Our [control model](../science/model.md) idealizes number-selective gates and the memory. An experimental comparison must specify their durations, the drive calibration, the accessible transitions and the loss channels.

## How radiation acquires information

[Blais et al.](https://arxiv.org/pdf/2005.12667v1) develop input-output theory, coherent driving and the measurement of qubits through oscillator fields. [Royer et al.](https://arxiv.org/pdf/1603.04424v3#page=3) analyze conditional motion and dephasing during an entangling gate. [Eickbusch et al.](https://arxiv.org/pdf/2111.06414v2) use large displacements and dispersive coupling for fast oscillator control. These works motivate the force and loss mechanisms. An echoed displacement compiled from available pulses need not have the same open-system action as an independently supplied conditional force.

The [pulse calculation](../science/pulses.md) uses the familiar squared distance between emitted coherent fields. It starts from Fock states and includes the cost of entering the coherent regime. The [general converse](../science/front.md) bounds propagation of arbitrary number distributions and relates it to two positive operators in the polar decomposition of a cross term. It assumes neither a Gaussian state nor a particular measurement of the environment.

## A coherent field as a reference

[Skotiniotis, Dür and Sekatski](https://arxiv.org/pdf/1705.07053v3#page=5), Sec. 3.1, Eqs. (18)–(25), identify the overlap of shifted photon-number distributions in a static phase-reference experiment. We use their sector argument. The trace distance between opposite signs is twice the distance between one sign and the equal mixture. The sum can be written over total number starting at $`N`$, or over the smaller reference occupation starting at zero.

The new application is the [channel representation](../science/reference.md) of a single prescribed drive under loss. Its reference budget is bounded by $`g^2T/\kappa`$ at positive loss. Although the static bound allows joint access to the entire reference and oscillator, a memory qubit alone attains the limiting value at the first possible leading time. The same input-field argument cannot simply be applied to a tag-dependent coupling.

## Other loss and control problems

- [Quantum Battery Recoverability](https://github.com/GoGoKo699/Quantum-Battery-Recoverability/blob/dda67a41ffa79568ae38fe9f610cc1fc5a593be0/science/control-converse.md) uses early emission to limit recovery of a register dressed with a battery. There the total charge, native exchange and terminal decoder define a different time scale. Here unrestricted terminal oscillator access would allow immediate sign readout.
- [Dispersive Readout Reset Frontier](https://github.com/GoGoKo699/Dispersive-Readout-Reset-Frontier/blob/cb7a850611b618359ab78347cbdeda2fae592953/science/frontier.md) optimizes a coherent pulse to reveal a qubit through an observed output subject to a reset constraint. Here the output is inaccessible, so its ability to resolve the branches hurts the signal in memory.

The sharp separation concerns these two specified actuator models. It does not rule out faster measurements with multiphoton transitions, new dissipation channels or direct detection of the outgoing field.
