"""Core views: Dedicated Full-Screen Cover Page, Main Lab Hub, and Architecture Docs."""
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET
from reports.models import ExperimentRecord


def cover_page(request):
    """
    Dedicated full-screen animated cover experience.
    Does NOT render main application underneath it.
    """
    return render(request, 'core/cover.html', {
        'page_title': 'Enter the Lab — Quantum Secure Communication Lab',
    })


def home_hub(request):
    """Main Quantum Secure Communication Lab Control Hub (inspired by Ref 01 & Ref 02)."""
    recent_experiments = ExperimentRecord.objects.order_by('-created_at')[:5]
    total_experiments = ExperimentRecord.objects.count()
    return render(request, 'core/home.html', {
        'page_title': 'Lab Control Hub',
        'nav_active': 'home',
        'page_context': 'Main Lab Control Hub — Quantum Secure Communication Overview',
        'breadcrumbs': [{'label': 'Home', 'url': '/lab/'}],
        'recent_experiments': recent_experiments,
        'total_experiments': total_experiments,
    })


def architecture_diagrams(request):
    """Interactive System Architecture, Protocol Flows, and Reference Image Mapping."""
    return render(request, 'core/architecture.html', {
        'page_title': 'Architecture & Protocol Diagrams',
        'nav_active': 'reports',
        'page_context': 'System Architecture, Protocol Flow Diagrams, and Reference Visual Mapping',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Architecture & Flows', 'url': '/architecture/'},
        ],
    })


def intrino_showcase(request):
    """How Quantum Digital Learning Twins directly promote Intrino's Digital Twin & XR business."""
    return render(request, 'core/intrino.html', {
        'page_title': 'Intrino Digital Twin Showcase & Industry Value',
        'nav_active': 'home',
        'page_context': 'Intrino Digital Twin Commercial Promotion, Product Demos & Quantum-Safe Twin Value',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Intrino Showcase', 'url': '/intrino/'},
        ],
    })


@require_GET
def session_progress_api(request):
    completed = request.session.get('completed_modules', [])
    return JsonResponse({
        'completed_modules': completed,
        'completed_count': len(completed),
    })
