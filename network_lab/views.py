"""Trusted-Node QKD Network Lab views (modeled after Reference Image 03 isometric relay)."""
import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from reports.views import log_experiment
from simulation_engine.trusted_network import (
    DEFAULT_LINKS,
    DEFAULT_NODES,
    simulate_trusted_network_relay,
)


def network_lab_home(request):
    initial = simulate_trusted_network_relay(seed=101)
    return render(request, 'network_lab/home.html', {
        'page_title': 'Trusted-Node Network Lab',
        'nav_active': 'network',
        'page_context': 'Trusted-Node QKD Relay Network Topology & Key Forwarding Lab',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Network Lab', 'url': '/network/'},
        ],
        'initial_nodes_json': json.dumps(DEFAULT_NODES),
        'initial_links_json': json.dumps(DEFAULT_LINKS),
        'initial_sim_json': json.dumps(initial),
    })


@require_POST
def api_network_simulate(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        nodes = p.get('nodes') or DEFAULT_NODES
        links = p.get('links') or DEFAULT_LINKS
        source = p.get('source', 'Alice')
        target = p.get('target', 'Bob')
        qubits_per_hop = int(p.get('qubits_per_hop', 96))
        seed = int(p['seed']) if p.get('seed') not in (None, '', 'null') else None

        res = simulate_trusted_network_relay(
            nodes=nodes,
            links=links,
            source=source,
            target=target,
            qubits_per_hop=qubits_per_hop,
            seed=seed,
        )
        if p.get('save_record') and res.get('hops'):
            avg_qber = sum(h['qber_pct'] for h in res['hops']) / len(res['hops'])
            log_experiment(
                protocol='NETWORK',
                title=f"Trusted Relay Route: {' → '.join(res.get('route', []))}",
                seed=res.get('seed', 0),
                parameters={'num_qubits': qubits_per_hop, 'route': res.get('route', [])},
                metrics={'qber_pct': round(avg_qber, 2), 'sifted_length': sum(h['sifted_bits'] for h in res['hops'])},
                assumptions=[res.get('trust_warning', '')],
            )
        return JsonResponse(res)
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
