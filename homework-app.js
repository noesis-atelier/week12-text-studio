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
  const READER_STORAGE_KEYS = [
    "week12-text-studio:reader:v1",
    "study-harness:week12-reader:v3",
  ];

  const HELPER_SECTIONS = [
    { id: "sec-1", number: 1, title: "Introduction", label: "§1 GLUE Leap" },
    { id: "sec-2", number: 2, title: "Writing Their Own Rules", label: "§2 Word Order" },
    { id: "sec-3", number: 3, title: "A Powerful Recipe", label: "§3 BERT Recipe" },
    { id: "sec-4", number: 4, title: "Refining the Recipe", label: "§4 Recipe vs. Science" },
    { id: "sec-5", number: 5, title: "Clever but Not Smart", label: "§5 Clever Hans" },
  ];

  const GLOSSARY_TERMS = {
    glue: "GLUE (General Language Understanding Evaluation): 9-task English reading-comprehension test created by Sam Bowman (NYU) in 2018.",
    bert: "BERT (Bidirectional Encoder Representations from Transformers): Google's 2018 pretraining recipe that pushed GLUE from 69 to 80.5.",
    "clever-hans": "Clever Hans: Early 20th-century horse that seemed able to do arithmetic by reading subtle involuntary cues from trainers.",
    "chinese-room": "Chinese Room: John Searle's thought experiment contrasting syntactic symbol rule-following with genuine semantic understanding.",
    embeddings: "Word Embeddings: Numeric word dictionaries that encode word similarity but stay blind to sentence-level word order.",
    pretraining: "Pretraining & Fine-Tuning: Inducing general syntax rules via next-word or masked-word prediction before adapting to one specific task.",
    transformer: "Transformer: Jakob Uszkoreit's 2017 architecture processing all words in a sentence simultaneously via attention weights.",
    treelike: "Treelike Attention: Linking verb (bites) directly to subject (dog) and object (man) across a sentence regardless of distance.",
    "masked-lm": "Masked Language Modeling: Mad-Libs style training where hidden middle words are predicted using both left and right context.",
    roberta: "RoBERTa & ALBERT: Refined BERT recipes (more data, dropped next-sentence prediction, shared parameters) competing on GLUE.",
    linzen: "Tal Linzen's Critique: Distinguishes leaderboard tuning from scientific testing of whether neural nets know language or dataset tricks.",
    spurious: "Spurious Cues: Accidental surface clues in datasets (e.g., matching warrants containing 'not' for 61% accuracy) exploited as shortcuts.",
    hans: "HANS (Heuristic Analysis for NLI Systems): Diagnostic benchmark designed by Linzen's group to expose surface-heuristic shortcuts.",
    "adv-filter": "Adversarial Filtering (Yejin Choi): Scrubbing predictable surface patterns from training sets so human accuracy stays high while BERT drops.",
    superglue: "SuperGLUE: Harder follow-up comprehension suite built by Bowman's team after BERT surpassed human baselines on GLUE.",
  };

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
      activeHighlightSection: "sec-1",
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

  function mergeReaderToHomework(hwState, readerState) {
    const base = Object.assign(emptyState(), hwState || {});
    if (!readerState || typeof readerState !== "object") return base;

    const highlights = readerState.highlights && typeof readerState.highlights === "object"
      ? Object.values(readerState.highlights)
      : [];
    const firstUnderstand = highlights.find((h) => h && h.kind === "understand" && h.text);
    const firstQuestion = highlights.find((h) => h && h.kind === "unclear" && h.text);

    const fillIfBlank = (field, candidate) => {
      if (!String(base[field] || "").trim() && String(candidate || "").trim()) {
        base[field] = String(candidate).trim();
      }
    };

    fillIfBlank("theory", readerState.theory);
    fillIfBlank("understandHighlight", readerState.understandNote || firstUnderstand?.text);
    fillIfBlank("questionHighlight", readerState.unclearNote || firstQuestion?.text);
    fillIfBlank("meaningAnswer", readerState.understandingAnswer);
    fillIfBlank("fpQuestions", readerState.fpQuestions);
    fillIfBlank("fpImages", readerState.fpImages);
    fillIfBlank("fpSounds", readerState.fpSounds);
    fillIfBlank("fpColors", readerState.fpColors);
    fillIfBlank("fpText", readerState.fpText);

    if ((!hwState || !hwState.activeHighlightSection) && HELPER_SECTIONS.some((s) => s.id === readerState.activeSectionId)) {
      base.activeHighlightSection = readerState.activeSectionId;
    }
    return base;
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
        const initial = raw ? Object.assign(emptyState(), JSON.parse(raw)) : null;
        state = initial || emptyState();
        for (const rKey of READER_STORAGE_KEYS) {
          const rRaw = window.localStorage.getItem(rKey);
          if (rRaw) {
            const parsedReader = JSON.parse(rRaw);
            state = mergeReaderToHomework(initial, parsedReader);
            break;
          }
        }
        if (!HELPER_SECTIONS.some((s) => s.id === state.activeHighlightSection)) {
          state.activeHighlightSection = "sec-1";
        }
      } catch (_err) {
        state = emptyState();
      }
    }

    function saveState() {
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        let targetReaderKey = READER_STORAGE_KEYS[0];
        for (const rKey of READER_STORAGE_KEYS) {
          if (window.localStorage.getItem(rKey)) {
            targetReaderKey = rKey;
            break;
          }
        }
        const existingRaw = window.localStorage.getItem(targetReaderKey);
        const existing = existingRaw ? JSON.parse(existingRaw) : {};
        const nextReader = Object.assign({}, existing && typeof existing === "object" ? existing : {});
        if (String(state.theory || "").trim()) nextReader.theory = state.theory;
        if (String(state.understandHighlight || "").trim()) nextReader.understandNote = state.understandHighlight;
        if (String(state.questionHighlight || "").trim()) nextReader.unclearNote = state.questionHighlight;
        if (String(state.meaningAnswer || "").trim()) nextReader.understandingAnswer = state.meaningAnswer;
        if (String(state.fpQuestions || "").trim()) nextReader.fpQuestions = state.fpQuestions;
        if (String(state.fpImages || "").trim()) nextReader.fpImages = state.fpImages;
        if (String(state.fpSounds || "").trim()) nextReader.fpSounds = state.fpSounds;
        if (String(state.fpColors || "").trim()) nextReader.fpColors = state.fpColors;
        if (String(state.fpText || "").trim()) nextReader.fpText = state.fpText;
        if (HELPER_SECTIONS.some((s) => s.id === state.activeHighlightSection)) {
          nextReader.activeSectionId = state.activeHighlightSection;
        }
        window.localStorage.setItem(targetReaderKey, JSON.stringify(nextReader));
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

    function renderHelperSection() {
      const activeId = HELPER_SECTIONS.some((s) => s.id === state.activeHighlightSection)
        ? state.activeHighlightSection
        : "sec-1";
      const idx = HELPER_SECTIONS.findIndex((s) => s.id === activeId);
      const sec = HELPER_SECTIONS[idx >= 0 ? idx : 0];

      document.querySelectorAll("[data-helper-sec-btn]").forEach((btn) => {
        btn.setAttribute("aria-pressed", String(btn.dataset.helperSecBtn === sec.id));
      });
      document.querySelectorAll("[data-helper-panel]").forEach((panel) => {
        panel.hidden = panel.dataset.helperPanel !== sec.id;
      });

      const prog = document.getElementById("hw-helper-progress");
      if (prog) {
        prog.textContent = `Section ${sec.number} of ${HELPER_SECTIONS.length} · ${sec.title}`;
      }

      const prevBtn = document.getElementById("hw-helper-prev");
      const nextBtn = document.getElementById("hw-helper-next");
      if (prevBtn) prevBtn.disabled = idx <= 0;
      if (nextBtn) nextBtn.disabled = idx >= HELPER_SECTIONS.length - 1;
    }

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
      renderHelperSection();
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
        pill.classList.toggle("is-complete", progress.doneCount === progress.total);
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

      document.querySelectorAll("[data-helper-sec-btn]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const secId = btn.dataset.helperSecBtn;
          if (!HELPER_SECTIONS.some((s) => s.id === secId)) return;
          state.activeHighlightSection = secId;
          saveState();
          renderHelperSection();
        });
      });

      document.getElementById("hw-helper-prev")?.addEventListener("click", () => {
        const idx = HELPER_SECTIONS.findIndex((s) => s.id === state.activeHighlightSection);
        if (idx > 0) {
          state.activeHighlightSection = HELPER_SECTIONS[idx - 1].id;
          saveState();
          renderHelperSection();
        }
      });

      document.getElementById("hw-helper-next")?.addEventListener("click", () => {
        const idx = HELPER_SECTIONS.findIndex((s) => s.id === state.activeHighlightSection);
        if (idx >= 0 && idx < HELPER_SECTIONS.length - 1) {
          state.activeHighlightSection = HELPER_SECTIONS[idx + 1].id;
          saveState();
          renderHelperSection();
        }
      });

      document.querySelectorAll("[data-load-sec-pair]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = SECTION_HIGHLIGHT_OPTIONS.find((item) => item.id === btn.dataset.loadSecPair);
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

      document.querySelectorAll("[data-pick-kind]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const item = btn.closest(".hw-passage-item");
          const rawText = item?.querySelector(".hw-passage-text")?.textContent?.trim() || "";
          if (!rawText) return;
          const secId = btn.dataset.pickSec || state.activeHighlightSection;
          const sec = HELPER_SECTIONS.find((s) => s.id === secId) || HELPER_SECTIONS[0];
          if (btn.dataset.pickKind === "understand") {
            state.understandHighlight = rawText;
            flashStatus(`Picked ✓ Understand from §${sec.number}.`);
          } else {
            state.questionHighlight = `Question on §${sec.number}: ${rawText}`;
            flashStatus(`Picked ? Question anchor from §${sec.number} — refine your specific question below.`);
          }
          saveState();
          syncInputsFromState();
          renderDashboard();
        });
      });

      document.querySelectorAll(".glossary-chips").forEach((group) => {
        const secId = group.dataset.sectionGlossary;
        const box = document.querySelector(`[data-glossary-output="${secId}"]`);
        if (!box) return;
        group.querySelectorAll(".term-chip").forEach((chip) => {
          chip.addEventListener("click", () => {
            const term = chip.dataset.term;
            const wasExpanded = chip.getAttribute("aria-expanded") === "true";
            group.querySelectorAll(".term-chip").forEach((c) => c.setAttribute("aria-expanded", "false"));
            if (wasExpanded) {
              box.hidden = true;
              box.textContent = "";
              return;
            }
            chip.setAttribute("aria-expanded", "true");
            box.textContent = GLOSSARY_TERMS[term] || "";
            box.hidden = false;
          });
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
      if (
        !document.documentElement.dataset.portable &&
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
        navigator.serviceWorker
          .register("./sw.js", { updateViaCache: "none" })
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
  }

  return {
    HELPER_SECTIONS,
    GLOSSARY_TERMS,
    STARTER_THEORIES,
    SECTION_HIGHLIGHT_OPTIONS,
    UNDERSTANDING_STARTERS,
    CODE_SEED_OPTIONS,
    DEFAULT_STARTER_DRAFT,
    computeHomeworkProgress,
    mergeReaderToHomework,
    formatWikiLink,
    formatWeek12BlogPost,
  };
});
