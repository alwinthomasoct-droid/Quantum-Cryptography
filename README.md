# Quantum Secure Communication Lab

An interactive Django-based scientific learning platform, 3D digital twin laboratory, QKD protocol simulator, and secure messaging demonstration.

## Features
- **Full-Screen 3D Cover Page**: Three.js holographic quantum chamber modeled after Reference Image 02 (`ref_02_holo_lab.jpg`), with mouse parallax, ambient synth toggle, and smooth transition into `/lab/`.
- **7-Module Progressive Curriculum (`/learn/`)**: Teaches quantum cryptography from zero using analogies, where analogies break down, KaTeX equations, symbol tables, worked numerical examples, interactive twins, and graded quizzes.
- **13 Interactive Digital Twins (`/digital-twins/`)**: Connected directly to Python calculations with Start/Pause/Step/Reset controls and component hover descriptions.
- **Protocol Lab (`/protocols/`)**: Learn Mode + Experiment Mode for **BB84** (full sifting, error estimation, block-parity reconciliation, SHA-256 privacy amplification), **B92** (conclusive vs inconclusive detection), and **E91** (singlet correlation & CHSH $S$ Bell violation test).
- **Security, QRNG & QBER Analytics**: Side-by-side Ideal vs Noise vs Intercept-Resend Eve, simulated $|+\rangle \to Z$ QRNG vs weak classical LCG PRNG with NIST-style Frequency & Runs tests, and multi-trial QBER sweep charts with complete scientific interpretations.
- **Trusted-Node Network Lab (`/network/`)**: Rotatable 3D isometric Alice–Charlie–Bob relay cutaway modeled after Reference Image 03 (`ref_03_isometric_network.jpg`), with dynamic node/route controls and trust-assumption warnings.
- **Secure Communication Centre (`/secure-comm/`)**: HKDF-SHA256 key derivation from privacy-amplified QKD keys + AES-256-GCM authenticated encryption & decryption.
- **Context-Aware AI Tutor & Voice Integration (`/assistant/`)**: Server-side Gemini API integration (configured via `.env`, never exposed to client) with verified curriculum fallback, Web Speech TTS (Play/Pause/Stop/Speed), Speech Recognition microphone input, and Voice Navigation commands.
- **Experiment Reports (`/reports/`)**: SQLite/PostgreSQL experiment ledger storing seeds, software version, and assumptions, with side-by-side comparison, CSV export, and ReportLab PDF export.

## Windows PowerShell Setup & Run Instructions

1. **Open PowerShell and navigate to the project directory**:
   ```powershell
   cd C:\Users\jmkar.000\.gemini\antigravity\scratch\quantum_secure_lab
   ```
2. **Activate the virtual environment** (already created with dependencies installed, or create fresh with `python -m venv .venv` and `pip install -r requirements.txt`):
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
3. **Configure environment variables** (optional: add your `GEMINI_API_KEY` inside `.env` — copied from `.env.example`):
   ```powershell
   Copy-Item .env.example .env -ErrorAction SilentlyContinue
   ```
4. **Apply database migrations**:
   ```powershell
   .\.venv\Scripts\python.exe manage.py migrate
   ```
5. **Run the automated test suite**:
   ```powershell
   .\.venv\Scripts\python.exe manage.py test
   ```
6. **Start the local development server**:
   ```powershell
   .\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
   ```
7. **Open in your browser**:
   Visit `http://127.0.0.1:8000/` for the Cover Page, or `http://127.0.0.1:8000/lab/` for the Main Lab Control Hub.

## Scientific Accuracy & Simulation Limitations
- All quantum simulations execute in pure Python/NumPy (`simulation_engine/`) and model idealized quantum optics equations (Born rule, Malus's law, singlet correlations).
- Software QRNG demonstrates Born-rule modeling backed by OS/PCG64 entropy, not a physical quantum hardware RNG.
- Ideal BB84 assumes single-photon sources and an authenticated classical channel; low QBER alone does not guarantee absolute security without classical authentication and finite-key privacy amplification.
