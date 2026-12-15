"""Research & Experiment Reports views, CSV/PDF export, and comparison."""
import csv
import io
import json
from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET, require_POST
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .models import ExperimentRecord, SampleConfiguration

DEFAULT_SAMPLES = [
    {
        "name": "Ideal BB84 Baseline (128 qubits)",
        "protocol": "BB84",
        "description": "Noiseless channel with zero eavesdropping; expects ~0% QBER and ~50% sifting yield.",
        "parameters_json": {"num_qubits": 128, "eve_intercept_prob": 0.0, "channel_noise_prob": 0.0, "seed": 42},
    },
    {
        "name": "BB84 Under Full Intercept-Resend Eve",
        "protocol": "BB84",
        "description": "100% Intercept-Resend attack; expects ~25% QBER, triggering abort (>11% Shor-Preskill bound).",
        "parameters_json": {"num_qubits": 128, "eve_intercept_prob": 1.0, "channel_noise_prob": 0.0, "seed": 108},
    },
    {
        "name": "B92 Two-State Ideal Run",
        "protocol": "B92",
        "description": "Non-orthogonal |0> and |+> states; expects ~25% conclusive yield and 0% QBER.",
        "parameters_json": {"num_qubits": 160, "eve_intercept_prob": 0.0, "channel_noise_prob": 0.0, "seed": 77},
    },
    {
        "name": "E91 Singlet Bell Violation Test",
        "protocol": "E91",
        "description": "600 entangled pairs with zero eavesdropping; expects CHSH |S| > 2 (near 2.828).",
        "parameters_json": {"num_pairs": 600, "eve_intercept_prob": 0.0, "channel_noise_prob": 0.0, "seed": 314},
    },
]


def _ensure_default_samples():
    if SampleConfiguration.objects.count() == 0:
        for item in DEFAULT_SAMPLES:
            SampleConfiguration.objects.create(**item)


def log_experiment(
    protocol: str,
    title: str,
    seed: int,
    parameters: dict,
    metrics: dict,
    assumptions: list | None = None,
    notes: str = "",
) -> ExperimentRecord:
    """Persist a simulation run without storing raw secret keys or user plaintext."""
    num_qubits = int(parameters.get("num_qubits") or parameters.get("num_pairs") or parameters.get("num_bits") or 64)
    noise_prob = float(parameters.get("channel_noise_prob") or parameters.get("channel_noise") or 0.0)
    eve_prob = float(parameters.get("eve_intercept_prob") or parameters.get("eve_prob") or 0.0)
    sifted_length = int(metrics.get("sifted_length") or metrics.get("conclusive_count") or metrics.get("sifted_key_length") or 0)
    qber_pct = float(metrics.get("qber_full_sifted_pct") or metrics.get("qber_pct") or 0.0)
    final_key_bits = int(metrics.get("final_secret_key_bits") or 0)
    chsh_s = metrics.get("chsh_s")

    return ExperimentRecord.objects.create(
        protocol=protocol,
        title=title[:160],
        seed=int(seed),
        engine_version=getattr(settings, "SIMULATION_ENGINE_VERSION", "1.0.0"),
        num_qubits=num_qubits,
        noise_prob=noise_prob,
        eve_prob=eve_prob,
        sifted_length=sifted_length,
        qber_pct=qber_pct,
        final_key_bits=final_key_bits,
        chsh_s=float(chsh_s) if chsh_s is not None else None,
        parameters_json=parameters,
        metrics_json=metrics,
        assumptions_json=assumptions or [],
        notes=notes,
    )


def reports_dashboard(request):
    _ensure_default_samples()
    protocol_filter = request.GET.get("protocol", "").strip().upper()
    records = ExperimentRecord.objects.all()
    if protocol_filter:
        records = records.filter(protocol=protocol_filter)

    samples = list(SampleConfiguration.objects.all())
    for s in samples:
        s.json_str = json.dumps(s.parameters_json)
    return render(request, 'reports/dashboard.html', {
        'page_title': 'Research & Experiment Reports',
        'nav_active': 'reports',
        'page_context': 'Experiment Tracking, Reproducibility Logs, CSV/PDF Exports & Sample Configurations',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Research & Reports', 'url': '/reports/'},
        ],
        'records': records[:100],
        'samples': samples,
        'protocol_filter': protocol_filter,
        'protocol_choices': ExperimentRecord.PROTOCOL_CHOICES,
    })


def compare_experiments(request):
    ids = request.GET.getlist('ids')
    selected = []
    if len(ids) >= 2:
        selected = list(ExperimentRecord.objects.filter(id__in=ids[:4]))
    else:
        selected = list(ExperimentRecord.objects.all()[:2])

    return render(request, 'reports/compare.html', {
        'page_title': 'Compare Experiments',
        'nav_active': 'reports',
        'page_context': 'Side-by-Side Scientific Experiment Comparison',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Research & Reports', 'url': '/reports/'},
            {'label': 'Compare', 'url': '/reports/compare/'},
        ],
        'selected_records': selected,
        'all_records': ExperimentRecord.objects.all()[:50],
    })


@require_GET
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="quantum_lab_experiments.csv"'
    writer = csv.writer(response)
    writer.writerow([
        'ID', 'Protocol', 'Title', 'Seed', 'Engine Version',
        'Qubits/Pairs', 'Noise Prob', 'Eve Prob', 'Sifted Length',
        'QBER (%)', 'Final Key Bits', 'CHSH S', 'Created At'
    ])
    for rec in ExperimentRecord.objects.all():
        writer.writerow([
            rec.id, rec.protocol, rec.title, rec.seed, rec.engine_version,
            rec.num_qubits, rec.noise_prob, rec.eve_prob, rec.sifted_length,
            rec.qber_pct, rec.final_key_bits, rec.chsh_s if rec.chsh_s is not None else '',
            rec.created_at.isoformat(),
        ])
    return response


@require_GET
def export_pdf(request, record_id: int):
    rec = get_object_or_404(ExperimentRecord, pk=record_id)
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, title=f"Quantum Lab Report #{rec.id}")
    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Quantum Secure Communication Lab — Technical Experiment Report", styles['Title']),
        Spacer(1, 12),
        Paragraph(f"<b>Report ID:</b> #{rec.id} &nbsp;&nbsp; <b>Protocol:</b> {rec.protocol}", styles['Normal']),
        Paragraph(f"<b>Experiment Title:</b> {rec.title}", styles['Normal']),
        Paragraph(f"<b>Timestamp (UTC):</b> {rec.created_at.strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']),
        Paragraph(f"<b>Reproducibility Seed:</b> {rec.seed} &nbsp;&nbsp; <b>Engine Version:</b> {rec.engine_version}", styles['Normal']),
        Spacer(1, 14),
    ]

    data = [
        ['Parameter / Metric', 'Value'],
        ['Qubits / Pairs / Bits', str(rec.num_qubits)],
        ['Channel Noise Probability', f"{rec.noise_prob:.4f}"],
        ['Eve Interception Probability', f"{rec.eve_prob:.4f}"],
        ['Sifted / Conclusive Length', str(rec.sifted_length)],
        ['Measured QBER (%)', f"{rec.qber_pct:.2f}%"],
        ['Final Secret Key Bits', str(rec.final_key_bits)],
    ]
    if rec.chsh_s is not None:
        data.append(['CHSH Correlation S', f"{rec.chsh_s:.4f}"])

    table = Table(data, colWidths=[220, 240])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0f172a')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 16))
    elements.append(Paragraph("<b>Simulation Assumptions & Limitations</b>", styles['Heading3']))
    for item in (rec.assumptions_json or ["Standard idealized software QKD simulation model."]):
        elements.append(Paragraph(f"• {item}", styles['Normal']))

    doc.build(elements)
    buf.seek(0)
    resp = HttpResponse(buf.getvalue(), content_type='application/pdf')
    resp['Content-Disposition'] = f'attachment; filename="qslab_report_{rec.id}.pdf"'
    return resp


@require_POST
def save_experiment_api(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
        rec = log_experiment(
            protocol=payload.get('protocol', 'BB84'),
            title=payload.get('title', 'Saved Lab Experiment'),
            seed=int(payload.get('seed', 0)),
            parameters=payload.get('parameters', {}),
            metrics=payload.get('metrics', {}),
            assumptions=payload.get('assumptions', []),
            notes=payload.get('notes', ''),
        )
        return JsonResponse({'saved': True, 'id': rec.id})
    except Exception as exc:
        return JsonResponse({'saved': False, 'error': str(exc)}, status=400)


@require_GET
def load_sample_configs_api(request):
    _ensure_default_samples()
    data = [
        {
            'id': s.id,
            'name': s.name,
            'protocol': s.protocol,
            'description': s.description,
            'parameters': s.parameters_json,
        }
        for s in SampleConfiguration.objects.all()
    ]
    return JsonResponse({'samples': data})
