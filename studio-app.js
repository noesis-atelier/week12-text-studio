(function () {
  "use strict";

  const STORAGE_KEY = "study-harness-week12-notes-v1";
  const FALLBACK_CORPORA = {
    turkey: "gobble gobble turkey stuffing mashed potatoes cranberry pie family dinner",
    america: "o beautiful for spacious skies for amber waves of grain",
    virgeon: "like a surgeon cutting for the very first time like a virgin",
    bang: "the horizon problem becomes apparent when we compare causal regions of the early universe",
    ted: "Ted fed Fred bread. Fred fed Ted bread.",
  };

  const state = {
    corpora: { ...FALLBACK_CORPORA },
    activeCorpus: "turkey",
    customText: FALLBACK_CORPORA.turkey,
    userEdited: false,
    attentionSentence: "a man bit the dog",
    wordCloudSketch: null,
    markovSketch: null,
  };

  function core() {
    return globalThis.Week12Core;
  }

  function setStatus(msg) {
    const el = document.getElementById("studio-status");
    if (el) el.textContent = msg;
  }

  function updateRuntimeBadges() {
    const p5Pill = document.getElementById("p5-version-pill");
    const ml5Pill = document.getElementById("ml5-version-pill");
    if (p5Pill) {
      const ver = typeof p5 !== "undefined" && p5.VERSION ? p5.VERSION : "2.3.4";
      p5Pill.textContent = `p5@${ver}: ready`;
      p5Pill.classList.add("ok");
    }
    if (ml5Pill) {
      const ver = typeof ml5 !== "undefined" && ml5.version ? ml5.version : "1.4.0";
      ml5Pill.textContent = `ml5@${ver}: ready (offline-safe)`;
      ml5Pill.classList.add("ok");
    }
  }

  function renderTokenizePanel() {
    const c = core();
    const tokens = c.tokenize(state.customText);
    const freqs = c.sortedWordFrequencies(tokens);
    const stats = document.getElementById("corpus-stats");
    if (stats) {
      stats.textContent = `Active: ${state.activeCorpus} | ${tokens.length} tokens | ${freqs.length} unique`;
    }

    const tbody = document.getElementById("freq-table-body");
    if (tbody) {
      tbody.innerHTML = "";
      const limit = Math.min(freqs.length, 40);
      for (let i = 0; i < limit; i += 1) {
        const tr = document.createElement("tr");
        tr.innerHTML = `<td>${i + 1}</td><td class="mono"></td><td class="mono">${freqs[i].count}</td>`;
        tr.children[1].textContent = freqs[i].word;
        tbody.appendChild(tr);
      }
    }

    if (state.wordCloudSketch && typeof state.wordCloudSketch.redraw === "function") {
      state.wordCloudSketch.redraw();
    }
  }

  function renderMarkovPanel() {
    const c = core();
    const order = Number(document.getElementById("markov-order")?.value || 1);
    const seed = Number(document.getElementById("markov-seed")?.value || 20);
    const length = Number(document.getElementById("markov-length")?.value || 18);
    const mashup = Boolean(document.getElementById("mashup-toggle")?.checked);

    const combinedText = mashup ? `${state.customText}\n${state.corpora.bang || ""}` : state.customText;
    const scrambled = c.scrambleWords(combinedText, { seed, length });
    const chain = c.buildMarkovChain(combinedText, { order });
    const generated = c.generateMarkov(chain, { seed, length });

    const scrEl = document.getElementById("scramble-output");
    if (scrEl) scrEl.textContent = scrambled.join(" ") || "(empty corpus)";

    const mkEl = document.getElementById("markov-output");
    if (mkEl) mkEl.textContent = generated.join(" ") || "(empty corpus)";

    const sampleBox = document.getElementById("chain-sample-box");
    if (sampleBox) {
      const sampleKeys = chain.states.slice(0, 8).map((k) => {
        const displayKey = k.replaceAll(c.ORDER2_SEP, " ");
        return `"${displayKey}" -> [${chain.transitions[k].slice(0, 5).join(", ")}]`;
      });
      sampleBox.textContent = sampleKeys.join("\n") || "(no transitions)";
    }

    if (state.markovSketch && typeof state.markovSketch.redraw === "function") {
      state.markovSketch.redraw();
    }
  }

  function renderAttentionPanel() {
    const c = core();
    const res = c.computeToyAttention(state.attentionSentence);
    const summaryEl = document.getElementById("attention-summary");
    if (summaryEl) {
      summaryEl.textContent = `Sentence: "${state.attentionSentence}" | Verb "bit" -> agent="${res.agentOfBit}", patient="${res.patientOfBit}" (scaled by sqrt(d_k=${res.dk}))`;
    }

    const hm = document.getElementById("attention-heatmap");
    if (hm) {
      const n = res.tokens.length;
      hm.style.gridTemplateColumns = `repeat(${n + 1}, minmax(0, 1fr))`;
      hm.innerHTML = "";

      const corner = document.createElement("div");
      corner.className = "hm-cell hm-header";
      corner.textContent = "Q \\ K";
      hm.appendChild(corner);

      for (const tok of res.tokens) {
        const hdr = document.createElement("div");
        hdr.className = "hm-cell hm-header";
        hdr.textContent = tok;
        hm.appendChild(hdr);
      }

      for (let i = 0; i < n; i += 1) {
        const rowHdr = document.createElement("div");
        rowHdr.className = "hm-cell hm-header";
        rowHdr.textContent = res.tokens[i];
        hm.appendChild(rowHdr);

        for (let j = 0; j < n; j += 1) {
          const w = res.weights[i][j];
          const cell = document.createElement("div");
          cell.className = "hm-cell";
          const alpha = (0.14 + w * 0.72).toFixed(2);
          cell.style.backgroundColor = `rgba(95, 184, 166, ${alpha})`;
          cell.style.color = w > 0.45 ? "#111214" : "#eceae4";
          cell.textContent = w.toFixed(2);
          hm.appendChild(cell);
        }
      }
    }

    document.querySelectorAll(".sentence-btn").forEach((btn) => {
      const active = btn.dataset.sentence === state.attentionSentence;
      btn.classList.toggle("primary", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });

    const chToggle = document.getElementById("clever-hans-toggle")?.checked;
    const chBox = document.getElementById("clever-hans-status");
    if (chBox) {
      chBox.innerHTML = chToggle
        ? "<strong>Cue Scrubbed (Adversarial Test):</strong> BERT accuracy drops from <code>77%</code> to <code>53%</code> (near 50% random guessing), while human readers remain at <code>80%</code>."
        : "<strong>With Spurious Cue ('not'):</strong> Relying solely on the presence of <code>'not'</code> yields <code>61%</code> accuracy; fine-tuned BERT reaches <code>77%</code> via Clever Hans dataset shortcuts.";
    }
  }

  function initP5Canvases() {
    if (typeof p5 !== "function") return;
    const c = core();

    const wcHost = document.getElementById("wordcloud-canvas-host");
    if (wcHost) {
      state.wordCloudSketch = new p5((p) => {
        p.setup = () => {
          const canvas = p.createCanvas(520, 260);
          canvas.parent(wcHost);
          p.describe("Proportional word cloud sized by token frequency in the active Week 12 corpus.");
          p.noLoop();
        };
        p.draw = () => {
          p.background(17, 18, 20);
          const freqs = c.sortedWordFrequencies(state.customText).slice(0, 18);
          if (freqs.length === 0) {
            p.fill(168, 171, 178);
            p.textSize(14);
            p.text("No tokens to display.", 20, 40);
            return;
          }
          const maxCount = freqs[0].count || 1;
          p.textAlign(p.LEFT, p.BASELINE);
          let x = 18;
          let y = 42;
          for (let i = 0; i < freqs.length; i += 1) {
            const item = freqs[i];
            const sz = 12 + Math.round((item.count / maxCount) * 24);
            const label = `${item.word} (${item.count})`;
            p.textSize(sz);
            const w = p.textWidth(label);
            if (x > 18 && x + w > p.width - 18) {
              x = 18;
              y += 42;
            }
            if (y > p.height - 16) break;
            p.fill(i % 3 === 0 ? "#5fb8a6" : i % 3 === 1 ? "#d9a45b" : "#7aa7d9");
            p.text(label, x, y);
            x += w + 18;
          }
        };
      });
    }

    const mkHost = document.getElementById("markov-canvas-host");
    if (mkHost) {
      state.markovSketch = new p5((p) => {
        p.setup = () => {
          const canvas = p.createCanvas(520, 260);
          canvas.parent(mkHost);
          p.describe("Circular word transition graph for the active Week 12 Markov chain.");
          p.noLoop();
        };
        p.draw = () => {
          p.background(17, 18, 20);
          const order = Number(document.getElementById("markov-order")?.value || 1);
          const mashup = Boolean(document.getElementById("mashup-toggle")?.checked);
          const combinedText = mashup ? `${state.customText}\n${state.corpora.bang || ""}` : state.customText;
          const freqs = c.sortedWordFrequencies(combinedText).slice(0, 10);
          if (freqs.length === 0) return;
          const chain = c.buildMarkovChain(combinedText, { order });
          const cx = p.width / 2;
          const cy = p.height / 2;
          const radius = 92;
          const coords = new Map();
          for (let i = 0; i < freqs.length; i += 1) {
            const angle = (Math.PI * 2 * i) / freqs.length - Math.PI / 2;
            coords.set(freqs[i].word, {
              x: cx + Math.cos(angle) * radius,
              y: cy + Math.sin(angle) * radius,
            });
          }
          const edgeCounts = new Map();
          for (const [key, nexts] of Object.entries(chain.transitions)) {
            const parts = key.split(c.ORDER2_SEP);
            const fromWord = parts[parts.length - 1];
            if (!coords.has(fromWord)) continue;
            for (const nxt of nexts) {
              if (!coords.has(nxt)) continue;
              const edgeKey = `${fromWord}\u0000${nxt}`;
              edgeCounts.set(edgeKey, (edgeCounts.get(edgeKey) || 0) + 1);
            }
          }
          for (const [edgeKey, count] of edgeCounts.entries()) {
            const [fromWord, nxt] = edgeKey.split("\u0000");
            const pos = coords.get(fromWord);
            const target = coords.get(nxt);
            if (!pos || !target) continue;
            p.stroke(122, 167, 217, Math.min(220, 85 + count * 28));
            p.strokeWeight(1 + Math.min(4, count - 1));
            p.line(pos.x, pos.y, target.x, target.y);
          }
          p.strokeWeight(1);
          p.noStroke();
          for (const [word, pos] of coords.entries()) {
            p.fill("#15171a");
            p.stroke("#5fb8a6");
            p.circle(pos.x, pos.y, 12);
            p.noStroke();
            p.fill("#eceae4");
            p.textSize(11);
            p.textAlign(p.CENTER, p.CENTER);
            p.text(word, pos.x, pos.y - 16);
          }
        };
      });
    }
  }

  function wireTabs() {
    const buttons = [...document.querySelectorAll('[role="tab"]')];
    const panels = [...document.querySelectorAll('[role="tabpanel"]')];
    function activate(tabName) {
      buttons.forEach((btn) => {
        const selected = btn.dataset.tab === tabName;
        btn.setAttribute("aria-selected", selected ? "true" : "false");
      });
      panels.forEach((panel) => {
        panel.hidden = panel.id !== `panel-${tabName}`;
      });
      setStatus(`Active studio module: ${tabName}`);
    }
    buttons.forEach((btn) => {
      btn.addEventListener("click", () => activate(btn.dataset.tab));
    });
  }

  function loadSavedNotes() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return;
      const saved = JSON.parse(raw);
      if (saved.theoryNote) document.getElementById("theory-note-input").value = saved.theoryNote;
      if (saved.annotationNote) document.getElementById("annotation-note-input").value = saved.annotationNote;
      if (saved.images) document.getElementById("fp-images").value = saved.images;
      if (saved.sounds) document.getElementById("fp-sounds").value = saved.sounds;
      if (saved.colors) document.getElementById("fp-colors").value = saved.colors;
      if (saved.text) document.getElementById("fp-text").value = saved.text;
    } catch (_err) {
      // Ignore storage errors in restricted environments
    }
  }

  function saveNotes() {
    const payload = {
      theoryNote: document.getElementById("theory-note-input")?.value || "",
      annotationNote: document.getElementById("annotation-note-input")?.value || "",
      images: document.getElementById("fp-images")?.value || "",
      sounds: document.getElementById("fp-sounds")?.value || "",
      colors: document.getElementById("fp-colors")?.value || "",
      text: document.getElementById("fp-text")?.value || "",
      savedAt: new Date().toISOString(),
    };
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
      setStatus("Study notes and final-project collector saved to localStorage.");
    } catch (_err) {
      setStatus("Prepared notes payload (localStorage unavailable in this context).");
    }
    return payload;
  }

  async function fetchCorpora() {
    const names = ["turkey", "america", "virgeon", "bang"];
    await Promise.all(
      names.map(async (name) => {
        try {
          const resp = await fetch(`./corpora/${name}.txt`);
          if (resp.ok) {
            state.corpora[name] = await resp.text();
          }
        } catch (_err) {
          // Retain fallback text if fetch fails
        }
      })
    );
    if (!state.userEdited) {
      state.customText = state.corpora[state.activeCorpus] || FALLBACK_CORPORA.turkey;
      const input = document.getElementById("custom-text-input");
      if (input) input.value = state.customText;
      renderTokenizePanel();
      renderMarkovPanel();
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    updateRuntimeBadges();
    wireTabs();
    loadSavedNotes();

    const input = document.getElementById("custom-text-input");
    if (input) {
      input.value = state.customText;
      input.addEventListener("input", () => {
        state.userEdited = true;
      });
    }

    initP5Canvases();
    renderTokenizePanel();
    renderMarkovPanel();
    renderAttentionPanel();
    fetchCorpora();

    document.getElementById("corpus-select")?.addEventListener("change", (ev) => {
      state.userEdited = true;
      state.activeCorpus = ev.target.value;
      state.customText = state.corpora[state.activeCorpus] || "";
      if (input) input.value = state.customText;
      renderTokenizePanel();
      renderMarkovPanel();
      setStatus(`Loaded corpus ${state.activeCorpus}.`);
    });

    document.getElementById("apply-custom-btn")?.addEventListener("click", () => {
      state.userEdited = true;
      state.customText = input?.value || "";
      renderTokenizePanel();
      renderMarkovPanel();
    });

    document.getElementById("reset-corpus-btn")?.addEventListener("click", () => {
      state.userEdited = false;
      state.customText = state.corpora[state.activeCorpus] || "";
      if (input) input.value = state.customText;
      renderTokenizePanel();
      renderMarkovPanel();
    });

    document.getElementById("run-markov-btn")?.addEventListener("click", renderMarkovPanel);
    document.getElementById("markov-order")?.addEventListener("change", renderMarkovPanel);
    document.getElementById("mashup-toggle")?.addEventListener("change", renderMarkovPanel);

    document.querySelectorAll(".sentence-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.attentionSentence = btn.dataset.sentence;
        renderAttentionPanel();
      });
    });

    document.getElementById("clever-hans-toggle")?.addEventListener("change", renderAttentionPanel);
    document.getElementById("save-notes-btn")?.addEventListener("click", saveNotes);
    document.getElementById("save-fp-btn")?.addEventListener("click", saveNotes);

    document.getElementById("export-notes-btn")?.addEventListener("click", () => {
      const payload = saveNotes();
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "week12-study-notes.json";
      a.click();
      URL.revokeObjectURL(url);
    });

    document.getElementById("ml5-sim-btn")?.addEventListener("click", () => {
      const out = document.getElementById("ml5-output");
      const hasFn = typeof ml5 !== "undefined" && typeof ml5.imageClassifier === "function";
      if (out) {
        out.textContent = `Simulated Teachable Machine output (ml5.imageClassifier ready=${hasFn}): Class 1 "Notebook Sketch" (94.2%), Class 2 "Coffee Mug" (4.1%), Class 3 "Background" (1.7%).`;
      }
    });

    document.getElementById("ml5-live-btn")?.addEventListener("click", async () => {
      const out = document.getElementById("ml5-output");
      if (out) out.textContent = "Attempting user-triggered ml5.imageClassifier('MobileNet') load…";
      try {
        const classifier = await ml5.imageClassifier("MobileNet");
        if (out) out.textContent = `Live classifier loaded: ${Boolean(classifier)}`;
      } catch (err) {
        if (out) out.textContent = `Live model unavailable offline (${err.message}). Offline simulator remains active.`;
      }
    });

    setStatus("Studio ready (offline p5@2.3.4 + ml5@1.4.0).");
  });
})();
