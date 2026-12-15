"""
Structured 7-Module Progressive Quantum Curriculum (Zero-to-Hero).
Every module follows the 10-step pedagogical sequence:
Real-world problem -> Everyday analogy -> Visual twin -> Scientific concept ->
Mathematical foundation -> Symbol definitions -> Worked example ->
Interactive activity -> Knowledge check -> System connection & Next lesson.
"""

MODULES = [
    {
        "number": 1,
        "slug": "why-secure-comm",
        "title": "Why Do We Need Secure Communication?",
        "short_title": "Why Secure Comm?",
        "twin_type": "network_eavesdrop",
        "eli10": "Sending normal internet messages without encryption is like shouting a secret across a crowded cafeteria—anyone nearby can copy it silently. Locking the message inside a coded box helps, but how do you safely pass the key across that same crowded room?",
        "what_am_i_looking_at": "Blue cable = Public network wire carrying cyan data packets. Toggle Eve Spy Drone above the wire to see a red wireframe tap silently cloning packets upward without breaking the cable!",
        "depth_simple": "Every bank login, hospital chart, and chat message passes through third-party routers. Classical encryption locks the data, yet sharing the key over public wires faces classical eavesdropping and future quantum decryption threats.",
        "depth_intermediate": "Public-key standards like RSA and ECC depend on integer factorization or discrete logarithms being slow. Shor's quantum algorithm solves both in polynomial time once large fault-tolerant quantum computers exist.",
        "depth_expert": "Because classical signals can be cloned passively ('Harvest Now, Decrypt Later'), long-lived secrets face retroactive exposure. QKD uses quantum no-cloning to generate symmetric keys whose quantum-channel interception introduces detectable physical errors.",
        "myth_vs_fact": ("Myth: HTTPS/RSA traffic intercepted today is safe forever because quantum computers aren't huge yet.", "Fact: Adversaries can record encrypted ciphertext today and decrypt it years later when scalable quantum computers arrive ('Harvest Now, Decrypt Later')."),
        "pencil_challenge": ("If Alice XORs message byte 01000001 with key 11111111, what ciphertext byte travels over the wire?", "10111110 — every bit flips, hiding the original letter completely unless Bob holds the exact key."),
        "objectives": [
            "Understand how digital messages travel across shared public networks.",
            "Identify what an unauthorized observer (Eve) can read on an unencrypted channel.",
            "Explain symmetric encryption and why key distribution is the hardest problem.",
            "Recognize the 'Harvest Now, Decrypt Later' quantum computing threat.",
        ],
        "prerequisites": "None — designed for complete beginners.",
        "real_world_problem": (
            "Every time you log into a bank, send a medical record, or message a friend, your data leaves your "
            "device as electrical pulses, radio waves, or light through fiber-optic cables. Those cables pass "
            "through routers, switches, and servers you do not control. Anyone tapping a fiber splice or router "
            "can copy every packet traveling past."
        ),
        "analogy": (
            "Sending an unencrypted message over the internet is like mailing a postcard: any postal worker or "
            "bystander can read it without leaving a trace. Classical encryption is like locking the message inside "
            "a steel box—only someone holding the matching secret key can open it. But how do Alice and Bob share "
            "that secret key in the first place if they have never met in person?"
        ),
        "analogy_limit": (
            "In classical networks, copying an encrypted file or intercepting a classical key-exchange signal leaves "
            "zero physical trace on the wire. Quantum physics changes the rules for distributing the key."
        ),
        "scientific_concept": (
            "Classical public-key cryptography (like RSA and Diffie-Hellman) relies on mathematical problems assumed "
            "to be slow for classical computers (integer factorization or discrete logarithms). However, a sufficiently "
            "large fault-tolerant quantum computer running Shor's algorithm could solve those problems exponentially faster. "
            "Even today, adversaries can record encrypted traffic ('Harvest Now, Decrypt Later') waiting for future quantum machines. "
            "Quantum Key Distribution (QKD) establishes shared secret keys whose security against eavesdropping on the quantum "
            "channel rests on quantum physical laws rather than computational hardness assumptions."
        ),
        "math_latex": r"C = E_K(M), \qquad M = D_K(C)",
        "symbols": [
            {"sym": r"M", "meaning": "Plaintext message (e.g., bank transfer, medical scan, password)."},
            {"sym": r"K", "meaning": "Secret symmetric encryption key shared exclusively by Alice and Bob."},
            {"sym": r"E_K(\cdot)", "meaning": "Symmetric encryption algorithm (e.g., AES-256-GCM) locked with key K."},
            {"sym": r"C", "meaning": "Ciphertext — scrambled unreadable data safe to transmit over public channels."},
            {"sym": r"D_K(\cdot)", "meaning": "Decryption algorithm that recovers M using the identical key K."},
        ],
        "worked_example": (
            "Suppose Alice wants to send a 1-byte ASCII character 'A' (binary 01000001) using a simple one-time pad "
            "key K = 10110100. She computes bitwise XOR: C = 01000001 XOR 10110100 = 11110101. An eavesdropper Eve "
            "seeing only 11110101 learns nothing about 'A'. Bob computes 11110101 XOR 10110100 = 01000001 ('A'). "
            "Notice that security depends entirely on keeping K secret!"
        ),
        "system_connection": (
            "In our Quantum Secure Communication Lab, QKD solves the key-distribution problem to create K, "
            "and AES-256-GCM uses a key derived from K to encrypt real messages."
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "Why can't we simply send a classical encryption key in plaintext before encrypting messages?",
                "options": [
                    "An eavesdropper can silently copy the classical key off the network without leaving a trace.",
                    "Classical keys are too large to fit into fiber-optic cables.",
                    "Computers cannot transmit binary numbers over cables.",
                ],
                "answer_index": 0,
                "explanation": "Classical signals can be passively copied and amplified without disturbing the original signal.",
            },
            {
                "id": "q2",
                "question": "What does 'Harvest Now, Decrypt Later' mean?",
                "options": [
                    "Adversaries store encrypted classical traffic today hoping future quantum computers will break its public-key exchange.",
                    "Photons are stored in batteries until nighttime.",
                    "Users delay typing passwords until after network traffic slows down.",
                ],
                "answer_index": 0,
                "explanation": "Recorded RSA/ECC-protected traffic could be retroactively decrypted once scalable quantum computers exist.",
            },
        ],
        "next_slug": "bits-and-qubits",
    },
    {
        "number": 2,
        "slug": "bits-and-qubits",
        "title": "Classical Bits and Quantum Bits (Qubits)",
        "short_title": "Bits & Qubits",
        "twin_type": "bit_vs_qubit",
        "eli10": "A classical bit is a light switch that can only click UP (1) or DOWN (0). A qubit is like a spinning globe arrow that can point at the North Pole, South Pole, or anywhere smoothly in between before you check it!",
        "what_am_i_looking_at": "Left grey tower = Classical Binary Switch snapping strictly between 0 (bottom red pad) and 1 (top green pad). Right wireframe icosahedron = Quantum Qubit Orb with live cyan |α|² and amber |β|² probability halo rings scaling smoothly as you drag θ!",
        "depth_simple": "Computers store text, images, and keys as 0s and 1s. Quantum communication encodes 0 and 1 onto single photons using Dirac ket labels |0⟩ and |1⟩.",
        "depth_intermediate": "A pure qubit state is a 2-element complex vector |ψ⟩ = α|0⟩ + β|1⟩ where |α|² + |β|² = 1. Measuring in Z yields 0 with probability |α|² and 1 with probability |β|².",
        "depth_expert": "Unlike a classical probabilistic bit described by a real simplex (p, 1−p), a qubit lives in projective complex Hilbert space CP¹ = SU(2)/U(1), enabling relative phase interference.",
        "myth_vs_fact": ("Myth: A qubit stores infinitely many readable numbers simultaneously in one measurement.", "Fact: A single projective measurement always extracts at most 1 classical bit (0 or 1); Holevo's bound limits accessible information per qubit to 1 bit."),
        "pencil_challenge": ("If α = 0.6 and β = 0.8, what is the probability of measuring |1⟩?", "0.8² = 0.64 (64%), and 0.6² + 0.8² = 0.36 + 0.64 = 1.00."),
        "objectives": [
            "Represent numbers and text using classical binary bits (0 and 1).",
            "Understand Dirac ket notation |0⟩ and |1⟩.",
            "Compare a classical bit state with a quantum two-level state vector.",
        ],
        "prerequisites": "Module 1: Why Secure Communication?",
        "real_world_problem": (
            "Inside your phone or laptop, every photo, song, and message is encoded as billions of switches that are "
            "either OFF (0) or ON (1). To carry quantum cryptographic information, we need a physical carrier that obeys "
            "quantum mechanics—such as the polarization of a single photon."
        ),
        "analogy": (
            "A classical bit is like a light switch with only two legal positions: strictly OFF (0) or strictly ON (1). "
            "A qubit is more like an arrow pointing somewhere on the surface of a globe: North Pole is |0⟩, South Pole is |1⟩, "
            "and every point on the sphere is a valid quantum state before measurement."
        ),
        "analogy_limit": (
            "While a globe arrow can point anywhere continuously, measuring a qubit in a chosen basis always returns only "
            "one discrete binary outcome (0 or 1)—you never read out the continuous angle directly in a single shot."
        ),
        "scientific_concept": (
            "A classical bit exists in state 0 or 1. A qubit (quantum bit) is a two-level quantum mechanical system whose "
            "state resides in a 2D complex vector space (Hilbert space). Its basis states are written in Dirac notation as "
            "|0⟩ = [1, 0]^T and |1⟩ = [0, 1]^T, and a general pure state is a linear combination |ψ⟩ = α|0⟩ + β|1⟩."
        ),
        "math_latex": r"|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad |1\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \quad |\psi\rangle = \alpha|0\rangle + \beta|1\rangle",
        "symbols": [
            {"sym": r"|0\rangle, |1\rangle", "meaning": "Orthonormal computational basis 'ket' vectors representing definite bit outcomes 0 and 1."},
            {"sym": r"|\psi\rangle", "meaning": "General quantum state vector of the qubit."},
            {"sym": r"\alpha, \beta \in \mathbb{C}", "meaning": "Complex probability amplitudes associated with |0⟩ and |1⟩."},
        ],
        "worked_example": (
            "If α = 1/√2 ≈ 0.7071 and β = 1/√2 ≈ 0.7071, then |ψ⟩ = (1/√2)|0⟩ + (1/√2)|1⟩, known as the |+⟩ state. "
            "Squaring the magnitudes gives P(0) = |α|² = 0.5 and P(1) = |β|² = 0.5, summing to 1."
        ),
        "system_connection": (
            "In BB84, Alice encodes each classical random bit (0 or 1) onto a single qubit state (|0⟩, |1⟩, |+⟩, or |−⟩) "
            "before sending the photon across the optical fiber."
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "What does the Dirac notation |0⟩ represent?",
                "options": [
                    "A column vector [1, 0]^T representing the computational 0 quantum basis state.",
                    "A number strictly equal to zero volts.",
                    "An empty photon detector.",
                ],
                "answer_index": 0,
                "explanation": "|0⟩ is the standard ket vector for the computational basis state 0.",
            },
            {
                "id": "q2",
                "question": "For a valid pure qubit state |ψ⟩ = α|0⟩ + β|1⟩, what must |α|² + |β|² equal?",
                "options": ["1", "0", "2"],
                "answer_index": 0,
                "explanation": "Probabilities of all mutually exclusive measurement outcomes must sum to 1 (normalization).",
            },
        ],
        "next_slug": "superposition",
    },
    {
        "number": 3,
        "slug": "superposition",
        "title": "Quantum Superposition & The Bloch Sphere",
        "short_title": "Superposition",
        "twin_type": "bloch_sphere",
        "eli10": "Imagine two ripples on a pond meeting: when peak meets peak they double, when peak meets valley they cancel flat! Superposition lets a qubit combine |0⟩ and |1⟩ with a wave-shift angle φ so some answers cancel and others grow.",
        "what_am_i_looking_at": "Back CYAN row = |0⟩ amplitude wave. Middle AMBER row = e^{iφ}|1⟩ phase-shifted wave. Front VIOLET row = The LIVE interference sum! Slide φ to 180° (|−⟩) and watch the violet sum wave cancel completely flat while the golden phase dot orbits the right ring.",
        "depth_simple": "Superposition is NOT 'it is secretly 0 or 1 behind a curtain.' Both |0⟩ and |1⟩ amplitudes coexist and interfere when measured along tilted bases.",
        "depth_intermediate": "Parameterizing |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩ gives P(0)=cos²(θ/2) and P(1)=sin²(θ/2). Notice φ cancels out in Z-probabilities |e^{iφ}|²=1, yet flips X-basis outcomes!",
        "depth_expert": "Bloch coordinates (x, y, z) = (sinθ cosφ, sinθ sinφ, cosθ) map directly onto Pauli expectation values ⟨σ_x⟩, ⟨σ_y⟩, ⟨σ_z⟩.",
        "myth_vs_fact": ("Myth: Superposition means a particle is physically in two classical places like a blurry photograph.", "Fact: Superposition is a coherent complex vector sum whose interference pattern vanishes upon decoherence or projective measurement."),
        "pencil_challenge": ("Why do |+⟩ (φ=0°) and |−⟩ (φ=180°) give identical 50/50 clicks in Z, yet 100% opposite clicks in X?", "Because φ shifts relative sign (+ vs −) between |0⟩ and |1⟩, causing constructive vs destructive interference in the X-basis!"),
        "objectives": [
            "Distinguish quantum superposition from classical ignorance (coin flip in a cup).",
            "Compute measurement probabilities from complex probability amplitudes.",
            "Explore Bloch sphere angles θ (polar) and φ (azimuthal phase).",
        ],
        "prerequisites": "Module 2: Classical Bits & Qubits",
        "real_world_problem": (
            "People often ask: 'If a qubit gives 0 half the time and 1 half the time, isn't it just a hidden coin flip?' "
            "If it were only a hidden classical coin, quantum cryptography and quantum interference would not work!"
        ),
        "analogy": (
            "Think of a musical chord played on a piano: it is not 'either note C or note G, and you just don't know which.' "
            "Both waves are physically present together and interfere. Similarly, a qubit in superposition combines |0⟩ and |1⟩ "
            "with a relative phase φ that determines how amplitudes interfere when measured in another basis."
        ),
        "analogy_limit": (
            "Sound waves are classical and you can hear both notes simultaneously. A qubit cannot be split into 'half a 0 and half a 1' "
            "upon a single Z-measurement—it yields a single discrete click (0 or 1), yet rotating your measurement basis reveals interference."
        ),
        "scientific_concept": (
            "Any pure qubit state can be parameterized by two real angles on the Bloch sphere: polar angle θ ∈ [0, π] and "
            "azimuthal phase angle φ ∈ [0, 2π). Changing φ does not change the Z-basis probabilities |α|² and |β|², "
            "but completely changes outcomes in the X (diagonal) or Y (circular) bases!"
        ),
        "math_latex": r"|\psi(\theta, \phi)\rangle = \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle, \quad P(0)=\cos^2\!\left(\frac{\theta}{2}\right), \quad P(1)=\sin^2\!\left(\frac{\theta}{2}\right)",
        "symbols": [
            {"sym": r"\theta \in [0, \pi]", "meaning": "Polar angle from the +Z axis (0° = |0⟩, 90° = equator, 180° = |1⟩)."},
            {"sym": r"\phi \in [0, 2\pi)", "meaning": "Relative phase angle around the Z axis (0° gives |+⟩, 180° gives |−⟩ when θ=90°)."},
            {"sym": r"e^{i\phi}", "meaning": "Complex phase factor governing quantum interference between |0⟩ and |1⟩."},
        ],
        "worked_example": (
            "Set θ = 60° (π/3 rad) and φ = 0°. Then cos(30°) = √3/2 ≈ 0.866 and sin(30°) = 0.5. "
            "The Z-measurement probabilities are P(0) = (0.866)² = 0.75 (75%) and P(1) = (0.5)² = 0.25 (25%). "
            "Notice 0.75 + 0.25 = 1.00."
        ),
        "system_connection": (
            "The states |+⟩ (θ=90°, φ=0°) and |−⟩ (θ=90°, φ=180°) lie on the Bloch equator. They have identical 50/50 Z-probabilities "
            "but are 100% orthogonal in the X-basis—the exact geometry that powers BB84 and B92!"
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "Compare |+⟩ = (|0⟩+|1⟩)/√2 and |−⟩ = (|0⟩−|1⟩)/√2. How do they differ?",
                "options": [
                    "They have the same Z-basis probabilities (50%/50%) but opposite relative phase, making them orthogonal in the X-basis.",
                    "One always gives 0 in the Z-basis and the other always gives 1.",
                    "They are identical physical states.",
                ],
                "answer_index": 0,
                "explanation": "Relative phase φ=0 vs φ=π cannot be seen in Z-basis counts, only via X-basis interference.",
            },
        ],
        "next_slug": "quantum-measurement",
    },
    {
        "number": 4,
        "slug": "quantum-measurement",
        "title": "Quantum Measurement & State Collapse",
        "short_title": "Quantum Measurement",
        "twin_type": "measurement_station",
        "eli10": "Before it enters the violet prism, the photon hasn't picked up or down yet. The instant the prism checks it, the photon MUST snap either to the cyan top bell (0) or amber bottom bell (1) — and forgets its old direction!",
        "what_am_i_looking_at": "Watch the golden East-pointing compass needle enter Gate 1 (violet basis ring) and immediately snap upright (0) or downward (1)—then pass straight through Gate 2 (cyan identical basis ring) 100% locked to prove repeated same-basis measurement never flips!",
        "depth_simple": "Measuring in the matching basis gives a 100% predictable bell click. Measuring in a mismatched basis forces a 50/50 coin-flip snap and erases the original state.",
        "depth_intermediate": "Born's rule states P(k) = |⟨e_k|ψ⟩|². Post-measurement, |ψ⟩ collapses to |e_k⟩, so repeating the exact same measurement always returns k.",
        "depth_expert": "Projective measurements obey Π_k = |e_k⟩⟨e_k| with incompatible observables [Z, X] ≠ 0 preventing simultaneous sharp values on non-eigenstates.",
        "myth_vs_fact": ("Myth: A clever scientist can gently read a single photon's state without altering it.", "Fact: Extracting any distinguishing information between non-orthogonal states inevitably disturbs them (information-disturbance trade-off)."),
        "pencil_challenge": ("Alice sends |0⟩. Eve measures in X and gets |+⟩. Bob later measures in Z. What is Bob's probability of getting the WRONG bit (1)?", "50%! Because Eve collapsed |0⟩ to |+⟩ = (|0⟩+|1⟩)/√2, which gives 1 half the time in Z."),
        "objectives": [
            "Predict outcome probabilities using the Born rule |⟨e_k|ψ⟩|².",
            "Observe how measuring in a mismatched basis collapses and alters the state.",
            "Understand why repeated measurements in the same basis stay consistent.",
        ],
        "prerequisites": "Module 3: Superposition",
        "real_world_problem": (
            "To read information sent by Alice, Bob must pass the incoming photon through a detector aligned to a chosen axis. "
            "What happens if Bob guesses the wrong axis?"
        ),
        "analogy": (
            "Imagine asking a question that only accepts 'North or South' to an arrow pointing strictly East. "
            "In quantum physics, forcing an East-pointing state |+⟩ through a North/South (Z) detector forces it to randomly "
            "snap to either North |0⟩ or South |1⟩—erasing its original East direction."
        ),
        "analogy_limit": (
            "A classical arrow doesn't physically snap to North when you check its North component. A single qubit truly collapses "
            "to the measured eigenstate in the standard projective measurement model."
        ),
        "scientific_concept": (
            "Under projective measurement in orthonormal basis {|e₀⟩, |e₁⟩}, outcome k occurs with Born probability "
            "P(k) = |⟨e_k|ψ⟩|². Immediately afterward, the post-measurement state becomes |e_k⟩. Measuring again in the same "
            "basis always repeats outcome k with 100% certainty, whereas measuring in an incompatible basis randomizes the result."
        ),
        "math_latex": r"P(k) = |\langle e_k | \psi \rangle|^2, \qquad |\psi\rangle \xrightarrow{\text{outcome } k} |e_k\rangle",
        "symbols": [
            {"sym": r"|e_k\rangle", "meaning": "Eigenstate corresponding to measurement outcome k ∈ {0, 1} of the chosen detector basis."},
            {"sym": r"\langle e_k | \psi \rangle", "meaning": "Inner product (overlap amplitude) between detector eigenstate and incoming state."},
            {"sym": r"P(k)", "meaning": "Born probability of observing detector click k."},
        ],
        "worked_example": (
            "Alice sends |+⟩ = (|0⟩+|1⟩)/√2, and Bob measures in the Z-basis {|0⟩, |1⟩}. "
            "The overlap ⟨0|+⟩ = 1/√2, so P(0) = |1/√2|² = 0.5. If Bob observes 0, the photon collapses to |0⟩. "
            "If Eve did this before Bob, Bob's later X-basis check now sees |0⟩ instead of |+⟩ and gets |−⟩ 50% of the time!"
        ),
        "system_connection": (
            "State collapse on mismatched bases is the physical alarm bell of QKD: Eve's wrong-basis measurements permanently "
            "disturb photons, raising Bob's error rate."
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "If Alice prepares |0⟩ and Bob measures in the X-basis {|+⟩, |−⟩}, what happens?",
                "options": [
                    "Bob gets |+⟩ with 50% probability and |−⟩ with 50% probability.",
                    "Bob always gets |+⟩.",
                    "Bob's detector refuses to click.",
                ],
                "answer_index": 0,
                "explanation": "|⟨+|0⟩|² = (1/√2)² = 0.5 and |⟨−|0⟩|² = 0.5.",
            },
        ],
        "next_slug": "polarization",
    },
    {
        "number": 5,
        "slug": "polarization",
        "title": "Photon Polarization & Optical Bases",
        "short_title": "Photon Polarization",
        "twin_type": "polarization_lab",
        "eli10": "Picture shaking a jump rope through a wooden fence: vertical shakes slip through vertical slats cleanly, horizontal shakes get blocked, and 45° diagonal shakes face a 50/50 coin flip per photon!",
        "what_am_i_looking_at": "Left cyan wave = Shaking 'jump-rope' light tilted at α. Center dark picket-fence shutter = Polarized sunglasses rotated to β. Right emerald wave & vertical bar = Exact Malus's law cos²(α−β) transmitted amplitude!",
        "depth_simple": "In BB84, + basis uses 0° (↑) and 90° (↓), while × basis uses 45° (↗) and 135° (↘). Matching bases give 100% agreement; mismatched bases give 50/50 random outcomes.",
        "depth_intermediate": "Malus's Law gives P_aligned = cos²(α − β) and P_orthogonal = sin²(α − β). Notice 90° difference gives cos²(90°) = 0 (orthogonal!), while 45° gives 0.50.",
        "depth_expert": "Polarization angle α maps to Bloch polar angle θ = 2α in the real XZ plane, explaining why 90° optical rotation (|H⟩ to |V⟩) corresponds to 180° (opposite poles) on the Bloch sphere.",
        "myth_vs_fact": ("Myth: A 45° photon dims into half a photon after a 0° polarizer.", "Fact: A single photon is indivisible—either 100% of its energy triggers the aligned detector or 100% triggers the orthogonal channel."),
        "pencil_challenge": ("Using Malus's law, what is P_aligned if Alice sends 0° and Bob sets his polarizer to 30°?", "cos²(30°) = (√3/2)² = 0.75 (75%)."),
        "objectives": [
            "Visualize horizontal (0°), vertical (90°), diagonal (45°), and anti-diagonal (135°) photon polarization.",
            "Apply Malus's law P = cos²(Δθ) to single-photon polarizers.",
            "Map polarization angles directly onto the Rectilinear (+) and Diagonal (×) QKD bases.",
        ],
        "prerequisites": "Module 4: Quantum Measurement",
        "real_world_problem": (
            "How do physical QKD transmitters actually encode |0⟩, |1⟩, |+⟩, and |−⟩ onto light flying down a fiber or free-space telescope?"
        ),
        "analogy": (
            "Think of polarized sunglasses or a slotted picket fence. Vertical waves slip right through vertical slats, "
            "horizontal waves are blocked completely, and a 45° wave hits a vertical slot with a 50/50 chance of passing or blocking."
        ),
        "analogy_limit": (
            "Classical sunlight dims smoothly to 50% intensity through a 45° polarizer. A single photon cannot split in half—it "
            "either passes whole (detected as 0) or is deflected/absorbed (detected as 1) with probability cos²(Δθ)."
        ),
        "scientific_concept": (
            "In optical BB84, bit 0 and bit 1 are encoded into orthogonal linear polarizations within either the Rectilinear basis (+) "
            "at 0° (↑) / 90° (↓) or the Diagonal basis (×) at 45° (↗) / 135° (↘). A polarizing beam splitter oriented at angle β "
            "transmits a photon prepared at angle α with probability cos²(α − β)."
        ),
        "math_latex": r"|\psi(\alpha)\rangle = \cos\alpha|H\rangle + \sin\alpha|V\rangle, \qquad P_{\text{aligned}} = \cos^2(\alpha - \beta)",
        "symbols": [
            {"sym": r"|H\rangle, |V\rangle", "meaning": "Horizontal (0°) and Vertical (90°) polarization basis states."},
            {"sym": r"\alpha", "meaning": "Prepared photon polarization angle (0°, 90°, 45°, or 135°)."},
            {"sym": r"\beta", "meaning": "Receiver's polarizer / beam-splitter orientation angle."},
        ],
        "worked_example": (
            "Alice sends a 45° photon (bit 0 in Diagonal basis ×). Bob sets his analyzer to Rectilinear basis (β = 0°). "
            "Then Δθ = 45° − 0° = 45°, so P_aligned = cos²(45°) = (√2/2)² = 0.50 (50% chance of H, 50% chance of V)."
        ),
        "system_connection": (
            "Every arrow symbol (↑, ↓, ↗, ↘) in our BB84 Protocol Lab and Reference Diagram 04 represents one of these four polarization states."
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "If Alice sends 45° (↗) and Bob measures with a 45° analyzer (× basis), what is P_aligned?",
                "options": ["100% (cos²(0°) = 1)", "50% (cos²(45°) = 0.5)", "0% (cos²(90°) = 0)"],
                "answer_index": 0,
                "explanation": "Matched basis means α - β = 0°, so Bob recovers Alice's bit deterministically (in an ideal channel).",
            },
        ],
        "next_slug": "uncertainty-no-cloning",
    },
    {
        "number": 6,
        "slug": "uncertainty-no-cloning",
        "title": "Quantum Uncertainty & The No-Cloning Theorem",
        "short_title": "No-Cloning Theorem",
        "twin_type": "no_cloning",
        "eli10": "You can photocopy a printed worksheet all day long, so why can't Eve photocopy a flying qubit? Because quantum rules forbid making an exact twin of an unknown state—any quantum photocopier scrambles the copy and alerts Bob!",
        "what_am_i_looking_at": "Left cyan photon enters the red wireframe 'Attempted Cloner Box'. Instead of two identical cyan photons exiting, two jittering red/amber disturbed states shoot out—visualizing why unknown non-orthogonal states cannot be cloned faithfully.",
        "depth_simple": "If Eve could clone unknown photons, she could keep one copy, send the original untouched to Bob, wait for Alice and Bob to announce bases, and never cause errors. No-Cloning makes that impossible!",
        "depth_intermediate": "For a unitary cloner U(|ψ⟩|s⟩) = |ψ⟩|ψ⟩, inner products must satisfy ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², which holds only if ⟨ψ|φ⟩ = 0 (orthogonal) or 1 (identical)—never for |0⟩ and |+⟩ where ⟨0|+⟩ = 1/√2.",
        "depth_expert": "Optimal symmetric universal quantum cloning achieves maximum fidelity F = 5/6 (83.3%), still introducing measurable disturbance (QBER > 16% on sifted bits) exceeding the 11% BB84 abort threshold.",
        "myth_vs_fact": ("Myth: Quantum states can never be copied under ANY circumstances.", "Fact: KNOWN orthogonal states (like classical |0⟩ and |1⟩ in a known Z-basis) CAN be copied with a CNOT gate; it is cloning UNKNOWN non-orthogonal states that is forbidden."),
        "pencil_challenge": ("Check x = 1/√2. Does x = x² hold?", "No! (1/√2)² = 1/2 ≈ 0.5 ≠ 0.7071 — proving unitary cloning of {|0⟩, |+⟩} is mathematically impossible."),
        "objectives": [
            "Understand why an unknown quantum state cannot be perfectly copied.",
            "Connect Heisenberg/incompatible-basis uncertainty to eavesdropper detection.",
            "Quantify why Eve introduces ~25% QBER under a full Intercept-Resend attack.",
        ],
        "prerequisites": "Module 5: Photon Polarization",
        "real_world_problem": (
            "Wait—what if Eve doesn't measure Alice's photon on the fly? What if Eve builds a quantum photocopier, keeps "
            "an exact clone of Alice's photon, lets the original reach Bob undisturbed, and waits for Alice and Bob to announce bases?"
        ),
        "analogy": (
            "Copying a classical file is like photocopying a printed page. Copying an unknown quantum state is impossible "
            "because quantum evolution is strictly linear and unitary: any device that copies |0⟩ and |1⟩ accurately fails on |+⟩."
        ),
        "analogy_limit": (
            "Note that KNOWN orthogonal states (like |0⟩ and |1⟩ when you already know the basis) CAN be copied—what is forbidden "
            "is a universal cloner for arbitrary unknown non-orthogonal states like {|0⟩, |1⟩, |+⟩, |−⟩}."
        ),
        "scientific_concept": (
            "Wootters, Zurek, and Dieks (1982) proved the No-Cloning Theorem: there exists no unitary operator U such that "
            "U(|ψ⟩|0⟩) = |ψ⟩|ψ⟩ for all arbitrary states |ψ⟩. Because Eve cannot clone an unknown BB84 photon, she must either "
            "measure it (collapsing it with 50% wrong-basis probability, causing 50%×50% = 25% error rate at Bob) or leave it alone."
        ),
        "math_latex": r"\text{Assume } U(|\psi\rangle|s\rangle) = |\psi\rangle|\psi\rangle \implies \langle\psi|\phi\rangle = (\langle\psi|\phi\rangle)^2 \implies \langle\psi|\phi\rangle \in \{0, 1\}",
        "symbols": [
            {"sym": r"U", "meaning": "Hypothetical unitary (inner-product preserving) quantum cloning operator."},
            {"sym": r"|\psi\rangle, |\phi\rangle", "meaning": "Two distinct non-orthogonal quantum states (e.g., |0⟩ and |+⟩)."},
            {"sym": r"\langle\psi|\phi\rangle", "meaning": "State overlap; for |0⟩ and |+⟩ it equals 1/√2, which cannot satisfy x = x²."},
        ],
        "worked_example": (
            "Check x = ⟨0|+⟩ = 1/√2 ≈ 0.7071. Under a unitary cloner, unitarity requires x = x². "
            "But (1/√2)² = 0.5 ≠ 0.7071! Contradiction—therefore no universal quantum photocopier can exist."
        ),
        "system_connection": (
            "No-cloning plus non-orthogonal bases is the fundamental reason Eve cannot passively copy BB84/B92 photons without leaving statistical errors."
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "If Eve intercepts every BB84 photon, guesses a random basis (Z or X), measures, and resends, what average QBER does she cause on Bob's sifted key?",
                "options": ["25%", "0%", "100%"],
                "answer_index": 0,
                "explanation": "Eve picks the wrong basis 50% of the time, randomizing the state; Bob then gets the wrong bit 50% of those times: 0.5 × 0.5 = 25%.",
            },
        ],
        "next_slug": "intro-to-qkd",
    },
    {
        "number": 7,
        "slug": "intro-to-qkd",
        "title": "Introduction to Quantum Key Distribution (QKD)",
        "short_title": "Intro to QKD",
        "twin_type": "complete_qkd",
        "eli10": "All seven puzzle pieces snap together here: Alice sends quantum light flashes on the top wire, talks with Bob on the bottom wire to throw away mismatched guesses and check for spies (QBER), fixes tiny typos, shrinks the key, and locks real secrets!",
        "what_am_i_looking_at": "5 sequential glowing stations along the conveyor belt: (1) Blue Photon Emitter → (2) Cyan Basis Sifter (dropping mismatched grey bits) → (3) Amber QBER Scanner → (4) Violet Parity Fixer → (5) Emerald SHA-256 Privacy Amplifier producing the final armored key!",
        "depth_simple": "QKD has 5 key stages: (1) Send & measure photons, (2) Sift matching bases, (3) Check QBER on a sample, (4) Fix errors (reconciliation), (5) Shrink key (privacy amplification).",
        "depth_intermediate": "Even when QBER is small (e.g. 2% from fiber noise), Alice and Bob must discard leaked error-reconciliation parity bits and compress the key by 1 − 2·H₂(QBER) before deriving an AES key.",
        "depth_expert": "QKD provides information-theoretic security on the key-exchange link under three explicit assumptions: single-photon / decoy-state source integrity, trusted isolated endpoints, and an authenticated classical channel.",
        "myth_vs_fact": ("Myth: Low QBER alone proves a QKD system is 100% unhackable.", "Fact: Without classical channel authentication, detector-side blinding protections, and proper privacy amplification, low QBER alone does not guarantee security."),
        "pencil_challenge": ("Why must Alice and Bob sacrifice part of their sifted key publicly to measure QBER?", "To verify whether Eve disturbed the photons; once revealed publicly, those sample bits are permanently discarded and never used in the final key."),
        "objectives": [
            "Trace the two channels of QKD: Quantum Channel (photons) and Authenticated Classical Channel.",
            "Distinguish raw key, sifted key, reconciled key, and privacy-amplified final secret key.",
            "Understand QKD security assumptions (authentication, device integrity, trusted endpoints).",
        ],
        "prerequisites": "Modules 1–6",
        "real_world_problem": (
            "How do all the quantum pieces—superposition, polarization, measurement collapse, and no-cloning—fit together into "
            "a complete cryptographic protocol that two distant labs can actually run?"
        ),
        "analogy": (
            "Alice sends locked mystery envelopes (quantum photons) through a public corridor. Bob checks which ones he caught "
            "with the right key-shape (basis sifting) over an authenticated public phone call, sacrifices a few to inspect for tampering "
            "(QBER check), fixes minor noise typos (reconciliation), and shrinks the rest into a fresh ultra-secure key (privacy amplification)."
        ),
        "analogy_limit": (
            "The classical channel MUST be authenticated—otherwise Eve could run a Man-in-the-Middle attack pretending to be Bob to Alice "
            "and Alice to Bob! QKD expands an initial authentication trust into unlimited fresh encryption keys."
        ),
        "scientific_concept": (
            "A complete QKD round never stops at raw sifted bits. It proceeds through five mandatory stages: "
            "(1) Quantum transmission & measurement, (2) Basis sifting, (3) Error estimation (QBER), "
            "(4) Classical error reconciliation (leaking parity info), and (5) Privacy amplification (universal hashing) "
            "to strip away any partial knowledge Eve may hold. Only if QBER is below the protocol threshold (~11% for ideal BB84) "
            "is a final secret key accepted."
        ),
        "math_latex": r"\text{QBER} = \frac{N_{\text{err}}}{N_{\text{sample}}}, \qquad r_{\text{sec}} \ge 1 - 2 H_2(\text{QBER})",
        "symbols": [
            {"sym": r"\text{QBER}", "meaning": "Quantum Bit Error Rate — fraction of mismatched bits in the sifted check sample."},
            {"sym": r"H_2(p)", "meaning": "Binary Shannon entropy: −p log₂ p − (1−p) log₂(1−p)."},
            {"sym": r"r_{\text{sec}}", "meaning": "Asymptotic Shor-Preskill secret key fraction per sifted bit (drops to 0 at QBER ≈ 11%)."},
        ],
        "worked_example": (
            "Suppose Alice and Bob obtain 200 sifted bits and test 50 of them, finding 1 error: QBER = 1/50 = 2.0%. "
            "Since H₂(0.02) ≈ 0.1414, 1 − 2(0.1414) ≈ 0.717. Out of the remaining 150 sifted bits, after subtracting "
            "reconciliation parity leaks (~15 bits), privacy amplification yields ~92 bits of final secret key."
        ),
        "system_connection": (
            "Congratulations! You are now ready to launch the 13 Digital Twins, run BB84/B92/E91 simulations, analyze QBER sweeps, "
            "and encrypt live messages in the Secure Communication Centre."
        ),
        "quiz": [
            {
                "id": "q1",
                "question": "Why is an unprocessed sifted BB84 key NOT safe to use directly for AES encryption?",
                "options": [
                    "It still contains channel/noise errors and partial information Eve may have gained before the QBER threshold.",
                    "Sifted bits are not made of 0s and 1s.",
                    "AES cannot accept binary keys.",
                ],
                "answer_index": 0,
                "explanation": "Error reconciliation removes bit mismatches and privacy amplification eliminates Eve's partial mutual information.",
            },
            {
                "id": "q2",
                "question": "What happens if the classical channel in BB84 is NOT authenticated?",
                "options": [
                    "Eve can mount a classical Man-in-the-Middle attack pretending to be Bob to Alice and Alice to Bob.",
                    "Photons move slower down the fiber.",
                    "Polarization angles flip by 90 degrees automatically.",
                ],
                "answer_index": 0,
                "explanation": "QKD requires an authenticated classical channel so Alice and Bob know they are sifting bases with each other.",
            },
        ],
        "next_slug": None,
    },
]

MODULE_MAP = {m["slug"]: m for m in MODULES}
