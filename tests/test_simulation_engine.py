"""Unit tests validating scientific accuracy of the pure-Python simulation engine."""
import math
import unittest
import numpy as np

from simulation_engine.b92 import run_b92
from simulation_engine.bb84 import run_bb84
from simulation_engine.crypto_utils import (
    decrypt_message_aes_gcm,
    derive_aes256_key_from_qkd,
    encrypt_message_aes_gcm,
)
from simulation_engine.e91 import run_e91
from simulation_engine.eavesdropping import run_security_comparison
from simulation_engine.qber_analytics import run_qber_analytics
from simulation_engine.qrng import run_qrng_experiment
from simulation_engine.quantum_math import (
    basis_eigenstates,
    bloch_coordinates,
    demonstrate_no_cloning_disturbance,
    measure_state_in_basis,
    polarization_measurement_probabilities,
)
from simulation_engine.trusted_network import find_route, simulate_trusted_network_relay


class QuantumMathTests(unittest.TestCase):
    def test_bloch_normalization_and_poles(self):
        north = bloch_coordinates(0.0, 0.0)
        self.assertAlmostEqual(north["z"], 1.0, places=5)
        self.assertAlmostEqual(north["prob_0"], 1.0, places=5)
        self.assertAlmostEqual(north["norm_squared"], 1.0, places=5)

        eq = bloch_coordinates(math.pi / 2.0, 0.0)
        self.assertAlmostEqual(eq["x"], 1.0, places=5)
        self.assertAlmostEqual(eq["prob_0"], 0.5, places=5)
        self.assertAlmostEqual(eq["prob_1"], 0.5, places=5)

    def test_measurement_probabilities_and_malus(self):
        plus, _ = basis_eigenstates("X")
        mz = measure_state_in_basis(plus, "Z", rng=np.random.default_rng(1))
        self.assertAlmostEqual(mz["prob_0"], 0.5, places=5)
        self.assertAlmostEqual(mz["prob_1"], 0.5, places=5)

        mx = measure_state_in_basis(plus, "X", rng=np.random.default_rng(1))
        self.assertAlmostEqual(mx["prob_0"], 1.0, places=5)
        self.assertEqual(mx["outcome"], 0)

        pol = polarization_measurement_probabilities(45.0, 0.0)
        self.assertAlmostEqual(pol["prob_aligned_0"], 0.5, places=5)

    def test_no_cloning_disturbance(self):
        res = demonstrate_no_cloning_disturbance(prep_basis="X", prep_bit=0, trials=400, seed=99)
        self.assertGreater(res["disturbance_rate"], 0.18)
        self.assertLess(res["disturbance_rate"], 0.32)


class QKDProtocolsTests(unittest.TestCase):
    def test_ideal_bb84_zero_qber_and_final_key(self):
        res = run_bb84(num_qubits=256, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=42)
        self.assertEqual(res["metrics"]["qber_full_sifted_pct"], 0.0)
        self.assertFalse(res["metrics"]["aborted"])
        self.assertGreater(res["metrics"]["sifted_length"], 90)
        self.assertGreater(res["metrics"]["final_secret_key_bits"], 40)
        self.assertTrue(len(res["keys"]["final_key_hex"]) > 0)

    def test_bb84_full_eve_aborts_near_25pct(self):
        res = run_bb84(num_qubits=400, eve_intercept_prob=1.0, channel_noise_prob=0.0, seed=123)
        self.assertGreater(res["metrics"]["qber_full_sifted_pct"], 18.0)
        self.assertLess(res["metrics"]["qber_full_sifted_pct"], 33.0)
        self.assertTrue(res["metrics"]["aborted"])
        self.assertEqual(res["metrics"]["final_secret_key_bits"], 0)

    def test_b92_conclusive_yield_and_eve(self):
        ideal = run_b92(num_qubits=400, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=11)
        self.assertAlmostEqual(ideal["metrics"]["conclusive_rate"], 0.25, delta=0.08)
        self.assertEqual(ideal["metrics"]["qber_pct"], 0.0)

        eve = run_b92(num_qubits=400, eve_intercept_prob=1.0, channel_noise_prob=0.0, seed=11)
        self.assertGreater(eve["metrics"]["qber_pct"], 12.0)

    def test_e91_bell_violation_and_eve_collapse(self):
        ideal = run_e91(num_pairs=1200, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=7)
        self.assertTrue(ideal["metrics"]["bell_violated"])
        self.assertGreater(ideal["metrics"]["chsh_s"], 2.5)
        self.assertEqual(ideal["metrics"]["qber_pct"], 0.0)

        eve = run_e91(num_pairs=1200, eve_intercept_prob=1.0, channel_noise_prob=0.0, seed=7)
        self.assertLessEqual(eve["metrics"]["chsh_s"], 2.1)
        self.assertFalse(eve["metrics"]["bell_violated"])


class SecurityQRNGCryptoNetworkTests(unittest.TestCase):
    def test_security_comparison_and_qber_sweep(self):
        comp = run_security_comparison(num_qubits=120, noise_prob=0.05, eve_prob=1.0, seed=55)
        self.assertEqual(len(comp["scenarios"]), 3)
        self.assertEqual(comp["scenarios"][0]["qber_pct"], 0.0)
        self.assertGreater(comp["scenarios"][2]["qber_pct"], 15.0)

        sweep = run_qber_analytics(num_qubits=64, trials_per_point=3, channel_noise=0.01, seed=9)
        self.assertEqual(len(sweep["eve_sweep"]["x_eve_prob"]), 11)
        self.assertGreater(sweep["eve_sweep"]["y_qber_mean_pct"][-1], 18.0)

    def test_qrng_passes_and_lcg_fails_runs(self):
        res = run_qrng_experiment(num_bits=512, seed=2026)
        self.assertTrue(res["quantum_model"]["frequency_test"]["passed"])
        self.assertTrue(res["quantum_model"]["runs_test"]["passed"])
        self.assertFalse(res["classical_prng"]["runs_test"]["passed"])

    def test_trusted_network_relay(self):
        res = simulate_trusted_network_relay(qubits_per_hop=96, seed=101)
        self.assertTrue(res["success"])
        self.assertEqual(res["route"], ["Alice", "Charlie", "Bob"])
        self.assertEqual(res["intermediate_trusted_relays"], ["Charlie"])

    def test_hkdf_and_aes_gcm_roundtrip_and_tamper(self):
        bb = run_bb84(num_qubits=256, eve_intercept_prob=0.0, seed=42)
        derived = derive_aes256_key_from_qkd(bb["keys"]["final_key_hex"])
        enc = encrypt_message_aes_gcm("Quantum message test", derived["aes_key_hex"], aad_text="HDR-1")
        dec = decrypt_message_aes_gcm(enc["ciphertext_b64"], enc["nonce_b64"], derived["aes_key_hex"], aad_text="HDR-1")
        self.assertEqual(dec, "Quantum message test")
        with self.assertRaises(Exception):
            decrypt_message_aes_gcm(enc["ciphertext_b64"], enc["nonce_b64"], derived["aes_key_hex"], aad_text="WRONG-AAD")
