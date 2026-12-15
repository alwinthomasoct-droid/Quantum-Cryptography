"""
E91 Entanglement-Based QKD Simulator (Ekert, 1991).

Models ideal singlet Bell pairs |Psi^-> = (|01> - |10>)/sqrt(2) distributed to Alice and Bob.
Polarization measurement angles:
- Alice: a1 = 0°, a2 = 22.5° (pi/8), a3 = 45° (pi/4)
- Bob:   b1 = 22.5° (pi/8), b2 = 45° (pi/4), b3 = 67.5° (3*pi/8)

Quantum singlet expectation value for outcome product (+1/-1):
  E(theta_A, theta_B) = -cos(2 * (theta_A - theta_B))

CHSH parameter:
  S = | E(a1, b1) - E(a1, b3) + E(a3, b1) + E(a3, b3) |
- Ideal quantum mechanics: S = 2 * sqrt(2) ~= 2.8284 (violates Bell bound |S| <= 2)
- Matched bases (a2, b1) and (a3, b2): perfect anti-correlation E = -1 -> Bob flips bit to match Alice.
- Intercept-Resend Eve collapses the pair into separable product states, pushing |S| <= 2.
"""
import math
import numpy as np

ALICE_ANGLES_DEG = {"a1": 0.0, "a2": 22.5, "a3": 45.0}
BOB_ANGLES_DEG = {"b1": 22.5, "b2": 45.0, "b3": 67.5}


def _singlet_outcomes(theta_a_deg: float, theta_b_deg: float, rng: np.random.Generator) -> tuple[int, int]:
    """
    Sample (+1, -1) outcomes from quantum singlet state |Psi^-> at angles theta_A, theta_B.
    Marginals are 50/50 (+1 or -1). Conditional correlation:
      P(same) = sin^2(theta_A - theta_B)
      P(opposite) = cos^2(theta_A - theta_B)
      => E = P(same) - P(opposite) = -cos(2 * (theta_A - theta_B))
    """
    a_val = 1 if rng.random() < 0.5 else -1
    delta = math.radians(theta_a_deg - theta_b_deg)
    p_same = math.sin(delta) ** 2
    b_val = a_val if rng.random() < p_same else -a_val
    return a_val, b_val


def _eve_separable_outcomes(
    theta_a_deg: float,
    theta_b_deg: float,
    rng: np.random.Generator,
) -> tuple[int, int]:
    """
    Simulate an intercept-resend / local hidden-variable Eve who measures the pair
    along a random axis lambda and prepares separable anti-correlated product states.
    """
    lam = rng.choice([0.0, 22.5, 45.0, 67.5])
    spin_sign = 1 if rng.random() < 0.5 else -1

    # Alice measures along theta_a_deg for state along lam (or lam + 90)
    p_a_plus = math.cos(math.radians(theta_a_deg - lam)) ** 2 if spin_sign == 1 else math.sin(math.radians(theta_a_deg - lam)) ** 2
    p_b_plus = math.sin(math.radians(theta_b_deg - lam)) ** 2 if spin_sign == 1 else math.cos(math.radians(theta_b_deg - lam)) ** 2

    a_val = 1 if rng.random() < p_a_plus else -1
    b_val = 1 if rng.random() < p_b_plus else -1
    return a_val, b_val


def run_e91(
    num_pairs: int = 400,
    eve_intercept_prob: float = 0.0,
    channel_noise_prob: float = 0.0,
    seed: int | None = None,
) -> dict:
    """Run an E91 entanglement-based QKD & CHSH Bell test simulation."""
    num_pairs = max(36, min(int(num_pairs), 5000))
    eve_intercept_prob = max(0.0, min(float(eve_intercept_prob), 1.0))
    channel_noise_prob = max(0.0, min(float(channel_noise_prob), 0.5))

    if seed is None:
        seed = int(np.random.SeedSequence().entropy % (2**31 - 1))
    rng = np.random.default_rng(seed)

    a_keys = list(ALICE_ANGLES_DEG.keys())
    b_keys = list(BOB_ANGLES_DEG.keys())

    # Accumulators for each (a_i, b_j) pair
    pair_products = {(ak, bk): [] for ak in a_keys for bk in b_keys}
    alice_key_bits = []
    bob_key_bits = []
    events_preview = []

    for i in range(num_pairs):
        ak = a_keys[int(rng.integers(0, 3))]
        bk = b_keys[int(rng.integers(0, 3))]
        ta = ALICE_ANGLES_DEG[ak]
        tb = BOB_ANGLES_DEG[bk]

        eve_intercepted = bool(rng.random() < eve_intercept_prob)
        if eve_intercepted:
            a_val, b_val = _eve_separable_outcomes(ta, tb, rng)
        else:
            a_val, b_val = _singlet_outcomes(ta, tb, rng)

        # Depolarizing / bit-flip channel noise on Bob's arm
        noise_hit = bool(rng.random() < channel_noise_prob)
        if noise_hit:
            b_val = -b_val

        pair_products[(ak, bk)].append(a_val * b_val)

        # Key generation uses matched settings: (a2, b1) -> 22.5° and (a3, b2) -> 45°
        matched_key_setting = (ak == "a2" and bk == "b1") or (ak == "a3" and bk == "b2")
        a_bit = 0 if a_val == 1 else 1
        # Because singlet is anti-correlated at equal angles, Bob inverts his result
        b_bit = 1 if b_val == 1 else 0
        if matched_key_setting:
            alice_key_bits.append(a_bit)
            bob_key_bits.append(b_bit)

        if i < 120:
            events_preview.append({
                "index": i + 1,
                "alice_setting": f"{ak} ({ta}°)",
                "bob_setting": f"{bk} ({tb}°)",
                "alice_outcome": "+1" if a_val == 1 else "-1",
                "bob_outcome": "+1" if b_val == 1 else "-1",
                "eve_intercepted": eve_intercepted,
                "matched_for_key": matched_key_setting,
                "bit_match": (a_bit == b_bit) if matched_key_setting else None,
            })

    def mean_corr(ak: str, bk: str) -> float:
        vals = pair_products[(ak, bk)]
        return float(np.mean(vals)) if vals else 0.0

    e_a1_b1 = mean_corr("a1", "b1")
    e_a1_b3 = mean_corr("a1", "b3")
    e_a3_b1 = mean_corr("a3", "b1")
    e_a3_b3 = mean_corr("a3", "b3")
    chsh_s = abs(e_a1_b1 - e_a1_b3 + e_a3_b1 + e_a3_b3)

    n_key = len(alice_key_bits)
    key_errors = sum(1 for a, b in zip(alice_key_bits, bob_key_bits) if a != b)
    qber = (key_errors / n_key) if n_key > 0 else 0.0
    bell_violated = chsh_s > 2.0

    return {
        "protocol": "E91",
        "seed": int(seed),
        "parameters": {
            "num_pairs": num_pairs,
            "eve_intercept_prob": eve_intercept_prob,
            "channel_noise_prob": channel_noise_prob,
        },
        "metrics": {
            "num_pairs": num_pairs,
            "sifted_key_length": n_key,
            "key_errors": key_errors,
            "qber": round(qber, 4),
            "qber_pct": round(qber * 100.0, 2),
            "chsh_s": round(chsh_s, 4),
            "classical_bell_bound": 2.0,
            "tsirelson_quantum_bound": round(2.0 * math.sqrt(2.0), 4),
            "bell_violated": bell_violated,
            "security_verdict": "QUANTUM ENTANGLEMENT VERIFIED (|S| > 2)" if bell_violated else "BELL VIOLATION LOST (|S| <= 2) - INSECURE",
        },
        "correlations": {
            "E(a1, b1)": round(e_a1_b1, 4),
            "E(a1, b3)": round(e_a1_b3, 4),
            "E(a3, b1)": round(e_a3_b1, 4),
            "E(a3, b3)": round(e_a3_b3, 4),
            "E(a2, b1)_key": round(mean_corr("a2", "b1"), 4),
            "E(a3, b2)_key": round(mean_corr("a3", "b2"), 4),
        },
        "keys": {
            "alice_key_preview": "".join(str(b) for b in alice_key_bits[:64]),
            "bob_key_preview": "".join(str(b) for b in bob_key_bits[:64]),
        },
        "events": events_preview,
        "assumptions": [
            "Idealized Monte Carlo simulation of singlet polarization correlations E(a,b) = -cos(2(a-b)).",
            "Assumes fair sampling and spacelike/independent measurement choices (no detector efficiency loophole modeled).",
            "Does not represent physical entangled photons; demonstrates statistical Bell/CHSH security verification.",
        ],
    }
