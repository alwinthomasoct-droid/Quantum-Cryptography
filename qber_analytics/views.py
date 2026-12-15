"""QBER Analytics Centre views and multi-trial sweep API."""
import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from reports.views import log_experiment
from simulation_engine.qber_analytics import run_qber_analytics


def qber_home(request):
    initial = run_qber_analytics(num_qubits=96, trials_per_point=6, channel_noise=0.02, seed=909)
    return render(request, 'qber_analytics/home.html', {
        'page_title': 'QBER Analytics Centre',
        'nav_active': 'qber',
        'page_context': 'Quantum Bit Error Rate (QBER) Statistical Analytics & Scientific Graph Interpretation',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'QBER Analytics', 'url': '/qber-analytics/'},
        ],
        'initial_json': json.dumps(initial),
    })


@require_POST
def api_qber_analyze(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        res = run_qber_analytics(
            num_qubits=int(p.get('num_qubits', 96)),
            trials_per_point=int(p.get('trials_per_point', 6)),
            channel_noise=float(p.get('channel_noise', 0.02)),
            seed=int(p['seed']) if p.get('seed') not in (None, '', 'null') else None,
        )
        if p.get('save_record'):
            log_experiment(
                protocol='QBER_SWEEP',
                title=f"QBER Multi-Trial Sweep (qubits={res['parameters']['num_qubits']}, trials={res['parameters']['trials_per_point']})",
                seed=res['seed'],
                parameters=res['parameters'],
                metrics={'qber_pct': res['eve_sweep']['y_qber_mean_pct'][-1], 'sifted_length': res['parameters']['num_qubits'] // 2},
                assumptions=["Averaged across multiple Monte Carlo BB84 runs per sweep coordinate."],
            )
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
