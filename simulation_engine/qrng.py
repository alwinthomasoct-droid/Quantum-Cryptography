"""
Quantum Random Number Generator (QRNG) Simulation & Statistical Testing Engine.

IMPORTANT SCIENTIFIC NOTE:
This software module models quantum measurement randomness (preparing |+> and measuring in Z)
using cryptographic/OS entropy or seeded NumPy generators. It is an educational model of
QRNG physics and statistical validation, NOT a physical hardware QRNG.
"""
import math
import os
import numpy as np
from scipy.special import erfc
from .quantum_math import basis_eigenstates, measure_state_in_basis


def _classical_lcg_bits(num_bits: int, seed: int = 12345) -> list[int]:
    """Simple 32-bit Linear Congruential Generator (PRNG) for contrast."""
    state = seed & 0xFFFFFFFF
    bits = []
    for _ in range(num_bits):
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        # Take LSB of state (historically weak bit in basic LCGs)
        bits.append(state & 1)
    return bits


def _frequency_monobit_test(bits: list[int]) -> dict:
    """NIST SP 800-22 Monobit Frequency Test."""
    n = len(bits)
    if n == 0:
        return {"p_value": 0.0, "passed": False}
    s_n = sum(1 if b == 1 else -1 for b in bits)
    s_obs = abs(s_n) / math.sqrt(n)
    p_value = float(erfc(s_obs / math.sqrt(2.0)))
    return {
        "test_name": "Frequency (Monobit) Test",
        "statistic": round(s_obs, 4),
        "p_value": round(p_value, 6),
        "passed": p_value >= 0.01,
    }


def _runs_test(bits: list[int]) -> dict:
    """NIST SP 800-22 Runs Test (tests oscillation rate between 0s and 1s)."""
    n = len(bits)
    if n < 2:
        return {"test_name": "Runs Test", "p_value": 0.0, "passed": False, "runs_count": 0}
    pi = sum(bits) / n
    tau = 2.0 / math.sqrt(n)
    if abs(pi - 0.5) >= tau:
        return {
            "test_name": "Runs Test",
            "runs_count": 0,
            "p_value": 0.0,
            "passed": False,
            "note": "Pre-requisite frequency proportion pi too far from 0.5.",
        }
    v_obs = 1 + sum(1 for i in range(n - 1) if bits[i] != bits[i + 1])
    denom = 2.0 * math.sqrt(2.0 * n) * pi * (1.0 - pi)
    p_value = float(erfc(abs(v_obs - 2.0 * n * pi * (1.0 - pi)) / denom)) if denom > 0 else 0.0
    return {
        "test_name": "Runs Test",
        "runs_count": v_obs,
        "p_value": round(p_value, 6),
        "passed": p_value >= 0.01,
    }


def _shannon_entropy(bits: list[int]) -> float:
    n = len(bits)
    if n == 0:
        return 0.0
    p1 = sum(bits) / n
    p0 = 1.0 - p1
    h = 0.0
    if p0 > 0:
        h -= p0 * math.log2(p0)
    if p1 > 0:
        h -= p1 * math.log2(p1)
    return round(h, 6)


def _longest_run_of_ones(bits: list[int]) -> int:
    best = 0
    cur = 0
    for b in bits:
        if b == 1:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


def run_qrng_experiment(num_bits: int = 256, seed: int | None = None) -> dict:
    """
    Simulate measurement-based QRNG (measuring |+> in Z-basis) and compare
    with a classical 32-bit LCG PRNG.
    """
    num_bits = max(32, min(int(num_bits), 4096))
    if seed is None:
        # Use OS cryptographic randomness to seed the quantum-measurement simulator
        seed = int.from_bytes(os.urandom(4), "big")
    rng = np.random.default_rng(seed)

    plus_state, _ = basis_eigenstates("X")
    quantum_bits = []
    for _ in range(num_bits):
        m = measure_state_in_basis(plus_state, "Z", rng=rng)
        quantum_bits.append(int(m["outcome"]))

    lcg_bits = _classical_lcg_bits(num_bits, seed=seed)

    q_zeros = num_bits - sum(quantum_bits)
    q_ones = sum(quantum_bits)
    c_zeros = num_bits - sum(lcg_bits)
    c_ones = sum(lcg_bits)

    return {
        "seed": int(seed),
        "num_bits": num_bits,
        "quantum_model": {
            "label": "Simulated Quantum Measurement QRNG (|+⟩ → Z-basis)",
            "bitstring": "".join(str(b) for b in quantum_bits),
            "zeros": q_zeros,
            "ones": q_ones,
            "ones_ratio": round(q_ones / num_bits, 4),
            "shannon_entropy": _shannon_entropy(quantum_bits),
            "longest_run_ones": _longest_run_of_ones(quantum_bits),
            "frequency_test": _frequency_monobit_test(quantum_bits),
            "runs_test": _runs_test(quantum_bits),
        },
        "classical_prng": {
            "label": "Weak Classical 32-bit LCG PRNG (LSB)",
            "bitstring": "".join(str(b) for b in lcg_bits),
            "zeros": c_zeros,
            "ones": c_ones,
            "ones_ratio": round(c_ones / num_bits, 4),
            "shannon_entropy": _shannon_entropy(lcg_bits),
            "longest_run_ones": _longest_run_of_ones(lcg_bits),
            "frequency_test": _frequency_monobit_test(lcg_bits),
            "runs_test": _runs_test(lcg_bits),
        },
        "scientific_caveat": (
            "Software simulation caveat: A classical computer cannot generate true physical quantum randomness "
            "on its own. This module models Born-rule collapse of |+> = (|0>+|1>)/sqrt(2) backed by seeded OS/PCG64 "
            "entropy, and contrasts it against a deterministic LCG PRNG where the least-significant bit alternates "
            "predictably (0, 1, 0, 1...), failing the NIST Runs Test despite having a 50/50 frequency!"
        ),
    }
