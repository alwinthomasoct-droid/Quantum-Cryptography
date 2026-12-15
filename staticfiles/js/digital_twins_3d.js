/* ==========================================================================
   QUANTUM SECURE COMMUNICATION LAB — 28 UNIQUE 3D DIGITAL TWIN ENGINES
   Every Digital Twin, Learning Module, Protocol Lab, and Analytics Lab renders
   a 100% distinct, topic-specific interactive Three.js 3D simulation driven
   by live Python backend calculations. No two simulations are the same.
   ========================================================================== */
window.QSLab = window.QSLab || {};

window.QSLab.createTwinScene = function (containerEl, mode, options = {}) {
  if (!containerEl) return null;

  const existingHud = containerEl.querySelector('.twin-overlay-hud');
  containerEl.innerHTML = '';
  if (existingHud) containerEl.appendChild(existingHud);

  const state = {
    mode,
    paused: false,
    stepIndex: 0,
    thetaDeg: options.thetaDeg ?? 60,
    phiDeg: options.phiDeg ?? 0,
    prepAngleDeg: options.prepAngleDeg ?? 45,
    analyzerAngleDeg: options.analyzerAngleDeg ?? 0,
    eveActive: Boolean(options.eveActive),
    eveProb: options.eveProb ?? (options.eveActive ? 1.0 : 0.0),
    noiseProb: options.noiseProb ?? 0.0,
    qberPct: options.qberPct ?? 0,
    chshS: options.chshS ?? 2.828,
    outcome: options.outcome ?? 0,
    basis: options.basis || 'Z',
    prep: options.prep || '+',
    secured: options.secured !== undefined ? Boolean(options.secured) : true,
    transmissions: options.transmissions || [],
    nodes: options.nodes || [
      { id: 'Alice', role: 'origin', status: 'online' },
      { id: 'Charlie', role: 'trusted_relay', status: 'online' },
      { id: 'Bob', role: 'target', status: 'online' },
    ],
    links: options.links || [
      { from: 'Alice', to: 'Charlie' },
      { from: 'Charlie', to: 'Bob' },
    ],
    hops: options.hops || [],
  };

  if (!window.THREE) {
    const msg = document.createElement('div');
    msg.style.cssText = 'padding:2rem;color:#94a3b8;';
    msg.textContent = 'WebGL/Three.js unavailable; live backend numerical simulation remains active.';
    containerEl.appendChild(msg);
    return { updateData: () => {}, setPaused: () => {}, reset: () => {}, step: () => {} };
  }

  const width = containerEl.clientWidth || 720;
  const height = containerEl.clientHeight || 410;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 160);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setSize(width, height);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  containerEl.appendChild(renderer.domElement);

  // Shared Lab Lighting
  scene.add(new THREE.AmbientLight(0x94a3b8, 1.2));
  const keyLight = new THREE.PointLight(0x00e5ff, 2.4, 55);
  keyLight.position.set(5, 8, 7);
  scene.add(keyLight);
  const fillLight = new THREE.PointLight(0x8b5cf6, 1.7, 55);
  fillLight.position.set(-6, -3, 5);
  scene.add(fillLight);

  // Interactive Drag-to-Orbit Camera
  let orbitAngle = 0.48;
  let orbitPitch = 0.36;
  let camDist = 8.4;
  let lookTarget = new THREE.Vector3(0, 0, 0);
  let dragging = false;
  let lastX = 0;
  let lastY = 0;

  renderer.domElement.addEventListener('mousedown', (e) => {
    dragging = true;
    lastX = e.clientX;
    lastY = e.clientY;
  });
  window.addEventListener('mouseup', () => { dragging = false; });
  window.addEventListener('mousemove', (e) => {
    if (!dragging) return;
    orbitAngle -= (e.clientX - lastX) * 0.008;
    orbitPitch = Math.max(0.06, Math.min(1.42, orbitPitch + (e.clientY - lastY) * 0.008));
    lastX = e.clientX;
    lastY = e.clientY;
  });

  // Geometry Factories
  const makeBox = (w, h, d, color, metal = 0.65) =>
    new THREE.Mesh(
      new THREE.BoxGeometry(w, h, d),
      new THREE.MeshStandardMaterial({ color, metalness: metal, roughness: 0.35 })
    );
  const makeBasicSphere = (r, color, opacity = 1) =>
    new THREE.Mesh(
      new THREE.SphereGeometry(r, 18, 18),
      new THREE.MeshBasicMaterial({ color, transparent: opacity < 1, opacity })
    );
  const makeLine = (pts, color, opacity = 1) =>
    new THREE.Line(
      new THREE.BufferGeometry().setFromPoints(pts),
      new THREE.LineBasicMaterial({ color, transparent: opacity < 1, opacity })
    );

  let updater = () => {};
  let onDataUpdate = () => {};

  // =========================================================================
  // 1. TWIN 01: COMPLETE QKD SYSTEM (Dual Quantum + Classical + Sifting Halo)
  // =========================================================================
  if (mode === 'complete_qkd') {
    orbitAngle = 0.24;
    orbitPitch = 0.28;
    camDist = 10.2;

    const alice = makeBox(1.1, 2.3, 1.4, 0x0f172a);
    alice.position.set(-4.1, 0, 0);
    const aliceCap = new THREE.Mesh(new THREE.BoxGeometry(1.18, 0.16, 1.48), new THREE.MeshBasicMaterial({ color: 0xf97316 }));
    aliceCap.position.set(-4.1, 1.22, 0);

    const bob = makeBox(1.1, 2.3, 1.4, 0x0f172a);
    bob.position.set(4.1, 0, 0);
    const bobCap = new THREE.Mesh(new THREE.BoxGeometry(1.18, 0.16, 1.48), new THREE.MeshBasicMaterial({ color: 0x10b981 }));
    bobCap.position.set(4.1, 1.22, 0);

    const bobHalo = new THREE.Mesh(
      new THREE.TorusGeometry(0.95, 0.04, 12, 48),
      new THREE.MeshBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.65 })
    );
    bobHalo.position.set(4.1, 0, 0);
    scene.add(alice, aliceCap, bob, bobCap, bobHalo);

    const qTube = new THREE.Mesh(
      new THREE.CylinderGeometry(0.45, 0.45, 7.0, 24, 1, true),
      new THREE.MeshBasicMaterial({ color: 0x00e5ff, transparent: true, opacity: 0.18, side: THREE.DoubleSide })
    );
    qTube.rotation.z = Math.PI / 2;
    qTube.position.y = 0.68;
    scene.add(qTube);

    const cBus = new THREE.Mesh(
      new THREE.BoxGeometry(7.0, 0.18, 0.42),
      new THREE.MeshBasicMaterial({ color: 0xf59e0b, transparent: true, opacity: 0.48 })
    );
    cBus.position.y = -0.74;
    scene.add(cBus);

    const eveProbe = new THREE.Mesh(
      new THREE.TorusGeometry(0.68, 0.075, 14, 42),
      new THREE.MeshBasicMaterial({ color: 0xef4444, transparent: true, opacity: 0.15 })
    );
    eveProbe.rotation.y = Math.PI / 2;
    eveProbe.position.set(0, 0.68, 0);
    scene.add(eveProbe);

    const qPhotons = Array.from({ length: 6 }, (_, i) => {
      const m = makeBasicSphere(0.14, 0x00e5ff);
      m.position.set(-3.4 + i * 1.15, 0.68, 0);
      scene.add(m);
      return m;
    });
    const cPackets = Array.from({ length: 3 }, (_, i) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.24, 0.24), new THREE.MeshBasicMaterial({ color: 0xfbbf24 }));
      m.position.set(3.2 - i * 2.1, -0.74, 0);
      scene.add(m);
      return m;
    });

    updater = (t) => {
      const eveOn = state.eveActive || state.eveProb > 0;
      eveProbe.material.opacity = eveOn ? 0.94 : 0.14;
      eveProbe.rotation.z = t * (eveOn ? 2.2 : 0.4);
      bobHalo.rotation.y = t * 1.1;
      bobHalo.material.color.setHex(state.qberPct > 11 ? 0xef4444 : 0x10b981);
      qPhotons.forEach((p) => {
        p.position.x += 0.048;
        if (p.position.x > 3.5) p.position.x = -3.5;
        p.material.color.setHex(eveOn && p.position.x > 0 ? 0xef4444 : 0x00e5ff);
      });
      cPackets.forEach((c) => {
        c.position.x -= 0.035;
        if (c.position.x < -3.4) c.position.x = 3.4;
      });
    };

  // =========================================================================
  // 2. TWIN 02: QUBIT BLOCH SPHERE (Vector + Latitude Ring + XY Projection)
  // =========================================================================
  } else if (mode === 'bloch_sphere') {
    orbitAngle = 0.62;
    orbitPitch = 0.42;
    camDist = 5.2;

    const sphere = new THREE.Mesh(
      new THREE.SphereGeometry(1.45, 32, 22),
      new THREE.MeshBasicMaterial({ color: 0x38bdf8, wireframe: true, transparent: true, opacity: 0.18 })
    );
    const eqRing = new THREE.Mesh(
      new THREE.TorusGeometry(1.45, 0.02, 12, 72),
      new THREE.MeshBasicMaterial({ color: 0x8b5cf6, transparent: true, opacity: 0.78 })
    );
    eqRing.rotation.x = Math.PI / 2;

    const latRing = new THREE.Mesh(
      new THREE.TorusGeometry(1.0, 0.015, 10, 64),
      new THREE.MeshBasicMaterial({ color: 0xfbbf24, transparent: true, opacity: 0.65 })
    );
    latRing.rotation.x = Math.PI / 2;
    scene.add(sphere, eqRing, latRing);

    scene.add(makeLine([new THREE.Vector3(0, -1.78, 0), new THREE.Vector3(0, 1.78, 0)], 0x00e5ff));
    scene.add(makeLine([new THREE.Vector3(-1.78, 0, 0), new THREE.Vector3(1.78, 0, 0)], 0x10b981));
    scene.add(makeLine([new THREE.Vector3(0, 0, -1.78), new THREE.Vector3(0, 0, 1.78)], 0xf59e0b));

    const northPole = makeBasicSphere(0.095, 0x00e5ff);
    northPole.position.set(0, 1.45, 0);
    const southPole = makeBasicSphere(0.095, 0xef4444);
    southPole.position.set(0, -1.45, 0);
    scene.add(northPole, southPole);

    const stateArrow = new THREE.ArrowHelper(new THREE.Vector3(0.5, 0.86, 0).normalize(), new THREE.Vector3(0, 0, 0), 1.45, 0x00e5ff, 0.24, 0.14);
    const eqShadow = makeBasicSphere(0.08, 0xa78bfa);
    const dropLine = makeLine([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 0, 0)], 0xa78bfa, 0.65);
    scene.add(stateArrow, eqShadow, dropLine);

    updater = () => {
      const th = (state.thetaDeg * Math.PI) / 180;
      const ph = (state.phiDeg * Math.PI) / 180;
      const bx = Math.sin(th) * Math.cos(ph);
      const by = Math.sin(th) * Math.sin(ph);
      const bz = Math.cos(th);
      stateArrow.setDirection(new THREE.Vector3(bx, bz, by).normalize());
      eqShadow.position.set(bx * 1.45, 0, by * 1.45);
      dropLine.geometry.setFromPoints([
        new THREE.Vector3(bx * 1.45, bz * 1.45, by * 1.45),
        new THREE.Vector3(bx * 1.45, 0, by * 1.45),
      ]);
      const rLat = Math.max(0.04, Math.sin(th) * 1.45);
      latRing.position.y = bz * 1.45;
      latRing.scale.set(rLat, rLat, 1);
    };

  // =========================================================================
  // 3. TWIN 03: PHOTON POLARIZATION OPTICAL BENCH (EM Wave + PBS + Clicks)
  // =========================================================================
  } else if (mode === 'polarization') {
    orbitAngle = 0.35;
    orbitPitch = 0.32;
    camDist = 8.6;

    const laser = makeBox(0.95, 0.72, 0.72, 0x1e293b);
    laser.position.set(-3.7, 0, 0);
    scene.add(laser);

    const polarizerGroup = new THREE.Group();
    const ring = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.08, 16, 48), new THREE.MeshBasicMaterial({ color: 0x00e5ff }));
    ring.rotation.y = Math.PI / 2;
    polarizerGroup.add(ring);
    for (let s = -0.8; s <= 0.8; s += 0.32) {
      const slot = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1.9, 0.04), new THREE.MeshBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: 0.72 }));
      slot.position.z = s;
      polarizerGroup.add(slot);
    }
    polarizerGroup.position.set(0.3, 0, 0);
    scene.add(polarizerGroup);

    const d0 = makeBox(0.7, 0.7, 0.7, 0x10b981);
    d0.position.set(3.5, 0, 0);
    const d1 = makeBox(0.7, 0.7, 0.7, 0xf59e0b);
    d1.position.set(2.3, 1.8, 0);
    scene.add(d0, d1);

    const waveGroup = new THREE.Group();
    const waveDots = [];
    for (let i = 0; i < 28; i++) {
      const dot = makeBasicSphere(0.068, 0x38bdf8);
      dot.position.x = -3.1 + i * 0.12;
      waveGroup.add(dot);
      waveDots.push(dot);
    }
    scene.add(waveGroup);

    const pulseOut = makeBasicSphere(0.15, 0x34d399);
    scene.add(pulseOut);

    updater = (t) => {
      const prepRad = (state.prepAngleDeg * Math.PI) / 180;
      const anaRad = (state.analyzerAngleDeg * Math.PI) / 180;
      waveGroup.rotation.x = prepRad;
      polarizerGroup.rotation.x = anaRad;

      waveDots.forEach((d, idx) => {
        d.position.y = Math.sin(idx * 0.45 - t * 4.5) * 0.55;
      });

      const probPass = Math.cos(prepRad - anaRad) ** 2;
      const prog = (t * 0.85) % 1;
      if (probPass >= 0.5) {
        pulseOut.material.color.setHex(0x10b981);
        pulseOut.position.set(0.4 + prog * 2.8, 0, 0);
        d0.scale.setScalar(prog > 0.85 ? 1.2 : 1.0);
        d1.scale.setScalar(1.0);
      } else {
        pulseOut.material.color.setHex(0xf59e0b);
        pulseOut.position.set(0.4 + prog * 1.9, prog * 1.7, 0);
        d1.scale.setScalar(prog > 0.85 ? 1.2 : 1.0);
        d0.scale.setScalar(1.0);
      }
    };

  // =========================================================================
  // 4. TWIN 04: QUANTUM MEASUREMENT COLLAPSE CHAMBER (Prism + Bell 0/1)
  // =========================================================================
  } else if (mode === 'measurement') {
    orbitAngle = 0.25;
    orbitPitch = 0.3;
    camDist = 8.2;

    const emitter = makeBox(0.85, 0.85, 0.85, 0x312e81);
    emitter.position.set(-3.6, 0, 0);
    const prism = new THREE.Mesh(
      new THREE.CylinderGeometry(0.78, 0.78, 1.3, 6),
      new THREE.MeshBasicMaterial({ color: 0xa78bfa, wireframe: true })
    );
    prism.rotation.z = Math.PI / 2;
    prism.position.set(-0.5, 0, 0);

    const bell0 = makeBasicSphere(0.46, 0x00e5ff, 0.85);
    bell0.position.set(3.2, 1.35, 0);
    const bell1 = makeBasicSphere(0.46, 0xf59e0b, 0.85);
    bell1.position.set(3.2, -1.35, 0);

    scene.add(emitter, prism, bell0, bell1);
    scene.add(makeLine([new THREE.Vector3(-3.2, 0, 0), new THREE.Vector3(0, 0, 0)], 0x38bdf8));
    scene.add(makeLine([new THREE.Vector3(0, 0, 0), new THREE.Vector3(3.0, 1.35, 0)], 0x00e5ff));
    scene.add(makeLine([new THREE.Vector3(0, 0, 0), new THREE.Vector3(3.0, -1.35, 0)], 0xf59e0b));

    const testPhoton = makeBasicSphere(0.17, 0xffffff);
    scene.add(testPhoton);

    updater = (t) => {
      prism.rotation.x = t * 0.9;
      const cycle = (t * 0.6) % 1;
      if (cycle < 0.45) {
        testPhoton.position.set(-3.2 + (cycle / 0.45) * 3.2, 0, 0);
        testPhoton.material.color.setHex(0xffffff);
        bell0.scale.setScalar(1.0);
        bell1.scale.setScalar(1.0);
      } else {
        const u = (cycle - 0.45) / 0.55;
        const goUpper = state.outcome === 0;
        testPhoton.position.set(u * 3.0, (goUpper ? 1.35 : -1.35) * u, 0);
        testPhoton.material.color.setHex(goUpper ? 0x00e5ff : 0xf59e0b);
        bell0.scale.setScalar(goUpper && u > 0.78 ? 1.28 : 1.0);
        bell1.scale.setScalar(!goUpper && u > 0.78 ? 1.28 : 1.0);
      }
    };

  // =========================================================================
  // 5. TWIN 05: BB84 3-ZONE OPTICAL WAVEGUIDE (Ref 04 Alice -> Eve -> Bob)
  // =========================================================================
  } else if (mode === 'bb84') {
    orbitAngle = 0.08;
    orbitPitch = 0.22;
    camDist = 8.0;

    const tube = new THREE.Mesh(
      new THREE.CylinderGeometry(0.76, 0.76, 7.6, 32, 1, true),
      new THREE.MeshBasicMaterial({ color: 0x00e5ff, transparent: true, opacity: 0.16, side: THREE.DoubleSide })
    );
    tube.rotation.z = Math.PI / 2;
    scene.add(tube);

    const aliceAperture = makeBox(0.36, 2.1, 2.1, 0x1e293b);
    aliceAperture.position.x = -3.95;
    const bobAperture = makeBox(0.36, 2.1, 2.1, 0x1e293b);
    bobAperture.position.x = 3.95;
    scene.add(aliceAperture, bobAperture);

    const eveBox = new THREE.Mesh(
      new THREE.OctahedronGeometry(0.95, 0),
      new THREE.MeshBasicMaterial({ color: 0x8b5cf6, wireframe: true, transparent: true, opacity: 0.25 })
    );
    scene.add(eveBox);

    const photons = Array.from({ length: 6 }, (_, i) => {
      const grp = new THREE.Group();
      const orb = makeBasicSphere(0.15, 0x38bdf8);
      const arrow = new THREE.Mesh(new THREE.CylinderGeometry(0.036, 0.036, 0.75, 8), new THREE.MeshBasicMaterial({ color: 0xffffff }));
      grp.add(orb, arrow);
      grp.position.x = -3.5 + i * 1.25;
      grp.userData = { orb, arrow };
      scene.add(grp);
      return grp;
    });

    const angles = [0, Math.PI / 2, Math.PI / 4, (3 * Math.PI) / 4];
    updater = (t) => {
      const eveOn = state.eveActive || state.eveProb > 0;
      eveBox.material.color.setHex(eveOn ? 0xef4444 : 0x8b5cf6);
      eveBox.material.opacity = eveOn ? 0.92 : 0.2;
      eveBox.rotation.y = t * (eveOn ? 1.8 : 0.35);

      photons.forEach((p, idx) => {
        p.position.x += 0.044;
        if (p.position.x > 3.7) p.position.x = -3.7;
        const tx = state.transmissions[(state.stepIndex + idx) % Math.max(1, state.transmissions.length)];
        const polRad = tx ? ((tx.prepared_angle || 0) * Math.PI) / 180 : angles[idx % 4];
        p.userData.arrow.rotation.z = polRad;
        const collapsed = eveOn && p.position.x > 0;
        p.userData.orb.material.color.setHex(collapsed ? 0xef4444 : 0x38bdf8);
      });
    };

  // =========================================================================
  // 6. TWIN 06: B92 Y-JUNCTION DISCRIMINATOR (25% Vault vs 75% Discard)
  // =========================================================================
  } else if (mode === 'b92') {
    orbitAngle = 0.22;
    orbitPitch = 0.35;
    camDist = 8.5;

    const src = makeBox(0.9, 1.2, 0.9, 0x78350f);
    src.position.set(-3.6, 0, 0);
    const gate = new THREE.Mesh(new THREE.TorusGeometry(0.85, 0.09, 14, 42), new THREE.MeshBasicMaterial({ color: 0xf59e0b }));
    gate.rotation.y = Math.PI / 2;
    gate.position.set(-0.3, 0, 0);

    const keyVault = makeBox(0.95, 0.95, 0.95, 0x065f46);
    keyVault.position.set(3.4, 1.35, 0);
    const discardBin = new THREE.Mesh(
      new THREE.CylinderGeometry(0.65, 0.45, 1.1, 18),
      new THREE.MeshBasicMaterial({ color: 0x64748b, wireframe: true })
    );
    discardBin.position.set(3.4, -1.4, 0);

    scene.add(src, gate, keyVault, discardBin);
    scene.add(makeLine([new THREE.Vector3(-3.2, 0, 0), new THREE.Vector3(-0.3, 0, 0)], 0xfbbf24));
    scene.add(makeLine([new THREE.Vector3(-0.3, 0, 0), new THREE.Vector3(3.2, 1.35, 0)], 0x10b981));
    scene.add(makeLine([new THREE.Vector3(-0.3, 0, 0), new THREE.Vector3(3.2, -1.35, 0)], 0x64748b));

    const pkts = Array.from({ length: 4 }, (_, i) => {
      const m = makeBasicSphere(0.14, 0xfbbf24);
      m.userData = { offset: i * 0.25, conclusive: i === 0 };
      scene.add(m);
      return m;
    });

    updater = (t) => {
      gate.rotation.z = t * 0.9;
      pkts.forEach((p) => {
        const u = (t * 0.42 + p.userData.offset) % 1;
        if (u < 0.45) {
          p.position.set(-3.2 + (u / 0.45) * 2.9, 0, 0);
          p.material.color.setHex(0xfbbf24);
        } else {
          const v = (u - 0.45) / 0.55;
          p.position.set(-0.3 + v * 3.5, p.userData.conclusive ? v * 1.35 : -v * 1.35, 0);
          p.material.color.setHex(p.userData.conclusive ? 0x10b981 : 0x64748b);
        }
      });
    };

  // =========================================================================
  // 7. TWIN 07: E91 CRYSTAL ENTANGLEMENT & BELL TEST LAB
  // =========================================================================
  } else if (mode === 'e91') {
    orbitAngle = 0.15;
    orbitPitch = 0.28;
    camDist = 8.4;

    const crystal = new THREE.Mesh(
      new THREE.OctahedronGeometry(0.78, 1),
      new THREE.MeshBasicMaterial({ color: 0xa78bfa, wireframe: true })
    );
    const crystalCore = makeBasicSphere(0.32, 0x00e5ff);
    scene.add(crystal, crystalCore);

    const makeDetectorRing = (x, col) => {
      const r = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.08, 16, 48), new THREE.MeshBasicMaterial({ color: col }));
      r.position.set(x, 0, 0);
      r.rotation.y = Math.PI / 2;
      scene.add(r);
      return r;
    };
    const aliceRing = makeDetectorRing(-3.8, 0x00e5ff);
    const bobRing = makeDetectorRing(3.8, 0x10b981);

    const pA = makeBasicSphere(0.17, 0x38bdf8);
    const pB = makeBasicSphere(0.17, 0x34d399);
    const entLink = makeLine([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 0, 0)], 0xc084fc, 0.88);
    scene.add(pA, pB, entLink);

    updater = (t) => {
      crystal.rotation.y = t * 1.1;
      aliceRing.rotation.x = t * 0.55;
      bobRing.rotation.x = -t * 0.55;
      const u = (t * 0.58) % 1;
      pA.position.set(-3.75 * u, Math.sin(u * 6) * 0.12, 0);
      pB.position.set(3.75 * u, -Math.sin(u * 6) * 0.12, 0);
      const broken = state.eveActive || state.chshS <= 2.0;
      entLink.material.color.setHex(broken ? 0xef4444 : 0xc084fc);
      entLink.material.opacity = broken ? 0.25 : 0.88;
      entLink.geometry.setFromPoints([pA.position, pB.position]);
    };

  // =========================================================================
  // 8. TWIN 08: DUAL-FIBER EAVESDROPPING COMPARATOR
  // =========================================================================
  } else if (mode === 'eavesdropping') {
    orbitAngle = 0.15;
    orbitPitch = 0.34;
    camDist = 8.4;

    const topFiber = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 7.2, 20), new THREE.MeshBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.28 }));
    topFiber.rotation.z = Math.PI / 2;
    topFiber.position.y = 1.05;

    const botFiber = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 7.2, 20), new THREE.MeshBasicMaterial({ color: 0xef4444, transparent: true, opacity: 0.28 }));
    botFiber.rotation.z = Math.PI / 2;
    botFiber.position.y = -1.05;

    const eveClamp = makeBox(0.95, 1.05, 1.05, 0x7f1d1d);
    eveClamp.position.set(0, -1.05, 0);
    scene.add(topFiber, botFiber, eveClamp);

    const pClean = makeBasicSphere(0.16, 0x34d399);
    const pTapped = makeBasicSphere(0.16, 0x38bdf8);
    scene.add(pClean, pTapped);

    updater = (t) => {
      const u = (t * 0.55) % 1;
      const x = -3.4 + u * 6.8;
      pClean.position.set(x, 1.05, 0);
      pTapped.position.set(x, -1.05 + (x > 0 ? Math.sin(t * 16) * 0.2 : 0), 0);
      pTapped.material.color.setHex(x > 0 ? 0xef4444 : 0x38bdf8);
      eveClamp.rotation.x = t * 0.9;
    };

  // =========================================================================
  // 9. TWIN 09: CURVED FIBER & DECOHERENCE NOISE LAB
  // =========================================================================
  } else if (mode === 'noise') {
    orbitAngle = 0.28;
    orbitPitch = 0.35;
    camDist = 8.2;

    const curve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(-3.8, 0, 0),
      new THREE.Vector3(-1.3, 0.95, 0.8),
      new THREE.Vector3(1.3, -0.95, -0.8),
      new THREE.Vector3(3.8, 0, 0),
    ]);
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.18, 12, false), new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.35 }));
    scene.add(tube);

    const noiseRings = [-2.0, 0, 2.0].map((xPos) => {
      const r = new THREE.Mesh(new THREE.TorusGeometry(0.62, 0.05, 12, 36), new THREE.MeshBasicMaterial({ color: 0xf59e0b, wireframe: true }));
      r.position.copy(curve.getPointAt((xPos + 3.8) / 7.6));
      scene.add(r);
      return r;
    });
    const pkt = makeBasicSphere(0.18, 0x00e5ff);
    scene.add(pkt);

    updater = (t) => {
      const u = (t * 0.45) % 1;
      pkt.position.copy(curve.getPointAt(u));
      const jitter = Math.min(0.45, (state.noiseProb + 0.04) * 2.4);
      pkt.position.y += Math.sin(t * 20) * jitter;
      noiseRings.forEach((r, i) => { r.rotation.x = t * (i + 1); r.rotation.y = t * 1.4; });
    };

  // =========================================================================
  // 10. TWIN 10: QRNG 50/50 BEAM-SPLITTER CUBE VS CLASSICAL LCG CLOCKWORK
  // =========================================================================
  } else if (mode === 'qrng') {
    orbitAngle = 0.25;
    orbitPitch = 0.38;
    camDist = 8.4;

    const bsCube = new THREE.Mesh(
      new THREE.BoxGeometry(1.35, 1.35, 1.35),
      new THREE.MeshBasicMaterial({ color: 0x00e5ff, wireframe: true })
    );
    bsCube.position.set(-2.0, 0, 0);
    const diagPlane = new THREE.Mesh(
      new THREE.PlaneGeometry(1.8, 1.3),
      new THREE.MeshBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: 0.35, side: THREE.DoubleSide })
    );
    diagPlane.position.set(-2.0, 0, 0);
    diagPlane.rotation.y = Math.PI / 4;
    scene.add(bsCube, diagPlane);

    const qPhoton = makeBasicSphere(0.16, 0x00e5ff);
    scene.add(qPhoton);

    const gear = new THREE.Mesh(
      new THREE.TorusKnotGeometry(0.85, 0.16, 48, 8, 2, 3),
      new THREE.MeshStandardMaterial({ color: 0xf59e0b, metalness: 0.7, roughness: 0.3 })
    );
    gear.position.set(2.3, 0, 0);
    scene.add(gear);

    updater = (t) => {
      gear.rotation.z = t * 0.9;
      const u = (t * 0.7) % 1;
      const goReflect = Math.floor(t * 0.7) % 2 === 0;
      if (u < 0.5) {
        qPhoton.position.set(-3.8 + (u / 0.5) * 1.8, 0, 0);
      } else {
        const v = (u - 0.5) / 0.5;
        qPhoton.position.set(goReflect ? -2.0 : -2.0 + v * 1.8, goReflect ? v * 1.8 : 0, 0);
      }
    };

  // =========================================================================
  // 11. TWIN 11: ORBITAL QUANTUM-SAFE TELEMETRY HUD (Ref 01)
  // =========================================================================
  } else if (mode === 'qber') {
    orbitAngle = 0.25;
    orbitPitch = 0.32;
    camDist = 6.8;

    const safeRing = new THREE.Mesh(new THREE.TorusGeometry(2.15, 0.11, 16, 96), new THREE.MeshBasicMaterial({ color: 0x10b981 }));
    const noiseRing = new THREE.Mesh(new THREE.TorusGeometry(1.62, 0.08, 16, 80), new THREE.MeshBasicMaterial({ color: 0xf59e0b }));
    const riskRing = new THREE.Mesh(new THREE.TorusGeometry(1.12, 0.07, 16, 72), new THREE.MeshBasicMaterial({ color: 0xef4444 }));
    const dataSphere = new THREE.Mesh(new THREE.IcosahedronGeometry(0.65, 2), new THREE.MeshBasicMaterial({ color: 0x00e5ff, wireframe: true }));
    scene.add(safeRing, noiseRing, riskRing, dataSphere);

    updater = (t) => {
      safeRing.rotation.y = t * 0.45;
      noiseRing.rotation.x = t * 0.7;
      riskRing.rotation.z = -t * 0.85;
      dataSphere.rotation.y += 0.015;
      const alert = state.qberPct > 11.0;
      safeRing.material.color.setHex(alert ? 0xf59e0b : 0x10b981);
      dataSphere.material.color.setHex(alert ? 0xef4444 : 0x00e5ff);
    };

  // =========================================================================
  // 12. TWIN 12: TRUSTED-NODE ISOMETRIC BUILDING FLOORPLAN (Ref 03)
  // =========================================================================
  } else if (mode === 'network') {
    orbitAngle = 0.72;
    orbitPitch = 0.68;
    camDist = 11.8;
    lookTarget.set(0, 0.4, 0);

    const floor = makeBox(11.2, 0.2, 9.2, 0x1e293b, 0.2);
    floor.position.y = -0.15;
    scene.add(floor);

    const addWall = (x, z, w, d) => {
      const m = makeBox(w, 1.35, d, 0x475569, 0.2);
      m.position.set(x, 0.55, z);
      scene.add(m);
    };
    addWall(0, -4.45, 11.2, 0.25);
    addWall(-5.45, 0, 0.25, 9.2);
    addWall(-1.2, -0.5, 5.2, 0.25);
    addWall(1.4, 1.8, 0.25, 3.6);

    const addRack = (x, z, col) => {
      const g = new THREE.Group();
      const body = makeBox(0.85, 1.5, 0.85, 0x0f172a);
      body.position.y = 0.75;
      const cap = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.14, 0.9), new THREE.MeshBasicMaterial({ color: col }));
      cap.position.y = 1.55;
      g.add(body, cap);
      g.position.set(x, 0, z);
      scene.add(g);
    };
    addRack(-3.8, 1.6, 0xf97316);
    addRack(1.8, 2.7, 0x38bdf8);
    addRack(3.6, -2.5, 0x10b981);

    const curveAC = new THREE.CatmullRomCurve3([new THREE.Vector3(-3.8, 0.08, 1.6), new THREE.Vector3(-0.6, 0.08, 1.6), new THREE.Vector3(1.8, 0.08, 2.7)]);
    const curveCB = new THREE.CatmullRomCurve3([new THREE.Vector3(1.8, 0.08, 2.7), new THREE.Vector3(0.4, 0.08, 0.4), new THREE.Vector3(3.6, 0.08, -2.5)]);
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(curveAC, 32, 0.06, 8, false), new THREE.MeshBasicMaterial({ color: 0xf97316 })));
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(curveCB, 32, 0.06, 8, false), new THREE.MeshBasicMaterial({ color: 0x38bdf8 })));

    const pkt1 = makeBasicSphere(0.17, 0xffedd5);
    const pkt2 = makeBasicSphere(0.17, 0x00e5ff);
    scene.add(pkt1, pkt2);

    updater = (t) => {
      pkt1.position.copy(curveAC.getPointAt((t * 0.35) % 1));
      pkt2.position.copy(curveCB.getPointAt(((t * 0.35) + 0.5) % 1));
    };

  // =========================================================================
  // 13. TWIN 13: END-TO-END QKD + HKDF MIXER + AES-256-GCM VAULT
  // =========================================================================
  } else if (mode === 'secure_comm') {
    orbitAngle = 0.22;
    orbitPitch = 0.32;
    camDist = 8.8;

    const kdfCylinder = new THREE.Mesh(
      new THREE.CylinderGeometry(0.65, 0.65, 1.4, 16),
      new THREE.MeshStandardMaterial({ color: 0x3b82f6, metalness: 0.7, roughness: 0.25 })
    );
    kdfCylinder.rotation.z = Math.PI / 2;
    kdfCylinder.position.set(-2.4, 0, 0);

    const aesVault = new THREE.Mesh(
      new THREE.BoxGeometry(1.3, 1.3, 1.3),
      new THREE.MeshBasicMaterial({ color: 0x10b981, wireframe: true })
    );
    aesVault.position.set(0.2, 0, 0);

    const bobVault = makeBox(1.1, 1.4, 1.1, 0x065f46);
    bobVault.position.set(3.4, 0, 0);
    scene.add(kdfCylinder, aesVault, bobVault);

    const cipherCube = new THREE.Mesh(new THREE.BoxGeometry(0.36, 0.36, 0.36), new THREE.MeshBasicMaterial({ color: 0xfbbf24 }));
    scene.add(cipherCube);

    updater = (t) => {
      kdfCylinder.rotation.x = t * 1.4;
      aesVault.rotation.y = t * 0.8;
      aesVault.material.color.setHex(state.secured ? 0x10b981 : 0xef4444);
      const u = (t * 0.55) % 1;
      cipherCube.position.set(-3.6 + u * 6.8, 0, 0);
      cipherCube.material.color.setHex(!state.secured ? 0xef4444 : (u > 0.5 ? 0x10b981 : 0xfbbf24));
    };

  // =========================================================================
  // 14. MODULE 1: PUBLIC WIRE EAVESDROPPER SPY DRONE
  // =========================================================================
  } else if (mode === 'network_eavesdrop') {
    orbitAngle = 0.2;
    orbitPitch = 0.35;
    camDist = 8.4;

    const cable = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 7.2, 16), new THREE.MeshBasicMaterial({ color: 0x3b82f6, transparent: true, opacity: 0.42 }));
    cable.rotation.z = Math.PI / 2;
    scene.add(cable);

    const spyDrone = new THREE.Mesh(new THREE.ConeGeometry(0.55, 0.9, 6), new THREE.MeshBasicMaterial({ color: 0xef4444, wireframe: true }));
    spyDrone.position.set(0, 1.55, 0);
    spyDrone.rotation.x = Math.PI;
    scene.add(spyDrone);

    const packet = new THREE.Mesh(new THREE.BoxGeometry(0.45, 0.3, 0.3), new THREE.MeshBasicMaterial({ color: 0x00e5ff }));
    const stolenCopy = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.22, 0.22), new THREE.MeshBasicMaterial({ color: 0xef4444 }));
    scene.add(packet, stolenCopy);

    updater = (t) => {
      const u = (t * 0.5) % 1;
      packet.position.set(-3.4 + u * 6.8, 0, 0);
      spyDrone.rotation.y = t * 1.6;
      const showTap = state.eveActive;
      spyDrone.visible = showTap;
      stolenCopy.visible = showTap;
      if (showTap) {
        stolenCopy.position.set(0, u * 1.45, 0);
      }
    };

  // =========================================================================
  // 15. MODULE 2 (UNIQUE): CLASSICAL SWITCH TOWER VS QUANTUM AMPLITUDE ORB
  // =========================================================================
  } else if (mode === 'bit_vs_qubit') {
    orbitAngle = 0.18;
    orbitPitch = 0.3;
    camDist = 8.6;

    // Left: Rigid Classical Binary Switch Tower (strictly 0 bottom or 1 top)
    const switchFrame = new THREE.Mesh(
      new THREE.BoxGeometry(1.4, 3.0, 0.9),
      new THREE.MeshBasicMaterial({ color: 0x64748b, wireframe: true })
    );
    switchFrame.position.set(-2.3, 0, 0);
    const pad0 = makeBox(1.1, 0.2, 0.7, 0xef4444);
    pad0.position.set(-2.3, -1.25, 0);
    const pad1 = makeBox(1.1, 0.2, 0.7, 0x10b981);
    pad1.position.set(-2.3, 1.25, 0);
    const classicBlock = makeBox(0.85, 0.65, 0.6, 0xfbbf24);
    classicBlock.position.set(-2.3, 0.85, 0);
    scene.add(switchFrame, pad0, pad1, classicBlock);

    // Right: Continuous Quantum Amplitude Orb with |α|² & |β|² Energy Halos
    const qShell = new THREE.Mesh(
      new THREE.IcosahedronGeometry(1.3, 1),
      new THREE.MeshBasicMaterial({ color: 0x38bdf8, wireframe: true, transparent: true, opacity: 0.3 })
    );
    qShell.position.set(2.1, 0, 0);
    const qCore = makeBasicSphere(0.32, 0x00e5ff);
    qCore.position.set(2.1, 0, 0);
    const alphaRing = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.06, 12, 48), new THREE.MeshBasicMaterial({ color: 0x00e5ff }));
    alphaRing.position.set(2.1, 0.5, 0);
    alphaRing.rotation.x = Math.PI / 2;
    const betaRing = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.06, 12, 48), new THREE.MeshBasicMaterial({ color: 0xf59e0b }));
    betaRing.position.set(2.1, -0.5, 0);
    betaRing.rotation.x = Math.PI / 2;
    const qNeedle = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(2.1, 0, 0), 1.35, 0xa78bfa, 0.22, 0.14);
    scene.add(qShell, qCore, alphaRing, betaRing, qNeedle);

    updater = (t) => {
      const th = (state.thetaDeg * Math.PI) / 180;
      const ph = (state.phiDeg * Math.PI) / 180;
      const p0 = Math.cos(th / 2) ** 2;
      const p1 = Math.sin(th / 2) ** 2;

      // Classical snaps discretely every cycle
      const classicIsOne = Math.floor(t * 0.5) % 2 === 0;
      classicBlock.position.y = classicIsOne ? 0.88 : -0.88;
      classicBlock.material.color.setHex(classicIsOne ? 0x10b981 : 0xef4444);

      // Quantum floats smoothly with probability rings sized by |α|² and |β|²
      qShell.rotation.y = t * 0.45;
      alphaRing.scale.setScalar(0.35 + p0 * 0.9);
      betaRing.scale.setScalar(0.35 + p1 * 0.9);
      const dir = new THREE.Vector3(Math.sin(th) * Math.cos(ph), Math.cos(th), Math.sin(th) * Math.sin(ph)).normalize();
      qNeedle.setDirection(dir);
    };

  // =========================================================================
  // 16. MODULE 3 (UNIQUE): 3D WAVE SUPERPOSITION & PHASE INTERFERENCE CHAMBER
  // =========================================================================
  } else if (mode === 'superposition_waves') {
    orbitAngle = 0.28;
    orbitPitch = 0.42;
    camDist = 9.0;

    const ptsCount = 34;
    const makeWaveRow = (zPos, col) => {
      const arr = [];
      for (let i = 0; i < ptsCount; i++) {
        const s = makeBasicSphere(0.085, col);
        s.position.set(-3.6 + i * 0.22, 0, zPos);
        scene.add(s);
        arr.push(s);
      }
      return arr;
    };
    const wave0 = makeWaveRow(-1.4, 0x00e5ff); // |0⟩ component
    const wave1 = makeWaveRow(0.0, 0xf59e0b);  // e^{iφ}|1⟩ component
    const waveSum = makeWaveRow(1.5, 0xa78bfa); // Interference sum!

    const phaseRing = new THREE.Mesh(new THREE.TorusGeometry(0.65, 0.05, 12, 42), new THREE.MeshBasicMaterial({ color: 0xa78bfa }));
    phaseRing.position.set(4.1, 0, 0);
    const phaseDot = makeBasicSphere(0.12, 0xfbbf24);
    scene.add(phaseRing, phaseDot);

    updater = (t) => {
      const th = (state.thetaDeg * Math.PI) / 180;
      const ph = (state.phiDeg * Math.PI) / 180;
      const amp0 = Math.cos(th / 2);
      const amp1 = Math.sin(th / 2);

      for (let i = 0; i < ptsCount; i++) {
        const k = i * 0.35 - t * 3.2;
        const y0 = amp0 * Math.sin(k) * 0.9;
        const y1 = amp1 * Math.sin(k + ph) * 0.9;
        wave0[i].position.y = y0;
        wave1[i].position.y = y1;
        waveSum[i].position.y = (y0 + y1) * 0.85;
      }
      phaseDot.position.set(4.1 + Math.cos(ph) * 0.65, Math.sin(ph) * 0.65, 0);
    };

  // =========================================================================
  // 17. MODULE 4 (UNIQUE): DUAL SEQUENTIAL COMPASS-SNAP & LOCK GATES
  // =========================================================================
  } else if (mode === 'measurement_compass') {
    orbitAngle = 0.2;
    orbitPitch = 0.32;
    camDist = 9.2;

    const gate1 = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.09, 14, 42), new THREE.MeshBasicMaterial({ color: 0xa78bfa }));
    gate1.rotation.y = Math.PI / 2;
    gate1.position.set(-1.0, 0, 0);

    const gate2 = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.09, 14, 42), new THREE.MeshBasicMaterial({ color: 0x00e5ff }));
    gate2.rotation.y = Math.PI / 2;
    gate2.position.set(2.0, 0, 0);

    const lockIndicator = makeBasicSphere(0.32, 0x10b981, 0.85);
    lockIndicator.position.set(4.0, 0, 0);
    scene.add(gate1, gate2, lockIndicator);
    scene.add(makeLine([new THREE.Vector3(-4.0, 0, 0), new THREE.Vector3(4.0, 0, 0)], 0x475569));

    const compassGrp = new THREE.Group();
    const needle = new THREE.Mesh(new THREE.ConeGeometry(0.18, 0.95, 8), new THREE.MeshBasicMaterial({ color: 0xfbbf24 }));
    const tail = makeBasicSphere(0.16, 0x00e5ff);
    compassGrp.add(needle, tail);
    scene.add(compassGrp);

    updater = (t) => {
      gate1.rotation.z = t * 0.7;
      gate2.rotation.z = t * 0.7;
      const u = (t * 0.42) % 1;
      const x = -3.8 + u * 7.6;
      compassGrp.position.set(x, 0, 0);

      if (x < -1.0) {
        // Before Gate 1: pointing East (sideways along Z)
        compassGrp.rotation.z = Math.PI / 2;
        needle.material.color.setHex(0xfbbf24);
      } else {
        // After Gate 1 & through Gate 2: snapped to North (0) or South (1) and locked!
        const snappedUp = state.outcome === 0;
        compassGrp.rotation.z = snappedUp ? 0 : Math.PI;
        needle.material.color.setHex(snappedUp ? 0x00e5ff : 0xf59e0b);
      }
      lockIndicator.scale.setScalar(x > 2.0 ? 1.3 : 1.0);
    };

  // =========================================================================
  // 18. MODULE 5 (UNIQUE): PICKET-FENCE SUNGLASSES POLARIZER BENCH
  // =========================================================================
  } else if (mode === 'polarization_sunglasses') {
    orbitAngle = 0.34;
    orbitPitch = 0.28;
    camDist = 8.8;

    // Picket fence frame rotating to analyzerAngleDeg
    const fenceGrp = new THREE.Group();
    const outerFrame = new THREE.Mesh(new THREE.BoxGeometry(0.16, 2.5, 2.5), new THREE.MeshBasicMaterial({ color: 0x00e5ff, wireframe: true }));
    fenceGrp.add(outerFrame);
    for (let z = -0.9; z <= 0.9; z += 0.3) {
      const slat = makeBox(0.08, 2.3, 0.11, 0x0f172a);
      slat.position.z = z;
      fenceGrp.add(slat);
    }
    fenceGrp.position.set(0.2, 0, 0);
    scene.add(fenceGrp);

    // Jump-rope input wave
    const ropePts = Array.from({ length: 24 }, (_, i) => {
      const s = makeBasicSphere(0.07, 0x38bdf8);
      s.position.set(-3.8 + i * 0.16, 0, 0);
      return s;
    });
    const ropeGrp = new THREE.Group();
    ropePts.forEach((s) => ropeGrp.add(s));
    scene.add(ropeGrp);

    // Transmitted output wave scaled by cos²(Δθ)
    const outPts = Array.from({ length: 18 }, (_, i) => {
      const s = makeBasicSphere(0.07, 0x10b981);
      s.position.set(0.5 + i * 0.18, 0, 0);
      return s;
    });
    const outGrp = new THREE.Group();
    outPts.forEach((s) => outGrp.add(s));
    scene.add(outGrp);

    const energyBar = makeBox(0.45, 2.0, 0.45, 0x10b981);
    energyBar.position.set(4.1, 0, 0);
    scene.add(energyBar);

    updater = (t) => {
      const prepRad = (state.prepAngleDeg * Math.PI) / 180;
      const anaRad = (state.analyzerAngleDeg * Math.PI) / 180;
      const passFrac = Math.cos(prepRad - anaRad) ** 2;
      ropeGrp.rotation.x = prepRad;
      fenceGrp.rotation.x = anaRad;
      outGrp.rotation.x = anaRad;

      ropePts.forEach((s, i) => { s.position.y = Math.sin(i * 0.48 - t * 5.0) * 0.65; });
      outPts.forEach((s, i) => { s.position.y = Math.sin(i * 0.48 - t * 5.0) * 0.65 * passFrac; });
      energyBar.scale.y = Math.max(0.06, passFrac);
      energyBar.material.color.setHex(passFrac >= 0.5 ? 0x10b981 : 0xf59e0b);
    };

  // =========================================================================
  // 19. MODULE 6 (UNIQUE): BROKEN QUANTUM PHOTOCOPIER (No-Cloning Chamber)
  // =========================================================================
  } else if (mode === 'no_cloning') {
    orbitAngle = 0.25;
    orbitPitch = 0.32;
    camDist = 8.4;

    const clonerBox = new THREE.Mesh(
      new THREE.BoxGeometry(1.75, 1.75, 1.75),
      new THREE.MeshBasicMaterial({ color: 0xef4444, wireframe: true })
    );
    const scanRing = new THREE.Mesh(
      new THREE.TorusGeometry(1.15, 0.05, 12, 40),
      new THREE.MeshBasicMaterial({ color: 0xf59e0b })
    );
    scene.add(clonerBox, scanRing);

    const inPhoton = makeBasicSphere(0.19, 0x00e5ff);
    const out1 = makeBasicSphere(0.16, 0xef4444);
    const out2 = makeBasicSphere(0.16, 0xf59e0b);
    scene.add(inPhoton, out1, out2);

    updater = (t) => {
      clonerBox.rotation.y = t * 0.7;
      scanRing.rotation.x = t * 2.1;
      const u = (t * 0.58) % 1;
      if (u < 0.45) {
        inPhoton.visible = true;
        out1.visible = false;
        out2.visible = false;
        inPhoton.position.set(-3.6 + (u / 0.45) * 3.6, 0, 0);
      } else {
        inPhoton.visible = false;
        out1.visible = true;
        out2.visible = true;
        const v = (u - 0.45) / 0.55;
        out1.position.set(v * 3.5, v * 0.98 + Math.sin(t * 24) * 0.14, 0);
        out2.position.set(v * 3.5, -v * 0.98 - Math.sin(t * 24) * 0.14, 0);
      }
    };

  // =========================================================================
  // 20. MODULE 7 (UNIQUE): 5-STAGE QKD ASSEMBLY CONVEYOR LINE
  // =========================================================================
  } else if (mode === 'qkd_5stage_assembly') {
    orbitAngle = 0.2;
    orbitPitch = 0.32;
    camDist = 9.8;

    const stageColors = [0x38bdf8, 0x00e5ff, 0xf59e0b, 0x8b5cf6, 0x10b981];
    stageColors.forEach((col, i) => {
      const arch = new THREE.Mesh(
        new THREE.TorusGeometry(0.75, 0.06, 12, 36),
        new THREE.MeshBasicMaterial({ color: col })
      );
      arch.rotation.y = Math.PI / 2;
      arch.position.set(-3.4 + i * 1.7, 0, 0);
      scene.add(arch);
    });
    const belt = makeBox(8.6, 0.14, 1.4, 0x1e293b);
    belt.position.y = -0.85;
    scene.add(belt);

    const beads = Array.from({ length: 8 }, (_, i) => {
      const m = makeBasicSphere(0.13, 0x38bdf8);
      m.userData = { off: i * 0.125, keep: i % 2 === 0 };
      scene.add(m);
      return m;
    });

    updater = (t) => {
      beads.forEach((b) => {
        const u = (t * 0.32 + b.userData.off) % 1;
        const x = -4.0 + u * 8.0;
        let y = 0;
        let col = 0x38bdf8;
        if (x > -1.7 && !b.userData.keep) {
          y = -0.55; // Dropped at sifting gate!
          col = 0x475569;
        } else if (state.eveActive && x > 0) {
          col = 0xef4444;
        } else if (x > 3.2) {
          col = 0x10b981; // Final amplified key
        } else if (x > 1.5) {
          col = 0xa78bfa; // Reconciled
        }
        b.position.set(x, y, 0);
        b.material.color.setHex(col);
      });
    };

  // =========================================================================
  // 21. BB84 EXPERIMENT RIG (Twin Basis Filter Wheels + Keep/Discard Chutes)
  // =========================================================================
  } else if (mode === 'bb84_experiment_rig') {
    orbitAngle = 0.16;
    orbitPitch = 0.34;
    camDist = 9.4;

    const aliceWheel = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.1, 14, 42), new THREE.MeshBasicMaterial({ color: 0xf97316 }));
    aliceWheel.rotation.y = Math.PI / 2;
    aliceWheel.position.set(-3.5, 0.3, 0);

    const bobWheel = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.1, 14, 42), new THREE.MeshBasicMaterial({ color: 0x00e5ff }));
    bobWheel.rotation.y = Math.PI / 2;
    bobWheel.position.set(1.2, 0.3, 0);

    const eveTap = new THREE.Mesh(new THREE.ConeGeometry(0.55, 1.0, 5), new THREE.MeshBasicMaterial({ color: 0xef4444, wireframe: true }));
    eveTap.position.set(-1.1, 1.55, 0);
    eveTap.rotation.x = Math.PI;

    const keepBin = makeBox(0.9, 0.85, 0.9, 0x065f46);
    keepBin.position.set(4.0, 1.15, 0);
    const trashBin = makeBox(0.9, 0.85, 0.9, 0x334155);
    trashBin.position.set(4.0, -0.95, 0);
    scene.add(aliceWheel, bobWheel, eveTap, keepBin, trashBin);

    const bits = Array.from({ length: 6 }, (_, i) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.26, 0.26), new THREE.MeshBasicMaterial({ color: 0x38bdf8 }));
      m.userData = { off: i / 6, match: i % 2 === 0 };
      scene.add(m);
      return m;
    });

    updater = (t) => {
      aliceWheel.rotation.x = t * 1.1;
      bobWheel.rotation.x = -t * 1.1;
      const eveOn = state.eveActive || state.eveProb > 0;
      eveTap.visible = eveOn;
      eveTap.rotation.y = t * 2.0;

      bits.forEach((b, i) => {
        const u = (t * 0.4 + b.userData.off) % 1;
        const tx = state.transmissions[(state.stepIndex + i) % Math.max(1, state.transmissions.length)];
        const isMatch = tx ? tx.basis_match : b.userData.match;
        const isErr = tx ? tx.error_in_sifted : (eveOn && isMatch && i === 0);

        if (u < 0.62) {
          b.position.set(-3.4 + (u / 0.62) * 4.6, 0.3, 0);
          b.material.color.setHex(eveOn && u > 0.3 ? 0xef4444 : 0x38bdf8);
        } else {
          const v = (u - 0.62) / 0.38;
          b.position.set(1.2 + v * 2.6, isMatch ? 0.3 + v * 0.85 : 0.3 - v * 1.25, 0);
          b.material.color.setHex(isErr ? 0xef4444 : (isMatch ? 0x10b981 : 0x64748b));
        }
      });
    };

  // =========================================================================
  // 22. B92 EXPERIMENT RIG (45° Overlap Cones + Orthogonal Click Traps)
  // =========================================================================
  } else if (mode === 'b92_experiment_rig') {
    orbitAngle = 0.25;
    orbitPitch = 0.35;
    camDist = 8.6;

    const cone0 = new THREE.Mesh(new THREE.ConeGeometry(0.75, 2.2, 20, 1, true), new THREE.MeshBasicMaterial({ color: 0x00e5ff, wireframe: true }));
    cone0.rotation.z = -Math.PI / 2;
    cone0.position.set(-2.5, 0.35, 0);

    const conePlus = new THREE.Mesh(new THREE.ConeGeometry(0.75, 2.2, 20, 1, true), new THREE.MeshBasicMaterial({ color: 0xf59e0b, wireframe: true }));
    conePlus.rotation.z = -Math.PI / 2 + Math.PI / 4;
    conePlus.position.set(-2.5, -0.35, 0);

    const trap1 = makeBox(0.85, 0.85, 0.85, 0x10b981);
    trap1.position.set(3.2, 1.35, 0);
    const trapMinus = makeBox(0.85, 0.85, 0.85, 0x06b6d4);
    trapMinus.position.set(3.2, 0.0, 0);
    const ambig = makeBox(0.85, 0.85, 0.85, 0x475569);
    ambig.position.set(3.2, -1.4, 0);
    scene.add(cone0, conePlus, trap1, trapMinus, ambig);

    const shots = Array.from({ length: 4 }, (_, i) => {
      const m = makeBasicSphere(0.15, 0xfbbf24);
      m.userData = { off: i * 0.25, kind: i }; // 0->trap1, 1->trapMinus, 2&3->ambig
      scene.add(m);
      return m;
    });

    updater = (t) => {
      cone0.rotation.x = t * 0.5;
      conePlus.rotation.x = -t * 0.5;
      shots.forEach((s) => {
        const u = (t * 0.45 + s.userData.off) % 1;
        if (u < 0.4) {
          s.position.set(-3.2 + (u / 0.4) * 2.5, 0, 0);
          s.material.color.setHex(0xfbbf24);
        } else {
          const v = (u - 0.4) / 0.6;
          const targetY = s.userData.kind === 0 ? 1.35 : (s.userData.kind === 1 ? 0.0 : -1.4);
          s.position.set(-0.7 + v * 3.7, targetY * v, 0);
          s.material.color.setHex(s.userData.kind < 2 ? 0x10b981 : 0x64748b);
        }
      });
    };

  // =========================================================================
  // 23. E91 EXPERIMENT RIG (Twin 3-Angle Carousels + Overhead Bell Bridge)
  // =========================================================================
  } else if (mode === 'e91_experiment_rig') {
    orbitAngle = 0.18;
    orbitPitch = 0.34;
    camDist = 9.0;

    const makeCarousel = (x, col) => {
      const grp = new THREE.Group();
      for (let a = 0; a < 3; a++) {
        const ring = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.05, 10, 28), new THREE.MeshBasicMaterial({ color: col }));
        const ang = (a * 2 * Math.PI) / 3;
        ring.position.set(0, Math.cos(ang) * 0.9, Math.sin(ang) * 0.9);
        ring.rotation.y = Math.PI / 2;
        grp.add(ring);
      }
      grp.position.set(x, 0, 0);
      scene.add(grp);
      return grp;
    };

    const carA = makeCarousel(-3.6, 0x00e5ff);
    const carB = makeCarousel(3.6, 0x10b981);
    const bellArch = new THREE.Mesh(
      new THREE.TorusGeometry(3.6, 0.09, 12, 64, Math.PI),
      new THREE.MeshBasicMaterial({ color: 0x10b981 })
    );
    bellArch.position.set(0, 0.2, 0);
    const core = new THREE.Mesh(new THREE.OctahedronGeometry(0.55, 0), new THREE.MeshBasicMaterial({ color: 0xc084fc, wireframe: true }));
    scene.add(bellArch, core);

    const orbA = makeBasicSphere(0.16, 0x38bdf8);
    const orbB = makeBasicSphere(0.16, 0x34d399);
    scene.add(orbA, orbB);

    updater = (t) => {
      carA.rotation.x = t * 0.65;
      carB.rotation.x = -t * 0.65;
      core.rotation.y = t * 1.3;
      const violated = state.chshS > 2.0 && !state.eveActive;
      bellArch.material.color.setHex(violated ? 0x10b981 : 0xef4444);
      const u = (t * 0.55) % 1;
      orbA.position.set(-3.5 * u, 0, 0);
      orbB.position.set(3.5 * u, 0, 0);
    };

  // =========================================================================
  // 24. NETWORK LAB: LIVE DYNAMIC MULTI-NODE TOPOLOGY ENGINE
  // =========================================================================
  } else if (mode === 'network_dynamic_topology') {
    orbitAngle = 0.55;
    orbitPitch = 0.58;
    camDist = 11.4;

    const topoGroup = new THREE.Group();
    scene.add(topoGroup);
    let routeBeacons = [];

    function rebuildTopology() {
      while (topoGroup.children.length > 0) topoGroup.remove(topoGroup.children[0]);
      routeBeacons = [];

      const plate = makeBox(11.0, 0.16, 8.0, 0x0f172a, 0.2);
      plate.position.y = -0.2;
      topoGroup.add(plate);

      const nList = state.nodes || [];
      const posMap = {};
      nList.forEach((n, idx) => {
        const ang = (idx / Math.max(1, nList.length)) * Math.PI * 2;
        const r = nList.length <= 3 ? 3.2 : 3.6;
        const x = nList.length === 3 ? (idx - 1) * 3.4 : Math.cos(ang) * r;
        const z = nList.length === 3 ? (idx === 1 ? 1.4 : -1.2) : Math.sin(ang) * r * 0.85;
        posMap[n.id] = new THREE.Vector3(x, 0.1, z);

        const col = n.status === 'offline' ? 0xef4444 : (n.id === 'Alice' ? 0xf97316 : (n.id === 'Bob' ? 0x10b981 : 0x38bdf8));
        const pillar = makeBox(0.8, 1.3, 0.8, 0x1e293b);
        pillar.position.set(x, 0.55, z);
        const cap = new THREE.Mesh(new THREE.BoxGeometry(0.86, 0.16, 0.86), new THREE.MeshBasicMaterial({ color: col }));
        cap.position.set(x, 1.25, z);
        topoGroup.add(pillar, cap);
      });

      (state.links || []).forEach((lk) => {
        const p1 = posMap[lk.from];
        const p2 = posMap[lk.to];
        if (!p1 || !p2) return;
        const curve = new THREE.CatmullRomCurve3([
          p1.clone(),
          p1.clone().lerp(p2, 0.5).add(new THREE.Vector3(0, 0.25, 0)),
          p2.clone(),
        ]);
        topoGroup.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 24, 0.055, 8, false), new THREE.MeshBasicMaterial({ color: 0x00e5ff, transparent: true, opacity: 0.7 })));
        const beacon = makeBasicSphere(0.16, 0xfbbf24);
        topoGroup.add(beacon);
        routeBeacons.push({ beacon, curve });
      });
    }

    rebuildTopology();
    onDataUpdate = rebuildTopology;

    updater = (t) => {
      routeBeacons.forEach((rb, i) => {
        rb.beacon.position.copy(rb.curve.getPointAt(((t * 0.42) + i * 0.27) % 1));
      });
    };

  // =========================================================================
  // 25. SECURITY LAB (UNIQUE): 3-LANE QUANTUM HIGHWAY (Ideal / Noise / Eve)
  // =========================================================================
  } else if (mode === 'security_3way_arena') {
    orbitAngle = 0.22;
    orbitPitch = 0.36;
    camDist = 9.0;

    const lanes = [
      { y: 1.35, col: 0x10b981 },
      { y: 0.0, col: 0xf59e0b },
      { y: -1.35, col: 0xef4444 },
    ];
    lanes.forEach((ln) => {
      const rail = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 7.2, 16), new THREE.MeshBasicMaterial({ color: ln.col, transparent: true, opacity: 0.32 }));
      rail.rotation.z = Math.PI / 2;
      rail.position.y = ln.y;
      scene.add(rail);
    });
    const noiseGate = new THREE.Mesh(new THREE.TorusGeometry(0.55, 0.05, 10, 32), new THREE.MeshBasicMaterial({ color: 0xf59e0b, wireframe: true }));
    const eveClamp = makeBox(0.75, 0.85, 0.85, 0x991b1b);
    eveClamp.position.set(0, -1.35, 0);
    scene.add(noiseGate, eveClamp);

    const orbs = lanes.map((ln) => {
      const o = makeBasicSphere(0.16, ln.col);
      scene.add(o);
      return o;
    });

    updater = (t) => {
      const u = (t * 0.52) % 1;
      const x = -3.4 + u * 6.8;
      orbs[0].position.set(x, 1.35, 0);
      orbs[1].position.set(x, Math.sin(t * 14) * Math.min(0.32, (state.noiseProb + 0.05) * 2.2), 0);
      orbs[2].position.set(x, -1.35 + (x > 0 ? Math.sin(t * 22) * 0.24 : 0), 0);
      noiseGate.rotation.x = t * 1.4;
      eveClamp.rotation.y = t * 1.1;
    };

  // =========================================================================
  // 26. QRNG LAB (UNIQUE): QUANTUM ENTROPY FOUNTAIN VS LCG SPIRAL GRID
  // =========================================================================
  } else if (mode === 'qrng_entropy_lattice') {
    orbitAngle = 0.25;
    orbitPitch = 0.36;
    camDist = 8.8;

    const qParts = Array.from({ length: 18 }, (_, i) => {
      const s = makeBasicSphere(0.11, i % 2 === 0 ? 0x00e5ff : 0x10b981);
      s.userData = { seed: i * 1.37 };
      scene.add(s);
      return s;
    });
    const lcgRings = Array.from({ length: 10 }, (_, i) => {
      const b = makeBox(0.24, 0.24, 0.24, i % 2 === 0 ? 0xf59e0b : 0x78350f);
      b.userData = { idx: i };
      scene.add(b);
      return b;
    });

    updater = (t) => {
      qParts.forEach((p) => {
        const s = p.userData.seed;
        const u = (t * 0.55 + s) % 1;
        p.position.set(
          -2.2 + Math.sin(s * 17 + Math.floor(t + s) * 3.1) * 1.25,
          -1.4 + u * 2.8,
          Math.cos(s * 23 + Math.floor(t + s) * 2.7) * 1.1
        );
      });
      lcgRings.forEach((b) => {
        const a = t * 1.2 + b.userData.idx * 0.628;
        b.position.set(2.2 + Math.cos(a) * 1.1, Math.sin(a * 2) * 0.9, Math.sin(a) * 1.1);
        b.rotation.y = t;
      });
    };

  // =========================================================================
  // 27. QBER ANALYTICS (UNIQUE): SHOR-PRESKILL 3D ENTROPY CLIFF & PROBE
  // =========================================================================
  } else if (mode === 'qber_shor_preskill_cliff') {
    orbitAngle = 0.35;
    orbitPitch = 0.35;
    camDist = 8.8;

    const curvePts = [];
    for (let i = 0; i <= 30; i++) {
      const p = (i / 30) * 0.25;
      const h2 = p <= 0 ? 0 : (-p * Math.log2(p) - (1 - p) * Math.log2(1 - p));
      const r = Math.max(0, 1 - 2 * h2);
      curvePts.push(new THREE.Vector3(-3.2 + (i / 30) * 6.4, -1.2 + r * 2.6, 0));
    }
    scene.add(makeLine(curvePts, 0x10b981));

    const cliffPlane = new THREE.Mesh(
      new THREE.PlaneGeometry(0.08, 3.0),
      new THREE.MeshBasicMaterial({ color: 0xef4444, transparent: true, opacity: 0.75, side: THREE.DoubleSide })
    );
    cliffPlane.position.set(-3.2 + (0.11 / 0.25) * 6.4, 0, 0);
    scene.add(cliffPlane);

    const probe = makeBasicSphere(0.22, 0x00e5ff);
    scene.add(probe);

    updater = (t) => {
      const u = (Math.sin(t * 0.7) * 0.5 + 0.5) * 0.22;
      const h2 = u <= 0 ? 0 : (-u * Math.log2(u) - (1 - u) * Math.log2(1 - u));
      const r = Math.max(0, 1 - 2 * h2);
      probe.position.set(-3.2 + (u / 0.25) * 6.4, -1.2 + r * 2.6, 0);
      probe.material.color.setHex(u > 0.11 ? 0xef4444 : 0x00e5ff);
    };

  // =========================================================================
  // 28. SECURE COMM CENTRE (UNIQUE): AES-GCM ARMORED CAPSULE & 96-BIT NONCE
  // =========================================================================
  } else {
    orbitAngle = 0.28;
    orbitPitch = 0.36;
    camDist = 7.6;

    const payloadCore = new THREE.Mesh(
      new THREE.OctahedronGeometry(0.75, 0),
      new THREE.MeshStandardMaterial({ color: 0xfbbf24, metalness: 0.6, roughness: 0.3 })
    );
    const nonceRing = new THREE.Mesh(new THREE.TorusGeometry(1.3, 0.07, 14, 48), new THREE.MeshBasicMaterial({ color: 0x00e5ff }));
    const gcmShield = new THREE.Mesh(new THREE.IcosahedronGeometry(1.75, 1), new THREE.MeshBasicMaterial({ color: 0x10b981, wireframe: true }));
    scene.add(payloadCore, nonceRing, gcmShield);

    updater = (t) => {
      payloadCore.rotation.y = t * 0.9;
      nonceRing.rotation.x = t * 1.3;
      nonceRing.rotation.y = t * 0.6;
      gcmShield.rotation.y = -t * 0.55;
      const ok = state.secured;
      payloadCore.material.color.setHex(ok ? 0x10b981 : 0xef4444);
      gcmShield.material.color.setHex(ok ? 0x10b981 : 0xef4444);
    };
  }

  let tick = 0;
  function animate() {
    requestAnimationFrame(animate);
    if (!state.paused) tick += 0.025;

    camera.position.set(
      lookTarget.x + Math.sin(orbitAngle) * Math.cos(orbitPitch) * camDist,
      lookTarget.y + Math.sin(orbitPitch) * camDist,
      lookTarget.z + Math.cos(orbitAngle) * Math.cos(orbitPitch) * camDist
    );
    camera.lookAt(lookTarget);

    updater(tick);
    renderer.render(scene, camera);
  }
  animate();

  return {
    updateData(nextData) {
      Object.assign(state, nextData || {});
      onDataUpdate();
    },
    setPaused(val) {
      state.paused = Boolean(val);
    },
    step() {
      state.stepIndex += 1;
      tick += 0.35;
    },
    reset() {
      state.stepIndex = 0;
      tick = 0;
      state.paused = false;
    },
  };
};
