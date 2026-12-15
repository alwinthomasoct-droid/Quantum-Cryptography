"""
B92 Two-State Quantum Key Distribution Simulator (Bennett, 1992).

Protocol rules:
- Alice encodes bit 0 -> |0> (Z basis, 0° H)
- Alice encodes bit 1 -> |+> (X basis, 45° D)
  Note: <0|+> = 1/sqrt(2) != 0 (non-orthogonal states).
- Bob randomly measures in Z basis or X basis:
  - If Bob chooses Z and measures |1> (orthogonal to |0>): CONCLUSIVE -> Alice sent |+> (bit 1)!
  - If Bob chooses X and measures |-> (orthogonal to |+>): CONCLUSIVE -> Alice sent |0> (bit 0)!
  - If Bob measures |0> or |+>: INCONCLUSIVE (could have come from either state) -> discarded.
Ideal conclusive yield is ~25% of transmitted qubits.
"""
import numpy as np
from .quantum_math import basis_eigenstates, measure_state_in_basis


def run_b92(
    num_qubits: int = 80,
    eve_intercept_prob: float = 0.0,
    channel_noise_prob: float = 0.0,
    seed: int | None = None,
) -> dict:
    """Run an end-to-end B92 QKD simulation."""
    num_qubits = max(8, min(int(num_qubits), 2048))
    eve_intercept_prob = max(0.0, min(float(eve_intercept_prob), 1.0))
    channel_noise_prob = max(0.0, min(float(channel_noise_prob), 0.5))

    if seed is None:
        seed = int(np.random.SeedSequence().entropy % (2**31 - 1))
    rng = np.random.default_rng(seed)

    z0, _ = basis_eigenstates("Z")
    x0, _ = basis_eigenstates("X")

    transmissions = []
    alice_conclusive = []
    bob_conclusive = []

    for i in range(num_qubits):
        a_bit = int(rng.integers(0, 2))
        state = z0 if a_bit == 0 else x0
        prepared_ket = "|0⟩" if a_bit == 0 else "|+⟩"

        eve_intercepted = bool(rng.random() < eve_intercept_prob)
        eve_basis = None
        if eve_intercepted:
            eve_basis = "Z" if rng.random() < 0.5 else "X"
            m_eve = measure_state_in_basis(state, eve_basis, rng=rng)
            state = m_eve["collapsed_state"]

        channel_flipped = bool(rng.random() < channel_noise_prob)
        if channel_flipped:
            state = np.array([-state[1], state[0]], dtype=np.complex128)

        b_basis = "Z" if rng.random() < 0.5 else "X"
        m_bob = measure_state_in_basis(state, b_basis, rng=rng)
        raw_outcome = int(m_bob["outcome"])

        # Conclusive condition:
        # Bob chose Z and got |1> (outcome == 1) => infers Alice bit = 1
        # Bob chose X and got |-> (outcome == 1) => infers Alice bit = 0
        conclusive = (raw_outcome == 1)
        bob_inferred_bit = None
        error = False

        if conclusive:
            bob_inferred_bit = 1 if b_basis == "Z" else 0
            alice_conclusive.append(a_bit)
            bob_conclusive.append(bob_inferred_bit)
            error = (a_bit != bob_inferred_bit)

        transmissions.append({
            "index": i + 1,
            "alice_bit": a_bit,
            "prepared_ket": prepared_ket,
            "eve_intercepted": eve_intercepted,
            "eve_basis": eve_basis,
            "channel_flipped": channel_flipped,
            "bob_basis": b_basis,
            "bob_measurement_ket": ("|1⟩" if raw_outcome == 1 else "|0⟩") if b_basis == "Z" else ("|−⟩" if raw_outcome == 1 else "|+⟩"),
            "conclusive": conclusive,
            "bob_inferred_bit": bob_inferred_bit,
            "error": error,
        })

    n_conclusive = len(alice_conclusive)
    n_inconclusive = num_qubits - n_conclusive
    errors = sum(1 for a, b in zip(alice_conclusive, bob_conclusive) if a != b)
    qber = (errors / n_conclusive) if n_conclusive > 0 else 0.0

    return {
        "protocol": "B92",
        "seed": int(seed),
        "parameters": {
            "num_qubits": num_qubits,
            "eve_intercept_prob": eve_intercept_prob,
            "channel_noise_prob": channel_noise_prob,
        },
        "metrics": {
            "raw_transmitted": num_qubits,
            "conclusive_count": n_conclusive,
            "inconclusive_count": n_inconclusive,
            "conclusive_rate": round(n_conclusive / num_qubits, 4),
            "theoretical_ideal_rate": 0.25,
            "errors": errors,
            "qber": round(qber, 4),
            "qber_pct": round(qber * 100.0, 2),
        },
        "keys": {
            "alice_conclusive": "".join(str(b) for b in alice_conclusive[:64]),
            "bob_conclusive": "".join(str(b) for b in bob_conclusive[:64]),
        },
        "transmissions": transmissions[:200],
        "assumptions": [
            "Non-orthogonal encoding |0> and |+> with inner product 1/sqrt(2).",
            "Ideal lossless channel assumed (unambiguous state discrimination requires monitoring loss in real optical setups).",
            "Because ~75% of events are inconclusive, real B92 implementations are vulnerable to loss-dependent attacks unless detector counts are checked.",
        ],
    }
