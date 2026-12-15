/* ==========================================================================
   COVER PAGE 3D HOLOGRAPHIC CHAMBER (Inspired by Reference Image 02)
   Renders glowing cylindrical hologram, central geodesic quantum sphere,
   orbiting entangled polyhedron, rising particle fountain, and server base.
   ========================================================================== */
(function () {
  const container = document.getElementById('cover-canvas-wrap');
  const loadBar = document.getElementById('cover-load-fill');
  const statusEl = document.getElementById('cover-status');
  const enterBtn = document.getElementById('enter-lab-btn');
  const soundBtn = document.getElementById('cover-sound-btn');

  let audioCtx = null;
  let oscNode = null;
  let gainNode = null;
  let soundOn = false;

  if (soundBtn) {
    soundBtn.addEventListener('click', () => {
      if (!soundOn) {
        try {
          audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
          oscNode = audioCtx.createOscillator();
          const subOsc = audioCtx.createOscillator();
          gainNode = audioCtx.createGain();
          oscNode.type = 'sine';
          oscNode.frequency.value = 110;
          subOsc.type = 'triangle';
          subOsc.frequency.value = 164.81;
          gainNode.gain.value = 0.025;
          oscNode.connect(gainNode);
          subOsc.connect(gainNode);
          gainNode.connect(audioCtx.destination);
          oscNode.start();
          subOsc.start();
          oscNode._sub = subOsc;
          soundOn = true;
          soundBtn.textContent = 'Sound: ON';
        } catch (e) {
          soundBtn.textContent = 'Audio Unavailable';
        }
      } else {
        if (oscNode) {
          try { oscNode.stop(); oscNode._sub && oscNode._sub.stop(); } catch (_) {}
          oscNode = null;
        }
        soundOn = false;
        soundBtn.textContent = 'Sound: OFF';
      }
    });
  }

  if (enterBtn) {
    enterBtn.addEventListener('click', () => {
      document.body.classList.add('entering-lab');
      setTimeout(() => {
        window.location.href = enterBtn.dataset.target || '/lab/';
      }, 480);
    });
  }

  function finishLoading() {
    if (loadBar) loadBar.style.width = '100%';
    if (statusEl) statusEl.textContent = 'QUANTUM CHAMBER INITIALIZED • READY';
  }

  if (!window.THREE || !container) {
    finishLoading();
    return;
  }

  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x030812, 0.045);

  const camera = new THREE.PerspectiveCamera(52, window.innerWidth / window.innerHeight, 0.1, 120);
  camera.position.set(0, 2.2, 11.5);

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (err) {
    finishLoading();
    return;
  }
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  container.appendChild(renderer.domElement);

  // Lighting
  const ambient = new THREE.AmbientLight(0x38bdf8, 0.9);
  scene.add(ambient);
  const pointCyan = new THREE.PointLight(0x00e5ff, 2.4, 30);
  pointCyan.position.set(0, 4, 3);
  scene.add(pointCyan);
  const pointViolet = new THREE.PointLight(0x8b5cf6, 2.0, 30);
  pointViolet.position.set(4, -2, -2);
  scene.add(pointViolet);

  // Holographic Chamber Cylinder (matches Ref 02 glowing cyan cylindrical projection)
  const cylGeo = new THREE.CylinderGeometry(4.4, 4.4, 5.2, 48, 1, true);
  const cylMat = new THREE.MeshBasicMaterial({
    color: 0x00e5ff,
    transparent: true,
    opacity: 0.075,
    side: THREE.DoubleSide,
    wireframe: false,
  });
  const holoCyl = new THREE.Mesh(cylGeo, cylMat);
  holoCyl.position.y = 1.1;
  scene.add(holoCyl);

  // Top and Bottom Glowing Rings of the Cylinder
  const ringGeo = new THREE.TorusGeometry(4.4, 0.035, 16, 96);
  const ringMat = new THREE.MeshBasicMaterial({ color: 0x00e5ff, transparent: true, opacity: 0.72 });
  const topRing = new THREE.Mesh(ringGeo, ringMat);
  topRing.rotation.x = Math.PI / 2;
  topRing.position.y = 3.7;
  scene.add(topRing);

  const botRing = new THREE.Mesh(ringGeo, ringMat);
  botRing.rotation.x = Math.PI / 2;
  botRing.position.y = -1.5;
  scene.add(botRing);

  // Circular Server Rack Pedestal at Base (Ref 02)
  const rackGroup = new THREE.Group();
  const rackGeo = new THREE.BoxGeometry(0.65, 1.35, 0.42);
  const rackMat = new THREE.MeshStandardMaterial({ color: 0x0f172a, metalness: 0.7, roughness: 0.35 });
  const ledMat = new THREE.MeshBasicMaterial({ color: 0x00e5ff });
  for (let i = 0; i < 12; i++) {
    const angle = (i / 12) * Math.PI * 2;
    const rack = new THREE.Mesh(rackGeo, rackMat);
    rack.position.set(Math.cos(angle) * 2.1, -2.55, Math.sin(angle) * 2.1);
    rack.lookAt(0, -2.55, 0);
    rackGroup.add(rack);
    const led = new THREE.Mesh(new THREE.BoxGeometry(0.45, 0.04, 0.05), ledMat);
    led.position.set(Math.cos(angle) * 2.32, -2.15, Math.sin(angle) * 2.32);
    led.lookAt(0, -2.15, 0);
    rackGroup.add(led);
  }
  scene.add(rackGroup);

  // Central Geodesic Quantum Sphere (Ref 02 center polyhedron)
  const mainGeo = new THREE.IcosahedronGeometry(1.55, 2);
  const mainWire = new THREE.Mesh(
    mainGeo,
    new THREE.MeshBasicMaterial({ color: 0x7dd3fc, wireframe: true, transparent: true, opacity: 0.75 })
  );
  mainWire.position.y = 0.75;
  scene.add(mainWire);

  const coreGlow = new THREE.Mesh(
    new THREE.SphereGeometry(0.55, 24, 24),
    new THREE.MeshBasicMaterial({ color: 0x00e5ff, transparent: true, opacity: 0.55 })
  );
  coreGlow.position.y = 0.75;
  scene.add(coreGlow);

  // Secondary Orbiting Polyhedron (Ref 02 right-side polyhedron)
  const subPoly = new THREE.Mesh(
    new THREE.IcosahedronGeometry(0.75, 1),
    new THREE.MeshBasicMaterial({ color: 0xa78bfa, wireframe: true, transparent: true, opacity: 0.8 })
  );
  scene.add(subPoly);

  // Quantum Particle Fountain + Orbital Photons
  const particleCount = 1200;
  const pos = new Float32Array(particleCount * 3);
  const speeds = new Float32Array(particleCount);
  for (let i = 0; i < particleCount; i++) {
    const r = 0.25 + Math.random() * 4.1;
    const a = Math.random() * Math.PI * 2;
    pos[i * 3] = Math.cos(a) * r;
    pos[i * 3 + 1] = -1.6 + Math.random() * 5.4;
    pos[i * 3 + 2] = Math.sin(a) * r;
    speeds[i] = 0.008 + Math.random() * 0.018;
  }
  const pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const pMat = new THREE.PointsMaterial({ color: 0x38bdf8, size: 0.055, transparent: true, opacity: 0.85 });
  const particles = new THREE.Points(pGeo, pMat);
  scene.add(particles);

  let mouseX = 0;
  let mouseY = 0;
  window.addEventListener('mousemove', (e) => {
    mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
    mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
  });

  window.addEventListener('resize', () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
  });

  finishLoading();

  let t = 0;
  function animate() {
    requestAnimationFrame(animate);
    t += 0.012;

    mainWire.rotation.y += 0.004;
    mainWire.rotation.x += 0.0018;
    coreGlow.scale.setScalar(1 + Math.sin(t * 2.5) * 0.08);

    subPoly.position.set(Math.cos(t * 0.7) * 3.1, 1.35 + Math.sin(t * 1.1) * 0.45, Math.sin(t * 0.7) * 3.1);
    subPoly.rotation.y -= 0.01;
    subPoly.rotation.z += 0.008;

    const attr = pGeo.attributes.position;
    for (let i = 0; i < particleCount; i++) {
      let y = attr.array[i * 3 + 1] + speeds[i];
      if (y > 3.75) y = -1.6;
      attr.array[i * 3 + 1] = y;
    }
    attr.needsUpdate = true;

    camera.position.x += (mouseX * 1.4 - camera.position.x) * 0.04;
    camera.position.y += (2.1 - mouseY * 0.6 - camera.position.y) * 0.04;
    camera.lookAt(0, 0.8, 0);

    renderer.render(scene, camera);
  }
  animate();
})();
