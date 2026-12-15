"""
Core single-qubit quantum mechanics helpers:
- Statevector representation |psi> = cos(theta/2)|0> + exp(i*phi)*sin(theta/2)|1>
- Bloch sphere coordinates (x, y, z)
- Polarization states and Malus's law probabilities
- Projective measurements in arbitrary bases (Born rule)
- No-cloning demonstration calculations
"""
import math
import numpy as np


def binary_entropy(p: float) -> float:
    """Binary Shannon entropy H2(p) in bits, clipped safely for p in [0, 1]."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return float(-p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p))


def qubit_statevector(theta_rad: float, phi_rad: float) -> np.ndarray:
    """
    Return normalized 2D complex statevector:
    |psi> = cos(theta/2)|0> + e^{i*phi} sin(theta/2)|1>
    """
    alpha = math.cos(theta_rad / 2.0)
    beta = complex(math.cos(phi_rad), math.sin(phi_rad)) * math.sin(theta_rad / 2.0)
    vec = np.array([alpha, beta], dtype=np.complex128)
    norm = np.linalg.norm(vec)
    return vec / norm if norm > 0 else np.array([1.0, 0.0], dtype=np.complex128)


def bloch_coordinates(theta_rad: float, phi_rad: float) -> dict:
    """Return Bloch sphere (x, y, z) coordinates and Born probabilities in Z-basis."""
    x = math.sin(theta_rad) * math.cos(phi_rad)
    y = math.sin(theta_rad) * math.sin(phi_rad)
    z = math.cos(theta_rad)
    vec = qubit_statevector(theta_rad, phi_rad)
    p0 = float(np.abs(vec[0]) ** 2)
    p1 = float(np.abs(vec[1]) ** 2)
    return {
        "x": round(x, 6),
        "y": round(y, 6),
        "z": round(z, 6),
        "alpha": {"re": round(float(vec[0].real), 6), "im": round(float(vec[0].imag), 6)},
        "beta": {"re": round(float(vec[1].real), 6), "im": round(float(vec[1].imag), 6)},
        "prob_0": round(p0, 6),
        "prob_1": round(p1, 6),
        "norm_squared": round(p0 + p1, 6),
    }


def basis_eigenstates(basis_name: str) -> tuple[np.ndarray, np.ndarray]:
    """
    Return orthonormal basis pair (|e0>, |e1>) for named measurement basis:
    - 'Z' (Rectilinear +): |0>, |1>
    - 'X' (Diagonal x): |+>, |->
    - 'Y' (Circular): |+i>, |-i>
    """
    b = basis_name.upper().strip()
    if b in ("Z", "+", "RECTILINEAR", "H/V"):
        return (
            np.array([1.0, 0.0], dtype=np.complex128),
            np.array([0.0, 1.0], dtype=np.complex128),
        )
    if b in ("X", "×", "DIAGONAL", "+/-", "D/A"):
        inv_sqrt2 = 1.0 / math.sqrt(2.0)
        return (
            np.array([inv_sqrt2, inv_sqrt2], dtype=np.complex128),
            np.array([inv_sqrt2, -inv_sqrt2], dtype=np.complex128),
        )
    if b in ("Y", "CIRCULAR"):
        inv_sqrt2 = 1.0 / math.sqrt(2.0)
        return (
            np.array([inv_sqrt2, 1j * inv_sqrt2], dtype=np.complex128),
            np.array([inv_sqrt2, -1j * inv_sqrt2], dtype=np.complex128),
        )
    raise ValueError(f"Unsupported basis: {basis_name}")


def measure_state_in_basis(
    state: np.ndarray,
    basis_name: str = "Z",
    rng: np.random.Generator | None = None,
) -> dict:
    """
    Perform a projective quantum measurement of `state` in `basis_name`.
    Returns Born probabilities and collapsed post-measurement outcome.
    """
    if rng is None:
        rng = np.random.default_rng()
    e0, e1 = basis_eigenstates(basis_name)
    p0 = float(np.abs(np.vdot(e0, state)) ** 2)
    p1 = float(np.abs(np.vdot(e1, state)) ** 2)
    total = p0 + p1
    if total > 0:
        p0, p1 = p0 / total, p1 / total
    outcome = 0 if rng.random() < p0 else 1
    collapsed = e0 if outcome == 0 else e1
    return {
        "outcome": outcome,
        "prob_0": round(p0, 6),
        "prob_1": round(p1, 6),
        "collapsed_state": collapsed,
    }


def polarization_measurement_probabilities(prep_angle_deg: float, analyzer_angle_deg: float) -> dict:
    """
    Compute photon polarization measurement probabilities using Malus's Law:
    P(pass / outcome 0) = cos^2(prep_angle - analyzer_angle)
    P(orthogonal / outcome 1) = sin^2(prep_angle - analyzer_angle)
    """
    delta_rad = math.radians(prep_angle_deg - analyzer_angle_deg)
    p_aligned = math.cos(delta_rad) ** 2
    p_orthogonal = math.sin(delta_rad) ** 2
    return {
        "prep_angle_deg": prep_angle_deg,
        "analyzer_angle_deg": analyzer_angle_deg,
        "angle_diff_deg": round((prep_angle_deg - analyzer_angle_deg) % 180.0, 4),
        "prob_aligned_0": round(p_aligned, 6),
        "prob_orthogonal_1": round(p_orthogonal, 6),
    }


def demonstrate_no_cloning_disturbance(
    prep_basis: str = "X",
    prep_bit: int = 0,
    trials: int = 100,
    seed: int | None = None,
) -> dict:
    """
    Educational demonstration of why an adversary cannot clone an unknown non-orthogonal state:
    Measuring in an unknown basis (randomly Z or X) and re-preparing causes state collapse
    on incompatible bases, yielding ~25% disturbance when verified in the original basis.
    """
    rng = np.random.default_rng(seed)
    e0, e1 = basis_eigenstates(prep_basis)
    prepared = e0 if prep_bit == 0 else e1

    disturbed_count = 0
    same_basis_count = 0
    sample_events = []

    for i in range(trials):
        intercept_basis = "Z" if rng.random() < 0.5 else "X"
        m_eve = measure_state_in_basis(prepared, intercept_basis, rng=rng)
        resent_state = m_eve["collapsed_state"]
        # Receiver verifies in original prep_basis
        m_bob = measure_state_in_basis(resent_state, prep_basis, rng=rng)
        disturbed = int(m_bob["outcome"]) != int(prep_bit)
        if intercept_basis == prep_basis:
            same_basis_count += 1
        if disturbed:
            disturbed_count += 1
        if i < 12:
            sample_events.append({
                "trial": i + 1,
                "prep_basis": prep_basis,
                "prep_bit": prep_bit,
                "intercept_basis": intercept_basis,
                "intercept_outcome": m_eve["outcome"],
                "verified_outcome": m_bob["outcome"],
                "disturbed": disturbed,
            })

    return {
        "prep_basis": prep_basis,
        "prep_bit": prep_bit,
        "trials": trials,
        "same_basis_fraction": round(same_basis_count / max(1, trials), 4),
        "disturbance_rate": round(disturbed_count / max(1, trials), 4),
        "theoretical_disturbance_rate": 0.25,
        "sample_events": sample_events,
    }
