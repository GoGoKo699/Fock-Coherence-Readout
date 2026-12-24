# Thirty milestones for Fock coherence readout

[Overview](../README.md) · [Circuit QED bridge](BRIDGE.md)

The first twelve milestones assemble the measurement problem from oscillator physics and binary decisions. The next eighteen connect the two upper bounds to the two protocols. The longer second phase reflects the need for separate optimality arguments despite the shared packet picture. Section numbers in the background refer to [Blais et al., arXiv:2005.12667v1](https://arxiv.org/pdf/2005.12667v1).

## Background and preliminaries

### M01 · What is one step on the ladder?

Use the square-root matrix element to explain why a higher edge supports faster transfer. Check the vacuum and the last available raising step. Start with [II.A and the cutoff](BRIDGE.md) and the [model](../science/model.md).

### M02 · Where is the hidden sign?

From M01, write the two density matrices. Their diagonals agree and only the two distant cross terms change sign. This identifies the observable the reader needs. See [the two inputs](../science/model.md) and VII.C.

### M03 · What can a neutral memory hold?

From M02, tag the two occupations without observing them. Tracing out orthogonal oscillator states still leaves the tag with no sign information. This is the obstacle to immediate readout. See [the tag measurement](../science/pulses.md) and V.C.1.

### M04 · How does a detector earn bias?

From M02–M03, relate the positive spectral projection of the output difference to equal-prior success. Translate a contrast of one half into 75% correct decisions. See [the score](../science/model.md) and V.C.2.

### M05 · Which terms in the dynamics move photons?

From M01 and M03, distinguish a diagonal tag operation, an adjacent transition and a force with the same scalar coefficient on every branch. This fixes the resource comparison. See [the two actuators](../science/model.md) and IV.F.

### M06 · What does a coherent amplitude mean?

From M01 and M05, square the coefficients in Eq. (85) to obtain Poisson weights. Relate a packet of mean occupation N to its radius and number spread. See [preparing the packet](../science/pulses.md) and IV.F.

### M07 · How fast does a field decay?

From M06, use the vacuum loss equation to distinguish amplitude damping at half the population rate from decay of the mean number. This supplies the time convention. See [the translation of rates](BRIDGE.md) and IV.B.

### M08 · What leaves through the output port?

From M06–M07 and Eq. (72), relate the difference between two outgoing fields to the intracavity separation. Equal counts can coexist with opposite phases. See [the lost phase](BRIDGE.md) and VI.B.2.

### M09 · Why do overlaps multiply?

From M03 and M08, trace a product of outgoing coherent bins. Their overlaps multiply the memory cross term, turning squared separations into an integrated exponent. See [motion and visibility](../science/pulses.md) and V.C.1.

### M10 · Which part of a cross term can reach memory?

From M03–M04, express the sign difference as a dyad plus its adjoint. Use trace-norm duality to see why discarding a subsystem cannot enlarge the dyad norm. This makes coherence a usable bound on bias. See [Section 1 of the converse](../science/front.md).

### M11 · How does a reference make a phase observable?

From M02 and M06, pair vacuum with a higher reference occupation and the high number state with a lower one. Only pairs of equal total number interfere in an invariant test. See [the sector argument](../science/reference.md) and IV.F.

### M12 · Which scales compete?

Combine M05–M11. A distance of order square root of N in field amplitude competes with a leakage rate of order N times the photon loss rate. Recover the dimensionless time and loss parameter and explain why the bath is inaccessible. See [the theorem](../science/model.md).

## Narrative and innovation

### M13 · How do unequal edges give a uniform speed?

From M01 and M12, sum reciprocal edge strengths. Explain why the resulting coordinate approximates square-root occupation and avoids a singular estimate at vacuum. See [the weighted coordinate](../science/front.md).

### M14 · What controls rare fast trajectories?

From M07 and M13, propagate increasing and decreasing exponential weights. The two signs differ because loss moves only downward. Bound the exceptional probabilities without assuming a narrow packet. See [the tail estimates](../science/front.md).

### M15 · Why must the branches overlap in number?

From M10 and M14, split the ladder by a projection. Off-diagonal blocks disappear under the oscillator trace and each surviving block contains a small tail. Deduce the earliest leading time. See [early readout](../science/front.md).

### M16 · What does one short interval of loss do?

From M07 and M10, factor the cross term using its left and right polar factors. Compare the no-jump decrease with the largest possible compensating jump. Explain why a singular cross term causes no differentiation problem. See [the contraction proof](../science/front.md).

### M17 · Why do the branch estimates constrain polar factors?

From M14 and M16, use positivity of the joint two-branch block to bound a projected cross term. Track the two square roots in the tail penalty. This connects physical probabilities to coherence decay. See [Section 4](../science/front.md).

### M18 · How much coherence is unavoidably lost?

From M15–M17, integrate half the squared shrinking gap until the earliest meeting. Explain why parking an early answer in memory extends the upper bound to arbitrary times. See [the finite-size bound](../science/front.md).

### M19 · Can the oscillator start from a number eigenstate?

From M05–M06 and M12, descend to the packet's lower edge, then leave successive amplitudes behind with real two-level rotations. Identify how the window sets preparation time and omitted probability. See [shaping](../science/pulses.md).

### M20 · Can one shared drive isolate an edge?

From M05 and M19, assign vertex signs whose products select a single edge. Bound the error of alternating conjugated drives and count the intervals. See [scalar preparation](../science/pulses.md).

### M21 · When is the price of shaping negligible?

From M07 and M19–M20, bound the loss during the entire rotation sequence in laboratory time. Distinguish the vanishing relative time from the growing number of ideal switches. See [the preparation bound](../science/pulses.md).

### M22 · Where should the packets meet?

From M09 and M19, solve the forced, damped amplitude equations. Find the first equality of radii and decide which branch needs a parity correction. See [the meeting condition](../science/pulses.md).

### M23 · What happens to the coherent tail beyond the cutoff?

From M06 and M22, project the infinite-ladder dyad. Identify the extra lowering term at the upper edge and integrate its residual with the finite channel. See [the boundary estimate](../science/pulses.md).

### M24 · Is the controlled ceiling attainable?

From M18 and M21–M23, combine all preparation and cutoff errors with the shrinking separation. Match the integrated exponent to the converse for a reader with one tag. See [the controlled limit](../science/pulses.md).

### M25 · Why does the shared path cost more?

From M08, M20 and M22, conjugate both the force and the jump by conditional parity. The terminal oscillator states agree while the outgoing fields still record opposite phases. See [the parity example](BRIDGE.md) and [the two paths](../science/pulses.md).

### M26 · Could another shared pulse evade the cost?

From M07, M11 and M25, replace a prescribed drive by weak coupling to independent coherent bins. Derive both terms of the generator and count the total reference photons. See [the input-field construction](../science/reference.md).

### M27 · How much sign survives a total-number constraint?

From M04, M11 and M26, diagonalize the sign difference inside each total-number sector. Sum the overlaps starting at reference occupation zero and distinguish testing opposite signs from testing against a mixture. See [the sector bound](../science/reference.md).

### M28 · What fixes the second exponent?

From M12, M25 and M27, exponentially tilt the two Poisson factors in opposite directions. Insert the leading time and match the upper bound to the opposite-ray protocol. See [the finite Poisson bound](../science/reference.md).

### M29 · What will a finite experiment see?

From M21, M23 and M28, compare the ideal moving packet with the complete noisy sequence. Read the width sweep at N = 48 and account for its changing duration before comparing biases. See [the numerical checks](../verification/README.md).

### M30 · Which physical advantage has been established?

Combine M15, M24 and M28–M29. Explain the two optimal biases at the earliest leading time, the necessary threefold time penalty at positive scaled loss and the remaining question of sufficiency. Distinguish ideal diagonal control from finite-bandwidth hardware. Return to [the precise theorem](../science/model.md) and [related work](../references/related-work.md).
