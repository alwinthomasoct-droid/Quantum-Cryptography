"""
QBER Analytics & Multi-Trial Statistical Engine.
Generates QBER sweeps over Eve interception probability, channel noise, and multi-trial distributions.
"""
import numpy as np
from .bb84 import run_bb84


def run_qber_analytics(
    num_qubits: int = 128,
    trials_per_point: int = 8,
    max_eve_prob: float = 1.0,
    channel_noise: float = 0.02,
    seed: int | None = None,
) -> dict:
    """Compute multi-trial QBER curves for interactive plotting and scientific interpretation."""
    num_qubits = max(24, min(int(num_qubits), 512))
    trials_per_point = max(2, min(int(trials_per_point), 25))
    if seed is None:
        seed = int(np.random.SeedSequence().entropy % (2**31 - 1))

    eve_levels = [round(x, 2) for x in np.linspace(0.0, max_eve_prob, 11)]
    eve_qber_means = []
    eve_qber_stds = []
    eve_key_rates = []
    theoretical_eve_qber = []

    step_seed = seed
    for p_eve in eve_levels:
        qbers = []
        key_rates = []
        for _ in range(trials_per_point):
            res = run_bb84(
                num_qubits=num_qubits,
                eve_intercept_prob=p_eve,
                channel_noise_prob=channel_noise,
                seed=step_seed,
            )
            step_seed += 1
            qbers.append(res["metrics"]["qber_full_sifted_pct"])
            key_rates.append(res["metrics"]["final_secret_key_bits"] / num_qubits)
        eve_qber_means.append(round(float(np.mean(qbers)), 2))
        eve_qber_stds.append(round(float(np.std(qbers)), 2))
        eve_key_rates.append(round(float(np.mean(key_rates)), 4))
        # Theoretical intercept-resend QBER with baseline noise: p_noise + (1 - 2*p_noise)*(0.25 * p_eve)
        theo = (channel_noise + (1.0 - 2.0 * channel_noise) * (0.25 * p_eve)) * 100.0
        theoretical_eve_qber.append(round(theo, 2))

    # Noise sweep (with Eve = 0)
    noise_levels = [round(x, 2) for x in np.linspace(0.0, 0.25, 11)]
    noise_qber_means = []
    for p_noise in noise_levels:
        nq = []
        for _ in range(trials_per_point):
            res = run_bb84(
                num_qubits=num_qubits,
                eve_intercept_prob=0.0,
                channel_noise_prob=p_noise,
                seed=step_seed,
            )
            step_seed += 1
            nq.append(res["metrics"]["qber_full_sifted_pct"])
        noise_qber_means.append(round(float(np.mean(nq)), 2))

    # Trial-by-trial distribution at p_eve = 0 vs p_eve = 1.0
    ideal_dist = []
    attacked_dist = []
    for _ in range(20):
        ideal_dist.append(run_bb84(num_qubits=num_qubits, eve_intercept_prob=0.0, channel_noise_prob=channel_noise, seed=step_seed)["metrics"]["qber_full_sifted_pct"])
        step_seed += 1
        attacked_dist.append(run_bb84(num_qubits=num_qubits, eve_intercept_prob=1.0, channel_noise_prob=channel_noise, seed=step_seed)["metrics"]["qber_full_sifted_pct"])
        step_seed += 1

    return {
        "seed": int(seed),
        "parameters": {
            "num_qubits": num_qubits,
            "trials_per_point": trials_per_point,
            "channel_noise": channel_noise,
        },
        "eve_sweep": {
            "x_eve_prob": eve_levels,
            "y_qber_mean_pct": eve_qber_means,
            "y_qber_std_pct": eve_qber_stds,
            "y_theoretical_pct": theoretical_eve_qber,
            "y_secret_key_rate": eve_key_rates,
            "shor_preskill_threshold_pct": 11.0,
        },
        "noise_sweep": {
            "x_noise_prob": noise_levels,
            "y_qber_mean_pct": noise_qber_means,
        },
        "trial_distributions": {
            "baseline_qber_pct": ideal_dist,
            "attacked_qber_pct": attacked_dist,
        },
    }
