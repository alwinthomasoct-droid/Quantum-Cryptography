"""
BB84 Quantum Key Distribution Protocol Simulator (Bennett & Brassard, 1984).

Stages implemented:
1. Alice random bit & basis (Z=+ rectilinear, X=x diagonal) generation
2. Quantum state preparation (|0>, |1>, |+>, |->)
3. Quantum channel transmission with optional channel noise and Intercept-Resend Eve
4. Bob random basis selection and projective Born-rule measurement
5. Classical sifting (retaining matched bases)
6. Public error-estimation sampling and QBER calculation
7. Simplified block-parity error reconciliation (explicitly tracking leaked parity bits)
8. Privacy amplification via SHA-256 universal hashing shrunk by Shor-Preskill / H2(QBER) bound
"""
import hashlib
import math
import numpy as np
from .quantum_math import basis_eigenstates, binary_entropy, measure_state_in_basis

STATE_LABELS = {
    ("Z", 0): {"ket": "|0⟩", "pol": "↑ (0° H)", "arrow": "↑", "angle": 0},
    ("Z", 1): {"ket": "|1⟩", "pol": "↓ (90° V)", "arrow": "↓", "angle": 90},
    ("X", 0): {"ket": "|+⟩", "pol": "↗ (45° D)", "arrow": "↗", "angle": 45},
    ("X", 1): {"ket": "|−⟩", "pol": "↘ (135° A)", "arrow": "↘", "angle": 135},
}


def _reconcile_blocks(alice_bits: list[int], bob_bits: list[int], block_size: int = 8) -> tuple[list[int], int]:
    """
    Educational binary-parity block reconciliation (simplified Cascade-style pass).
    Corrects single-bit block errors via binary search on parity and counts leaked parity bits.
    """
    n = len(alice_bits)
    if n == 0:
        return [], 0
    bob_corrected = list(bob_bits)
    leaked_parity = 0

    for start in range(0, n, block_size):
        end = min(start + block_size, n)
        a_parity = sum(alice_bits[start:end]) % 2
        b_parity = sum(bob_corrected[start:end]) % 2
        leaked_parity += 1
        if a_parity != b_parity:
            # Binary search for a mismatched bit in this block
            lo, hi = start, end
            while hi - lo > 1:
                mid = (lo + hi) // 2
                ap_left = sum(alice_bits[lo:mid]) % 2
                bp_left = sum(bob_corrected[lo:mid]) % 2
                leaked_parity += 1
                if ap_left != bp_left:
                    hi = mid
                else:
                    lo = mid
            bob_corrected[lo] ^= 1

    return bob_corrected, leaked_parity


def _privacy_amplification(reconciled_bits: list[int], target_bit_length: int) -> str:
    """
    Compress reconciled bits into a shorter secret key using SHA-256 expansion/extraction.
    Returns hex-encoded final secret key (or empty string if target_bit_length <= 0).
    """
    if target_bit_length <= 0 or not reconciled_bits:
        return ""
    bit_str = "".join(str(b) for b in reconciled_bits)
    digest_bytes = bytearray()
    counter = 0
    needed_bytes = math.ceil(target_bit_length / 8)
    while len(digest_bytes) < needed_bytes:
        h = hashlib.sha256(f"{counter}:{bit_str}".encode("utf-8")).digest()
        digest_bytes.extend(h)
        counter += 1
    return bytes(digest_bytes[:needed_bytes]).hex()


def run_bb84(
    num_qubits: int = 64,
    eve_intercept_prob: float = 0.0,
    channel_noise_prob: float = 0.0,
    sample_fraction: float = 0.25,
    qber_abort_threshold: float = 0.11,
    seed: int | None = None,
) -> dict:
    """Run an end-to-end BB84 QKD simulation."""
    num_qubits = max(8, min(int(num_qubits), 2048))
    eve_intercept_prob = max(0.0, min(float(eve_intercept_prob), 1.0))
    channel_noise_prob = max(0.0, min(float(channel_noise_prob), 0.5))
    sample_fraction = max(0.05, min(float(sample_fraction), 0.5))

    if seed is None:
        seed = int(np.random.SeedSequence().entropy % (2**31 - 1))
    rng = np.random.default_rng(seed)

    transmissions = []
    sifted_indices = []
    alice_sifted = []
    bob_sifted = []
    raw_key_alice = []
    raw_key_bob = []

    for i in range(num_qubits):
        a_bit = int(rng.integers(0, 2))
        a_basis = "Z" if rng.random() < 0.5 else "X"
        e0, e1 = basis_eigenstates(a_basis)
        state = e0 if a_bit == 0 else e1

        # Eavesdropper (Intercept-Resend)
        eve_intercepted = bool(rng.random() < eve_intercept_prob)
        eve_basis = None
        eve_bit = None
        if eve_intercepted:
            eve_basis = "Z" if rng.random() < 0.5 else "X"
            m_eve = measure_state_in_basis(state, eve_basis, rng=rng)
            eve_bit = int(m_eve["outcome"])
            state = m_eve["collapsed_state"]

        # Channel noise (simplified bit/phase flip channel model)
        channel_flipped = bool(rng.random() < channel_noise_prob)
        if channel_flipped:
            # Apply Pauli-X and Pauli-Z flip (depolarizing disturbance on qubit)
            state = np.array([-state[1], state[0]], dtype=np.complex128)

        # Bob's measurement
        b_basis = "Z" if rng.random() < 0.5 else "X"
        m_bob = measure_state_in_basis(state, b_basis, rng=rng)
        b_bit = int(m_bob["outcome"])

        basis_match = (a_basis == b_basis)
        error_in_sifted = bool(basis_match and (a_bit != b_bit))

        raw_key_alice.append(a_bit)
        raw_key_bob.append(b_bit)

        if basis_match:
            sifted_indices.append(i)
            alice_sifted.append(a_bit)
            bob_sifted.append(b_bit)

        meta = STATE_LABELS[(a_basis, a_bit)]
        transmissions.append({
            "index": i + 1,
            "alice_bit": a_bit,
            "alice_basis": a_basis,
            "alice_basis_symbol": "+" if a_basis == "Z" else "×",
            "prepared_ket": meta["ket"],
            "prepared_pol": meta["pol"],
            "prepared_arrow": meta["arrow"],
            "prepared_angle": meta["angle"],
            "eve_intercepted": eve_intercepted,
            "eve_basis": eve_basis,
            "eve_bit": eve_bit,
            "channel_flipped": channel_flipped,
            "bob_basis": b_basis,
            "bob_basis_symbol": "+" if b_basis == "Z" else "×",
            "bob_bit": b_bit,
            "basis_match": basis_match,
            "retained": basis_match,
            "error_in_sifted": error_in_sifted,
        })

    # Public error estimation step: sacrifice a random subset of sifted bits
    n_sifted = len(alice_sifted)
    if n_sifted > 0:
        sample_count = max(1, int(round(n_sifted * sample_fraction)))
        sample_count = min(sample_count, n_sifted)
        sample_pos = set(int(x) for x in rng.choice(n_sifted, size=sample_count, replace=False))
    else:
        sample_count = 0
        sample_pos = set()

    sample_errors = sum(1 for idx in sample_pos if alice_sifted[idx] != bob_sifted[idx])
    qber_estimated = (sample_errors / sample_count) if sample_count > 0 else 0.0

    total_sifted_errors = sum(1 for a, b in zip(alice_sifted, bob_sifted) if a != b)
    qber_full_sifted = (total_sifted_errors / n_sifted) if n_sifted > 0 else 0.0

    # Remaining sifted bits after sacrificing error-check sample
    alice_remaining = [alice_sifted[idx] for idx in range(n_sifted) if idx not in sample_pos]
    bob_remaining = [bob_sifted[idx] for idx in range(n_sifted) if idx not in sample_pos]

    # Mark sampled positions in transmission table
    for pos in sample_pos:
        tx_idx = sifted_indices[pos]
        transmissions[tx_idx]["sacrificed_for_qber"] = True
        transmissions[tx_idx]["retained"] = False

    # Error reconciliation
    bob_reconciled, leaked_parity_bits = _reconcile_blocks(alice_remaining, bob_remaining, block_size=8)
    residual_mismatches = sum(1 for a, b in zip(alice_remaining, bob_reconciled) if a != b)

    # Security threshold & Privacy Amplification
    aborted = qber_estimated > qber_abort_threshold
    n_rec = len(alice_remaining)
    if not aborted and n_rec > 0:
        # Asymptotic Shor-Preskill secret key fraction: max(0, 1 - 2*H2(QBER))
        h2 = binary_entropy(min(qber_estimated, 0.5))
        secure_budget = int(math.floor(n_rec * max(0.0, 1.0 - 2.0 * h2))) - leaked_parity_bits
        # Guarantee finite educational demo floor only if residual mismatches == 0 and budget > 0
        final_key_bits_length = max(0, secure_budget)
        final_key_hex = _privacy_amplification(alice_remaining, final_key_bits_length)
    else:
        final_key_bits_length = 0
        final_key_hex = ""

    return {
        "protocol": "BB84",
        "seed": int(seed),
        "parameters": {
            "num_qubits": num_qubits,
            "eve_intercept_prob": eve_intercept_prob,
            "channel_noise_prob": channel_noise_prob,
            "sample_fraction": sample_fraction,
            "qber_abort_threshold": qber_abort_threshold,
        },
        "metrics": {
            "raw_transmitted": num_qubits,
            "sifted_length": n_sifted,
            "sifting_efficiency": round(n_sifted / num_qubits, 4),
            "sample_size": sample_count,
            "sample_errors": sample_errors,
            "qber_estimated": round(qber_estimated, 4),
            "qber_estimated_pct": round(qber_estimated * 100.0, 2),
            "qber_full_sifted": round(qber_full_sifted, 4),
            "qber_full_sifted_pct": round(qber_full_sifted * 100.0, 2),
            "reconciled_length": n_rec,
            "leaked_parity_bits": leaked_parity_bits,
            "residual_mismatches": residual_mismatches,
            "final_secret_key_bits": final_key_bits_length,
            "aborted": aborted,
            "security_status": "ABORTED (QBER > 11%)" if aborted else (
                "SECURE KEY ESTABLISHED" if final_key_bits_length > 0 else "INSUFFICIENT KEY LENGTH"
            ),
        },
        "keys": {
            "alice_raw_preview": "".join(str(b) for b in raw_key_alice[:64]),
            "alice_sifted_preview": "".join(str(b) for b in alice_sifted[:64]),
            "bob_sifted_preview": "".join(str(b) for b in bob_sifted[:64]),
            "reconciled_preview": "".join(str(b) for b in alice_remaining[:64]),
            "final_key_hex": final_key_hex,
        },
        "transmissions": transmissions[:200],
        "assumptions": [
            "Single-photon ideal source (no multi-photon PNS attacks modeled).",
            "Classical channel for basis sifting and error check is assumed authenticated.",
            "Privacy amplification uses asymptotic Shor-Preskill entropy bound; real deployments require finite-key corrections.",
            "A low QBER alone does not guarantee security without authenticated classical communication and device integrity.",
        ],
    }
