"""
Registry of all 13 interactive, uniquely animated 3D Digital Twins in the Laboratory.
Each twin provides comprehensive, progressive-depth explanations modeled so any common
reader can understand from zero through expert physics:
  - Recap & Storytelling Arc
  - Explain Like I'm 10 (ELI10)
  - Everyday Analogy + Where the Analogy Breaks Down
  - Part-by-Part "What Am I Looking At?" 3D Visual Guide
  - Guided Interactive Solving Mission
  - 3-Tier Depth (Plain English -> Numbers & Rules -> Expert Formulation)
  - Symbol Passport, Worked Numerical Walkthrough, Myth vs. Fact, Pencil Challenge
  - Real Business Case & Solving Ability
"""

DIGITAL_TWINS = [
    {
        "num": "01",
        "slug": "01-complete-qkd",
        "title": "Complete Quantum Communication System",
        "subtitle": "Dual-channel architecture: Upper Quantum Fiber (photons) + Lower Authenticated Classical Bus",
        "mode": "complete_qkd",
        "ref_image": "ref_02_holo_lab.jpg",
        "recap": "In everyday internet apps, a secret key has to cross public wires where a hacker can copy it silently. Here you see the entire two-cable quantum solution working end-to-end.",
        "eli10": "Alice sends tiny fragile light flashes (photons) through the top glowing cyan tunnel, then chats with Bob over the bottom amber phone wire to check which flashes matched and whether anyone peeked—without ever reading the secret key out loud!",
        "analogy": "Imagine mailing locked mystery postcards along a fragile glass corridor (the quantum channel), then calling your friend on a verified telephone line (the classical channel) to ask 'Did you wear the + glasses or the × glasses for postcard #7?' Because you never say the secret color out loud—only which glasses you wore—nobody listening on the phone learns the key!",
        "analogy_limit": "Real postcards don't physically change when a mailman peeks at them with the wrong sunglasses. Single photons DO physically disturb and change state when an eavesdropper measures them in the wrong basis.",
        "what_am_i_looking_at": (
            "Left dark tower with glowing ORANGE cap = Alice's Quantum Transmitter. "
            "Right dark tower with glowing GREEN cap = Bob's Quantum Receiver. "
            "Top glowing CYAN hollow tube = Quantum Fiber carrying flying single-photon spheres. "
            "Bottom solid AMBER rail = Authenticated Classical Network carrying yellow basis-sifting and parity packets back and forth. "
            "Center RED spinning ring = Eve's optional wiretap probe (dim when Eve=0, bright spinning crimson when Eve>0, turning every downstream photon red to show quantum state disturbance). "
            "Orbiting data rings around Alice and Bob pulse faster as the key-distillation pipeline finishes."
        ),
        "story": (
            "Alice needs to send hospital records to Bob across a city fiber owned by strangers. A spy named Eve is hiding in a manhole midway along the cable. "
            "If Alice sent a normal digital key, Eve would copy it invisibly. Instead, Alice fires single photons down the upper cyan tube while talking to Bob on the lower amber wire. "
            "When Eve turns on her red probe ring, she breaks half the photons she touches—instantly tripping Bob's alarm bell before a single byte of real hospital data is ever encrypted."
        ),
        "mission": "First run with Eve = 0.0 and watch smooth cyan photons produce ~0% QBER. Then change Eve Interception Probability to 1.0, click 'Run Real Calculation', watch photons turn crimson at the center ring, and confirm QBER jumps past 11% and triggers ABORT!",
        "beginner_summary": "Observe the complete two-channel lifecycle: quantum photon transmission, classical basis sifting, QBER error checking, parity reconciliation, and privacy amplification.",
        "depth_simple": (
            "Many beginners think Quantum Key Distribution beams your actual video call or text message inside quantum light. It does NOT! "
            "Instead, Alice and Bob use fragile single photons purely as a physical 'tamper-evident coin toss' to grow an identical random secret padlock key. "
            "First, Alice sends photons one by one in random orientations. Second, Alice and Bob publicly compare which orientation rules they guessed (keeping ~50% that matched). "
            "Third, they sacrifice a small test sample of bits to check for errors (QBER). Only if the error rate is safe do they fix tiny typos and shrink the remaining bits into a rock-solid AES encryption key."
        ),
        "depth_intermediate": (
            "Statistically, Bob's independent basis choice (+ or ×) matches Alice's ~50% of the time—that is the Sifted Key. "
            "Next, Alice and Bob publicly reveal ~25% of those sifted bits to compute the Quantum Bit Error Rate: QBER = N_err / N_sample. "
            "If QBER > 11%, Eve could theoretically hold too much information, so the round immediately aborts and discards everything. "
            "If QBER ≤ 11%, Cascade/block-parity error reconciliation aligns any remaining mismatched bits (leaking L_parity bits publicly), and SHA-256 privacy amplification compresses the key according to the Shor-Preskill secret fraction."
        ),
        "depth_expert": (
            "Under the Shor-Preskill unconditional security proof for ideal BB84, the asymptotic secret key fraction per sifted bit is r ≥ 1 − 2 H₂(QBER), "
            "where H₂(p) = −p log₂ p − (1−p) log₂(1−p) is binary Shannon entropy. "
            "Notice that 1 − 2 H₂(p) crosses zero at p ≈ 0.1100 (11.00%), defining the maximum tolerable error threshold against coherent attacks. "
            "Practical deployments additionally require an unconditionally authenticated classical channel (typically seeded with a small pre-shared key using Wegman-Carter universal hash MACs) and decoy-state laser pulses to defeat Photon-Number Splitting (PNS) attacks."
        ),
        "math_latex": r"\text{QBER} = \frac{N_{\text{err}}}{N_{\text{sample}}}, \qquad L_{\text{final}} \approx \lfloor n_{\text{rec}}(1 - 2H_2(\text{QBER})) \rfloor - L_{\text{parity}}",
        "symbols": [
            {"sym": "N_err", "meaning": "Number of mismatched bits found when Alice and Bob compare their public check sample."},
            {"sym": "N_sample", "meaning": "Total sifted bits sacrificed publicly to test whether Eve disturbed the fiber."},
            {"sym": "H2(p)", "meaning": "Binary Shannon entropy measuring Eve's maximum possible information leakage."},
            {"sym": "n_rec", "meaning": "Length of the reconciled key after fixing channel typos."},
            {"sym": "L_parity", "meaning": "Parity check bits revealed publicly during error correction (must be subtracted!)."},
        ],
        "myth_vs_fact": (
            "Myth: QKD replaces AES encryption and sends your actual chat messages inside quantum photons.",
            "Fact: QKD only generates and refreshes symmetric secret keys; battle-tested classical AES-256-GCM still encrypts the high-speed application data."
        ),
        "worked_example": "Step 1: Alice sends 128 qubits → Step 2: ~64 bits survive basis sifting (50%) → Step 3: 16 bits are sacrificed for QBER check (0 errors → 0% QBER, safe!) → Step 4: Remaining 48 bits undergo parity reconciliation (0 parity leaked) → Step 5: Privacy amplification produces a 48-bit final secret key.",
        "pencil_challenge": (
            "If Alice sends 200 qubits in ideal BB84, roughly how many bits survive basis sifting BEFORE error sampling?",
            "About 100 bits (50%), because Alice and Bob independently pick between two bases (+ and ×) and match half the time."
        ),
        "real_business_case": "Telecom carriers, defense command links, and inter-datacenter banking backbones use dual-channel QKD appliances to continuously refresh AES-256 keys every few minutes against 'Harvest Now, Decrypt Later' fiber taps.",
        "solving_ability": "Computes full 5-stage BB84 key distillation in live Python (sifting, QBER sampling, block-parity reconciliation, SHA-256 privacy amplification) and verifies abort behavior when QBER exceeds 11%.",
        "components": [
            {
                "name": "Alice Transmitter Tower (Orange Cap)",
                "color": "#f97316",
                "desc": "Prepares single photons in random bit & basis states.",
                "role": "The sender station that picks random 0/1 bits and random +/× orientations.",
                "physics": "Weak coherent or single-photon optical source encoding |0⟩, |1⟩, |+⟩, |−⟩.",
                "animation": "Fires glowing cyan photon spheres down the upper tube while its orange beacon pulses.",
            },
            {
                "name": "Upper Quantum Tube (Cyan)",
                "color": "#00e5ff",
                "desc": "Optical waveguide carrying single-photon quantum states.",
                "role": "The fragile physical tunnel where peeking leaves permanent fingerprints.",
                "physics": "Single-mode optical fiber carrying non-orthogonal polarization/phase states.",
                "animation": "Translucent cyan waveguide guiding moving photons left-to-right.",
            },
            {
                "name": "Lower Classical Bus (Amber)",
                "color": "#f59e0b",
                "desc": "Authenticated public network exchanging basis choices and parity checks.",
                "role": "The ordinary verified internet wire used AFTER photons arrive to compare notes.",
                "physics": "Wegman-Carter authenticated public channel carrying sifting & Cascade parity.",
                "animation": "Amber cube packets shuttle back and forth between Alice and Bob.",
            },
            {
                "name": "Eve Probe Ring (Red)",
                "color": "#ef4444",
                "desc": "Optional intercept-resend unit disturbing mismatched photons.",
                "role": "The spy clamp—safe when dimmed, destructive when switched on.",
                "physics": "Intercept-resend attacker measuring in a random basis before re-preparing.",
                "animation": "Spins faster and lights bright crimson when Eve > 0, turning passing photons red.",
            },
            {
                "name": "Bob Receiver Tower (Emerald Cap)",
                "color": "#10b981",
                "desc": "Measures arriving photons and runs key distillation.",
                "role": "The receiver station that catches photons, counts errors, and distills the final key.",
                "physics": "Basis-switching single-photon avalanche diodes (SPADs) + classical post-processing.",
                "animation": "Emerald beacon flashes as photons arrive and key distillation completes.",
            },
        ],
    },
    {
        "num": "02",
        "slug": "02-qubit-bloch",
        "title": "Qubit Bloch Sphere Laboratory",
        "subtitle": "Interactive 3D Bloch vector, complex probability amplitudes α & β, and equatorial phase φ",
        "mode": "bloch_sphere",
        "ref_image": "ref_02_holo_lab.jpg",
        "recap": "In Twin 01 you saw photons carrying quantum states down a fiber. Now zoom inside ONE single qubit to see what a quantum state actually looks like geometrically.",
        "eli10": "A normal computer bit can only stand at the North Pole (0) or South Pole (1). A qubit is a glowing compass arrow that can point anywhere on the whole globe—and spinning it around the equator changes its hidden wave rhythm (phase)!",
        "analogy": "Think of a compass needle suspended inside a transparent crystal globe: latitude θ controls how strongly it leans toward 0 (North Pole) or 1 (South Pole), while longitude φ controls which direction around the equator it faces—just like turning around while standing on Earth's equator.",
        "analogy_limit": "A real globe arrow lets you read both latitude and longitude at once just by looking. With a real qubit, one measurement gives ONLY a single North or South (or East or West) answer—never the full continuous coordinates!",
        "what_am_i_looking_at": (
            "Translucent cyan wireframe globe = All possible pure single-qubit states. "
            "Vertical CYAN axis = Z-basis (North Pole dot = |0⟩, South Pole red dot = |1⟩). "
            "Horizontal GREEN axis = X-basis (|+⟩ and |−⟩). "
            "Depth AMBER axis = Y-basis (|+i⟩ and |−i⟩). "
            "Glowing CYAN 3D arrow from center = Your live qubit vector |ψ(θ, φ)⟩. "
            "VIOLET equatorial ring + glowing violet shadow dot = Shows where the arrow projects horizontally onto the interference plane, plus a golden latitude ring tracking θ!"
        ),
        "story": (
            "Many people believe a qubit in superposition is just 'secretly 0 or 1 in a closed box.' "
            "Rotate θ to 90° and watch the arrow land on the equator. When φ = 0° (|+⟩), a Z-detector sees 50/50. "
            "Now slide φ to 180° (|−⟩): the Z-probabilities stay 50/50, yet the arrow has flipped to the opposite side of the equator! That hidden direction φ is what makes quantum interference—and quantum cryptography—possible."
        ),
        "mission": "Drag Polar Angle θ to 90° (the equator), then sweep Azimuthal Phase φ from 0° to 180° and watch the violet equatorial dot swing to the opposite side while P(|0⟩) stays 50%!",
        "beginner_summary": "Drag polar angle θ and azimuthal phase φ to watch the 3D state vector move and verify that |α|² + |β|² always equals 1.",
        "depth_simple": (
            "When θ = 0°, the arrow points straight up at the North Pole: measuring Z gives 0 every single time (100%). "
            "When θ = 180°, the arrow points straight down at the South Pole: measuring Z gives 1 every single time (100%). "
            "Anywhere along the equator (θ = 90°), measuring Z gives 50% 0 and 50% 1—yet moving φ around the equator completely flips what happens if you measure sideways along X or Y!"
        ),
        "depth_intermediate": (
            "A general pure qubit is written |ψ(θ, φ)⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩, where α = cos(θ/2) and β = e^{iφ}sin(θ/2). "
            "Notice the half-angle θ/2! Because of θ/2, two states that are mathematically perpendicular (orthogonal, 90° in Hilbert space—like |0⟩ and |1⟩) sit 180° apart at opposite poles of the Bloch sphere. "
            "Similarly, |+⟩ (φ=0°) and |−⟩ (φ=180°) sit 180° apart across the equator."
        ),
        "depth_expert": (
            "The Bloch vector r = (x, y, z) = (sinθ cosφ, sinθ sinφ, cosθ) equals the expectation values (⟨σ_x⟩, ⟨σ_y⟩, ⟨σ_z⟩) of the Pauli matrices for density matrix ρ = ½(I + r·σ). "
            "Pure states satisfy |r| = 1 (surface of the sphere), while noisy/decohered mixed states shrink inside the interior (|r| < 1), reaching the maximally mixed center r = (0,0,0) when completely entangled with an environment or eavesdropper."
        ),
        "math_latex": r"|\psi(\theta,\phi)\rangle = \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle, \quad (x,y,z)=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)",
        "symbols": [
            {"sym": "θ", "meaning": "Polar tilt angle from the +Z North Pole (0° = |0⟩, 90° = equator, 180° = |1⟩)."},
            {"sym": "φ", "meaning": "Azimuthal phase angle spinning around the equator (0° to 360°)."},
            {"sym": "α, β", "meaning": "Complex probability amplitudes; squaring them gives P(0)=|α|² and P(1)=|β|²."},
            {"sym": "e^{iφ}", "meaning": "Unit complex phase factor causing wave interference along X and Y."},
        ],
        "myth_vs_fact": (
            "Myth: A qubit at the equator (|+⟩) is secretly 0 or 1 and we just forgot which.",
            "Fact: If it were a hidden classical coin, |+⟩ and |−⟩ would behave identically; instead, their opposite phase φ produces 100% vs 0% clicks in an X-basis measurement."
        ),
        "worked_example": "Set θ = 60°, φ = 0°: Half-angle θ/2 = 30°. So α = cos(30°) = 0.8660 → P(0) = 0.8660² = 0.75 (75%), and β = sin(30°) = 0.50 → P(1) = 0.50² = 0.25 (25%). Sum: 75% + 25% = 100%.",
        "pencil_challenge": (
            "Where on the Bloch sphere does |−⟩ = (|0⟩ − |1⟩)/√2 sit?",
            "On the equator at θ = 90°, φ = 180° (pointing along the negative X-axis, because e^{iπ} = −1)."
        ),
        "real_business_case": "Quantum algorithm engineers and optical-hardware calibration teams use Bloch sphere telemetry to visualize gate fidelity, phase drift in fiber links, and decoherence shrinking pure states toward the mixed center.",
        "solving_ability": "Computes live complex amplitudes (α, β), Bloch coordinates (x, y, z), Born probabilities, and normalization checks |α|² + |β|² = 1 in Python for any (θ, φ).",
        "components": [
            {
                "name": "3D Cyan State Arrow",
                "color": "#00e5ff",
                "desc": "Points to the active state |ψ(θ, φ)⟩.",
                "role": "Shows the exact direction of your qubit on the quantum globe.",
                "physics": "Unit Bloch vector r = (⟨X⟩, ⟨Y⟩, ⟨Z⟩) representing |ψ(θ,φ)⟩.",
                "animation": "Smoothly tilts and rotates in real time as you slide θ and φ.",
            },
            {
                "name": "Equatorial Phase Dot & Violet Ring",
                "color": "#a78bfa",
                "desc": "Tracks real-time projection onto the XY interference plane.",
                "role": "Reveals the hidden phase angle φ that Z-measurements cannot see.",
                "physics": "Projection (sinθ cosφ, sinθ sinφ, 0) onto the equatorial plane.",
                "animation": "Orbits around the violet equator while a vertical drop-line connects it to the arrow tip.",
            },
            {
                "name": "Golden Latitude Circle",
                "color": "#fbbf24",
                "desc": "Highlights the constant-probability ring for angle θ.",
                "role": "Every point on this golden ring has the exact same 0-vs-1 probability!",
                "physics": "Constant cos²(θ/2) level set showing global-phase / azimuthal Z invariance.",
                "animation": "Slides up and down the sphere and resizes dynamically with θ.",
            },
            {
                "name": "Z / X / Y Orthogonal Axes",
                "color": "#10b981",
                "desc": "Orthogonal measurement bases corresponding to Pauli observables.",
                "role": "The three perpendicular ways Bob can choose to ask the qubit a question.",
                "physics": "Eigenbases of Pauli operators σ_z, σ_x, and σ_y.",
                "animation": "Fixed reference triad with glowing North (|0⟩) and South (|1⟩) pole markers.",
            },
        ],
    },
    {
        "num": "03",
        "slug": "03-polarization",
        "title": "Photon Polarization Optical Bench",
        "subtitle": "Animated sinusoidal electromagnetic wave passing through a rotatable polarizer & beam splitter",
        "mode": "polarization",
        "ref_image": "ref_04_bb84_eavesdrop.jpg",
        "recap": "In Twin 02, a qubit was an abstract mathematical arrow on a sphere. Now see how physical light—a real photon—carries that qubit through optical glass!",
        "eli10": "Light wiggles side-to-side or up-and-down like shaking a jump rope. If your shaking rope lines up with the wooden slats of a picket fence, it slips cleanly through; if it hits crosswise, it bounces off into the side trap!",
        "analogy": "Polarized sunglasses block horizontal glare off a wet road because their microscopic slats only let vertical light waves pass. A single photon hitting a polarizing beam splitter acts like an indivisible marble hitting that slotted gate: it must choose ONE path completely.",
        "analogy_limit": "Classical sunlight dims smoothly to 50% brightness through a 45° filter. A single photon NEVER splits into two half-photons—100% of its energy clicks either the green straight detector or the amber side detector.",
        "what_am_i_looking_at": (
            "Left dark box = Laser emitter firing an oscillating CYAN sinusoidal electric-field wave tilted at angle α. "
            "Center CYAN slotted ring = Bob's rotatable Polarizing Beam Splitter (PBS) angled at β. "
            "Right GREEN cube = Aligned Detector (Bit 0) straight ahead. "
            "Upper AMBER cube = Orthogonal Deflected Detector (Bit 1) catching mismatched polarization. "
            "Moving glowing spheres after the ring = Individual quantized photon clicks showing whether Malus's law favors green (0) or amber (1)!"
        ),
        "story": (
            "In 1984, Charles Bennett and Gilles Brassard realized you don't need an exotic particle accelerator to build a quantum communicator—just polarized light! "
            "Alice twists her laser polarizer to 0°, 45°, 90°, or 135°. Bob twists his crystal analyzer to 0° or 45°. "
            "When they line up (Δθ = 0°), every photon hits green deterministically. When they are tilted 45° apart, physics flips a fair quantum coin!"
        ),
        "mission": "Set Prepared Angle α = 45° and Analyzer Angle β = 0° to see 50/50 splitting (cos²45° = 50%). Then align β to 45° and watch 100% of clicks lock straight into the green Aligned Detector!",
        "beginner_summary": "Tilt the incoming photon polarization α and rotate the analyzer β to observe deterministic alignment (0° difference) vs. 50/50 diagonal splitting (45° difference).",
        "depth_simple": (
            "Light is a transverse wave, meaning it vibrates perpendicular to its travel direction. "
            "When Alice's wave vibration angle α matches Bob's filter slot angle β, 100% of photons glide straight into the green detector. "
            "If Bob rotates his filter by 90°, 0% pass straight—100% deflect to the amber detector. At 45°, each single photon randomly picks green (50%) or amber (50%)."
        ),
        "depth_intermediate": (
            "Malus's Law predicts the exact click probabilities for any pair of angles (α, β): P_aligned = cos²(α − β) and P_orthogonal = sin²(α − β). "
            "Notice that at Δθ = 30°, cos²(30°) = (√3/2)² = 0.75 (75% green, 25% amber). "
            "In BB84, Alice uses + basis (0°, 90°) and × basis (45°, 135°), guaranteeing that matching bases give Δθ ∈ {0°, 90°} (100% certain) while mismatched bases always give Δθ = 45° (50/50 random)."
        ),
        "depth_expert": (
            "Linear polarization states span a 2D complex Hilbert space {|H⟩, |V⟩} with |ψ(α)⟩ = cos(α)|H⟩ + sin(α)|V⟩. "
            "Crucially, optical angle α maps to Bloch polar angle θ = 2α in the real XZ great circle: |H⟩ (0°) and |V⟩ (90°) are orthogonal in 2D space (90° apart) yet sit 180° apart on opposite poles of the Bloch sphere, while |D⟩ (45°) maps to |+⟩ (θ = 90°)."
        ),
        "math_latex": r"|\psi(\alpha)\rangle = \cos\alpha|H\rangle + \sin\alpha|V\rangle, \qquad P_{\text{aligned}} = \cos^2(\alpha - \beta)",
        "symbols": [
            {"sym": "α", "meaning": "Prepared linear polarization angle of Alice's photon (0°, 45°, 90°, 135°)."},
            {"sym": "β", "meaning": "Orientation angle of Bob's polarizing beam-splitter analyzer."},
            {"sym": "|H⟩, |V⟩", "meaning": "Horizontal (0°) and Vertical (90°) orthonormal polarization basis states."},
            {"sym": "Δθ", "meaning": "Angle mismatch |α − β| between photon wave and analyzer slots."},
        ],
        "myth_vs_fact": (
            "Myth: A single 45° photon splits into two half-photons at a 0° polarizer.",
            "Fact: Light energy is quantized in discrete packets—a single photon triggers EITHER the transmitted detector OR the reflected detector as one whole click."
        ),
        "worked_example": "Alice prepares α = 45° (↗). Bob sets β = 0° (Rectilinear). Δθ = 45° → cos²(45°) = (0.7071)² = 0.50 (50% green click, 50% amber click).",
        "pencil_challenge": (
            "What happens when Alice sends α = 0° (H) and Bob sets β = 90° (V)?",
            "Δθ = 90°, so cos²(90°) = 0% aligned and sin²(90°) = 100% orthogonal—every photon deflects cleanly into the amber Bit-1 detector!"
        ),
        "real_business_case": "Optical bench manufacturers, university physics labs, and telecom Pockels-cell polarizer calibration teams use virtual polarization twins to verify alignment and extinction ratios before deploying fragile optical hardware.",
        "solving_ability": "Solves Malus's law probabilities cos²(α − β) and sin²(α − β) live in Python and animates real-time electric field tilt and discrete single-photon routing.",
        "components": [
            {
                "name": "Laser Emitter & Sinusoidal Wave Beam",
                "color": "#38bdf8",
                "desc": "Shows the physical electric-field oscillation plane α.",
                "role": "Visualizes which way the light wave is vibrating before it hits the filter.",
                "physics": "Transverse electromagnetic wave oscillating along cos(α)Ĥ + sin(α)V̂.",
                "animation": "28 glowing wave beads ripple smoothly along the tilted polarization plane α.",
            },
            {
                "name": "Rotatable Slotted Polarizer Ring",
                "color": "#00e5ff",
                "desc": "Rotates interactively to Bob's analyzer angle β.",
                "role": "Acts like a slotted optical fence that only lets matching vibrations straight through.",
                "physics": "Polarizing Beam Splitter (PBS) projecting incoming states onto {β, β+90°}.",
                "animation": "Entire slotted ring physically rotates to match slider angle β.",
            },
            {
                "name": "Green (0) & Amber (1) Photon Detectors",
                "color": "#10b981",
                "desc": "Record aligned (0) vs orthogonal (1) single-photon clicks.",
                "role": "Proves that single photons arrive as whole clicks in one detector or the other.",
                "physics": "Dual single-photon counters registering projective outcomes.",
                "animation": "Discrete glowing photon packets route straight to Green or bounce up to Amber, pulsing the active detector.",
            },
        ],
    },
    {
        "num": "04",
        "slug": "04-measurement",
        "title": "Quantum Measurement & Collapse Chamber",
        "subtitle": "Stern-Gerlach basis splitter collapsing incoming states into discrete detector bells",
        "mode": "measurement",
        "ref_image": "ref_02_holo_lab.jpg",
        "recap": "In Twin 03 you rotated optical polarizers. Now generalize that idea to ANY quantum basis (Z, X, or Y) and see what 'wavefunction collapse' actually means!",
        "eli10": "Before you look, a spinning quantum marble can be in a blend of up and down. The instant it flies into the glowing purple prism, it MUST choose either the top cyan bell (0) or bottom amber bell (1)—and forgets its old direction!",
        "analogy": "Imagine asking a compass needle pointing strictly East: 'Hey, are you pointing North or South?' Forced to answer only North or South, a quantum compass randomly snaps onto North or South—and once it snaps, it completely forgets it ever pointed East.",
        "analogy_limit": "A classical metal compass doesn't physically snap to North just because you asked about its North-South component. A real qubit truly resets its state to the outcome |e_k⟩ you observed.",
        "what_am_i_looking_at": (
            "Left INDIGO emitter box = Prepares your chosen pure qubit state |ψ⟩ (e.g., |+⟩, |0⟩, |1⟩, |+i⟩). "
            "Center rotating VIOLET hexagonal prism = Bob's measurement apparatus set to Z, X, or Y basis. "
            "White incoming orb = Unmeasured coherent qubit flying into the prism. "
            "Forking upper CYAN path & lower AMBER path = The two mutually exclusive outcomes |e₀⟩ and |e₁⟩. "
            "Right CYAN Bell-0 & AMBER Bell-1 = Detector bells that physically pulse larger whenever a collapsed photon strikes them!"
        ),
        "story": (
            "Suppose Eve wants to cheat BB84 by taking 'just a tiny gentle peek' at Alice's flying photon without changing it. "
            "Inside this collapse chamber, you discover why she fails: quantum measurement is NOT passive reading—it is a forced projection. "
            "Whenever Eve's violet prism picks the wrong basis, she snaps Alice's state onto her prism's axis and erases the original state forever."
        ),
        "mission": "Prepare State |+⟩ and measure in Basis Z: click 'Run Real Calculation' several times and watch the photon randomly collapse 50% to Cyan Bell-0 and 50% to Amber Bell-1. Then switch Basis to X and watch it hit Bell-0 100% of the time!",
        "beginner_summary": "Choose any prepared state |ψ⟩ and measurement basis (Z, X, or Y) to trigger live projective collapse and observe Born probabilities.",
        "depth_simple": (
            "Measuring a qubit in the SAME basis it was prepared in (for example, |+⟩ in X, or |0⟩ in Z) is 100% predictable—one bell rings every single time. "
            "Measuring in an INCOMPATIBLE basis (like |+⟩ in Z, or |+i⟩ in X) forces a 50/50 random snap and permanently erases the original state."
        ),
        "depth_intermediate": (
            "Born's Rule tells us the exact probability of clicking Bell k ∈ {0, 1} when measuring |ψ⟩ in orthonormal basis {|e₀⟩, |e₁⟩}: "
            "P(k) = |⟨e_k|ψ⟩|². Immediately after detector k clicks, the quantum state collapses to |e_k⟩. "
            "Because it is now |e_k⟩, immediately running a second measurement in the exact same basis yields outcome k with probability |⟨e_k|e_k⟩|² = 1 (100%)."
        ),
        "depth_expert": (
            "Projective (von Neumann) measurements are modeled by orthogonal projection operators Π_k = |e_k⟩⟨e_k| obeying completeness ∑_k Π_k = I and idempotence Π_k² = Π_k. "
            "Because Pauli observables do not commute ([σ_z, σ_x] = 2iσ_y ≠ 0), no quantum state can simultaneously be a sharp eigenstate of both Z and X—the mathematical root of Heisenberg uncertainty and QKD eavesdropper disturbance."
        ),
        "math_latex": r"P(k) = |\langle e_k | \psi \rangle|^2, \qquad |\psi\rangle \xrightarrow{\text{meas } k} |e_k\rangle",
        "symbols": [
            {"sym": "|e_k⟩", "meaning": "Detector eigenstate corresponding to binary click outcome k ∈ {0, 1}."},
            {"sym": "⟨e_k|ψ⟩", "meaning": "Inner product (overlap amplitude) between detector axis and incoming state."},
            {"sym": "P(k)", "meaning": "Born probability of triggering Bell k."},
        ],
        "myth_vs_fact": (
            "Myth: Careful quantum sensors can peek at a single qubit gently without disturbing it.",
            "Fact: The information-disturbance theorem proves that any interaction extracting distinguishing information between non-orthogonal states MUST disturb them."
        ),
        "worked_example": "Measure |+⟩ = (|0⟩+|1⟩)/√2 in Z-basis {|0⟩, |1⟩}: overlap ⟨0|+⟩ = 1/√2, so P(0) = |1/√2|² = 0.50 (50% Cyan Bell-0, 50% Amber Bell-1). Measure |+⟩ in X-basis: ⟨+|+⟩ = 1, so P(0) = 1.00 (100% Cyan Bell-0).",
        "pencil_challenge": (
            "If Bob measures |+⟩ in Z and gets outcome 0, what does a SECOND Z-measurement immediately yield?",
            "Outcome 0 with 100% probability, because the first measurement collapsed the state from |+⟩ to |0⟩."
        ),
        "real_business_case": "Quantum sensor and photonic chip designers verify detector dark-count isolation and basis-projection contrast ratios using Born-rule collapse twins.",
        "solving_ability": "Computes exact complex inner products ⟨e_k|ψ⟩ and Born probabilities in Python for any combination of prepared state and Z/X/Y basis, then samples real collapse outcomes.",
        "components": [
            {
                "name": "Indigo State Emitter",
                "color": "#4f46e5",
                "desc": "Prepares the chosen pure state |ψ⟩.",
                "role": "Launches white unmeasured qubits toward the analyzer.",
                "physics": "Coherent state preparation in Z, X, or Y eigenbasis.",
                "animation": "Releases glowing white orbs along the entry waveguide.",
            },
            {
                "name": "Violet Rotating Basis Prism",
                "color": "#a78bfa",
                "desc": "Represents the chosen measurement basis orientation (Z, X, or Y).",
                "role": "The decision gate forcing the qubit to pick 0 or 1 along the selected axis.",
                "physics": "Stern-Gerlach / projective measurement operator Π_k = |e_k⟩⟨e_k|.",
                "animation": "Hexagonal wireframe prism rotates steadily as qubits pass through its core.",
            },
            {
                "name": "Cyan Bell 0 & Amber Bell 1",
                "color": "#00e5ff",
                "desc": "Upper and lower detector channels scaling up on click.",
                "role": "Shows which definite classical bit (0 or 1) the collapsed photon chose.",
                "physics": "Discrete orthogonal detector eigenstates |e₀⟩ and |e₁⟩.",
                "animation": "Winning bell physically swells and glows bright when the photon strikes it.",
            },
        ],
    },
    {
        "num": "05",
        "slug": "05-bb84",
        "title": "BB84 3-Zone Optical Waveguide",
        "subtitle": "Modeled on Reference 04: Alice's 4-state turret → Eve's diamond prism → Bob's receiver",
        "mode": "bb84",
        "ref_image": "ref_04_bb84_eavesdrop.jpg",
        "recap": "You now understand qubits, polarization, and collapse. Twin 05 combines all three into BB84—the world's first and most famous Quantum Key Distribution protocol (Bennett & Brassard, 1984).",
        "eli10": "Alice shoots glowing arrows pointing up (↑), down (↓), or slanted (↗ ↘) through a cyan tunnel. If sneaky Eve places her diamond crystal in the middle, she bends some arrows the wrong way—and when Alice and Bob compare notes later, they catch her mistakes immediately!",
        "analogy": "Think of Alice dropping four kinds of shaped sticks (+ upright/flat, or × slanted left/right) down a mail chute. Bob holds up either a + slot or a × slot at the bottom. Afterward they announce which slot shape they used—keeping only matching guesses and checking a sample for bent sticks!",
        "analogy_limit": "In a wooden chute, a spy could gently inspect a stick with a mirror and put it back unchanged. Quantum photons obey the No-Cloning Theorem, so Eve CANNOT copy an unknown photon without risking a wrong-basis measurement.",
        "what_am_i_looking_at": (
            "Modeled directly after Reference Diagram 04: "
            "Left aperture plate = Alice's 4-state polarizer turret firing spinning white polarization sticks (0° ↑, 90° ↓, 45° ↗, 135° ↘) into the glowing CYAN waveguide tube. "
            "Center wireframe OCTAHEDRON = Eve's Intercept-Resend Prism (calm dim purple when Eve=0; blazing spinning RED when Eve>0). "
            "Notice how CYAN photons passing through an active red Eve prism turn CRIMSON RED and tilt onto corrupted angles! "
            "Right aperture plate = Bob's receiver collecting photons for basis sifting and QBER calculation."
        ),
        "story": (
            "In 1984, physicist Charles Bennett and cryptographer Gilles Brassard sketched BB84 on a napkin—a way to turn quantum uncertainty from a headache into a security alarm. "
            "Watch the cyan photons stream from Alice's turret: as long as Eve stays away, Bob's matching-basis measurements agree 100%. "
            "The moment Eve lowers her red octahedron into the beam, she guesses wrong half the time—and those wrong guesses scar 25% of Bob's key!"
        ),
        "mission": "Set Qubits = 64 and Eve = 0.0: verify QBER is 0% and key generation succeeds. Now set Eve = 1.0: watch the center prism ignite red, turn downstream photons crimson, and push QBER to ~25% (Protocol ABORTED).",
        "beginner_summary": "Adjust qubit count, Eve interception probability, and noise to watch live BB84 sifting and error detection.",
        "depth_simple": (
            "Alice encodes bit 0 as ↑ (0°) or ↗ (45°), and bit 1 as ↓ (90°) or ↘ (135°). Bob randomly picks + or × for each incoming photon. "
            "Later over a verified classical line, they throw away every round where their basis symbols (+ vs ×) didn't match (~50% discarded). "
            "If Eve tapped the fiber, she had to guess + or × BEFORE Bob announced his basis—scrambling half the photons she intercepted."
        ),
        "depth_intermediate": (
            "Why does 100% Intercept-Resend cause 25% QBER? Break it into two coin flips: "
            "(1) Eve guesses the wrong basis relative to Alice 50% (1/2) of the time, collapsing the photon onto the orthogonal basis. "
            "(2) When Bob later measures in Alice's true basis, that collapsed photon gives the WRONG bit 50% (1/2) of the time. "
            "Multiply them: (1/2) × (1/2) = 1/4 = 25% error rate! For partial interception p_eve, expected QBER = 0.25 × p_eve."
        ),
        "depth_expert": (
            "Full BB84 execution spans 8 stages: (1) PRNG/QRNG bit & basis selection, (2) polarization encoding, (3) quantum channel + optional Eve/depolarizing noise, "
            "(4) Bob measurement, (5) classical basis sifting, (6) random subset QBER estimation against the 11% Shor-Preskill bound, "
            "(7) interactive block-parity / Cascade error reconciliation tracking leaked bits L_parity, and (8) Toeplitz/SHA-256 privacy amplification."
        ),
        "math_latex": r"\text{QBER}_{\text{Eve}} = \frac{1}{2} \times \frac{1}{2} \times p_{\text{eve}} = 0.25\,p_{\text{eve}}",
        "symbols": [
            {"sym": "+", "meaning": "Rectilinear basis Z: 0° (|0⟩ ↑) for bit 0, 90° (|1⟩ ↓) for bit 1."},
            {"sym": "×", "meaning": "Diagonal basis X: 45° (|+⟩ ↗) for bit 0, 135° (|−⟩ ↘) for bit 1."},
            {"sym": "p_eve", "meaning": "Fraction of photons intercepted and re-sent by Eve (0.0 to 1.0)."},
        ],
        "myth_vs_fact": (
            "Myth: QBER = 0% by itself proves nobody can ever hack the BB84 system.",
            "Fact: Security requires BOTH low QBER AND an authenticated classical channel so Eve cannot impersonate Bob to Alice and Alice to Bob during sifting."
        ),
        "worked_example": "With p_eve = 1.0 (100% interception) and 64 qubits: ~32 bits survive basis sifting → ~8 errors occur → QBER ≈ 25% > 11% limit → Session safely aborts before any AES key is used.",
        "pencil_challenge": (
            "Why does Eve's attack fail even if she guesses Bob's basis right 50% of the time?",
            "Because Eve has to measure BEFORE Alice and Bob announce bases! Half the time her basis disagrees with Alice's, destroying the original state before Bob ever sees it."
        ),
        "real_business_case": "Metropolitan fiber QKD networks (ID Quantique, Toshiba, QNu Labs) run BB84 variants over dark optical fiber to protect banking clearinghouses, data-center replication, and defense links.",
        "solving_ability": "Simulates photon-by-photon BB84 trajectories in Python, drives real polarization angles (0°/45°/90°/135°) onto the 3D sticks, and computes exact sifted/reconciled/amplified key yields.",
        "components": [
            {
                "name": "Polarized Photon Sticks (↑ ↓ ↗ ↘)",
                "color": "#38bdf8",
                "desc": "Rotating white sticks showing 0°, 45°, 90°, 135° angles.",
                "role": "Physically displays the exact polarization angle of each flying photon from Python.",
                "physics": "Four non-orthogonal BB84 polarization states across Z and X conjugate bases.",
                "animation": "Glide down the cyan optical tunnel tilted to their simulated angles.",
            },
            {
                "name": "Eve Diamond Interceptor",
                "color": "#ef4444",
                "desc": "Spins red when intercepting, collapsing passing photons.",
                "role": "Shows the exact midpoint where eavesdropping disturbs quantum states.",
                "physics": "Projective measurement + re-preparation causing 0.25·p_eve sifted bit errors.",
                "animation": "Rotates slowly in violet when inactive; flashes bright spinning crimson when Eve > 0.",
            },
            {
                "name": "Bob Receiver Aperture",
                "color": "#10b981",
                "desc": "Captures photons for basis sifting and QBER check.",
                "role": "Collects arriving photons and feeds Bob's measurement table.",
                "physics": "Random Z/X basis selector + single-photon detection.",
                "animation": "Anchors the right waveguide termination with status HUD telemetry.",
            },
        ],
    },
    {
        "num": "06",
        "slug": "06-b92",
        "title": "B92 Two-State Y-Junction Discriminator",
        "subtitle": "Non-orthogonal |0⟩ and |+⟩ beams separating conclusive clicks (25%) from inconclusive discards (75%)",
        "mode": "b92",
        "ref_image": "ref_04_bb84_eavesdrop.jpg",
        "recap": "BB84 needed 4 different photon states (|0⟩, |1⟩, |+⟩, |−⟩). In 1992, Charles Bennett asked: can we cut the hardware complexity in HALF and use just TWO states?",
        "eli10": "Instead of 4 arrow angles, Alice only uses 2 (straight up or 45° slanted). Most of the time Bob can't tell which one arrived, so he drops those fuzzy 75% clicks into a grey trash funnel and keeps ONLY the ~25% super-certain emerald clicks!",
        "analogy": "Imagine two overlapping colored flashlights—pure blue and greenish-blue. 75% of the time a photon passes in a way that could have come from either flashlight, so you throw it in the discard bin. 25% of the time a detector clicks that ONLY ONE specific flashlight could ever trigger—giving you 100% certainty!",
        "analogy_limit": "In classical flashlights you can measure brightness to tell them apart. With single photons, B92 relies on Unambiguous State Discrimination (USD), where wrong-basis measurements eliminate one possibility completely.",
        "what_am_i_looking_at": (
            "Left AMBER emitter box = Alice firing ONLY two non-orthogonal states (0° |0⟩ for bit 0, 45° |+⟩ for bit 1). "
            "Center spinning AMBER ring = Bob's random Z/X basis filter gate. "
            "Y-Junction split after the gate: "
            "Top branch leading to EMERALD cube (Key Vault) = The ~25% CONCLUSIVE orthogonal clicks (|1⟩ proves |+⟩; |−⟩ proves |0⟩). "
            "Bottom branch dropping into GREY wireframe funnel (Discard Bin) = The ~75% INCONCLUSIVE detections safely thrown away!"
        ),
        "story": (
            "Eight years after BB84, Bennett proved that you don't even need four quantum states to detect a spy—just two non-orthogonal states whose wavefunctions overlap! "
            "Watch the amber packets enter the ring: three out of four drop quietly into the grey discard funnel, while one bright emerald packet shoots up into Bob's Key Vault. "
            "If Eve tries to intercept and copy those photons, she cannot distinguish |0⟩ from |+⟩ cleanly either—and her wrong guesses bleed errors straight into the emerald vault!"
        ),
        "mission": "Run B92 with 64 qubits and Eve = 0.0: verify that the conclusive rate stays near 25% (1 in 4) and QBER is 0%. Then increase Eve to 1.0 and inspect how errors appear inside the conclusive bits!",
        "beginner_summary": "Compare B92's two-state hardware simplicity against BB84's four-state higher key rate.",
        "depth_simple": (
            "Alice sends |0⟩ for bit 0 and |+⟩ for bit 1. Notice these two states are only 45° apart optically (non-orthogonal), so no machine can tell them apart 100% of the time. "
            "Bob randomly chooses Z or X: if he measures Z and sees |1⟩, it could NEVER have been |0⟩—so Alice definitely sent |+⟩ (bit 1)! "
            "If he measures X and sees |−⟩, it could NEVER have been |+⟩—so Alice definitely sent |0⟩ (bit 0)! Every |0⟩ and |+⟩ click is ambiguous and tossed out."
        ),
        "depth_intermediate": (
            "Because ⟨0|+⟩ = 1/√2, the probability of a wrong-basis measurement (50% of runs) yielding the forbidden orthogonal state is |⟨1|+⟩|² = 1/2 (and |⟨−|0⟩|² = 1/2). "
            "Multiplying gives P(conclusive) = 0.5 × 0.5 = 0.25 (25%), exactly half of BB84's 50% raw sifting rate. "
            "Notice Bob doesn't even have to tell Alice which basis he picked—only WHICH round indices were conclusive!"
        ),
        "depth_expert": (
            "B92 exemplifies Unambiguous State Discrimination (USD), bounded by the Ivanovic-Dieks-Peres limit P_USD ≤ 1 − |⟨ψ₀|ψ₁⟩|. "
            "For angle separation θ between two states, P_opt = 1 − cosθ. A subtle security caveat in real fiber: because 75% of events are legitimately discarded, "
            "an attacker on a lossy link could run an unambiguous state discrimination + selective suppression attack unless Bob audits channel loss rates strictly."
        ),
        "math_latex": r"|\langle 0 | + \rangle|^2 = \frac{1}{2}, \qquad P(\text{conclusive}) = \frac{1}{2}\cdot\frac{1}{2} = \frac{1}{4}",
        "symbols": [
            {"sym": "|0⟩, |+⟩", "meaning": "The two non-orthogonal states prepared by Alice (bit 0 and bit 1)."},
            {"sym": "|1⟩, |−⟩", "meaning": "Orthogonal conclusive detections proving bit 1 or bit 0 respectively."},
            {"sym": "⟨0|+⟩", "meaning": "Quantum overlap (1/√2) that makes cloning or perfect separation impossible."},
        ],
        "myth_vs_fact": (
            "Myth: B92 is strictly better than BB84 because it uses only 2 states instead of 4.",
            "Fact: B92 simplifies transmitter optics (2 lasers instead of 4), but cuts raw key efficiency in half (25% vs 50%) and requires strict loss monitoring."
        ),
        "worked_example": "Send 160 qubits in ideal B92 → ~80 happen to be measured in the opposite basis → ~40 (~25%) trigger orthogonal conclusive clicks (|1⟩ or |−⟩) → ~120 (~75%) are discarded → 0% QBER.",
        "pencil_challenge": (
            "If Bob chooses the Z-basis and detects |0⟩, why is that outcome inconclusive?",
            "Because BOTH Alice's |0⟩ (100% chance) AND Alice's |+⟩ (50% chance) can produce |0⟩ when measured in Z!"
        ),
        "real_business_case": "Low-SWaP (Size, Weight, and Power) satellite cubesats and compact free-space optical terminals favor minimal two-state B92/simplified transmitters when payload mass forbids four independent laser diodes.",
        "solving_ability": "Runs live B92 state discrimination in Python, separating conclusive orthogonal events from inconclusive discards and reporting live conclusive rate vs. the theoretical 25% bound.",
        "components": [
            {
                "name": "Amber 2-State Emitter & Filter Ring",
                "color": "#f59e0b",
                "desc": "Represents Bob's random Z or X measurement choice.",
                "role": "Fires only |0⟩ and |+⟩ states into Bob's rotating Z/X discriminator.",
                "physics": "Two-state non-orthogonal encoding with overlap |⟨0|+⟩|² = 1/2.",
                "animation": "Amber ring spins continuously while amber photons travel into the Y-split.",
            },
            {
                "name": "Emerald Key Vault (Top Branch)",
                "color": "#10b981",
                "desc": "Stores ~25% unambiguous orthogonal detections.",
                "role": "Collects ONLY the 1-in-4 clicks where Bob is 100% mathematically certain of Alice's bit.",
                "physics": "Orthogonal projections onto |1⟩ (proving |+⟩) or |−⟩ (proving |0⟩).",
                "animation": "25% of packets turn bright emerald and climb into the top Key Vault.",
            },
            {
                "name": "Wireframe Discard Funnel (Bottom Branch)",
                "color": "#64748b",
                "desc": "Collects ~75% ambiguous detections safely discarded.",
                "role": "Safely disposes of every ambiguous |0⟩ or |+⟩ click so no false guesses enter the key.",
                "physics": "Inconclusive USD outcomes preserving zero-error ideal operation.",
                "animation": "75% of packets turn slate grey and drop into the lower funnel.",
            },
        ],
    },
    {
        "num": "07",
        "slug": "07-e91",
        "title": "E91 Crystal Entanglement & Bell Test Lab",
        "subtitle": "Central singlet crystal emitting twin photons linked by an entanglement filament to 3-angle stations",
        "mode": "e91",
        "ref_image": "ref_02_holo_lab.jpg",
        "recap": "In BB84 and B92, Alice had to send quantum states directly to Bob. In 1991, Artur Ekert discovered a wild twist: what if NOBODY sends the key—a central crystal spawns twin entangled photons instead?",
        "eli10": "A glowing diamond crystal in the middle shoots twin magic photons in opposite directions, connected by an invisible purple thread. Whenever Alice and Bob check matching angles, their results always land opposite; if Eve peeks on the way, the purple thread snaps red and Bell's scoreboard catches her!",
        "analogy": "Imagine a factory firing pairs of sealed boxes—one containing a left glove, one a right glove—to Alice and Bob. Classical gloves always had a hidden label inside before leaving the factory. Quantum entangled twins behave stronger than ANY pre-written label could ever allow, and the CHSH score S > 2 proves nobody opened or pre-rigged the boxes!",
        "analogy_limit": "Entanglement does NOT let Alice send instant faster-than-light secret messages to Bob! Alice's individual results look completely random (50/50); the magical correlation only appears when Alice and Bob compare logs over an ordinary phone line.",
        "what_am_i_looking_at": (
            "Center VIOLET/CYAN octahedral crystal = BBO parametric down-conversion source creating entangled singlet |Ψ⁻⟩ photon pairs. "
            "Left CYAN spinning torus ring = Alice's 3-angle polarization station (0°, 22.5°, 45°). "
            "Right EMERALD spinning torus ring = Bob's 3-angle polarization station (22.5°, 45°, 67.5°). "
            "Two flying orbs linked by a shimmering PURPLE filament = Counter-propagating entangled twins! "
            "Watch what happens when Eve > 0 or CHSH S drops ≤ 2: the purple entanglement filament SNAPS to broken dim RED, proving local realism / eavesdropping broke quantum correlation!"
        ),
        "story": (
            "What if you don't even trust the laser source sitting between Alice and Bob? Artur Ekert proved in 1991 that Alice and Bob don't have to trust the source at all! "
            "Even if an adversary owned the crystal factory, if Alice and Bob measure mismatched angles and observe the CHSH Bell score S > 2 (near 2.828), "
            "quantum physics guarantees the twins were genuinely entangled and un-intercepted. The moment Eve intercepts a photon, entanglement collapses and S falls below 2!"
        ),
        "mission": "Run with 128 qubits (512 pairs) and Eve = 0.0: confirm the purple entanglement thread stays glowing and CHSH S ≈ 2.7–2.9 (> 2.0, Bell Violated!). Then set Eve = 1.0 and watch S collapse ≤ 2.0 and the thread snap red!",
        "beginner_summary": "Run Monte Carlo singlet pairs to verify quantum CHSH Bell violation (S ≈ 2.828 > 2) and watch S collapse below 2 under Eve.",
        "depth_simple": (
            "Alice randomly picks one of three angles (0°, 22.5°, 45°) and Bob randomly picks from (22.5°, 45°, 67.5°). "
            "When they happen to pick the SAME angle (22.5°/22.5° or 45°/45°), their outcomes are always opposite (+1 vs −1), so Bob flips his bit to build the secret key. "
            "All the OTHER mismatched angle pairs aren't wasted—they feed Bell's CHSH scoreboard S to prove nobody tapped the link!"
        ),
        "depth_intermediate": (
            "For singlet state |Ψ⁻⟩ = (|01⟩ − |10⟩)/√2, the correlation between Alice's angle θ_A and Bob's angle θ_B follows E(θ_A, θ_B) = −cos(2(θ_A − θ_B)). "
            "At the optimal CHSH angles (a₁=0°, a₃=45°, b₁=22.5°, b₃=67.5°), the parameter S = |E(a₁,b₁) − E(a₁,b₃) + E(a₃,b₁) + E(a₃,b₃)| reaches 2√2 ≈ 2.8284. "
            "Any classical hidden-variable strategy or intercept-resend Eve is mathematically trapped at |S| ≤ 2.0."
        ),
        "depth_expert": (
            "Bell-CHSH violation S > 2 rules out all local hidden-variable models (Bell's Theorem, 1964) and certifies monogamy of entanglement: "
            "the closer S approaches Tsirelson's bound 2√2, the lower Eve's maximum Holevo information χ(E:A) becomes—forming the conceptual foundation of modern Device-Independent QKD (DI-QKD)."
        ),
        "math_latex": r"|\Psi^-\rangle = \frac{|01\rangle - |10\rangle}{\sqrt{2}}, \qquad S = |E(a_1,b_1) - E(a_1,b_3) + E(a_3,b_1) + E(a_3,b_3)| \le 2\sqrt{2}",
        "symbols": [
            {"sym": "|Ψ⁻⟩", "meaning": "Maximally entangled Bell singlet state (100% anti-correlated at matched angles)."},
            {"sym": "E(a,b)", "meaning": "Average product (+1 or −1) of Alice and Bob outcomes at angles a and b."},
            {"sym": "S", "meaning": "CHSH Bell score: ≤ 2.0 classical/intercepted, up to 2√2 ≈ 2.8284 quantum."},
        ],
        "myth_vs_fact": (
            "Myth: Entanglement lets Alice send instant faster-than-light secret messages to Bob.",
            "Fact: Alice's individual clicks are 50/50 random; correlations only emerge when Alice and Bob compare angle logs over an ordinary sub-light classical channel."
        ),
        "worked_example": "Run 500 singlet pairs with Eve = 0 → S ≈ 2.75–2.88 (> 2.0, entanglement verified!). Set Eve = 1.0 → S collapses to ~1.4–1.9 (≤ 2.0, Bell violation lost → Abort!).",
        "pencil_challenge": (
            "Why does Bob flip his bit on matched angles (a₂=22.5°, b₁=22.5°) in E91?",
            "Because the singlet |Ψ⁻⟩ is anti-correlated: when Alice measures +1, Bob measures −1, so flipping aligns their bits to match!"
        ),
        "real_business_case": "Quantum satellite downlinks (like Micius) and future Device-Independent QKD networks use entanglement distribution + Bell inequality testing so users don't even have to trust the satellite relay hardware.",
        "solving_ability": "Simulates full Monte Carlo singlet statistics in Python, evaluates all 4 CHSH correlation terms E(a_i, b_j), and verifies Bell violation vs. classical collapse.",
        "components": [
            {
                "name": "Central Singlet Crystal Source",
                "color": "#00e5ff",
                "desc": "Emits anti-correlated entangled photon pairs.",
                "role": "The non-linear crystal splitting pump light into entangled photon twins.",
                "physics": "Spontaneous Parametric Down-Conversion (SPDC) creating |Ψ⁻⟩.",
                "animation": "Rotating wireframe octahedron enclosing a glowing cyan singlet core.",
            },
            {
                "name": "Violet Entanglement Filament",
                "color": "#c084fc",
                "desc": "Visually breaks to red when CHSH S falls to ≤ 2.",
                "role": "Shows the non-local quantum link tying Alice's and Bob's twin photons together.",
                "physics": "Non-separable Bell correlation exceeding local hidden-variable bound S ≤ 2.",
                "animation": "Live dynamic line stretching between the flying twin photons; turns broken crimson if S ≤ 2.",
            },
            {
                "name": "Alice (Cyan) & Bob (Emerald) 3-Angle Rings",
                "color": "#10b981",
                "desc": "Represent Alice's and Bob's independent basis selectors.",
                "role": "Two stations independently twisting among three polarizer angles.",
                "physics": "Alice {0°, 22.5°, 45°} and Bob {22.5°, 45°, 67.5°} CHSH test analyzers.",
                "animation": "Counter-rotating torus analyzers catching each arriving photon.",
            },
        ],
    },
    {
        "num": "08",
        "slug": "08-eavesdropping",
        "title": "Dual-Fiber Eavesdropping Comparator",
        "subtitle": "Side-by-side clean reference fiber (top) vs. Eve's clamped interceptor fiber (bottom)",
        "mode": "eavesdropping",
        "ref_image": "ref_04_bb84_eavesdrop.jpg",
        "recap": "You've seen how BB84, B92, and E91 work. Twin 08 puts a clean fiber and a tapped fiber right on top of each other so you can watch Eve's physical disturbance side-by-side!",
        "eli10": "Look at two tunnels side by side: the top green tunnel has no spy, so the photon glides smooth as glass. The bottom red tunnel has Eve's rotating clamp grabbing photons right in the middle—making them wobble wildly and turn red!",
        "analogy": "Imagine comparing a quiet hallway to a hallway with a clumsy tollbooth that forces every runner to stop, spin around, and guess which lane to restart in. Even if the tollbooth puts a new runner back on the track, half of them start in the wrong lane!",
        "analogy_limit": "A human tollbooth could secretly film the runner first without stopping them. Because photons are single quanta obeying the No-Cloning Theorem, Eve MUST intercept and disturb to learn anything.",
        "what_am_i_looking_at": (
            "Top EMERALD cylinder = Clean reference quantum fiber (Eve = 0%). Notice the emerald photon glides straight with zero wobble. "
            "Bottom CRIMSON cylinder = Attacked quantum fiber with Eve's rotating dark-red intercept-resend clamp in the middle. "
            "Notice how the bottom cyan photon enters calmly, hits Eve's clamp at x = 0, immediately turns CRIMSON RED, and jitters violently all the way to Bob!"
        ),
        "story": (
            "In classical cybersecurity, a passive fiber tap (bending a cable slightly to siphon 1% of light) is nearly undetectable because millions of photons still reach Bob. "
            "In single-photon QKD, there is no 1% to siphon—each pulse is ONE photon. Watch the bottom arm: Eve's clamp has to grab the photon, measure it, and fire a replacement—and that replacement carries her wrong-basis scars straight to Bob."
        ),
        "mission": "Compare Eve = 1.0 (default, ~25% QBER) vs. Eve = 0.2 (20% interception → ~5% QBER). Notice how lowering Eve's tapping rate shrinks QBER proportionally, and see why Alice and Bob still check sample bits continuously!",
        "beginner_summary": "Compare ideal channels against intercept-resend attacks and inspect why Eve cannot hide.",
        "depth_simple": (
            "Even if Eve has infinite computer speed and resends a brand-new photon in milliseconds after measuring, she has no way to know whether Alice sent + or ×. "
            "So Eve guesses wrong 50% of the time—and every wrong guess scrambles Bob's matching-basis outcome 50% of the time, creating 25% undeniable bit errors."
        ),
        "depth_intermediate": (
            "Under partial interception where Eve only taps a fraction p_eve of photons (trying to stay quiet under the 11% alarm), Bob's expected error rate is QBER ≈ 0.25 · p_eve. "
            "Wait: what if p_eve = 0.20 (5% QBER)? Does Eve get away with 5% free spying? NO! Privacy amplification uses H₂(5%) ≈ 0.286 to hash away 100% of Eve's partial knowledge!"
        ),
        "depth_expert": (
            "Information-theoretically, Eve's mutual information I(A:E) under optimal individual attack scales with QBER, while Alice-Bob mutual information is 1 − H₂(QBER). "
            "Secret key capacity remains positive iff I(A:B) > I(A:E), i.e., 1 − 2 H₂(QBER) > 0. Beyond individual intercept-resend, decoy-state protocols add varying mean photon numbers μ to expose Photon-Number Splitting (PNS) attacks on multi-photon laser pulses."
        ),
        "math_latex": r"\text{QBER}(p_{\text{eve}}) = 0.25\, p_{\text{eve}} \quad (\text{ideal channel})",
        "symbols": [
            {"sym": "p_eve", "meaning": "Fraction of qubits intercepted and re-prepared by Eve (0.0 to 1.0)."},
            {"sym": "0.25", "meaning": "50% wrong Eve basis × 50% wrong Bob outcome on matched sifted bits."},
            {"sym": "I(A:E)", "meaning": "Mutual information leaked to Eve, neutralized via privacy amplification below 11%."},
        ],
        "myth_vs_fact": (
            "Myth: Eve can tap 1% of a single-photon QKD beam like an FM radio antenna without affecting QBER.",
            "Fact: A single photon cannot be split—tapping either loses the photon entirely (tracked via loss/decoy stats) or disturbs its state."
        ),
        "worked_example": "At p_eve = 0.8 (80% tapped), expected QBER = 0.25 × 0.80 = 20.0% — well above the 11% Shor-Preskill limit, forcing an immediate abort!",
        "pencil_challenge": (
            "If Eve intercepts 20% of qubits on a noiseless link, what QBER do Alice and Bob expect?",
            "0.25 × 0.20 = 0.05 (5.0% QBER). Even though it's under 11%, privacy amplification shrinks the final key to erase Eve's 20% partial knowledge!"
        ),
        "real_business_case": "Security auditors and red-team optical engineers test QKD intrusion-detection thresholds against partial-interception and fiber-splice attacks before certifying links for classified traffic.",
        "solving_ability": "Runs side-by-side Python simulations comparing Clean vs. Attacked QBER, sifted yields, and abort decisions at any interception probability.",
        "components": [
            {
                "name": "Clean Reference Arm (Top Emerald)",
                "color": "#10b981",
                "desc": "Shows unperturbed photon propagation.",
                "role": "Baseline control link showing what zero-eavesdropping transmission looks like.",
                "physics": "Identity quantum channel U = I preserving prepared polarization.",
                "animation": "Smooth emerald photon glides straight along y = +1 with zero jitter.",
            },
            {
                "name": "Eve Clamp & Tapped Arm (Bottom Crimson)",
                "color": "#ef4444",
                "desc": "Shows projective disturbance and red error jitter.",
                "role": "Demonstrates physical collapse and downstream error noise caused by tapping.",
                "physics": "Intercept-resend channel introducing 25%·p_eve bit errors.",
                "animation": "Rotating red clamp at x = 0 flips photon color to red and triggers high-frequency jitter.",
            },
        ],
    },
    {
        "num": "09",
        "slug": "09-noise",
        "title": "Curved Fiber & Decoherence Noise Lab",
        "subtitle": "Long-haul curved optical waveguide surrounded by rotating thermal & birefringence noise rings",
        "mode": "noise",
        "ref_image": "ref_01_quantum_safe_hud.jpg",
        "recap": "Twin 08 showed intentional spying by Eve. What if there is NO spy at all, just 50 kilometers of real, bumpy, temperature-shifting glass cable underground?",
        "eli10": "Even with zero spies, long underground fiber cables shake slightly from passing trucks, temperature swings, and tight bends. Those spinning amber rings show natural static bumping the tiny photon off-course!",
        "analogy": "Imagine whispering a secret down a long windy canyon: even when nobody is spying on you, gusts of wind garble a few words. To stay safe, Alice and Bob have to assume ANY garbled word could have been caused by a hidden spy!",
        "analogy_limit": "In a canyon, you might tell wind noise apart from a person shouting back. In QKD, Bob cannot distinguish a 4% hardware noise error from a 4% stealthy spy error just by looking at bits—so QKD conservatively treats ALL errors as potential leaks!",
        "what_am_i_looking_at": (
            "S-curved glowing BLUE tube = Real-world optical fiber bending underground across buildings and trenches. "
            "Three spinning AMBER wireframe torus rings = Environmental decoherence zones (thermal drift, mechanical vibration, and fiber birefringence). "
            "Glowing CYAN photon sphere = Notice how increasing 'Channel Noise Probability' physically widens the photon's vertical jitter as it fights through the bent cable!"
        ),
        "story": (
            "Real optical fibers aren't straight laser tunnels in vacuum—they snake under busy city streets where vibrations and temperature shifts twist light polarization! "
            "As you raise Channel Noise from 0.00 to 0.08, the photon shakes harder through the amber rings. "
            "Watch what happens to your final key length: even with Eve = 0.0, higher noise shrinks your final secret key because error correction leaks parity and privacy amplification assumes Eve might be behind the noise."
        ),
        "mission": "Keep Eve = 0.0 and raise Channel Noise from 0.02 → 0.08 → 0.14. Watch the photon jitter intensify and see the exact point where natural noise alone pushes QBER past 11% and forces an abort!",
        "beginner_summary": "Increase channel noise probability to watch accidental bit errors grow even when Eve interception is 0%.",
        "depth_simple": (
            "Bob only sees whether his bit matched Alice's—he cannot tell whether a 5% error came from noisy fiber or a clever spy. "
            "Therefore, QKD follows a strict golden rule: treat 100% of observed QBER as potential eavesdropping! "
            "Low noise (1–5%) is fixable with error reconciliation; high noise (>11%) makes secure key generation impossible."
        ),
        "depth_intermediate": (
            "When channel bit-flip noise p_noise and Eve interception p_eve act independently, a double-flip restores the original bit, giving combined error rate: "
            "QBER ≈ p_noise + (1 − 2·p_noise) × (0.25·p_eve). "
            "For example, if p_noise = 0.04 and p_eve = 0.20, QBER ≈ 0.04 + 0.92 × 0.05 = 8.6%."
        ),
        "depth_expert": (
            "Real single-mode telecom fibers at 1550 nm experience ~0.2 dB/km attenuation (exponential photon loss) plus Polarization Mode Dispersion (PMD) and detector dark counts. "
            "Remarkably, fiber attenuation reduces raw bit rate without raising QBER—until photon arrival rate drops close to detector dark-count rate, at which point random dark clicks drive QBER rapidly above 11% and cap point-to-point fiber QKD near ~100–150 km."
        ),
        "math_latex": r"\text{QBER}_{\text{total}} \approx p_{\text{noise}} + (1 - 2p_{\text{noise}})\cdot 0.25\,p_{\text{eve}}",
        "symbols": [
            {"sym": "p_noise", "meaning": "Probability of an accidental channel bit/polarization flip due to fiber drift."},
            {"sym": "1 - 2p_noise", "meaning": "Correction factor accounting for two flips canceling back to the original bit."},
            {"sym": "0.2 dB/km", "meaning": "Typical attenuation loss rate in standard 1550 nm optical fiber."},
        ],
        "myth_vs_fact": (
            "Myth: If we know 6% QBER comes from old fiber hardware, we can ignore it during privacy amplification.",
            "Fact: Security proofs attribute ALL observed QBER to potential eavesdropping information leakage (because Eve could replace noisy fiber with lossless superconducting cable and spoof the 6% error!)."
        ),
        "worked_example": "With p_noise = 0.08 (8%) and Eve = 0.0: QBER ≈ 8% (under 11%), so reconciliation fixes the 8% typos while leaking parity, and privacy amplification shrinks the remaining key safely.",
        "pencil_challenge": (
            "Why does secret key length shrink when p_noise increases from 0% to 8%, even with Eve = 0?",
            "Because BOTH error-reconciliation parity bits AND conservative Shor-Preskill privacy amplification subtract entropy proportional to H₂(QBER)!"
        ),
        "real_business_case": "Telecom network engineers run noise-margin simulations before leasing dark fiber between city campuses to verify whether fiber birefringence stays safely below the 11% ceiling.",
        "solving_ability": "Models combined depolarizing channel noise and intercept-resend disturbance in Python, showing exact reconciliation parity leakage and post-amplification key survival.",
        "components": [
            {
                "name": "Curved S-Bend Optical Waveguide",
                "color": "#38bdf8",
                "desc": "Models non-ideal physical fiber geometry.",
                "role": "Shows that real fibers bend through conduits rather than running straight.",
                "physics": "Catmull-Rom optical path experiencing birefringence and attenuation.",
                "animation": "Translucent blue curved tube spanning Alice to Bob.",
            },
            {
                "name": "Amber Decoherence Rings",
                "color": "#f59e0b",
                "desc": "Represent environmental phase and polarization drift.",
                "role": "Visualizes vibration, thermal drift, and physical stressors shaking the photon.",
                "physics": "Depolarizing channel noise channel ρ → (1−p)ρ + p(I/2).",
                "animation": "Three amber wireframe rings tumble at different speeds while jitter amplitude scales directly with p_noise.",
            },
        ],
    },
    {
        "num": "10",
        "slug": "10-qrng",
        "title": "Quantum Beam-Splitter vs. Classical Clockwork",
        "subtitle": "50/50 Hadamard beam-splitter cube (left) contrasted against deterministic LCG gearwork (right)",
        "mode": "qrng",
        "ref_image": "ref_01_quantum_safe_hud.jpg",
        "recap": "In BB84 and B92, Alice and Bob had to pick random bits and random bases (+ or ×). What happens if their random number generator is secretly predictable?",
        "eli10": "On the left, a single light speck hits a 50/50 half-silvered mirror cube and genuinely flips a quantum coin—bounce UP (0) or go STRAIGHT (1). On the right, turning amber metal gears follow a strict clockwork math recipe that looks random until you notice its hidden rhythm!",
        "analogy": "A hardware QRNG is like radioactive decay or a photon hitting a beam splitter—nature itself hasn't decided the answer until measurement. A classical PRNG is like opening a printed book of numbers to page 400: anyone who guesses your starting page predicts every single future number!",
        "analogy_limit": "Important honesty check: any simulation running purely in software on your laptop (including this educational lab!) uses OS cryptographic/PCG64 pseudorandom math to MODEL Born-rule 50/50 probabilities—a true QRNG requires physical quantum hardware.",
        "what_am_i_looking_at": (
            "Left CYAN wireframe cube with 45° glass diagonal plane = Quantum 50/50 Hadamard Beam Splitter preparing |+⟩ and measuring in Z—watch incoming photons randomly reflect UP (bit 0) or transmit STRAIGHT (bit 1)! "
            "Right spinning AMBER torus-knot gearwork = Classical 32-bit Linear Congruential Generator (LCG) clockwork. Its gears turn deterministically—and its lowest bit alternates 0,1,0,1,0,1 forever!"
        ),
        "story": (
            "Suppose Alice builds a billion-dollar BB84 laser bench, but saves \$5 by using a cheap classical LCG formula to choose her bases. "
            "Eve spots the pattern after watching just a few rounds, predicts EVERY future basis Alice will pick, measures in the exact right basis every time, and steals the entire key with 0% QBER! "
            "Unpredictable quantum randomness is the bedrock of cryptography."
        ),
        "mission": "Click 'Run Real Calculation' to generate fresh bitstreams and inspect the NIST-inspired Monobit Frequency and Runs tests: observe how the Simulated QRNG passes both (p ≥ 0.01), while the Classical LCG fails the Runs Test (p = 0.0000)!",
        "beginner_summary": "Compare simulated |+⟩ quantum measurements against a weak classical LCG using NIST-inspired Frequency and Runs tests.",
        "depth_simple": (
            "You might think 'as long as there are 50% zeros and 50% ones, the numbers are random!' "
            "Wrong! Look at '010101010101': it has exactly 50% zeros and 50% ones, yet it is 100% predictable. "
            "Real randomness tests check BOTH overall balance (Frequency Test) AND whether streaks/switches look natural (Runs Test)."
        ),
        "depth_intermediate": (
            "A 32-bit Linear Congruential Generator follows X_{n+1} = (a·X_n + c) mod 2^{32}. Because c is odd and a ≡ 1 (mod 4), the least-significant bit X_n mod 2 literally alternates 0, 1, 0, 1... every single step! "
            "In NIST SP 800-22 style checks, a stream passes if its p-value ≥ 0.01. Our simulated QRNG passes both Monobit Frequency and Runs; the weak LCG passes Frequency (50/50!) yet fails Runs with p = 0.0000."
        ),
        "depth_expert": (
            "Physical QRNGs extract min-entropy from fundamental quantum indeterminacy—such as single-photon 50/50 beam-splitter arrival paths (|+⟩ = H|0⟩ → Z measurement), photon arrival time jitter, or vacuum shot noise—followed by Toeplitz randomness extraction to remove detector bias. "
            "By contrast, software simulations approximate Born probabilities via CSPRNGs/PCG64; never mistake a software math model for physical hardware entropy."
        ),
        "math_latex": r"|+\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}} \xrightarrow{Z\text{-meas}} P(0)=P(1)=\frac{1}{2}, \qquad s_{\text{obs}} = \frac{|\sum (2b_i - 1)|}{\sqrt{n}}",
        "symbols": [
            {"sym": "b_i", "meaning": "Generated binary bit (0 or 1) at position i."},
            {"sym": "p-value", "meaning": "Statistical NIST score: ≥ 0.01 passes randomness check; < 0.01 fails."},
            {"sym": "H_∞ / H", "meaning": "Shannon / min-entropy per bit (1.0000 bits/symbol is ideal uniform)."},
        ],
        "myth_vs_fact": (
            "Myth: Any software random() function in Python or JavaScript is a real Quantum Random Number Generator.",
            "Fact: Software generators are deterministic state machines; true QRNGs require physical quantum hardware measurement."
        ),
        "worked_example": "Generate 256 bits: Simulated QRNG produces ~128 zeros & ~128 ones with natural streaks (Frequency p > 0.01 PASS, Runs p > 0.01 PASS). Classical 32-bit LCG LSB produces 128 zeros & 128 ones alternating 010101... (Frequency PASS, Runs p = 0.0000 FAIL!).",
        "pencil_challenge": (
            "Does the string '010101010101' pass the Monobit Frequency test? Does it pass the Runs test?",
            "It passes Monobit Frequency (exact 50/50 split of 6 zeros and 6 ones) but catastrophically FAILS the Runs test because every single bit flips instead of forming natural streaks!"
        ),
        "real_business_case": "Cloud HSMs, gaming fairness auditors, automotive V2X PKI, and IoT key-provisioning factories deploy PCIe/USB QRNG chips so keys can never be predicted from predictable boot-time PRNG seeds.",
        "solving_ability": "Runs live NIST-inspired Monobit Frequency, Runs Test, Shannon entropy, and longest-run diagnostics in Python/SciPy on both simulated QRNG and deterministic LCG streams.",
        "components": [
            {
                "name": "50/50 Quantum Beam-Splitter Cube (Left)",
                "color": "#00e5ff",
                "desc": "Models Hadamard superposition and Z-basis detection.",
                "role": "Shows genuine 50/50 quantum branching at a half-silvered mirror.",
                "physics": "Hadamard gate H|0⟩ = |+⟩ followed by projective Z measurement.",
                "animation": "Cyan photons strike the 45° glass plane and randomly bounce up (0) or pass straight (1).",
            },
            {
                "name": "Deterministic Clockwork Knot (Right)",
                "color": "#f59e0b",
                "desc": "Represents classical LCG arithmetic periodicity.",
                "role": "Reminds learners that classical PRNGs are rigid mathematical gears.",
                "physics": "Modular linear recurrence X_{n+1} = (aX_n + c) mod 2^{32}.",
                "animation": "Amber metal torus-knot turns at constant deterministic mechanical speed.",
            },
        ],
    },
    {
        "num": "11",
        "slug": "11-qber-lab",
        "title": "Orbital Quantum-Safe Telemetry HUD",
        "subtitle": "Inspired by Reference 01: Concentric risk rings reacting dynamically to QBER vs. 11% threshold",
        "mode": "qber",
        "ref_image": "ref_01_quantum_safe_hud.jpg",
        "recap": "In earlier twins you saw QBER rise when Eve tapped the fiber or noise shook the cable. Why is 11% the magic red-alert boundary in BB84?",
        "eli10": "Think of this glowing orbital dial like a car dashboard speedometer for spying: green means safe cruising, amber means bumpy static, and the moment QBER crosses 11%, the center core flashes crimson red—pull over and throw the key away!",
        "analogy": "Just like a hospital ICU monitor tracks heart-rate limits and sounds an alarm if a vital sign crosses a red line, a QKD controller watches QBER across concentric telemetry rings every second.",
        "analogy_limit": "In a hospital monitor, crossing a threshold means treat the patient. In QKD, crossing 11% means the key itself cannot be distilled securely—so you NEVER try to 'patch' it; you burn the round and restart!",
        "what_am_i_looking_at": (
            "Modeled directly after Reference HUD 01: "
            "Outer EMERALD ring = Remaining Quantum-Safe secret key budget (turns warning AMBER when QBER > 11%). "
            "Middle AMBER ring = Natural noise & parity-leakage overhead margin. "
            "Inner CRIMSON ring = Eavesdropping exposure risk. "
            "Center spinning geodesic ICOSAHEDRON = Telemetry core (glows healthy CYAN below 11% QBER, switches immediately to alert CRIMSON above 11%!)."
        ),
        "story": (
            "A common mistake is thinking: 'If QBER is 15%, 85% of the bits still match—can't we just keep the 85%?' "
            "Shor and Preskill proved why that's fatal: at 15% QBER, Eve's potential mutual information exceeds what remains after fixing errors! "
            "Watch the orbital HUD react live as you dial Eve or noise up: the moment QBER crosses 11.0%, the central geodesic core snaps to red alert."
        ),
        "mission": "Start with Eve = 0.0 (core stays glowing cyan, outer ring emerald). Now set Eve = 0.6 (QBER ~15% > 11%): watch the center icosahedron flip to alert red and the outer ring shift to warning amber!",
        "beginner_summary": "Test how QBER shifts the Quantum-Safe vs. Exposure balance and learn why 11% is the critical BB84 boundary.",
        "depth_simple": (
            "When QBER is tiny (say 1%–2%), almost all reconciled bits survive into your final AES key. "
            "As QBER climbs toward 11%, you lose bits twice: first revealing parity hints to fix typos, and second hashing away what Eve might know. "
            "At 11%, the remaining safe key hits ZERO—so Bob and Alice abort immediately."
        ),
        "depth_intermediate": (
            "The Shor-Preskill secret key rate formula is r_sec = max(0, 1 − 2·H₂(QBER)). "
            "Test some numbers: at QBER = 0%, H₂(0) = 0 → r_sec = 100%. At QBER = 5%, H₂(0.05) ≈ 0.2864 → r_sec = 1 − 0.5728 = 42.7%. "
            "At QBER = 11.00%, H₂(0.11) ≈ 0.500 → 1 − 2(0.500) = 0.0%!"
        ),
        "depth_expert": (
            "The 11.00% figure is the ASYMPTOTIC bound assuming infinitely many sample bits. "
            "In real finite-size QKD sessions (e.g., 1,000–100,000 qubits), statistical Hoeffding/Serfling confidence intervals around N_err/N_sample tighten the practical abort cutoff (often 7%–9%) to guarantee composable ε-security against fluctuations."
        ),
        "math_latex": r"r_{\text{sec}} = \max\!\big(0,\; 1 - 2H_2(\text{QBER})\big) = 0 \;\;\text{at}\;\; \text{QBER} \approx 11.0\%",
        "symbols": [
            {"sym": "r_sec", "meaning": "Asymptotic fraction of final secret bits remaining per reconciled sifted bit."},
            {"sym": "H2(p)", "meaning": "Binary Shannon entropy −p log₂ p − (1−p) log₂(1−p)."},
            {"sym": "11%", "meaning": "Shor-Preskill upper QBER bound where BB84 secret key capacity hits zero."},
        ],
        "myth_vs_fact": (
            "Myth: QBER = 5% means 95% of the sifted bits become AES key.",
            "Fact: At QBER = 5%, H₂(0.05) ≈ 0.286, so 1 − 2(0.286) ≈ 42.7% remains asymptotically—and even less after subtracting parity bits!"
        ),
        "worked_example": "At QBER = 0%, r_sec = 100%. At QBER = 5%, r_sec ≈ 42.7%. At QBER = 11.0%, H₂(0.11) ≈ 0.50 → r_sec ≈ 0% → Abort!",
        "pencil_challenge": (
            "If 50 sample bits show 7 errors, what is QBER and should the session abort?",
            "QBER = 7 / 50 = 14.0%, which exceeds the 11.0% Shor-Preskill bound—so the session MUST abort!"
        ),
        "real_business_case": "Security Operations Centers (SOCs) and Quantum Network Management Systems display live orbital QBER gauges to trigger automatic key-rotation failovers or route rerouting before secrets are exposed.",
        "solving_ability": "Computes live QBER, binary Shannon entropy H₂(QBER), Shor-Preskill secret key fraction, and automatic ABORT/ACCEPT status in Python.",
        "components": [
            {
                "name": "Outer Safe Orbit Ring",
                "color": "#10b981",
                "desc": "Signals positive secret-key generation when green.",
                "role": "Shows whether net secure key capacity remains positive.",
                "physics": "Visualizes r_sec = 1 − 2H₂(QBER) > 0 regime.",
                "animation": "Rotates smoothly around Y-axis; turns amber when QBER > 11%.",
            },
            {
                "name": "Middle Noise & Inner Exposure Rings",
                "color": "#f59e0b",
                "desc": "Track channel noise margin and eavesdropping exposure fraction.",
                "role": "Separates operational error budget from intrusion risk.",
                "physics": "Coupled H₂(QBER) reconciliation + privacy amplification overhead.",
                "animation": "Counter-rotate on X and Z axes creating an interactive gyroscopic HUD.",
            },
            {
                "name": "Central Geodesic Telemetry Core",
                "color": "#00e5ff",
                "desc": "Switches to alert crimson above the 11% Shor-Preskill bound.",
                "role": "Instant red/cyan visual verdict on link trustworthiness.",
                "physics": "Shor-Preskill security threshold indicator (QBER ≤ 11%).",
                "animation": "Spins continuously in cyan when safe, flips to crimson alert above 11%.",
            },
        ],
    },
    {
        "num": "12",
        "slug": "12-trusted-network",
        "title": "Trusted-Node Isometric Building Network",
        "subtitle": "Modeled on Reference 03: Cutaway floorplan with Alice, Charlie relay, and Bob fiber conduits",
        "mode": "network",
        "ref_image": "ref_03_isometric_network.jpg",
        "recap": "So far we connected ONE Alice directly to ONE Bob. In the real world, single photons get absorbed in glass fiber after ~100 km—so how do you span a city or enterprise campus?",
        "eli10": "Single photons get tired and disappear in long cables! To connect Alice and Bob across wings or cities, Charlie stands in the middle inside a guarded vault room: he unlocks Alice's key box with his Alice-key, and re-locks it with his Bob-key!",
        "analogy": "Imagine two armored trucks that can only drive 50 miles each. Truck 1 delivers a locked cash box from Bank A to a guarded transfer vault at Charlie; guards inside Charlie move the cash into Truck 2 and lock it for Bank B. Each highway leg is armored—but you MUST physically trust the guards inside Charlie's transfer room!",
        "analogy_limit": "Remember: inside Charlie's server rack, the end-to-end session key exists briefly in ordinary classical RAM while being XOR-forwarded. Until true quantum repeaters exist, every relay node must be physically guarded!",
        "what_am_i_looking_at": (
            "Directly modeled after Reference Image 03 and Intrino's spatial digital twin style: "
            "Dark architectural cutaway walls & floor slab = Multi-room enterprise facility. "
            "Left CORAL-capped server rack = Alice's origin node. "
            "Front-right CYAN-capped server rack = Charlie's Trusted Relay Node. "
            "Back-right EMERALD-capped server rack = Bob's destination node. "
            "Glowing ORANGE and CYAN floor conduits = Physical optical fibers running Link 1 (K_AC) and Link 2 (K_CB), with bright key-relay orbs traveling hop-by-hop!"
        ),
        "story": (
            "A bank headquarters (Alice) needs quantum keys at its clearing center (Bob) across town, passing through a substation (Charlie). "
            "Link 1 runs BB84 between Alice and Charlie to build key K_AC. Link 2 runs independent BB84 between Charlie and Bob to build K_CB. "
            "Watch the two glowing relay tokens travel the floor conduits: Charlie unmasks the session key using K_AC and immediately re-masks it with K_CB—extending QKD range while flagging the exact physical trust requirement at Charlie."
        ),
        "mission": "Orbit the 3D isometric building by dragging with your mouse, inspect the floor conduits connecting Alice → Charlie → Bob, and run the calculation to view each hop's independent QBER and XOR relay tokens!",
        "beginner_summary": "Rotate the 3D isometric building and observe hop-by-hop BB84 key generation and trusted-relay XOR forwarding.",
        "depth_simple": (
            "Link 1 (Alice–Charlie) runs BB84 to create a shared key K_AC. Link 2 (Charlie–Bob) runs separate BB84 to create K_CB. "
            "Alice picks a final session key S, masks it as S ⊕ K_AC, and sends it to Charlie. Charlie XORs K_AC back out to read S, then re-masks it as S ⊕ K_CB for Bob."
        ),
        "depth_intermediate": (
            "XOR masking obeys (S ⊕ K_AC) ⊕ K_AC = S. Notice that Link 1 and Link 2 have completely independent QBER checks and seeds. "
            "If Eve taps Link 2 only, Link 2 aborts while Link 1 stays healthy—and because Charlie briefly holds plaintext S in memory during the XOR handoff, Charlie MUST be a physically audited 'trusted node'."
        ),
        "depth_expert": (
            "Trusted-node QKD topologies power today's operational metropolitan networks (e.g., Beijing–Shanghai backbone, Tokyo QKD Network, EuroQCI testbeds) because optical amplifiers violate the No-Cloning Theorem. "
            "Replacing trusted nodes with untrusted relays requires Measurement-Device-Independent (MDI-QKD) for one-hop extension or entanglement-swapping quantum repeaters with quantum memories for arbitrary end-to-end untrusted distance."
        ),
        "math_latex": r"C_{AC} = K_{\text{session}} \oplus K_{AC}, \qquad C_{CB} = K_{\text{session}} \oplus K_{CB}",
        "symbols": [
            {"sym": "K_AC, K_CB", "meaning": "Independent hop-by-hop BB84 keys generated on Link 1 and Link 2."},
            {"sym": "K_session", "meaning": "End-to-end session key relayed from Alice to Bob through Charlie."},
            {"sym": "⊕", "meaning": "Bitwise XOR (one-time-pad masking along each trusted link)."},
        ],
        "myth_vs_fact": (
            "Myth: Trusted-node QKD networks stay quantum-secure even if a hacker compromises Charlie's server room.",
            "Fact: Every trusted relay sees K_session in classical memory during handoff—physical & insider security at intermediate relay rooms is mandatory!"
        ),
        "worked_example": "Link 1 (Alice→Charlie): 64 qubits → QBER 0.0% → 20-bit K_AC. Link 2 (Charlie→Bob): 64 qubits → QBER 0.0% → 20-bit K_CB. Session key relays cleanly to Bob, while the trust audit explicitly flags Charlie.",
        "pencil_challenge": (
            "Why can't Alice just put an ordinary optical laser amplifier halfway at Charlie instead of a trusted-node QKD relay?",
            "Because amplifying an unknown quantum state violates the No-Cloning Theorem and injects spontaneous emission noise that destroys the qubit superposition!"
        ),
        "real_business_case": "Directly showcases Intrino's Smart-Building & Campus Digital Twin architecture: facility managers visualize exact server-room placement, floor fiber conduits, physical trust perimeters, and multi-hop QKD resilience in 3D.",
        "solving_ability": "Simulates multi-hop shortest-path routing, independent per-hop BB84 key generation, XOR relay token generation, and automated classical trust-assumption auditing in Python.",
        "components": [
            {
                "name": "Isometric Cutaway Building Shell",
                "color": "#475569",
                "desc": "Architectural walls and floorplan showing physical room isolation.",
                "role": "Shows why physical room security matters at every trusted relay station.",
                "physics": "Trusted perimeter isolating classical key memory at intermediate hops.",
                "animation": "Fully rotatable 3D architectural cutaway modeled after Reference 03.",
            },
            {
                "name": "Alice (Coral), Charlie (Cyan), Bob (Emerald) Racks",
                "color": "#38bdf8",
                "desc": "Origin, trusted relay, and destination optical QKD cabinets.",
                "role": "Color-coded hardware racks showing each node's role in the relay chain.",
                "physics": "Independent QKD transceivers running pairwise BB84 over adjacent spans.",
                "animation": "Glowing colored rack caps identify source, relay, and target at a glance.",
            },
            {
                "name": "Orange & Cyan Floor Fiber Conduits",
                "color": "#f97316",
                "desc": "Carry hop-by-hop photons and XOR relay tokens between rooms.",
                "role": "Traces exact cable pathways under the raised floor.",
                "physics": "Pairwise optical links establishing K_AC and K_CB.",
                "animation": "Glowing spheres glide along curved paths from Alice→Charlie and Charlie→Bob.",
            },
        ],
    },
    {
        "num": "13",
        "slug": "13-secure-comm",
        "title": "End-to-End QKD + AES-256-GCM Vault Pipeline",
        "subtitle": "Spinning HKDF-SHA256 key mixer feeding an armored AES-256-GCM encryption & authentication lockbox",
        "mode": "secure_comm",
        "ref_image": "ref_01_quantum_safe_hud.jpg",
        "recap": "In Twins 01–12, Alice and Bob built and verified a secret quantum key. Twin 13 completes the journey: how do you actually use that quantum key to lock and authenticate a real message?",
        "eli10": "Once Alice and Bob finish making their quantum key, they stir it inside a cryptographic blender (HKDF) to cut a crisp 256-bit key, lock the message inside an armored green safe (AES-GCM), and stamp a tamper-proof wax seal so nobody can change even one comma!",
        "analogy": "QKD mines the raw precious metal; HKDF mints it into a standardized precision 256-bit key; AES-256-GCM is the heavy bank vault with a glass tamper-alarm seal that shatters immediately if an attacker flips even a single bit of ciphertext.",
        "analogy_limit": "Unlike a one-time pad, AES-256-GCM is computationally secure (not unconditionally information-theoretic)—yet against quantum computers, Grover's algorithm only halves 256-bit search to 2^{128} operations, keeping AES-256 quantum-safe!",
        "what_am_i_looking_at": (
            "Left spinning BLUE cylinder = HKDF-SHA256 Key Derivation Function stretching privacy-amplified QKD material into a uniform 256-bit AES key. "
            "Center rotating EMERALD wireframe cube = AES-256-GCM Authenticated Encryption Engine (AEAD). "
            "Moving cube passing through the pipeline = Starts AMBER (unencrypted plaintext message), enters the AES-256-GCM cube, and exits EMERALD (authenticated ciphertext + 96-bit IV + 128-bit GCM tag) into Bob's armored decryption vault on the right!"
        ),
        "story": (
            "A hospital wants to transmit patient MRI scans using the QKD key just established in Twin 01. "
            "Never plug raw sifted bits straight into AES! First QKD performs reconciliation + privacy amplification. Next HKDF-SHA256 derives a clean 256-bit key. "
            "Finally AES-256-GCM locks the scan with a fresh 96-bit random nonce and a 128-bit authentication tag—so if Eve tampers with a single ciphertext byte, Bob's vault rejects it instantly."
        ),
        "mission": "Run with Eve = 0.0 to watch the full pipeline mint an AES-256 fingerprint and encrypt a sample message. Then set Eve = 1.0 and see the security guardrails BLOCK encryption rather than ever using a compromised key!",
        "beginner_summary": "Run the complete practical workflow: BB84 distillation → HKDF-SHA256 → AES-256-GCM encryption & decryption.",
        "depth_simple": (
            "Two golden engineering rules govern practical quantum-safe messaging: "
            "(1) Never feed raw sifted BB84 bits straight into AES—always check QBER, reconcile errors, and privacy-amplify first. "
            "(2) Always use Authenticated Encryption (AES-256-GCM) so attackers cannot silently modify ciphertext in flight."
        ),
        "depth_intermediate": (
            "HKDF-SHA256 (RFC 5869) runs Extract-and-Expand over the privacy-amplified key K_PA with domain-separation info string to yield a uniform 32-byte (256-bit) key K_AES. "
            "AES-256-GCM then requires a unique 96-bit Nonce/IV per message and outputs (Ciphertext, 128-bit GHASH Tag) authenticating both the secret payload and public Associated Authenticated Data (AAD)."
        ),
        "depth_expert": (
            "Why doesn't Shor's algorithm break AES-256? Shor exploits hidden subgroup / period structure in RSA/ECC, which symmetric block ciphers lack. "
            "Grover's unstructured quantum search provides at most a quadratic speedup, reducing 2^{256} brute force to O(2^{128}) operations—still utterly infeasible even for fault-tolerant quantum computers. Combining QKD key rotation with AES-256-GCM yields defense-in-depth."
        ),
        "math_latex": r"K_{\text{AES}} = \text{HKDF}_{\text{SHA256}}(K_{\text{PA}}, \text{salt}, \text{info}), \quad (C, T) = \text{AES-256-GCM}(K_{\text{AES}}, \text{IV}, M, \text{AAD})",
        "symbols": [
            {"sym": "K_PA", "meaning": "Privacy-amplified QKD secret key surviving QBER check & reconciliation."},
            {"sym": "IV", "meaning": "Fresh 96-bit nonce ensuring identical messages produce totally different ciphertexts."},
            {"sym": "T", "meaning": "128-bit GCM authentication tag rejecting any 1-bit tampering in ciphertext or AAD."},
            {"sym": "AAD", "meaning": "Associated Authenticated Data (header metadata authenticated without hiding it)."},
        ],
        "myth_vs_fact": (
            "Myth: Shor's quantum algorithm breaks AES-256 just like it breaks RSA-2048.",
            "Fact: Shor's algorithm breaks RSA/ECC public-key math; Grover's algorithm only halves symmetric key strength, leaving AES-256 at ~128-bit post-quantum security."
        ),
        "worked_example": "96+ BB84 qubits (Eve=0) → privacy-amplified key K_PA → HKDF-SHA256 produces 256-bit K_AES (64 hex chars) → AES-256-GCM seals 'Quantum Lab telemetry verified.' with a 12-byte IV and 16-byte authentication tag.",
        "pencil_challenge": (
            "What happens at Bob's receiver if an attacker flips even 1 bit of the AES-GCM ciphertext or AAD header?",
            "GCM's 128-bit GHASH authentication tag verification fails immediately and throws an error—preventing Bob from ever accepting corrupted or forged data!"
        ),
        "real_business_case": "Enterprise VPN gateways, financial clearing APIs, and defense telemetry bridges pair QKD/PQC key exchange with hardware-accelerated AES-256-GCM line encryptors.",
        "solving_ability": "Executes real end-to-end cryptography in Python using the `cryptography` library (HKDF-SHA256 + AES-256-GCM with 96-bit CSPRNG nonces) gated on QKD QBER ≤ 11%.",
        "components": [
            {
                "name": "HKDF-SHA256 Key Blender Cylinder",
                "color": "#3b82f6",
                "desc": "Derives a uniform 256-bit AES key from privacy-amplified QKD material.",
                "role": "Turns variable-length distilled QKD bits into a clean cryptographic 256-bit key.",
                "physics": "RFC 5869 HMAC-SHA256 Extract & Expand key derivation.",
                "animation": "Spins continuously on its horizontal axis as data cubes pass into the mixer.",
            },
            {
                "name": "AES-256-GCM Encryption Cage",
                "color": "#10b981",
                "desc": "Encrypts plaintext with 96-bit nonce and authentication tag.",
                "role": "Locks the plaintext message and attaches a tamper-proof cryptographic seal.",
                "physics": "Galois/Counter Mode AEAD cipher (128-bit authentication tag).",
                "animation": "Rotating emerald wireframe cube transforming amber plaintext cubes into emerald ciphertext.",
            },
            {
                "name": "Bob Decryption Vault",
                "color": "#065f46",
                "desc": "Verifies tag and recovers original UTF-8 plaintext.",
                "role": "Checks the wax seal first, then unlocks the secret message safely.",
                "physics": "Authenticated decryption rejecting any modified ciphertext or AAD.",
                "animation": "Receives armored emerald ciphertext cubes at the right terminus.",
            },
        ],
    },
]

TWIN_MAP = {t["slug"]: t for t in DIGITAL_TWINS}
