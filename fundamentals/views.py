"""Views & interactive quantum-math APIs for the 7-Module Quantum Learning Centre."""
import json
import math
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from simulation_engine.quantum_math import (
    basis_eigenstates,
    bloch_coordinates,
    demonstrate_no_cloning_disturbance,
    measure_state_in_basis,
    polarization_measurement_probabilities,
    qubit_statevector,
)
from .lessons_data import MODULES, MODULE_MAP
from .models import QuizAttempt


def curriculum_index(request):
    completed = request.session.get('completed_modules', [])
    return render(request, 'fundamentals/index.html', {
        'page_title': 'Quantum Fundamentals — Zero to QKD',
        'nav_active': 'learn',
        'page_context': '7-Module Progressive Quantum Cryptography Curriculum',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Learn Quantum', 'url': '/learn/'},
        ],
        'modules': MODULES,
        'completed': completed,
    })


def lesson_detail(request, slug: str):
    mod = MODULE_MAP.get(slug)
    if not mod:
        raise Http404("Lesson module not found")
    completed = request.session.get('completed_modules', [])
    next_mod = MODULE_MAP.get(mod['next_slug']) if mod['next_slug'] else None
    return render(request, 'fundamentals/lesson.html', {
        'page_title': f"Module {mod['number']}: {mod['title']}",
        'nav_active': 'learn',
        'page_context': f"Learning Module {mod['number']}: {mod['title']}",
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'Learn Quantum', 'url': '/learn/'},
            {'label': mod['short_title'], 'url': f"/learn/module/{mod['slug']}/"},
        ],
        'module': mod,
        'next_module': next_mod,
        'is_completed': slug in completed,
        'all_modules': MODULES,
    })


@require_GET
def api_bloch_state(request):
    theta_deg = float(request.GET.get('theta', 60.0))
    phi_deg = float(request.GET.get('phi', 0.0))
    data = bloch_coordinates(math.radians(theta_deg), math.radians(phi_deg))
    data['theta_deg'] = theta_deg
    data['phi_deg'] = phi_deg
    return JsonResponse(data)


@require_GET
def api_measure_state(request):
    prep = request.GET.get('prep', '0')
    basis = request.GET.get('basis', 'Z')
    shots = max(1, min(int(request.GET.get('shots', 1)), 500))

    prep_map = {
        '0': ('Z', 0),
        '1': ('Z', 1),
        '+': ('X', 0),
        '-': ('X', 1),
        '+i': ('Y', 0),
        '-i': ('Y', 1),
    }
    p_basis, p_bit = prep_map.get(prep, ('Z', 0))
    e0, e1 = basis_eigenstates(p_basis)
    state = e0 if p_bit == 0 else e1

    c0 = 0
    c1 = 0
    last = None
    for _ in range(shots):
        last = measure_state_in_basis(state, basis)
        if last['outcome'] == 0:
            c0 += 1
        else:
            c1 += 1

    return JsonResponse({
        'prep': prep,
        'basis': basis,
        'shots': shots,
        'count_0': c0,
        'count_1': c1,
        'theoretical_prob_0': last['prob_0'] if last else 0.5,
        'theoretical_prob_1': last['prob_1'] if last else 0.5,
        'last_outcome': last['outcome'] if last else 0,
    })


@require_GET
def api_polarization(request):
    prep_deg = float(request.GET.get('prep_angle', 45.0))
    analyzer_deg = float(request.GET.get('analyzer_angle', 0.0))
    return JsonResponse(polarization_measurement_probabilities(prep_deg, analyzer_deg))


@require_GET
def api_no_cloning(request):
    prep_basis = request.GET.get('basis', 'X')
    prep_bit = int(request.GET.get('bit', 0))
    trials = max(10, min(int(request.GET.get('trials', 100)), 1000))
    return JsonResponse(demonstrate_no_cloning_disturbance(prep_basis=prep_basis, prep_bit=prep_bit, trials=trials))


@require_POST
def api_quiz_submit(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
        slug = payload.get('slug', '')
        answers = payload.get('answers', {})
        mod = MODULE_MAP.get(slug)
        if not mod:
            return JsonResponse({'error': 'Invalid module'}, status=404)

        results = []
        score = 0
        for q in mod['quiz']:
            chosen = answers.get(q['id'])
            correct = (chosen is not None and int(chosen) == q['answer_index'])
            if correct:
                score += 1
            results.append({
                'id': q['id'],
                'correct': correct,
                'correct_index': q['answer_index'],
                'explanation': q['explanation'],
            })

        passed = (score == len(mod['quiz']))
        completed = request.session.get('completed_modules', [])
        if not isinstance(completed, list):
            completed = []
        if passed and slug not in completed:
            completed.append(slug)
            request.session['completed_modules'] = completed
            request.session.modified = True

        if not request.session.session_key:
            request.session.create()
        QuizAttempt.objects.update_or_create(
            session_key=request.session.session_key,
            module_slug=slug,
            defaults={'score': score, 'total_questions': len(mod['quiz'])},
        )

        return JsonResponse({
            'score': score,
            'total': len(mod['quiz']),
            'passed': passed,
            'results': results,
            'completed_count': len(completed),
        })
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=400)
