"""
Global navigation, breadcrumbs, progress indicators, and contextual next-step engine.
"""

LEARNING_PATH = [
    {"slug": "why-secure-comm", "title": "1. Why Secure Communication?", "url": "/learn/module/why-secure-comm/"},
    {"slug": "bits-and-qubits", "title": "2. Classical Bits & Qubits", "url": "/learn/module/bits-and-qubits/"},
    {"slug": "superposition", "title": "3. Superposition", "url": "/learn/module/superposition/"},
    {"slug": "quantum-measurement", "title": "4. Quantum Measurement", "url": "/learn/module/quantum-measurement/"},
    {"slug": "polarization", "title": "5. Quantum Polarization", "url": "/learn/module/polarization/"},
    {"slug": "uncertainty-no-cloning", "title": "6. Uncertainty & No-Cloning", "url": "/learn/module/uncertainty-no-cloning/"},
    {"slug": "intro-to-qkd", "title": "7. Introduction to QKD", "url": "/learn/module/intro-to-qkd/"},
]

NAV_ITEMS = [
    {"key": "home", "label": "Home", "url": "/lab/", "icon": "home", "children": [
        {"title": "Lab Control Hub", "url": "/lab/"},
        {"title": "Intrino Digital Twin Value", "url": "/intrino/"},
        {"title": "System Architecture", "url": "/architecture/"},
    ]},
    {
        "key": "learn",
        "label": "Learn Quantum",
        "url": "/learn/",
        "icon": "book",
        "children": LEARNING_PATH,
    },
    {
        "key": "twins",
        "label": "Digital Twin Lab",
        "url": "/digital-twins/",
        "icon": "cube",
        "children": [
            {"title": "All 13 Digital Twins", "url": "/digital-twins/"},
            {"title": "01. Complete QKD System", "url": "/digital-twins/01-complete-qkd/"},
            {"title": "02. Qubit Bloch Lab", "url": "/digital-twins/02-qubit-bloch/"},
            {"title": "03. Photon Polarization", "url": "/digital-twins/03-polarization/"},
            {"title": "05. BB84 3D System", "url": "/digital-twins/05-bb84/"},
            {"title": "07. E91 Entanglement", "url": "/digital-twins/07-e91/"},
            {"title": "12. Trusted-Node Network", "url": "/digital-twins/12-trusted-network/"},
        ],
    },
    {
        "key": "protocols",
        "label": "Protocol Lab",
        "url": "/protocols/",
        "icon": "layers",
        "children": [
            {"title": "Protocol Overview & Comparison", "url": "/protocols/"},
            {"title": "BB84 Protocol Lab", "url": "/protocols/bb84/"},
            {"title": "B92 Protocol Lab", "url": "/protocols/b92/"},
            {"title": "E91 Entanglement Lab", "url": "/protocols/e91/"},
        ],
    },
    {"key": "security", "label": "Security Lab", "url": "/security/", "icon": "shield"},
    {"key": "qrng", "label": "QRNG Lab", "url": "/qrng/", "icon": "cpu"},
    {"key": "qber", "label": "QBER Analytics", "url": "/qber-analytics/", "icon": "activity"},
    {"key": "secure_comm", "label": "Secure Comm", "url": "/secure-comm/", "icon": "lock"},
    {"key": "network", "label": "Network Lab", "url": "/network/", "icon": "share-2"},
    {"key": "reports", "label": "Research & Reports", "url": "/reports/", "icon": "file-text"},
    {"key": "assistant", "label": "AI Assistant", "url": "/assistant/", "icon": "sparkles"},
]


def lab_navigation_context(request):
    """Provide consistent navigation, session progress, and next-step guidance across all templates."""
    completed = request.session.get("completed_modules", [])
    if not isinstance(completed, list):
        completed = []
    total_modules = len(LEARNING_PATH)
    completed_count = len([m for m in LEARNING_PATH if m["slug"] in completed])
    progress_pct = int(round((completed_count / total_modules) * 100)) if total_modules else 0

    next_module = next((m for m in LEARNING_PATH if m["slug"] not in completed), None)
    if next_module is None:
        next_step = {"title": "Run BB84 Protocol Experiments", "url": "/protocols/bb84/"}
    else:
        next_step = {"title": f"Continue: {next_module['title']}", "url": next_module["url"]}

    return {
        "nav_items": NAV_ITEMS,
        "learning_path": LEARNING_PATH,
        "completed_modules": completed,
        "completed_count": completed_count,
        "total_modules": total_modules,
        "progress_pct": progress_pct,
        "recommended_next": next_step,
        "active_path": request.path,
    }
