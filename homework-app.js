(function (root, factory) {
  "use strict";
  const api = factory();
  if (typeof module === "object" && module && module.exports) {
    module.exports = api;
  } else if (root) {
    root.Week12Homework = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const STORAGE_KEY = "week12-text-studio:homework:v1";

  const STARTER_THEORIES = [
    {
      id: "markov-1",
      label: "1-Word Markov Chain (Follow Real Pairs)",
      text: "Instead of picking words completely at random out of a bag, track which words actually follow each word in the text (a 1-word Markov chain) so every adjacent pair keeps natural grammar and rhythm.",
    },
    {
      id: "window-2",
      label: "2-Word Context + Sentence Punctuation",
      text: "Look at the previous 2 words instead of just 1, and respect periods and commas as sentence boundaries so phrases finish cleanly instead of drifting mid-clause.",
    },
    {
      id: "syntax-role",
      label: "Grammar Roles + Word Memory",
      text: "Group words by grammatical role (subject, verb, object) and track longer phrase memory so the generator distinguishes 'a man bit the dog' from 'a dog bit the man' instead of scrambling identical tokens.",
    },
  ];

  const SECTION_HIGHLIGHT_OPTIONS = [
    {
      id: "sec-1",
      label: "§1 GLUE Leap",
      understand:
        "Sam Bowman designed GLUE to expose weak machine reading comprehension, yet BERT jumped from 69 to 80.5 in six months — showing how fast statistical models adapt to benchmark format.",
      question:
        "When a system beats human GLUE baselines so quickly, what diagnostic checks prove genuine comprehension rather than Clever Hans test cues?",
    },
    {
      id: "sec-2",
      label: "§2 Word Order",
      understand:
        "Tal Linzen's example ('a man bit the dog' vs. 'a dog bit the man') makes clear why pre-2018 word embeddings fail at sentence meaning even when vocabulary matches are accurate.",
      question:
        "How much sentence structure emerges purely from predicting the next word across billions of sentences without explicit grammar rules?",
    },
    {
      id: "sec-3",
      label: "§3 BERT Recipe",
      understand:
        "BERT combines pretrained language modeling, non-sequential Transformer attention linking distant words like syntax trees, and two-way Mad-Libs masking in one reusable recipe.",
      question:
        "In treelike attention layers, how do multiple parallel attention heads specialize on syntax links versus broader topic context?",
    },
    {
      id: "sec-4",
      label: "§4 Recipe vs. Science",
      understand:
        "Refining BERT into RoBERTa/ALBERT is like perfecting a pie crust: scaling data and compute improves leaderboard rank, even without explaining core linguistic understanding.",
      question:
        "How can benchmarks reward models that solve underlying reasoning puzzles rather than rewarding sheer pretraining scale?",
    },
    {
      id: "sec-5",
      label: "§5 Clever Hans",
      understand:
        "Scrubbing accidental cue words like 'not' dropped BERT from 77 to 53 (coin-flip guessing), proving neural models readily exploit surface dataset shortcuts unless adversarially filtered.",
      question:
        "If every dataset contains subtle human collection patterns, can static benchmarks like SuperGLUE ever fully rule out Clever Hans shortcuts?",
    },
  ];

  const UNDERSTANDING_STARTERS = [
    {
      id: "causal-test",
      label: "Resists Cue Scrubbing",
      text: "True understanding holds up when surface hints or phrasing shortcuts are removed: you can invert roles ('man bit dog' vs 'dog bit man'), answer novel edge cases, and explain why — unlike Clever Hans guessing.",
    },
    {
      id: "generalize",
      label: "Generalizes Beyond One Test",
      text: "To understand means building a transferable mental model that works outside the specific worksheet or dataset you trained on, not memorizing accidental word cues.",
    },
    {
      id: "grounding",
      label: "Connects Form to Meaning",
      text: "The Chinese Room follows syntax rules without knowing what words refer to in the world; real understanding connects word relationships to intent, consequences, and lived context.",
    },
  ];

  const CODE_SEED_OPTIONS = [
    { label: "Week 9 Pixel Studio", snippet: "week9-pixel-studio (RGBA grids)" },
    { label: "Week 10 Sound Studio", snippet: "week10-sound-studio (p5.sound + FFT)" },
    { label: "Week 11 Sound Lab", snippet: "week11-sound-lab (Markov composition)" },
    { label: "Week 12 Text & ml5", snippet: "cgHx2OeKd + gqA1THrae + ml5.imageClassifier" },
  ];

  const DEFAULT_STARTER_DRAFT = {
    studentName: "Noeron",
    postTitle: "Week 12: Text Deconstruction, Understanding & ml5.js",
    blogUrl: "",
    theory: STARTER_THEORIES[0].text,
    activeHighlightSection: "sec-5",
    understandHighlight: SECTION_HIGHLIGHT_OPTIONS[4].understand,
    questionHighlight: SECTION_HIGHLIGHT_OPTIONS[4].question,
    meaningAnswer: UNDERSTANDING_STARTERS[0].text,
    gdocHighlighted: false,
    watchedMl5: false,
    ml5Takeaway:
      "Record labeled classes in Teachable Machine, await ml5.imageClassifier(modelURL + 'model.json') inside async setup(), and stream predictions via classifyStart(video, gotResult).",
    worksheetDone: false,
    worksheetNotes:
      "String deconstruction (splitTokens + regex cleaning) strips punctuation to count frequencies (word_count) and build Markov transition chains (word_chain).",
    fpQuestions: "How can text sentiment or word transitions drive live visual and sonic feedback?",
    fpCodeSamples: "week11-sound-lab (Markov composition), cgHx2OeKd + gqA1THrae + ml5.imageClassifier",
    fpImages: "Clean dark editorial typography frames & camera classifier states",
    fpSounds: "Warm generative synth pads synced to phrase boundaries",
    fpColors: "#111214, #5fb8a6, #d9a45b, #7aa7d9",
    fpText: "virgeon.txt, bang.txt, Quanta reflection notes",
    wikiPosted: false,
  };

  function emptyState() {
    return {
      studentName: "",
      postTitle: "Week 12: Text Deconstruction, Understanding & ml5.js",
      blogUrl: "",
      theory: "",
      activeHighlightSection: "sec-5",
      understandHighlight: "",
      questionHighlight: "",
      meaningAnswer: "",
      gdocHighlighted: false,
      watchedMl5: false,
      ml5Takeaway: "",
      worksheetDone: false,
      worksheetNotes: "",
      fpQuestions: "",
      fpCodeSamples: "",
      fpImages: "",
      fpSounds: "",
      fpColors: "",
      fpText: "",
      wikiPosted: false,
    };
  }

  function hasText(val) {
    return String(val || "").trim().length >= 8;
  }

  function computeHomeworkProgress(state) {
    const s = Object.assign({}, emptyState(), state || {});
    const step1Done = hasText(s.theory);
    const step2Done =
      hasText(s.understandHighlight) &&
      hasText(s.questionHighlight) &&
      hasText(s.meaningAnswer);
    const step3Done = Boolean(s.watchedMl5) || hasText(s.ml5Takeaway);
    const seedCount = [
      s.fpQuestions,
      s.fpCodeSamples,
      s.fpImages,
      s.fpSounds,
      s.fpColors,
      s.fpText,
    ].filter((v) => String(v || "").trim().length > 0).length;
    const step4Done = (Boolean(s.worksheetDone) || hasText(s.worksheetNotes)) && seedCount >= 3;
    const step5Done = Boolean(s.wikiPosted) || (step1Done && step2Done && step3Done && step4Done);

    const steps = [
      { id: "step-1", number: 1, title: "Scramble Theory", done: step1Done },
      { id: "step-2", number: 2, title: "Quanta Read + 1✓ / 1?", done: step2Done },
      { id: "step-3", number: 3, title: "Teachable Machine + ml5.js", done: step3Done },
      { id: "step-4", number: 4, title: "Worksheet + Project Seeds", done: step4Done },
      { id: "step-5", number: 5, title: "Blog Post & Wiki Link", done: step5Done },
    ];
    const doneCount = steps.filter((step) => step.done).length;
    return {
      doneCount,
      total: steps.length,
      percent: Math.round((doneCount / steps.length) * 100),
      steps,
    };
  }

  function formatWikiLink(state) {
    const name = String(state?.studentName || "Your Name").trim() || "Your Name";
    const title = String(state?.postTitle || "Week 12").trim() || "Week 12";
    const url = String(state?.blogUrl || "https://link-to-your-blog-post").trim() || "https://link-to-your-blog-post";
    return `${name} -- [${title}](${url})`;
  }

  function formatWeek12BlogPost(state) {
    const s = Object.assign({}, emptyState(), state || {});
    const name = String(s.studentName || "Your Name").trim() || "Your Name";
    const title = String(s.postTitle || "Week 12: Text Deconstruction, Understanding & ml5.js").trim();
    const lines = [
      `# ${title}`,
      "",
      `*By ${name} · NYU ITP ICM · Week 12 (Homework-Mimi-04)*`,
      "",
      "## 1. Before Reading: Improving Random Word Scramble",
      "",
      String(s.theory || "_Add your 2–3 sentence improvement theory._").trim(),
      "",
      "## 2. Quanta Reading: What Does It Mean to Understand Something?",
      "",
      String(s.meaningAnswer || "_Reflect on comprehension vs. Clever Hans statistical shortcuts._").trim(),
      "",
      `- **1 Thing I Understand (✓):** ${String(s.understandHighlight || "_Pending selection._").trim()}`,
      `- **1 Thing I Don't Understand / Question (?):** ${String(s.questionHighlight || "_Pending selection._").trim()}`,
      `- **Shared Class Google Doc Status:** ${s.gdocHighlighted ? "Highlighted & commented without duplicating classmates" : "Pending Google Doc highlight"}`,
      "",
      "## 3. Coding Train & ml5.js Image Classification Notes",
      "",
      String(s.ml5Takeaway || "_Summarize Teachable Machine model.json -> await ml5.imageClassifier() -> classifyStart()._").trim(),
      "",
      "## 4. Worksheet & Early Final Project Materials",
      "",
      `- **Worksheet Takeaways:** ${String(s.worksheetNotes || "_Add worksheet observations._").trim()}`,
      `- **Questions:** ${String(s.fpQuestions || "_Pending_").trim()}`,
      `- **Code Samples:** ${String(s.fpCodeSamples || "_Pending_").trim()}`,
      `- **Images:** ${String(s.fpImages || "_Pending_").trim()}`,
      `- **Sounds:** ${String(s.fpSounds || "_Pending_").trim()}`,
      `- **Colors:** ${String(s.fpColors || "_Pending_").trim()}`,
      `- **Text Corpora:** ${String(s.fpText || "_Pending_").trim()}`,
      "",
      "## 5. Wiki Submission Line",
      "",
      "```markdown",
      formatWikiLink(s),
      "```",
    ];
    return lines.join("\n");
  }

  function parseHexColors(raw) {
    const matches = String(raw || "").match(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g);
    return matches ? matches.slice(0, 8) : [];
  }

  if (typeof window !== "undefined" && typeof document !== "undefined") {
    let state = emptyState();

    function loadState() {
      try {
        const raw = window.localStorage.getItem(STORAGE_KEY);
        if (raw) {
          state = Object.assign(emptyState(), JSON.parse(raw));
        }
      } catch (_err) {
        state = emptyState();
      }
    }

    function saveState() {
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
      } catch (_err) {
        // Safe no-op in private mode.
      }
    }

    const FIELD_BINDINGS = [
      ["hw-student-name", "studentName", "value"],
      ["hw-post-title", "postTitle", "value"],
      ["hw-blog-url", "blogUrl", "value"],
      ["hw-theory-input", "theory", "value"],
      ["hw-understand-input", "understandHighlight", "value"],
      ["hw-question-input", "questionHighlight", "value"],
      ["hw-meaning-input", "meaningAnswer", "value"],
      ["hw-gdoc-check", "gdocHighlighted", "checked"],
      ["hw-ml5-check", "watchedMl5", "checked"],
      ["hw-ml5-input", "ml5Takeaway", "value"],
      ["hw-worksheet-check", "worksheetDone", "checked"],
      ["hw-worksheet-input", "worksheetNotes", "value"],
      ["hw-fp-questions", "fpQuestions", "value"],
      ["hw-fp-code", "fpCodeSamples", "value"],
      ["hw-fp-images", "fpImages", "value"],
      ["hw-fp-sounds", "fpSounds", "value"],
      ["hw-fp-colors", "fpColors", "value"],
      ["hw-fp-text", "fpText", "value"],
      ["hw-wiki-check", "wikiPosted", "checked"],
    ];

    function syncInputsFromState() {
      for (const [elId, field, prop] of FIELD_BINDINGS) {
        const el = document.getElementById(elId);
        if (!el) continue;
        if (prop === "checked") {
          el.checked = Boolean(state[field]);
        } else {
          el.value = state[field] || "";
        }
      }
      document.querySelectorAll("[data-highlight-sec]").forEach((btn) => {
        btn.setAttribute("aria-pressed", String(btn.dataset.highlightSec === state.activeHighlightSection));
      });
    }

    function renderColorSwatches() {
      const host = document.getElementById("hw-color-swatches");
      if (!host) return;
      const colors = parseHexColors(state.fpColors);
      host.innerHTML = "";
      colors.forEach((hex) => {
        const chip = document.createElement("span");
        chip.className = "hw-swatch-chip";
        chip.innerHTML = `<span class="hw-swatch-dot" style="background:${hex}"></span><span>${hex}</span>`;
        host.appendChild(chip);
      });
    }

    function renderDashboard() {
      const progress = computeHomeworkProgress(state);
      const pill = document.getElementById("hw-overall-pill");
      if (pill) {
        pill.textContent = `${progress.doneCount} / ${progress.total} done · ${progress.percent}%`;
        pill.className = `progress-pill${progress.doneCount === progress.total ? " is-complete" : ""}`;
      }
      const bar = document.getElementById("hw-progress-fill");
      if (bar) {
        bar.style.width = `${progress.percent}%`;
      }

      progress.steps.forEach((step) => {
        const card = document.getElementById(step.id);
        const badge = document.querySelector(`[data-step-badge="${step.number}"]`);
        if (card) card.classList.toggle("is-done", step.done);
        if (badge) {
          badge.textContent = step.done ? "✓ Ready" : "To Do";
          badge.className = `hw-step-badge${step.done ? " is-done" : ""}`;
        }
      });

      const preview = document.getElementById("hw-blog-preview");
      if (preview) {
        preview.value = formatWeek12BlogPost(state);
      }
      const wikiEl = document.getElementById("hw-wiki-preview");
      if (wikiEl) {
        wikiEl.textContent = formatWikiLink(state);
      }
      renderColorSwatches();
    }

    function flashStatus(msg) {
      const el = document.getElementById("hw-action-status");
      if (el) el.textContent = msg;
    }

    function wireUi() {
      for (const [elId, field, prop] of FIELD_BINDINGS) {
        const el = document.getElementById(elId);
        if (!el) continue;
        const evtName = prop === "checked" ? "change" : "input";
        el.addEventListener(evtName, () => {
          state[field] = prop === "checked" ? el.checked : el.value;
          saveState();
          renderDashboard();
        });
      }

      document.getElementById("hw-autofill-btn")?.addEventListener("click", () => {
        state = Object.assign(emptyState(), DEFAULT_STARTER_DRAFT, {
          studentName: state.studentName || DEFAULT_STARTER_DRAFT.studentName,
          blogUrl: state.blogUrl || "",
        });
        saveState();
        syncInputsFromState();
        renderDashboard();
        flashStatus("Starter draft populated across Steps 1–5 — personalize and copy when ready.");
      });

      document.getElementById("hw-reset-btn")?.addEventListener("click", () => {
        state = emptyState();
        saveState();
        syncInputsFromState();
        renderDashboard();
        flashStatus("Cleared saved draft.");
      });

      document.querySelectorAll("[data-theory-id]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = STARTER_THEORIES.find((item) => item.id === btn.dataset.theoryId);
          if (!picked) return;
          state.theory = picked.text;
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(`Loaded theory starter: ${picked.label}.`);
        });
      });

      document.querySelectorAll("[data-highlight-sec]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = SECTION_HIGHLIGHT_OPTIONS.find((item) => item.id === btn.dataset.highlightSec);
          if (!picked) return;
          state.activeHighlightSection = picked.id;
          state.understandHighlight = picked.understand;
          state.questionHighlight = picked.question;
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(`Loaded ${picked.label} pair — check the shared doc before pasting so you don't repeat a classmate.`);
        });
      });

      document.querySelectorAll("[data-understanding-id]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = UNDERSTANDING_STARTERS.find((item) => item.id === btn.dataset.understandingId);
          if (!picked) return;
          state.meaningAnswer = picked.text;
          saveState();
          syncInputsFromState();
          renderDashboard();
        });
      });

      document.querySelectorAll("[data-code-seed]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const snippet = btn.dataset.codeSeed || "";
          const existing = String(state.fpCodeSamples || "")
            .split(",")
            .map((s) => s.trim())
            .filter(Boolean);
          if (!existing.includes(snippet)) {
            existing.push(snippet);
          }
          state.fpCodeSamples = existing.join(", ");
          saveState();
          syncInputsFromState();
          renderDashboard();
        });
      });

      document.getElementById("hw-copy-blog-btn")?.addEventListener("click", async () => {
        const md = formatWeek12BlogPost(state);
        try {
          await navigator.clipboard.writeText(md);
          flashStatus("Copied full formatted Week 12 blog post!");
        } catch (_err) {
          flashStatus("Select and copy the Markdown box above.");
        }
      });

      document.getElementById("hw-copy-wiki-btn")?.addEventListener("click", async () => {
        const line = formatWikiLink(state);
        try {
          await navigator.clipboard.writeText(line);
          flashStatus("Copied Markdown Homework Wiki line!");
        } catch (_err) {
          flashStatus("Copy the Homework Wiki line shown above.");
        }
      });

      document.getElementById("hw-download-md-btn")?.addEventListener("click", () => {
        const md = formatWeek12BlogPost(state);
        const blob = new Blob([md], { type: "text/markdown;charset=utf-8" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "week12-homework-post.md";
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
        flashStatus("Downloaded week12-homework-post.md.");
      });

      document.getElementById("hw-share-btn")?.addEventListener("click", async () => {
        const md = formatWeek12BlogPost(state);
        if (navigator.share) {
          try {
            await navigator.share({ title: state.postTitle || "Week 12 Post", text: md });
            flashStatus("Shared Week 12 post.");
            return;
          } catch (_err) {
            // Fall through cleanly.
          }
        }
        try {
          await navigator.clipboard.writeText(md);
          flashStatus("Copied Week 12 post for sharing.");
        } catch (_err) {
          flashStatus("Ready in preview box above.");
        }
      });
    }

    window.addEventListener("DOMContentLoaded", () => {
      loadState();
      syncInputsFromState();
      wireUi();
      renderDashboard();
    });
  }

  return {
    STARTER_THEORIES,
    SECTION_HIGHLIGHT_OPTIONS,
    UNDERSTANDING_STARTERS,
    CODE_SEED_OPTIONS,
    DEFAULT_STARTER_DRAFT,
    computeHomeworkProgress,
    formatWikiLink,
    formatWeek12BlogPost,
  };
});
