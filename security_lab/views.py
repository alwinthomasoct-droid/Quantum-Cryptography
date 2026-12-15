"""Eavesdropping & Channel Security Lab views."""
import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from reports.views import log_experiment
from simulation_engine.eavesdropping import run_security_comparison


def security_lab_home(request):
    initial = run_security_comparison(num_qubits=128, noise_prob=0.05, eve_prob=1.0, seed=55)
    return render(request, 'security_lab/home.html', {
        'page_title': 'Eavesdropping & Channel Security Lab',
        'nav_active': 'security',
        'page_context': 'Eavesdropping vs Channel Noise Security Laboratory',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Security Lab', 'url': '/security/'},
        ],
        'initial_json': json.dumps(initial),
    })


@require_POST
def api_security_compare(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        res = run_security_comparison(
            num_qubits=int(p.get('num_qubits', 128)),
            noise_prob=float(p.get('noise_prob', 0.05)),
            eve_prob=float(p.get('eve_prob', 1.0)),
            seed=int(p['seed']) if p.get('seed') not in (None, '', 'null') else None,
        )
        if p.get('save_record'):
            eve_sc = res['scenarios'][2]
            log_experiment(
                protocol='SECURITY',
                title=f"Security Comparison (Noise={p.get('noise_prob', 0.05)}, Eve={p.get('eve_prob', 1.0)})",
                seed=res['seed'],
                parameters={'num_qubits': res['num_qubits'], 'channel_noise_prob': float(p.get('noise_prob', 0.05)), 'eve_intercept_prob': float(p.get('eve_prob', 1.0))},
                metrics={'qber_pct': eve_sc['qber_pct'], 'sifted_length': eve_sc['sifted_length'], 'final_secret_key_bits': eve_sc['final_secret_key_bits']},
                assumptions=[res['scientific_distinction']],
            )
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
