"""Views and live backend simulation bridge for all 13 Digital Twins."""
import json
import math
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from simulation_engine.b92 import run_b92
from simulation_engine.bb84 import run_bb84
from simulation_engine.crypto_utils import derive_aes256_key_from_qkd, encrypt_message_aes_gcm
from simulation_engine.e91 import run_e91
from simulation_engine.eavesdropping import run_security_comparison
from simulation_engine.qrng import run_qrng_experiment
from simulation_engine.quantum_math import (
    basis_eigenstates,
    bloch_coordinates,
    measure_state_in_basis,
    polarization_measurement_probabilities,
)
from simulation_engine.trusted_network import simulate_trusted_network_relay
from .twins_catalog import DIGITAL_TWINS, TWIN_MAP


def twins_index(request):
    return render(request, 'digital_twins/index.html', {
        'page_title': 'Digital Twin Laboratory (13 Twins)',
        'nav_active': 'twins',
        'page_context': 'Digital Twin Laboratory — Interactive 3D & 2D Scientific Models',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Digital Twin Lab', 'url': '/digital-twins/'},
        ],
        'twins': DIGITAL_TWINS,
    })


def twin_detail(request, slug: str):
    twin = TWIN_MAP.get(slug)
    if not twin:
        raise Http404("Digital Twin not found")
    idx = DIGITAL_TWINS.index(twin)
    next_twin = DIGITAL_TWINS[(idx + 1) % len(DIGITAL_TWINS)]
    return render(request, 'digital_twins/detail.html', {
        'page_title': f"Twin {twin['num']}: {twin['title']}",
        'nav_active': 'twins',
        'page_context': f"Digital Twin {twin['num']} — {twin['title']}",
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Digital Twin Lab', 'url': '/digital-twins/'},
            {'label': f"{twin['num']}. {twin['title']}", 'url': f"/digital-twins/{twin['slug']}/"},
        ],
        'twin': twin,
        'next_twin': next_twin,
        'all_twins': DIGITAL_TWINS,
    })


@require_POST
def api_twin_simulate(request):
    """Unified simulation endpoint connecting every Digital Twin to live Python physics calculations."""
    try:
        payload = json.loads(request.body.decode('utf-8'))
        mode = payload.get('mode', 'bb84')
        num_qubits = int(payload.get('num_qubits', 32))
        eve_prob = float(payload.get('eve_prob', 0.0))
        noise_prob = float(payload.get('noise_prob', 0.0))
        seed = payload.get('seed')
        seed = int(seed) if seed not in (None, '', 'null') else None

        if mode in ('complete_qkd', 'bb84', 'eavesdropping', 'noise', 'qber'):
            res = run_bb84(
                num_qubits=num_qubits,
                eve_intercept_prob=eve_prob,
                channel_noise_prob=noise_prob,
                seed=seed,
            )
            return JsonResponse(res)

        if mode == 'bloch_sphere':
            theta = float(payload.get('theta', 60.0))
            phi = float(payload.get('phi', 0.0))
            return JsonResponse(bloch_coordinates(math.radians(theta), math.radians(phi)))

        if mode == 'polarization':
            prep_angle = float(payload.get('prep_angle', 45.0))
            analyzer_angle = float(payload.get('analyzer_angle', 0.0))
            return JsonResponse(polarization_measurement_probabilities(prep_angle, analyzer_angle))

        if mode == 'measurement':
            prep = payload.get('prep', '+')
            basis = payload.get('basis', 'Z')
            p_map = {'0': ('Z', 0), '1': ('Z', 1), '+': ('X', 0), '-': ('X', 1), '+i': ('Y', 0), '-i': ('Y', 1)}
            pb, pbit = p_map.get(prep, ('X', 0))
            e0, e1 = basis_eigenstates(pb)
            m = measure_state_in_basis(e0 if pbit == 0 else e1, basis)
            return JsonResponse({
                'prep': prep,
                'basis': basis,
                'outcome': m['outcome'],
                'prob_0': m['prob_0'],
                'prob_1': m['prob_1'],
            })

        if mode == 'b92':
            return JsonResponse(run_b92(num_qubits=num_qubits, eve_intercept_prob=eve_prob, channel_noise_prob=noise_prob, seed=seed))

        if mode == 'e91':
            return JsonResponse(run_e91(num_pairs=max(60, num_qubits * 4), eve_intercept_prob=eve_prob, channel_noise_prob=noise_prob, seed=seed))

        if mode == 'qrng':
            return JsonResponse(run_qrng_experiment(num_bits=max(64, num_qubits * 4), seed=seed))

        if mode == 'network':
            return JsonResponse(simulate_trusted_network_relay(qubits_per_hop=max(32, num_qubits), seed=seed))

        if mode == 'secure_comm':
            bb = run_bb84(num_qubits=max(96, num_qubits), eve_intercept_prob=eve_prob, channel_noise_prob=noise_prob, seed=seed)
            out = {'qkd': bb}
            if not bb['metrics']['aborted'] and bb['keys']['final_key_hex']:
                derived = derive_aes256_key_from_qkd(bb['keys']['final_key_hex'])
                msg = payload.get('message', 'Quantum Lab telemetry verified.')
                enc = encrypt_message_aes_gcm(msg, derived['aes_key_hex'])
                out['crypto'] = {'derived_fingerprint': derived['key_fingerprint'], **enc}
            else:
                out['crypto'] = {'error': 'Key aborted or insufficient bits due to high QBER.'}
            return JsonResponse(out)

        return JsonResponse(run_security_comparison(num_qubits=num_qubits, noise_prob=noise_prob, eve_prob=eve_prob, seed=seed))
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
