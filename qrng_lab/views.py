"""Quantum Random Number Generator (QRNG) Laboratory views."""
import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from reports.views import log_experiment
from simulation_engine.qrng import run_qrng_experiment


def qrng_home(request):
    initial = run_qrng_experiment(num_bits=256, seed=2026)
    return render(request, 'qrng_lab/home.html', {
        'page_title': 'QRNG Laboratory',
        'nav_active': 'qrng',
        'page_context': 'Quantum Random Number Generator (QRNG) & Statistical Testing Lab',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'QRNG Lab', 'url': '/qrng/'},
        ],
        'initial_json': json.dumps(initial),
    })


@require_POST
def api_qrng_generate(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        num_bits = int(p.get('num_bits', 256))
        seed = int(p['seed']) if p.get('seed') not in (None, '', 'null') else None
        res = run_qrng_experiment(num_bits=num_bits, seed=seed)
        if p.get('save_record'):
            log_experiment(
                protocol='QRNG',
                title=f"QRNG Statistical Test ({res['num_bits']} bits)",
                seed=res['seed'],
                parameters={'num_bits': res['num_bits']},
                metrics={
                    'qber_pct': 0.0,
                    'sifted_length': res['num_bits'],
                    'final_secret_key_bits': res['num_bits'],
                    'quantum_entropy': res['quantum_model']['shannon_entropy'],
                    'quantum_runs_p': res['quantum_model']['runs_test']['p_value'],
                },
                assumptions=[res['scientific_caveat']],
            )
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
