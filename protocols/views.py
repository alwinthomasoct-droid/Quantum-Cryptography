"""Protocol Lab views and live JSON simulation APIs for BB84, B92, and E91."""
import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from reports.views import log_experiment
from simulation_engine.b92 import run_b92
from simulation_engine.bb84 import run_bb84
from simulation_engine.e91 import run_e91


def protocols_comparison(request):
    return render(request, 'protocols/comparison.html', {
        'page_title': 'Protocol Lab & Comparison (BB84 vs B92 vs E91)',
        'nav_active': 'protocols',
        'page_context': 'QKD Protocol Comparison Dashboard — BB84, B92, and E91',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Protocol Lab', 'url': '/protocols/'},
        ],
    })


def bb84_lab(request):
    initial = run_bb84(num_qubits=32, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=42)
    return render(request, 'protocols/bb84.html', {
        'page_title': 'BB84 Protocol Laboratory',
        'nav_active': 'protocols',
        'page_context': 'BB84 Protocol Lab (Learn Mode + Live Experiment Simulation)',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Protocol Lab', 'url': '/protocols/'},
            {'label': 'BB84', 'url': '/protocols/bb84/'},
        ],
        'initial_json': json.dumps(initial),
    })


def b92_lab(request):
    initial = run_b92(num_qubits=48, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=77)
    return render(request, 'protocols/b92.html', {
        'page_title': 'B92 Protocol Laboratory',
        'nav_active': 'protocols',
        'page_context': 'B92 Two-State Protocol Lab (Learn Mode + Live Experiment Simulation)',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Protocol Lab', 'url': '/protocols/'},
            {'label': 'B92', 'url': '/protocols/b92/'},
        ],
        'initial_json': json.dumps(initial),
    })


def e91_lab(request):
    initial = run_e91(num_pairs=400, eve_intercept_prob=0.0, channel_noise_prob=0.0, seed=314)
    return render(request, 'protocols/e91.html', {
        'page_title': 'E91 Entanglement Protocol Laboratory',
        'nav_active': 'protocols',
        'page_context': 'E91 Entanglement & CHSH Bell Inequality Lab',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Protocol Lab', 'url': '/protocols/'},
            {'label': 'E91', 'url': '/protocols/e91/'},
        ],
        'initial_json': json.dumps(initial),
    })


def _parse_seed(val):
    return int(val) if val not in (None, '', 'null') else None


@require_POST
def api_run_bb84(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        res = run_bb84(
            num_qubits=int(p.get('num_qubits', 64)),
            eve_intercept_prob=float(p.get('eve_intercept_prob', 0.0)),
            channel_noise_prob=float(p.get('channel_noise_prob', 0.0)),
            sample_fraction=float(p.get('sample_fraction', 0.25)),
            seed=_parse_seed(p.get('seed')),
        )
        if p.get('save_record'):
            rec = log_experiment(
                protocol='BB84',
                title=p.get('title') or f"BB84 ({res['parameters']['num_qubits']} qubits, Eve={res['parameters']['eve_intercept_prob']:.2f})",
                seed=res['seed'],
                parameters=res['parameters'],
                metrics=res['metrics'],
                assumptions=res['assumptions'],
            )
            res['saved_record_id'] = rec.id
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)


@require_POST
def api_run_b92(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        res = run_b92(
            num_qubits=int(p.get('num_qubits', 80)),
            eve_intercept_prob=float(p.get('eve_intercept_prob', 0.0)),
            channel_noise_prob=float(p.get('channel_noise_prob', 0.0)),
            seed=_parse_seed(p.get('seed')),
        )
        if p.get('save_record'):
            rec = log_experiment(
                protocol='B92',
                title=p.get('title') or f"B92 ({res['parameters']['num_qubits']} qubits)",
                seed=res['seed'],
                parameters=res['parameters'],
                metrics=res['metrics'],
                assumptions=res['assumptions'],
            )
            res['saved_record_id'] = rec.id
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)


@require_POST
def api_run_e91(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        res = run_e91(
            num_pairs=int(p.get('num_pairs', 400)),
            eve_intercept_prob=float(p.get('eve_intercept_prob', 0.0)),
            channel_noise_prob=float(p.get('channel_noise_prob', 0.0)),
            seed=_parse_seed(p.get('seed')),
        )
        if p.get('save_record'):
            rec = log_experiment(
                protocol='E91',
                title=p.get('title') or f"E91 ({res['parameters']['num_pairs']} pairs, S={res['metrics']['chsh_s']})",
                seed=res['seed'],
                parameters=res['parameters'],
                metrics=res['metrics'],
                assumptions=res['assumptions'],
            )
            res['saved_record_id'] = rec.id
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
