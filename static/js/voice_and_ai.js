/* ==========================================================================
   GLOBAL UTILITIES: CSRF, THEME TOGGLE, AI ASSISTANT, & VOICE TTS/STT
   ========================================================================== */
window.QSLab = window.QSLab || {};

window.QSLab.getCookie = function (name) {
  let val = null;
  if (document.cookie && document.cookie !== '') {
    document.cookie.split(';').forEach((c) => {
      const trimmed = c.trim();
      if (trimmed.startsWith(name + '=')) {
        val = decodeURIComponent(trimmed.substring(name.length + 1));
      }
    });
  }
  return val;
};

window.QSLab.postJSON = async function (url, payload) {
  const resp = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': window.QSLab.getCookie('csrftoken') || '',
    },
    body: JSON.stringify(payload || {}),
  });
  return resp.json();
};

// Render KaTeX equations inside any element
window.QSLab.renderMath = function (rootEl) {
  if (typeof renderMathInElement === 'function') {
    renderMathInElement(rootEl || document.body, {
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '\\[', right: '\\]', display: true },
        { left: '$', right: '$', display: false },
        { left: '\\(', right: '\\)', display: false },
      ],
      throwOnError: false,
    });
  }
};

document.addEventListener('DOMContentLoaded', () => {
  window.QSLab.renderMath();

  // Theme Toggle
  const themeBtn = document.getElementById('theme-toggle-btn');
  if (localStorage.getItem('qslab_theme') === 'light') {
    document.body.classList.add('light-theme');
  }
  if (themeBtn) {
    const syncThemeLabel = () => {
      themeBtn.textContent = document.body.classList.contains('light-theme') ? 'Dark Mode' : 'Light Mode';
    };
    syncThemeLabel();
    themeBtn.addEventListener('click', () => {
      document.body.classList.toggle('light-theme');
      localStorage.setItem('qslab_theme', document.body.classList.contains('light-theme') ? 'light' : 'dark');
      syncThemeLabel();
    });
  }

  // ========================================================================
  // TEXT-TO-SPEECH (Play / Pause / Stop / Speed + Math Normalization)
  // ========================================================================
  const synth = window.speechSynthesis;
  const ttsPlay = document.getElementById('tts-play-btn');
  const ttsPause = document.getElementById('tts-pause-btn');
  const ttsStop = document.getElementById('tts-stop-btn');
  const ttsRate = document.getElementById('tts-rate-select');

  function cleanTextForSpeech(text) {
    return text
      .replace(/\|0⟩/g, 'ket zero')
      .replace(/\|1⟩/g, 'ket one')
      .replace(/\|\+⟩/g, 'ket plus')
      .replace(/\|−⟩|\|-⟩/g, 'ket minus')
      .replace(/\|ψ⟩/g, 'ket psi')
      .replace(/\|Ψ⁻⟩/g, 'singlet state psi minus')
      .replace(/θ/g, 'theta')
      .replace(/φ/g, 'phi')
      .replace(/α/g, 'alpha')
      .replace(/β/g, 'beta')
      .replace(/⊕/g, 'exclusive or')
      .replace(/QBER/g, 'Q-B-E-R, quantum bit error rate')
      .replace(/\s+/g, ' ')
      .trim();
  }

  window.QSLab.speakText = function (rawText) {
    if (!synth) return;
    synth.cancel();
    const utt = new SpeechSynthesisUtterance(cleanTextForSpeech(rawText));
    utt.rate = ttsRate ? parseFloat(ttsRate.value) : 1.0;
    synth.speak(utt);
  };

  if (ttsPlay && synth) {
    ttsPlay.addEventListener('click', () => {
      if (synth.paused) {
        synth.resume();
        return;
      }
      const target = document.getElementById('main-readable-content') || document.querySelector('.main-container');
      if (target) {
        window.QSLab.speakText(target.innerText.slice(0, 3500));
      }
    });
  }
  if (ttsPause && synth) {
    ttsPause.addEventListener('click', () => {
      if (synth.speaking && !synth.paused) synth.pause();
      else if (synth.paused) synth.resume();
    });
  }
  if (ttsStop && synth) {
    ttsStop.addEventListener('click', () => synth.cancel());
  }

  // ========================================================================
  // FLOATING AI TEACHING ASSISTANT DRAWER
  // ========================================================================
  const fabToggle = document.getElementById('ai-drawer-toggle');
  const drawer = document.getElementById('ai-drawer');
  const closeDrawer = document.getElementById('ai-drawer-close');
  const chatForm = document.getElementById('ai-drawer-form');
  const chatInput = document.getElementById('ai-drawer-input');
  const chatLog = document.getElementById('ai-drawer-messages');
  const pageContext = document.body.dataset.pageContext || 'Quantum Secure Communication Lab';
  const speakReplyToggle = document.getElementById('ai-speak-replies');

  function appendMsg(role, text) {
    if (!chatLog) return;
    const div = document.createElement('div');
    div.className = `ai-msg ${role}`;
    div.textContent = text;
    chatLog.appendChild(div);
    chatLog.scrollTop = chatLog.scrollHeight;
  }

  async function askAssistant(questionText) {
    if (!questionText.trim()) return;
    if (drawer && !drawer.classList.contains('open')) drawer.classList.add('open');
    appendMsg('user', questionText);
    const loadingDiv = document.createElement('div');
    loadingDiv.className = 'ai-msg bot';
    loadingDiv.textContent = 'Analyzing quantum context...';
    chatLog.appendChild(loadingDiv);

    try {
      const data = await window.QSLab.postJSON('/assistant/api/chat/', {
        message: questionText,
        page_context: pageContext,
      });
      loadingDiv.textContent = data.reply || data.error || 'No response received.';
      if (speakReplyToggle && speakReplyToggle.checked && data.reply) {
        window.QSLab.speakText(data.reply);
      }
    } catch (err) {
      loadingDiv.textContent = 'Assistant request failed. Please check local server connection.';
    }
    chatLog.scrollTop = chatLog.scrollHeight;
  }

  window.QSLab.askAssistant = askAssistant;

  if (fabToggle && drawer) {
    fabToggle.addEventListener('click', () => drawer.classList.toggle('open'));
  }
  if (closeDrawer && drawer) {
    closeDrawer.addEventListener('click', () => drawer.classList.remove('open'));
  }
  if (chatForm && chatInput) {
    chatForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const q = chatInput.value;
      chatInput.value = '';
      askAssistant(q);
    });
  }

  document.querySelectorAll('.ai-suggested-btn').forEach((btn) => {
    btn.addEventListener('click', () => askAssistant(btn.dataset.prompt || btn.textContent));
  });

  // ========================================================================
  // SPEECH RECOGNITION & VOICE NAVIGATION
  // ========================================================================
  const micBtn = document.getElementById('voice-mic-btn');
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;

  function handleVoiceCommand(transcript) {
    const cmd = transcript.toLowerCase().trim();
    if (cmd.includes('open bb84') || cmd.includes('go to bb84')) {
      window.location.href = '/protocols/bb84/';
      return true;
    }
    if (cmd.includes('open b92')) {
      window.location.href = '/protocols/b92/';
      return true;
    }
    if (cmd.includes('open e91')) {
      window.location.href = '/protocols/e91/';
      return true;
    }
    if (cmd.includes('next lesson')) {
      const nextLink = document.getElementById('next-lesson-link');
      if (nextLink) { window.location.href = nextLink.href; return true; }
    }
    if (cmd.includes('start the simulation') || cmd.includes('start simulation')) {
      const runBtn = document.querySelector('[data-voice-action="start-sim"]');
      if (runBtn) { runBtn.click(); return true; }
    }
    if (cmd.includes('pause the simulation') || cmd.includes('pause simulation')) {
      const pauseBtn = document.querySelector('[data-voice-action="pause-sim"]');
      if (pauseBtn) { pauseBtn.click(); return true; }
    }
    if (cmd.includes('explain this graph')) {
      askAssistant('Explain the scientific meaning of the graph on this page, including axes and curve trends.');
      return true;
    }
    if (cmd.includes('explain superposition')) {
      askAssistant('Explain quantum superposition simply with an everyday analogy and its equation.');
      return true;
    }
    return false;
  }

  if (micBtn) {
    if (!SpeechRec) {
      micBtn.title = 'Voice recognition unavailable in this browser; type in AI Assistant instead.';
      micBtn.addEventListener('click', () => {
        if (drawer) drawer.classList.add('open');
        if (chatInput) chatInput.focus();
      });
    } else {
      const rec = new SpeechRec();
      rec.lang = 'en-US';
      rec.interimResults = false;
      micBtn.addEventListener('click', () => {
        micBtn.textContent = 'Listening...';
        try { rec.start(); } catch (_) {}
      });
      rec.onresult = (event) => {
        micBtn.textContent = 'Voice Ask';
        const transcript = event.results[0][0].transcript;
        if (!handleVoiceCommand(transcript)) {
          askAssistant(transcript);
        }
      };
      rec.onerror = () => { micBtn.textContent = 'Voice Ask'; };
      rec.onend = () => { micBtn.textContent = 'Voice Ask'; };
    }
  }
});
