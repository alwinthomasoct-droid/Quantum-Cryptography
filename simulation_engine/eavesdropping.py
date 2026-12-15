"""
Eavesdropping & Channel Noise Comparative Simulation Engine.
Compares Ideal, Channel-Noise-Only, and Intercept-Resend Eve scenarios.
"""
import numpy as np
from .bb84 import run_bb84


def run_security_comparison(
    num_qubits: int = 128,
    noise_prob: float = 0.06,
    eve_prob: float = 1.0,
    seed: int | None = None,
) -> dict:
    """Run Ideal, Noise-Only, and Intercept-Resend Eve scenarios on matched seeds."""
    if seed is None:
        seed = int(np.random.SeedSequence().entropy % (2**31 - 1))

    ideal = run_bb84(num_qubits=num_qubits, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=seed)
    noisy = run_bb84(num_qubits=num_qubits, eve_intercept_prob=0.0, channel_noise_prob=noise_prob, seed=seed + 1)
    eve = run_bb84(num_qubits=num_qubits, eve_intercept_prob=eve_prob, channel_noise_prob=0.0, seed=seed + 2)

    return {
        "seed": int(seed),
        "num_qubits": int(num_qubits),
        "scenarios": [
            {
                "name": "Ideal Quantum Channel",
                "code": "ideal",
                "qber_pct": ideal["metrics"]["qber_full_sifted_pct"],
                "qber_estimated_pct": ideal["metrics"]["qber_estimated_pct"],
                "sifted_length": ideal["metrics"]["sifted_length"],
                "final_secret_key_bits": ideal["metrics"]["final_secret_key_bits"],
                "status": ideal["metrics"]["security_status"],
                "transmissions": ideal["transmissions"][:40],
            },
            {
                "name": f"Channel Noise Only (p={noise_prob:.2f})",
                "code": "noise",
                "qber_pct": noisy["metrics"]["qber_full_sifted_pct"],
                "qber_estimated_pct": noisy["metrics"]["qber_estimated_pct"],
                "sifted_length": noisy["metrics"]["sifted_length"],
                "final_secret_key_bits": noisy["metrics"]["final_secret_key_bits"],
                "status": noisy["metrics"]["security_status"],
                "transmissions": noisy["transmissions"][:40],
            },
            {
                "name": f"Intercept-Resend Eve (p={eve_prob:.2f})",
                "code": "eve",
                "qber_pct": eve["metrics"]["qber_full_sifted_pct"],
                "qber_estimated_pct": eve["metrics"]["qber_estimated_pct"],
                "sifted_length": eve["metrics"]["sifted_length"],
                "final_secret_key_bits": eve["metrics"]["final_secret_key_bits"],
                "status": eve["metrics"]["security_status"],
                "transmissions": eve["transmissions"][:40],
            },
        ],
        "scientific_distinction": (
            "In BB84, Bob and Alice cannot tell from a single QBER number alone whether an error came from "
            "fiber/detector noise or from an active eavesdropper. Conservatively, QKD security proofs attribute ALL "
            "observed channel errors (above hardware baseline) to potential eavesdropping information leakage. "
            "If QBER exceeds ~11% (Shor-Preskill threshold), error reconciliation and privacy amplification can no "
            "longer guarantee a positive secret key rate, so the session must be aborted."
        ),
    }
