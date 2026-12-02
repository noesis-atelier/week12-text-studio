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
    llmAttentionSentence: "a man bit the dog",
    bpeText: "strawberry",
    cueScrubPercent: 0,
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

  function renderBpePanel() {
    const c = core();
    const res = c.bpeToyTokenize(state.bpeText);
    const statsEl = document.getElementById("bpe-stats");
    if (statsEl) {
      statsEl.textContent = `${res.charCount} characters -> ${res.tokenCount} subword tokens`;
    }

    const pillsEl = document.getElementById("bpe-pills");
    if (pillsEl) {
      pillsEl.innerHTML = "";
      if (res.tokens.length === 0) {
        const empty = document.createElement("span");
        empty.className = "muted mono";
        empty.textContent = "(enter text above to tokenize)";
        pillsEl.appendChild(empty);
      } else {
        for (let i = 0; i < res.tokens.length; i += 1) {
          const pill = document.createElement("span");
          pill.className = `bpe-pill tone-${i % 3}`;
          const tokSpan = document.createElement("span");
          tokSpan.className = "bpe-pill-text";
          tokSpan.textContent = res.tokens[i];
          const idSpan = document.createElement("span");
          idSpan.className = "bpe-pill-id";
          idSpan.textContent = `#${res.ids[i]}`;
          pill.appendChild(tokSpan);
          pill.appendChild(idSpan);
          pillsEl.appendChild(pill);
        }
      }
    }

    const noteEl = document.getElementById("bpe-letter-note");
    if (noteEl) {
      const lower = state.bpeText.trim().toLowerCase();
      if (lower === "strawberry") {
        const rCount = (lower.match(/r/g) || []).length;
        noteEl.textContent = `Why letter-counting is hard: the model never sees 10 separate letters—it only sees 3 atomic IDs [${res.ids.join(", ")}] for ["str", "aw", "berry"], hiding the ${rCount} "r" characters inside opaque chunks.`;
      } else if (res.tokens.length > 0) {
        noteEl.textContent = `Why letter-counting is hard: "${state.bpeText.trim()}" enters the Transformer as ${res.tokenCount} integer token IDs [${res.ids.join(", ")}], not ${res.charCount} character positions, so character-level spelling must be inferred indirectly.`;
      } else {
        noteEl.textContent = "Why letter-counting is hard: LLMs read subword token IDs rather than raw character arrays.";
      }
    }

    document.querySelectorAll(".bpe-preset-btn").forEach((btn) => {
      const active = btn.dataset.word === state.bpeText.trim().toLowerCase();
      btn.classList.toggle("primary", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });
  }

  function renderLlmSyntaxAttention() {
    const c = core();
    const res = c.computeSyntaxAttention(state.llmAttentionSentence);
    const summaryEl = document.getElementById("llm-attn-summary");
    if (summaryEl) {
      const subj = res.subject ? `${res.subject.token} (${(res.subject.weight * 100).toFixed(1)}%)` : "none";
      const obj = res.object ? `${res.object.token} (${(res.object.weight * 100).toFixed(1)}%)` : "none";
      summaryEl.textContent = `Query "${res.verbToken || "bit"}" -> subject=${subj} | object=${obj}`;
    }

    const barsEl = document.getElementById("llm-attn-bars");
    if (barsEl) {
      barsEl.innerHTML = "";
      for (let i = 0; i < res.focusWeights.length; i += 1) {
        const item = res.focusWeights[i];
        const pct = Math.round(item.weight * 1000) / 10;
        const row = document.createElement("div");
        row.className = "bar-row";

        const label = document.createElement("div");
        label.className = "bar-label";
        const tokSpan = document.createElement("span");
        tokSpan.textContent = item.token;
        const roleTag = document.createElement("span");
        roleTag.className = `role-tag role-${item.role}`;
        roleTag.textContent = item.role;
        label.appendChild(tokSpan);
        label.appendChild(roleTag);

        const track = document.createElement("div");
        track.className = "bar-track";
        const fill = document.createElement("div");
        const fillClass =
          item.role === "subject"
            ? "fill-accent"
            : item.role === "object"
              ? "fill-blue"
              : item.role === "verb"
                ? "fill-amber"
                : "fill-muted";
        fill.className = `bar-fill ${fillClass}`;
        fill.style.width = `${Math.max(2, pct)}%`;
        track.appendChild(fill);

        const val = document.createElement("div");
        val.className = "bar-val";
        val.textContent = `${pct.toFixed(1)}%`;

        row.appendChild(label);
        row.appendChild(track);
        row.appendChild(val);
        barsEl.appendChild(row);
      }
    }

    document.querySelectorAll(".llm-order-btn").forEach((btn) => {
      const active = btn.dataset.sentence === state.llmAttentionSentence;
      btn.classList.toggle("primary", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });
  }

  function renderCueScrubber() {
    const c = core();
    const res = c.simulateCueScrub(state.cueScrubPercent);
    const pctEl = document.getElementById("cue-scrub-pct");
    if (pctEl) {
      pctEl.textContent = `${res.scrubPercent}% scrubbed`;
    }

    const barsEl = document.getElementById("cue-scrub-bars");
    if (barsEl) {
      barsEl.innerHTML = "";
      const rows = [
        { label: "Human", role: "stable", score: res.humanScore, fillClass: "fill-accent" },
        {
          label: "BERT",
          role: res.scrubPercent >= 75 ? "shortcut lost" : "cue-assisted",
          score: res.bertScore,
          fillClass: res.scrubPercent >= 75 ? "fill-danger" : "fill-amber",
        },
        { label: "Coin Flip", role: "50% floor", score: res.randomBaseline, fillClass: "fill-muted" },
      ];
      for (let i = 0; i < rows.length; i += 1) {
        const item = rows[i];
        const row = document.createElement("div");
        row.className = "bar-row";

        const label = document.createElement("div");
        label.className = "bar-label";
        const nameSpan = document.createElement("span");
        nameSpan.textContent = item.label;
        const tag = document.createElement("span");
        tag.className = "role-tag";
        tag.textContent = item.role;
        label.appendChild(nameSpan);
        label.appendChild(tag);

        const track = document.createElement("div");
        track.className = "bar-track";
        const fill = document.createElement("div");
        fill.className = `bar-fill ${item.fillClass}`;
        fill.style.width = `${item.score}%`;
        track.appendChild(fill);

        const val = document.createElement("div");
        val.className = "bar-val";
        val.textContent = `${item.score}%`;

        row.appendChild(label);
        row.appendChild(track);
        row.appendChild(val);
        barsEl.appendChild(row);
      }
    }

    const captionEl = document.getElementById("cue-scrub-caption");
    if (captionEl) {
      captionEl.textContent =
        res.scrubPercent === 0
          ? `0% scrubbed ("not" cue intact): BERT scores 77% (Human 80%)—appearing nearly human-level on the leaderboard.`
          : res.scrubPercent === 100
            ? `100% scrubbed (adversarial test): BERT collapses to ${res.bertScore}% (near 50% coin-flip) while Human stays at ${res.humanScore}%.`
            : `${res.scrubPercent}% scrubbed: BERT drops to ${res.bertScore}% (gap to Human: ${res.gapToHuman} pts) as spurious "not" shortcuts vanish.`;
    }

    document.querySelectorAll(".cue-preset-btn").forEach((btn) => {
      const active = Number(btn.dataset.scrub) === res.scrubPercent;
      btn.classList.toggle("primary", active);
    });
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
    renderBpePanel();
    renderLlmSyntaxAttention();
    renderCueScrubber();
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

    const bpeInput = document.getElementById("bpe-input");
    if (bpeInput) {
      bpeInput.addEventListener("input", () => {
        state.bpeText = bpeInput.value;
        renderBpePanel();
      });
    }
    document.querySelectorAll(".bpe-preset-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.bpeText = btn.dataset.word || "";
        if (bpeInput) bpeInput.value = state.bpeText;
        renderBpePanel();
      });
    });

    document.querySelectorAll(".llm-order-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.llmAttentionSentence = btn.dataset.sentence || "a man bit the dog";
        renderLlmSyntaxAttention();
      });
    });

    const scrubSlider = document.getElementById("cue-scrub-slider");
    if (scrubSlider) {
      scrubSlider.addEventListener("input", () => {
        state.cueScrubPercent = Number(scrubSlider.value);
        renderCueScrubber();
      });
    }
    document.querySelectorAll(".cue-preset-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.scrub || 0);
        state.cueScrubPercent = val;
        if (scrubSlider) scrubSlider.value = String(val);
        renderCueScrubber();
      });
    });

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

    if (
      !window.__W12_SW_BOOTSTRAPPED__ &&
      "serviceWorker" in navigator &&
      (window.location.protocol === "https:" ||
        window.location.hostname === "127.0.0.1" ||
        window.location.hostname === "localhost")
    ) {
      window.__W12_SW_BOOTSTRAPPED__ = true;
      const hadController = Boolean(navigator.serviceWorker.controller);
      let reloading = false;
      navigator.serviceWorker.addEventListener("controllerchange", () => {
        if (!hadController || reloading) return;
        reloading = true;
        window.location.reload();
      });
      const swUrl = window.location.pathname.includes("/studies/week12/")
        ? "../../sw.js"
        : window.location.pathname.includes("/portal/")
          ? "../sw.js"
          : "./sw.js";
      navigator.serviceWorker
        .register(swUrl, { updateViaCache: "none" })
        .then((reg) => {
          if (!reg) return;
          if (reg.update) reg.update().catch(() => undefined);
          document.addEventListener("visibilitychange", () => {
            if (document.visibilityState === "visible" && reg.update) {
              reg.update().catch(() => undefined);
            }
          });
        })
        .catch(() => undefined);
    }
  });
})();
