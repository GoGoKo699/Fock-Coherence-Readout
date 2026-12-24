# Finite checks for Fock coherence readout

[Model and theorem](../science/model.md) · [Pulse construction](../science/pulses.md) · [Check script](check.py)

The main finite-size cost in these examples is preparing the packet. At N = 48 and x = 3, the block protocol gives a bias of 0.78104 if its packet is supplied without loss. Running the same rotations with loss reduces this to 0.04460. Narrowing the packet raises the simulated bias to 0.34695. The asymptotic theorem allows preparation time to become small relative to the subsequent motion as N grows.

## Run the checks

From the repository root, use Python 3 with NumPy and SciPy. The following commands reproduce the tested package versions using Python 3.12.16 in a fresh environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install numpy==2.3.5 scipy==1.17.0
OPENBLAS_NUM_THREADS=1 python3 -B verification/check.py
```

With the dependencies already installed, run just the last line. A successful run prints the numerical comparisons and ends with `All checks passed.` The script writes no results to disk. It uses a fixed random seed for the matrix inequalities.

## What changes when preparation costs time?

Set g = 1 and κ = x / (N√N). Bias is twice the success probability minus one. The tables report the signed tag signal, with one trial counted for every input. No runs are discarded.

At N = 48 and x = 3, the motion takes 3.437317 time units. Each row adds the listed preparation time. The packet covers N − w through N + w. The baseline w = 0 skips shaping. The asymptotic choice gives w = 27.

| w | Prep time | Block | Shared, echo limit |
| ---: | ---: | ---: | ---: |
| 0 | 0.0000 | 0.18619 | 0.11262 |
| 3 | 1.5763 | 0.34695 | 0.21030 |
| 4 | 2.1572 | 0.34533 | 0.20961 |
| 5 | 2.7502 | 0.33413 | 0.20314 |
| 27 | 17.7239 | 0.04460 | 0.02781 |

The script scans every integer w from 0 through 27. Both columns peak at w = 3 within this family. Total times vary across rows. The sweep makes no claim about a fixed deadline or the best possible controls. It evolves the readout observable backwards once per drive and checks agreement with forward evolution at w = 27.

**Finite switching.** With w = 3, the shared drive uses nine rotations and 48 echo pairs per rotation. Propagating all 864 drive intervals with loss and the actual sign gates gives bias **0.20912061**. The Poisson upper bound at the full duration is 0.59536000.

**Echo limit.** For block preparation, one side of the cross term stays in vacuum. The jump term vanishes, so a two-level matrix exponential with number damping on the active pair, plus damping on every other level, gives the exact selective evolution. For a shared drive, the average over the two sign frames leaves the same vacuum side invariant. Both jump terms then vanish and number damping is unchanged. This explains the limiting preparation column. At finite switching rate the vacuum side can move within a pair, so the script evolves both sides.

At N = 4 and κ = 0.25, the Frobenius distance from the selective cross term after preparation decreases from 0.06000 to 0.01505 to 0.00375 for 4, 16 and 64 pairs per rotation. The calculation uses laboratory-frame evolution between successive sign gates.

## Checking the motion separately

The script solves the finite Lindblad equation for the cross term on levels 0 through 2N. It compares the resulting tag signal against a separate quadrature of the squared separation of the two real coherent amplitudes. For this comparison alone, the initial high packet is a coherent ket projected onto the full ladder and normalized. All entries below are for x = 3.

| N | Drive | Direct | Coherent path |
| ---: | --- | ---: | ---: |
| 24 | Block | 0.78326631 | 0.78326563 |
| 24 | Shared | 0.48858020 | 0.48857932 |
| 48 | Block | 0.78105754 | 0.78105754 |
| 48 | Shared | 0.48057063 | 0.48057063 |

The output also shows the Frobenius residual against the projected coherent dyad, the narrower packet prepared by lossless adjacent rotations, and the packet prepared with loss. Further cases cover zero loss and x = 6. Each tolerance is specified in [check.py](check.py) for the stated cases.

**Negative control.** Dropping the terminal parity gate in the shared-drive calculation leaves an absolute signal below 0.00001 in every projected-input test. Assigning both drives the same bath separation also fails. At x = 3 the directly computed signals differ by more than 0.25 despite the identical radii.

## Checking the bounds

- [Shared-drive reference](../science/reference.md). Dephasing a joint sign-state difference by total photon number at N = 4 and reference mean 1.5 gives half trace norm 0.21403110. This matches the log-space Poisson overlap including index zero. Omitting that index would lose more than 0.1. At the nominal motion deadline with x = 3 and N = 256, the overlap is 0.47235439. The limiting value is 0.47236655. Comparisons to full protocols use the full drive time, including preparation.
- [Propagation and loss](../science/front.md). Small matrices test both signs of the weighted drift bound. Singular-value decompositions test the polar tail and trace inequalities for input factors of ranks 1, 4 and 17.
- [Limiting exponents](../science/pulses.md). At N = 1,000,000 the script integrates only the two scalar paths for x = 3 and 6. No million-level matrix is constructed.

These are floating-point checks of particular identities and protocols. The proofs establish uniformity over controls and the limiting claims. The calculations assume instantaneous diagonal gates and ideal memory throughout.
