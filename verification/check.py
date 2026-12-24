"""Finite ladder checks. Run with Python 3, NumPy and SciPy. Units set g = 1."""

from math import ceil, exp, log, log1p, pi, sqrt

import numpy as np
from scipy import sparse
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
from scipy.special import gammaln, logsumexp
from scipy.stats import poisson


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def near(actual, expected, tolerance, label):
    np.testing.assert_allclose(actual, expected, atol=tolerance, rtol=0, err_msg=label)


def ladder(n):
    return np.diag(np.sqrt(np.arange(1, 2 * n + 1)), 1)


def ket(alpha, dimension):
    """Coherent coefficients projected to the ladder, without renormalization."""
    out = np.empty(dimension)
    out[0] = exp(-alpha**2 / 2)
    out[1:] = out[0] * np.cumprod(alpha / np.sqrt(np.arange(1, dimension)))
    return out


def train(n, width=None):
    """Return (lower bond index, signed angle) pairs and the target packet."""
    w = ceil(sqrt(n) * log(n)) if width is None else width
    left, right = n - w, n + w
    require(0 <= left and right <= 2 * n, "packet outside ladder")
    packet = ket(sqrt(n), 2 * n + 1)
    packet[:left] = packet[right + 1:] = 0
    packet /= np.linalg.norm(packet)
    pulses = [(j, -pi / 2) for j in range(n - 1, left - 1, -1)]
    for j in range(left, right):
        tail = np.linalg.norm(packet[j + 1:right + 1])
        pulses.append((j, np.arctan2(tail, packet[j])))
    return pulses, packet


def prepare(n, kappa, width=None):
    """Exact tagged-edge evolution on the high side of the cross dyad.

    The low side stays in vacuum. The jump term therefore vanishes during
    these selective pulses, leaving uniform-in-time number damping on the ket.
    """
    pulses, packet = train(n, width)
    numbers = np.arange(2 * n + 1)
    high = np.eye(2 * n + 1)[n]
    elapsed = 0.0
    for j, angle in pulses:
        t = abs(angle) / sqrt(j + 1)
        active = slice(j, j + 2)
        local = np.array([[0, -angle], [angle, 0]])
        local -= np.diag(kappa * numbers[active] * t / 2)
        rotated = expm(local) @ high[active]
        high *= np.exp(-kappa * t * numbers / 2)
        high[active] = rotated
        elapsed += t
    if kappa == 0:
        near(high, packet, 3e-14, "lossless rotation train")
    return high, elapsed


def generator(n, kappa, v_low, v_high):
    """Sparse row-major evolution of X = |low><high|, with both tags implicit."""
    a = sparse.csr_matrix(ladder(n))
    b = a.T - a
    number = a.T @ a
    identity = sparse.eye(a.shape[0])
    left = v_low * b - kappa * number / 2
    right = v_high * b - kappa * number / 2
    return (sparse.kron(left, identity) + sparse.kron(identity, right)
            + kappa * sparse.kron(a, a)).tocsr()


def evolve(matrix, t, dyad):
    return expm_multiply(t * matrix, dyad.ravel()).reshape(dyad.shape)


def echo_prepare(n, kappa, width, pairs):
    """Propagate both tags, with loss, for each half of each scalar echo."""
    d = 2 * n + 1
    parity = (-1.) ** np.arange(d)
    state = np.outer(np.eye(d)[0], np.eye(d)[n]).ravel()
    pulses, _ = train(n, width)
    for j, angle in pulses:
        drive = np.sign(angle)
        duration = abs(angle) / (2 * pairs * sqrt(j + 1))
        half = duration * generator(n, kappa, drive, drive)
        mask = parity.copy()
        mask[j + 1:] *= -1
        # D E D E is one pair. D acts on both sides of the dyad.
        signs = np.kron(parity, mask)
        if n == 4:
            signed = signs[:, None] * expm(half.toarray())
            state = np.linalg.matrix_power(signed, 2 * pairs) @ state
        else:
            for _ in range(2 * pairs):
                state = signs * expm_multiply(half, state)
    return state.reshape(d, d)


def echo_check():
    """Run a complete scalar protocol with a finite number of echo pairs."""
    n, kappa = 4, 0.25
    d = 2 * n + 1
    high, elapsed = prepare(n, kappa)
    target = np.outer(np.eye(d)[0], high)
    parity = (-1.) ** np.arange(d)
    errors, biases = [], []
    t = contact(n, kappa)
    bound = overlap(n, (elapsed + t) / kappa)
    for pairs in (4, 16, 64):
        prepared = echo_prepare(n, kappa, None, pairs)
        errors.append(np.linalg.norm(prepared - target))
        final = evolve(generator(n, kappa, 1, 1), t, prepared * parity)
        biases.append(final.diagonal() @ parity)
        require(0 < biases[-1] <= bound + 1e-12, "full-duration reference bound")
    require(errors[2] < errors[1] < errors[0] and errors[2] < 0.01, "echo convergence")
    near(biases[0], 0.11015991617119, 2e-10, "four-pair regression")
    print(f"echo errors {np.array(errors)}")
    print(f"scalar biases {np.array(biases)}, bound {bound:.8f}")


def contact(n, kappa):
    return 2 * log1p(kappa * sqrt(n) / 4) / kappa if kappa else sqrt(n) / 2


def paths(n, kappa, sign, t):
    """sign +1 gives opposite drives, sign -1 gives the common drive."""
    def amplitudes(s):
        low = -2 * np.expm1(-kappa * s / 2) / kappa if kappa else s
        high = sign * (sqrt(n) * exp(-kappa * s / 2) - low)
        return low, high

    def separation(s):
        low, high = amplitudes(s)
        return (high - low)**2

    exposure, _ = quad(separation, 0, t, epsabs=1e-12)
    return (*amplitudes(t), exp(-kappa * exposure / 2))


def flight_check(n, x):
    """Compare a finite sparse Lindblad solve with the ideal coherent paths."""
    kappa, d = x / n**1.5, 2 * n + 1
    t = contact(n, kappa)
    vacuum = np.eye(d)[0]
    parity = (-1.) ** np.arange(d)
    coherent = ket(sqrt(n), d)
    coherent /= np.linalg.norm(coherent)
    packet, _ = prepare(n, 0)
    damped, prep_time = prepare(n, kappa)
    results = []
    for sign in (1, -1):
        phase = np.ones(d) if sign == 1 else parity
        matrix = generator(n, kappa, 1, -sign)
        initial = np.outer(vacuum, phase * coherent)
        final = evolve(matrix, t, initial)
        low, high, predicted = paths(n, kappa, sign, t)
        near(high, sign * low, 1e-13, "meeting after terminal phase")
        projected = predicted * np.outer(ket(low, d), ket(high, d))
        distance = np.linalg.norm(final - projected)
        measured = final.diagonal() @ phase
        require(distance < 0.002, "projected dyad residual")
        near(measured, predicted, 2e-6, "visibility of projected coherent input")
        if sign == -1:
            require(abs(np.trace(final)) < 1e-5, "missing-parity control")
        narrow = evolve(matrix, t, np.outer(vacuum, phase * packet))
        shaped = narrow.diagonal() @ phase
        near(shaped, predicted, 6e-4, "visibility after lossless packet shaping")
        # Actual damped preparation for opposite drives, echo limit for common.
        full = evolve(matrix, t, np.outer(vacuum, phase * damped))
        bias = full.diagonal() @ phase
        require(0 < bias <= 1 + 1e-12, "prepared bias")
        if sign == -1 and kappa:
            bound = overlap(n, (prep_time + t) / kappa)
            require(bias <= bound + 1e-12, "scalar reference with preparation time")
        results.append((measured, predicted, shaped, bias, distance))
    if x == 3:
        require(results[0][0] - results[1][0] > 0.25, "wrong bath separation")
    print(f"N={n:2d} x={x}  prep={prep_time:.6f} flight={t:.6f}")
    print("           direct / path / packet / with loss in preparation / residual")
    for name, row in zip(("opposite", "common  "), results):
        print(" ", name, " ".join(f"{z:.8f}" for z in row))
    return [row[3] for row in results]


def width_check(forward):
    """Vary only the shaping window. Propagate the terminal observable backwards."""
    n = 48
    kappa = 3 / n**1.5
    t = contact(n, kappa)
    weights = []
    for sign in (1, -1):
        phase = float(sign) ** np.arange(2 * n + 1)
        matrix = generator(n, kappa, 1, -sign)
        observable = evolve(matrix.T, t, np.diag(phase))
        weights.append(phase * observable[0])
    print("N=48 x=3   width / prep time / opposite / common (echo limit)")
    rows = []
    for w in range(28):
        high, elapsed = prepare(n, kappa, w)
        opposite, common = np.array(weights) @ high
        rows.append((elapsed, opposite, common))
        if w in (0, 3, 4, 5, 27):
            print(f"{w:2d} {elapsed:.6f} {opposite:.8f} {common:.8f}")
    near(np.argmax(np.array(rows)[:, 1:], axis=0), [3, 3], 0, "width sweep")
    near(rows[-1][1:], forward, 2e-12, "forward/adjoint comparison")
    phase = (-1.) ** np.arange(2 * n + 1)
    prepared = echo_prepare(n, kappa, 3, n)
    final = evolve(generator(n, kappa, 1, 1), t, prepared * phase)
    bias = final.diagonal() @ phase
    near(bias, 0.20912061389358, 2e-10, "finite echo at width three")
    bound = overlap(n, (rows[3][0] + t) / kappa)
    require(bias < bound, "finite echo reference bound")
    print(f"width 3, 48 echo pairs per rotation: bias {bias:.8f}, bound {bound:.8f}")


def overlap(n, mu):
    """Poisson overlap in log space. Bound the omitted sum by Cauchy–Schwarz."""
    end = ceil(mu + 14 * sqrt(mu + 1) + 40)
    require(poisson.sf(end, mu) < 1e-25, "Poisson upper tail")
    k = np.arange(end + 1)

    def log_p(j):
        return -mu + j * log(mu) - gammaln(j + 1)

    return exp(logsumexp((log_p(k) + log_p(k + n)) / 2))


def reference_check():
    n, mu, d = 4, 1.5, 28
    ref = ket(sqrt(mu), d)
    # Difference of the two joint sign states, then total-number dephasing.
    delta = np.kron([[0, 1], [1, 0]], np.outer(ref, ref))
    charge = np.r_[np.arange(d), n + np.arange(d)]
    delta[charge[:, None] != charge[None, :]] = 0
    direct = np.linalg.norm(delta, ord="nuc") / 2
    near(direct, overlap(n, mu), 2e-14, "twirled trace distance")
    require(ref[0] * ref[n] > 0.1, "reference must include k=0")
    print(f"twirled bias {direct:.8f}")
    for x in (3, 6):
        values = [overlap(n, n**2 / (2 * x)) for n in (16, 64, 256)]
        near(values[-1], exp(-x / 4), 3e-5, "reference at nominal flight time")
        print(f"x={x} Poisson overlaps {np.array(values)}")
        n = 1_000_000
        kappa = x / n**1.5
        for sign, divisor in ((1, 12), (-1, 4)):
            _, _, predicted = paths(n, kappa, sign, contact(n, kappa))
            near(predicted, exp(-x / divisor), 1e-6, "large-N coherent path")


def inequality_check():
    """Small full matrices. Test the front and the two polar trace bounds."""
    rng = np.random.default_rng(20261224)
    n, kappa = 8, 0.3
    d = 2 * n + 1
    a = ladder(n)
    number = a.T @ a
    lam = n**(-0.25)
    r = np.r_[0, np.cumsum(0.5 / np.sqrt(np.arange(1, d)))]
    h = 1j * (a.T - a)
    for sign in (1, -1):
        weight = np.diag(np.exp(sign * lam * r))
        drift = 1j * (h @ weight - weight @ h)
        drift += kappa * (a.T @ weight @ a - number @ weight)
        inv = np.diag(1 / np.sqrt(weight.diagonal()))
        limit = 4 * np.sinh(lam / 4)
        if sign < 0:
            limit += kappa * lam * exp(lam / 2) * sqrt(2 * n) / 2
        require(np.linalg.eigvalsh(inv @ drift @ inv)[-1] <= limit + 1e-12,
                "weighted front")
    for rank in (1, 4, d):
        z = rng.normal(size=(d, rank, 2)) + 1j * rng.normal(size=(d, rank, 2))
        z /= np.linalg.norm(z, axis=(0, 1))
        cross = z[:, :, 0] @ z[:, :, 1].conj().T
        u, s, vh = np.linalg.svd(cross)
        left = (u * s) @ u.conj().T
        right = (vh.conj().T * s) @ vh
        for branch, polar in enumerate((left, right)):
            tail = np.trace(polar[n:, n:]).real
            require(tail <= np.linalg.norm(z[n:, :, branch]) + 1e-12, "polar tail")
        for op in (a, np.diag(np.exp(-0.03 * number.diagonal()))):
            value = np.linalg.norm(op @ cross @ op.T, ord="nuc")
            m_left = np.trace(op @ left @ op.T).real
            m_right = np.trace(op @ right @ op.T).real
            bound = sqrt(m_left * m_right)
            require(value <= bound + 1e-10, "polar trace bound")
    print("weighted front and polar trace bounds passed")


if __name__ == "__main__":
    inequality_check()
    reference_check()
    echo_check()
    flight_check(24, 0)
    flight_check(24, 3)
    baseline = flight_check(48, 3)
    flight_check(48, 6)
    width_check(baseline)
    print("All checks passed.")
