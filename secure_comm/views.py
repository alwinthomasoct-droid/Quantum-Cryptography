"""Secure Communication Centre: QKD Key Distillation -> HKDF-SHA256 -> AES-256-GCM."""
import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from simulation_engine.bb84 import run_bb84
from simulation_engine.crypto_utils import (
    decrypt_message_aes_gcm,
    derive_aes256_key_from_qkd,
    encrypt_message_aes_gcm,
)


def secure_comm_home(request):
    return render(request, 'secure_comm/home.html', {
        'page_title': 'Secure Communication Centre',
        'nav_active': 'secure_comm',
        'page_context': 'End-to-End QKD + HKDF-SHA256 + AES-256-GCM Secure Messaging Workflow',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Secure Comm', 'url': '/secure-comm/'},
        ],
    })


@require_POST
def api_establish_and_encrypt(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        num_qubits = max(64, int(p.get('num_qubits', 256)))
        eve_prob = float(p.get('eve_intercept_prob', 0.0))
        noise_prob = float(p.get('channel_noise_prob', 0.01))
        message = p.get('message', 'Confidential clinical telemetry: Patient vitals normal.')
        aad = p.get('aad', 'QSLAB-AUTH-V1')
        seed = int(p['seed']) if p.get('seed') not in (None, '', 'null') else None

        bb84_res = run_bb84(
            num_qubits=num_qubits,
            eve_intercept_prob=eve_prob,
            channel_noise_prob=noise_prob,
            seed=seed,
        )

        if bb84_res['metrics']['aborted'] or not bb84_res['keys']['final_key_hex']:
            return JsonResponse({
                'established': False,
                'reason': 'QKD session aborted or produced insufficient privacy-amplified key bits due to high QBER (>11%). Encryption blocked for safety!',
                'qkd': bb84_res,
            })

        derived = derive_aes256_key_from_qkd(bb84_res['keys']['final_key_hex'])
        encrypted = encrypt_message_aes_gcm(message, derived['aes_key_hex'], aad_text=aad)

        # Store session AES key in server-side session for Bob's decryption step (never logged in ExperimentRecord)
        request.session['last_qkd_aes_key_hex'] = derived['aes_key_hex']
        request.session.modified = True

        return JsonResponse({
            'established': True,
            'qkd': bb84_res,
            'key_management': {
                'kdf': derived['algorithm'],
                'salt_hex': derived['salt_hex'],
                'key_fingerprint': derived['key_fingerprint'],
                'note': 'Raw sifted bits were reconciled and privacy-amplified before HKDF-SHA256 derivation.',
            },
            'transmission': encrypted,
        })
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)


@require_POST
def api_decrypt(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        aes_key_hex = request.session.get('last_qkd_aes_key_hex')
        if not aes_key_hex:
            return JsonResponse({'error': 'No active QKD-derived session key found. Run key establishment & encryption first.'}, status=400)

        plaintext = decrypt_message_aes_gcm(
            ciphertext_b64=p.get('ciphertext_b64', ''),
            nonce_b64=p.get('nonce_b64', ''),
            aes_key_hex=aes_key_hex,
            aad_text=p.get('aad', 'QSLAB-AUTH-V1'),
        )
        return JsonResponse({'decrypted': True, 'plaintext': plaintext})
    except Exception as exc:
        return JsonResponse({'decrypted': False, 'error': f"Authentication/Decryption failed: {exc}"}, status=400)
