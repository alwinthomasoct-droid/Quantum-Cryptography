"""
Context-Aware AI Quantum Teaching Assistant Backend.
Reads GEMINI_API_KEY strictly from Django settings (never exposed to browser).
Provides graceful, scientifically accurate domain fallback if API key is absent or rate-limited.
"""
import json
import requests
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from .models import AssistantTurn

BUILTIN_TOPIC_GUIDE = {
    "bb84": (
        "BB84 (Bennett & Brassard, 1984) uses four polarization states across two conjugate bases: "
        "Rectilinear + (|0⟩=0°, |1⟩=90°) and Diagonal × (|+⟩=45°, |−⟩=135°). "
        "Alice and Bob keep only bits where their bases match (~50%), then sacrifice a random sample to compute QBER. "
        "If an eavesdropper Eve performs intercept-resend on every qubit, she picks the wrong basis 50% of the time and causes "
        "a 50% error on Bob's matched qubits, producing an expected QBER of 25% — well above the ~11% Shor-Preskill abort limit."
    ),
    "b92": (
        "B92 (Bennett, 1992) simplifies BB84 to just TWO non-orthogonal states: bit 0 → |0⟩ and bit 1 → |+⟩. "
        "Bob measures randomly in Z or X. Only orthogonal outcomes (|1⟩ in Z proves Alice sent |+⟩; |−⟩ in X proves Alice sent |0⟩) "
        "are conclusive (~25% of runs). All other clicks are inconclusive and discarded."
    ),
    "e91": (
        "E91 (Ekert, 1991) distributes entangled singlet pairs |Ψ⁻⟩ = (|01⟩−|10⟩)/√2 to Alice and Bob. "
        "Matched measurement angles yield anti-correlated key bits, while mismatched angles compute the CHSH Bell parameter S. "
        "Quantum entanglement achieves S ≈ 2√2 ≈ 2.828 (> 2). Any intercept-resend eavesdropper collapses entanglement and drops |S| ≤ 2."
    ),
    "superposition": (
        "A qubit state |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩ is a coherent linear combination of basis states, NOT classical ignorance. "
        "The relative phase φ does not alter Z-basis probabilities |α|² and |β|², but governs interference when measured in the X or Y basis."
    ),
    "qber": (
        "QBER (Quantum Bit Error Rate) = N_errors / N_sample. Even a low QBER requires error reconciliation and privacy amplification "
        "(using the Shor-Preskill bound 1 − 2·H₂(QBER)) plus an authenticated classical channel. Above ~11% in ideal BB84, no positive secret key rate remains."
    ),
    "qrng": (
        "True hardware QRNGs measure quantum phenomena such as photon polarization or vacuum fluctuations. "
        "Our software QRNG module simulates measuring |+⟩ in the Z-basis backed by OS/PCG64 entropy and contrasts it against a weak classical LCG PRNG "
        "using NIST-style Monobit Frequency and Runs tests."
    ),
    "network": (
        "Because single photons attenuate exponentially in fiber, long-distance QKD today often uses Trusted Relay Nodes (like Charlie between Alice and Bob). "
        "Each physical link establishes a local QKD key, and the trusted node XOR-forwards the end-to-end session key. Every intermediate trusted node must be physically secured."
    ),
    "aes": (
        "QKD establishes shared keys; it does not encrypt bulk data directly. After sifting, reconciliation, and privacy amplification, "
        "HKDF-SHA256 derives a 256-bit key for AES-256-GCM authenticated encryption with a fresh 96-bit nonce (IV)."
    ),
    "intrino": (
        "This Quantum Digital Learning Twin promotes Intrino Robotics & Technologies by turning complex hardware and security workflows "
        "into 28 unique, physics-backed 3D browser demos. It combines structured concept articleship (ELI10 -> Analogy -> 3-tier depth), "
        "live Python solving ability, interactive storytelling (Alice, Bob, Eve, Charlie), context-aware AI prompting & voice integration, "
        "and real business cases (smart-building trusted-node twins, telecom QKD planning, and zero-hardware B2B sales showrooms)."
    ),
}


def _offline_tutor_reply(question: str, page_context: str) -> str:
    q = (question + " " + page_context).lower()
    matched = []
    if "b92" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["b92"])
    if "e91" in q or "chsh" in q or "bell" in q or "entangle" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["e91"])
    if "bb84" in q or "eavesdrop" in q or "eve" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["bb84"])
    if "superposition" in q or "bloch" in q or "qubit" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["superposition"])
    if "qber" in q or "graph" in q or "error" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["qber"])
    if "qrng" in q or "random" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["qrng"])
    if "network" in q or "trusted" in q or "charlie" in q or "relay" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["network"])
    if "aes" in q or "encrypt" in q or "hkdf" in q or "secure comm" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["aes"])
    if "intrino" in q or "business" in q or "novel" in q or "story" in q or "article" in q or "promot" in q:
        matched.append(BUILTIN_TOPIC_GUIDE["intrino"])

    if not matched:
        matched.append(
            f"You are currently exploring: {page_context or 'Quantum Secure Communication Lab'}. "
            + BUILTIN_TOPIC_GUIDE["bb84"]
        )

    return (
        "\n\n".join(matched[:2])
        + "\n\n[Tutor Note: Live Gemini API is currently unconfigured in .env (GEMINI_API_KEY), so this response is served by the built-in verified quantum curriculum tutor.]"
    )


def _call_gemini_api(question: str, page_context: str, history: list[dict]) -> tuple[str, bool]:
    api_key = getattr(settings, "GEMINI_API_KEY", "").strip()
    model = getattr(settings, "GEMINI_MODEL", "gemini-2.5-flash").strip()
    if not api_key:
        return _offline_tutor_reply(question, page_context), False

    system_instruction = (
        "You are the Quantum Secure Communication Lab AI Teaching Assistant. "
        "Explain quantum physics, QKD protocols (BB84, B92, E91), QBER, QRNG, trusted-node networks, and AES-256-GCM clearly "
        "for both absolute beginners (using analogies first) and technical learners (defining every symbol in equations). "
        "Never invent quantum mechanics, never confuse classical probability with quantum superposition, and always prioritize "
        f"the user's current page context: '{page_context}'."
    )

    contents = []
    for turn in history[-6:]:
        contents.append({"role": "user", "parts": [{"text": turn["user_message"]}]})
        contents.append({"role": "model", "parts": [{"text": turn["assistant_reply"]}]})
    contents.append({"role": "user", "parts": [{"text": f"[Context: {page_context}]\n\n{question}"}]})

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    try:
        resp = requests.post(
            url,
            headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
            json={
                "system_instruction": {"parts": [{"text": system_instruction}]},
                "contents": contents,
                "generationConfig": {"temperature": 0.4, "maxOutputTokens": 700},
            },
            timeout=20,
        )
        if resp.status_code == 429:
            return (
                "The live AI service is temporarily rate-limited. Here is a verified curriculum explanation instead:\n\n"
                + _offline_tutor_reply(question, page_context),
                False,
            )
        resp.raise_for_status()
        data = resp.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        return text, True
    except Exception:
        return _offline_tutor_reply(question, page_context), False


def assistant_page(request):
    if not request.session.session_key:
        request.session.create()
    turns = AssistantTurn.objects.filter(session_key=request.session.session_key)[:30]
    return render(request, 'ai_assistant/home.html', {
        'page_title': 'AI Quantum Teaching Assistant',
        'nav_active': 'assistant',
        'page_context': 'AI Quantum Teaching Assistant & Voice Lab Tutor',
        'breadcrumbs': [
            {'label': 'Home', 'url': '/lab/'},
            {'label': 'AI Assistant', 'url': '/assistant/'},
        ],
        'history_turns': turns,
        'gemini_configured': bool(getattr(settings, 'GEMINI_API_KEY', '').strip()),
    })


@require_POST
def api_chat(request):
    try:
        p = json.loads(request.body.decode('utf-8'))
        question = (p.get('message') or '').strip()
        page_context = (p.get('page_context') or 'General Lab').strip()[:200]
        if not question:
            return JsonResponse({'error': 'Please enter or speak a question.'}, status=400)

        if not request.session.session_key:
            request.session.create()
        skey = request.session.session_key

        recent = list(
            AssistantTurn.objects.filter(session_key=skey).order_by('-created_at')[:6].values('user_message', 'assistant_reply')
        )
        recent.reverse()

        reply, used_live = _call_gemini_api(question, page_context, recent)

        AssistantTurn.objects.create(
            session_key=skey,
            page_context=page_context,
            user_message=question,
            assistant_reply=reply,
            used_live_llm=used_live,
        )
        return JsonResponse({
            'reply': reply,
            'used_live_llm': used_live,
            'page_context': page_context,
        })
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=500)


@require_GET
def api_history(request):
    if not request.session.session_key:
        return JsonResponse({'turns': []})
    turns = list(
        AssistantTurn.objects.filter(session_key=request.session.session_key)
        .order_by('-created_at')[:15]
        .values('page_context', 'user_message', 'assistant_reply', 'used_live_llm', 'created_at')
    )
    turns.reverse()
    return JsonResponse({'turns': turns})
