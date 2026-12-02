(function (root, factory) {
  "use strict";
  const api = factory(root);
  if (typeof module === "object" && module && module.exports) {
    module.exports = api;
  } else if (root) {
    root.Week12Reader = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function (root) {
  "use strict";

  const STORAGE_KEY = "week12-text-studio:reader:v1";
  const PREV_STORAGE_KEY = "study-harness:week12-reader:v3";
  const LEGACY_STORAGE_KEY = "study-harness:week12-reader:v2";

  const SECTIONS = [
    { id: "sec-1", number: 1, title: "Introduction", label: "§1 Intro", minP: 1, maxP: 4 },
    { id: "sec-2", number: 2, title: "Writing Their Own Rules", label: "§2 Rules", minP: 5, maxP: 8 },
    { id: "sec-3", number: 3, title: "A Powerful Recipe", label: "§3 BERT Recipe", minP: 9, maxP: 12 },
    { id: "sec-4", number: 4, title: "Refining the Recipe", label: "§4 Refining", minP: 13, maxP: 15 },
    { id: "sec-5", number: 5, title: "Clever but Not Smart", label: "§5 Clever Hans", minP: 16, maxP: 19 },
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

  const FALLBACK_CORPORA = {
    turkey:
      "I like turkey. You like turkey. We all like turkey. Gobble gobble gobble. Thanksgiving is when we eat turkey and pie.",
    virgeon:
      "I know that it is not so good. I want to see what it was and what it will be. You know that we all forgot the words we meant to say.",
  };

  const SKETCHES = {
    display: {
      title: "Display Strings (Bx95ZWp2z)",
      summary: "Draws a sentence one letter at a time across the canvas, measuring each letter's width so characters never collide.",
      lines: [
        { code: 'let st = "Ted fed Fred bread. Fred fed Ted bread.";', note: "Stores the sentence we are going to draw letter by letter." },
        { code: "let c = 0; let x = 0;", note: "c tracks which letter we are on; x tracks horizontal cursor placement." },
        { code: "function setup() { createCanvas(windowWidth, windowHeight); textSize(64); }", note: "Creates a full-window canvas and sets 64px typography." },
        { code: "if (frameCount % 10 == 1) {", note: "Adds one new letter every 10 frames so movement stays legible." },
        { code: "  let character = st.charAt(floor(c));", note: "Extracts the single character at string index c." },
        { code: "  let w = textWidth(character) + 5;", note: "Measures exact glyph width ('i' vs 'W') plus 5px spacing." },
        { code: "  if (x > width - w) { x = 0; y += textAscent() + textDescent(); }", note: "Wraps back to the left margin once the right edge is reached." },
        { code: "  text(character, x, random(height - h));", note: "Draws the glyph at x and randomized vertical position." },
        { code: "  x += w; c++; c %= st.length;", note: "Advances x and loops back to index 0 after the final character." },
      ],
    },
    scramble: {
      title: "Random Word Scramble (cgHx2OeKd)",
      summary: "Loads turkey.txt asynchronously, strips punctuation into clean lowercase tokens, and draws a random word every half second.",
      lines: [
        { code: "let words = []; let st = ''; let p;", note: "words holds cleaned tokens; st holds generated text; p renders HTML output." },
        { code: "async function setup() {", note: "p5.js 2.x marks setup() async so file loading can use await." },
        { code: "  await loadStrings('turkey.txt', process);", note: "Reads turkey.txt line-by-line and passes the array into process()." },
        { code: "function draw() { if (frameCount % 30 == 1) { st += random(words) + ' '; p.html(st); } }", note: "Appends one random unigram word every 30 frames (0-word memory)." },
        { code: "function process(lines) {", note: "Callback transforming raw text lines into normalized tokens." },
        { code: "  for (let line of lines) { words.push(...splitTokens(line)); }", note: "Splits each line on whitespace boundaries into word tokens." },
        { code: "  word = word.replace(/[-_:;.,!?()]/g, '').toLowerCase().trim();", note: "Strips punctuation and lowercases so 'Turkey!' matches 'turkey'." },
        { code: "  if (word.length < 1) words.splice(w, 1);", note: "Removes empty tokens leftover after punctuation stripping." },
      ],
    },
    count: {
      title: "Count Words (-mE9aOLiU)",
      summary: "Tallies how often every word appears in america.txt, then renders frequent tokens larger on the canvas.",
      lines: [
        { code: "let word_count = {};", note: "Dictionary mapping each normalized word to an integer count." },
        { code: "await loadStrings('america.txt', count);", note: "Loads america.txt and runs count() to clean and tally tokens." },
        { code: "for (let word in word_count) {", note: "Iterates through every distinct word key stored in the map." },
        { code: "  textSize(word_count[word] * 10);", note: "Scales display size directly by the token's frequency." },
        { code: "  text(word, random(10, width - 10), random(10, height - 10));", note: "Places the word at a random canvas coordinate." },
        { code: "if (word in word_count) word_count[word]++;", note: "Increments an existing word's count when seen again." },
        { code: "else word_count[word] = 1;", note: "Initializes a newly encountered word at count 1." },
      ],
    },
    markov: {
      title: "Simple Markov Chain (gqA1THrae)",
      summary: "Tracks every observed next-word follower in virgeon.txt so generated sequences keep local 1-step phrasing.",
      lines: [
        { code: "let word_chain = {}; let current_word = '';", note: "word_chain maps each word to an array of observed follower tokens." },
        { code: "async function setup() { randomSeed(20); await loadStrings('virgeon.txt', process); }", note: "Pins randomSeed(20) for reproducible output and loads virgeon.txt." },
        { code: "let next_possible_words = word_chain[current_word];", note: "Looks up the follower candidates recorded after current_word." },
        { code: "current_word = random(next_possible_words);", note: "Samples one real follower (duplicates naturally preserve frequency)." },
        { code: "for (let w = 0; w < words.length - 1; w++) {", note: "Slides across adjacent word pairs (words[w], words[w + 1])." },
        { code: "  if (word in word_chain) word_chain[word].push(next_word);", note: "Appends next_word to word's transition array." },
        { code: "  else word_chain[word] = [next_word];", note: "Creates a transition array the first time word appears." },
        { code: "if (!(last_word in word_chain)) word_chain[last_word] = [first_word];", note: "Wraps the final word back to the opening token to prevent dead ends." },
      ],
    },
  };

  function getSectionForParagraph(paraId) {
    const m = /^p-(\d+)$/.exec(String(paraId || "").trim());
    if (!m) return SECTIONS[0];
    const num = Number(m[1]);
    for (let i = 0; i < SECTIONS.length; i += 1) {
      if (num >= SECTIONS[i].minP && num <= SECTIONS[i].maxP) return SECTIONS[i];
    }
    return SECTIONS[0];
  }

  function toggleHighlightState(highlights, paraId, kind, text) {
    const next = Object.assign({}, highlights || {});
    const existing = next[paraId];
    if (existing && existing.kind === kind) {
      delete next[paraId];
      return next;
    }
    next[paraId] = { kind, text: String(text || "").trim() };
    return next;
  }

  function setParagraphNote(paraNotes, paraId, text) {
    const next = Object.assign({}, paraNotes || {});
    const cleaned = String(text || "").trim();
    if (!cleaned) {
      delete next[paraId];
      return next;
    }
    next[paraId] = cleaned;
    return next;
  }

  function findHighlightsByKind(highlights) {
    const understand = [];
    const unclear = [];
    const entries = Object.entries(highlights || {});
    for (let i = 0; i < entries.length; i += 1) {
      const id = entries[i][0];
      const item = entries[i][1];
      if (!item || !item.text) continue;
      if (item.kind === "understand") understand.push({ id, text: item.text });
      if (item.kind === "unclear") unclear.push({ id, text: item.text });
    }
    return { understand, unclear };
  }

  function groupNotesBySection(paraNotes) {
    const groups = SECTIONS.map((sec) => ({
      sectionId: sec.id,
      number: sec.number,
      title: sec.title,
      label: sec.label,
      items: [],
    }));
    const entries = Object.entries(paraNotes || {}).filter(([, v]) => String(v || "").trim().length > 0);
    entries.sort((a, b) => {
      const na = Number((/\d+/.exec(a[0]) || [0])[0]);
      const nb = Number((/\d+/.exec(b[0]) || [0])[0]);
      return na - nb;
    });
    for (let i = 0; i < entries.length; i += 1) {
      const pid = entries[i][0];
      const note = String(entries[i][1]).trim();
      const sec = getSectionForParagraph(pid);
      const bucket = groups.find((g) => g.sectionId === sec.id) || groups[0];
      bucket.items.push({ id: pid, note });
    }
    return groups.filter((g) => g.items.length > 0);
  }

  function _collectCommonFields(state) {
    const s = state || {};
    const groupedHl = findHighlightsByKind(s.highlights);
    const understandQuote =
      groupedHl.understand.length > 0
        ? groupedHl.understand[0].text
        : "(Mark a ✓ Understand paragraph in Read)";
    const unclearQuote =
      groupedHl.unclear.length > 0
        ? groupedHl.unclear[0].text
        : "(Mark a ? Question paragraph in Read)";
    const sectionNotes = groupNotesBySection(s.paraNotes);
    return { s, groupedHl, understandQuote, unclearQuote, sectionNotes };
  }

  function formatHomeworkMarkdown(state) {
    const { s, understandQuote, unclearQuote, sectionNotes } = _collectCommonFields(state);

    const noteLines = [];
    if (sectionNotes.length > 0) {
      sectionNotes.forEach((group) => {
        noteLines.push(`### §${group.number} · ${group.title}`);
        group.items.forEach((item) => {
          noteLines.push(`- **${item.id}:** ${item.note}`);
        });
        noteLines.push("");
      });
    } else {
      noteLines.push("_(No margin notes yet — click any paragraph in Read and choose ✎ Add Note)_", "");
    }

    const lines = [
      "---",
      "type: study-note",
      "week: 12",
      "language: en",
      "source: https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04",
      "---",
      "",
      "# Week 12 Reading & Reflection — Homework-Mimi-04",
      "",
      "## 1. Before-Reading Theory (Improving Random Word Scramble)",
      (s.theory || "").trim() || "_(Write your hypothesis in Code & Lab)_",
      "",
      "## 2. Quanta Magazine Reading Highlights",
      "",
      "### 1 Thing I Understand",
      `> ${understandQuote}`,
      "",
      `**In my own words:** ${(s.understandNote || "").trim() || "_(Add your explanation in Notes)_"}`,
      "",
      "### 1 Thing I Don't Understand",
      `> ${unclearQuote}`,
      "",
      `**My question:** ${(s.unclearNote || "").trim() || "_(Add your question in Notes)_"}`,
      "",
      "## 3. Inline Reading Notes",
      ...noteLines,
      "## 4. What Does It Mean to Understand Something?",
      (s.understandingAnswer || "").trim() || "_(Write your reflection in Notes)_",
      "",
      "## 5. Final Project Starter Board",
      `- **Questions:** ${(s.fpQuestions || "").trim() || "_(TBD)_"}`,
      `- **Images:** ${(s.fpImages || "").trim() || "_(TBD)_"}`,
      `- **Sounds:** ${(s.fpSounds || "").trim() || "_(TBD)_"}`,
      `- **Colors:** ${(s.fpColors || "").trim() || "_(TBD)_"}`,
      `- **Text:** ${(s.fpText || "").trim() || "_(TBD)_"}`,
      "",
    ];
    return lines.join("\n");
  }

  function formatObsidianMarkdown(state) {
    const { s, understandQuote, unclearQuote, sectionNotes } = _collectCommonFields(state);

    const noteLines = [];
    if (sectionNotes.length > 0) {
      sectionNotes.forEach((group) => {
        noteLines.push(`### §${group.number} ${group.title}`);
        group.items.forEach((item) => {
          noteLines.push(`- **${item.id}:** ${item.note}`);
        });
        noteLines.push("");
      });
    } else {
      noteLines.push("_(No margin notes captured yet)_", "");
    }

    const lines = [
      "---",
      "type: reading-note",
      "topic: text-generation-and-understanding",
      "week: 12",
      "language: en",
      "status: active",
      "sources:",
      '  - "https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04"',
      '  - "https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/"',
      "tags:",
      "  - study",
      "  - week12",
      "  - reading-note",
      "---",
      "",
      "# Week 12 Reading Notes — Text, Language & Understanding",
      "",
      "Related: [[Home|Study Library]] · [[Studies/Week-12-Text-and-ML|Week 12 Study Hub]] · [[Studies/Week-12-Concept-Map.canvas|Concept Map]]",
      "",
      "## Before-Reading Hypothesis (Random Word Scramble -> Markov)",
      "",
      "> [!note] Working Theory",
      `> ${(s.theory || "").trim() || "_(Write your hypothesis in Code & Lab)_"}`,
      "",
      "## Reading Highlights (Quanta Magazine)",
      "",
      "### ✓ 1 Thing I Understand",
      `> [!quote] Highlighted Passage`,
      `> ${understandQuote}`,
      "",
      `**In my own words:** ${(s.understandNote || "").trim() || "_(Add your explanation in Notes)_"}`,
      "",
      "### ? 1 Question / Unclear Point",
      `> [!question] Open Question`,
      `> ${unclearQuote}`,
      "",
      `**My question:** ${(s.unclearNote || "").trim() || "_(Add your question in Notes)_"}`,
      "",
      "## Section Margin Notes (§1–§5)",
      ...noteLines,
      "## Core Reflection: What Does It Mean to Understand Something?",
      (s.understandingAnswer || "").trim() || "_(Write your reflection in Notes)_",
      "",
      "## Final Project Seeds",
      `- **Questions:** ${(s.fpQuestions || "").trim() || "_(TBD)_"}`,
      `- **Images:** ${(s.fpImages || "").trim() || "_(TBD)_"}`,
      `- **Sounds:** ${(s.fpSounds || "").trim() || "_(TBD)_"}`,
      `- **Colors:** ${(s.fpColors || "").trim() || "_(TBD)_"}`,
      `- **Text:** ${(s.fpText || "").trim() || "_(TBD)_"}`,
      "",
    ];
    return lines.join("\n");
  }

  function mergeImportedState(currentState, importedState) {
    const base = Object.assign({}, defaultState(), currentState || {});
    if (!importedState || typeof importedState !== "object") return base;
    base.checks = Object.assign({}, base.checks || {}, importedState.checks || {});
    base.highlights = Object.assign({}, base.highlights || {}, importedState.highlights || {});
    base.paraNotes = Object.assign({}, base.paraNotes || {}, importedState.paraNotes || {});
    [
      "theory",
      "understandNote",
      "unclearNote",
      "understandingAnswer",
      "fpQuestions",
      "fpImages",
      "fpSounds",
      "fpColors",
      "fpText",
    ].forEach((field) => {
      const val = importedState[field];
      if (typeof val === "string" && val.trim().length > 0) {
        base[field] = val;
      }
    });
    if (SECTIONS.some((s) => s.id === importedState.activeSectionId)) {
      base.activeSectionId = importedState.activeSectionId;
    }
    return base;
  }

  function defaultState() {
    return {
      activeView: "overview",
      activeSectionId: "sec-1",
      sectionMode: "single",
      textSize: 18,
      focusMode: false,
      showGuides: true,
      selectedCorpus: "turkey",
      activeSketch: "scramble",
      activeLineIndex: 0,
      orderSentence: "a man bit the dog",
      checks: {},
      highlights: {},
      paraNotes: {},
      theory: "",
      understandNote: "",
      unclearNote: "",
      understandingAnswer: "",
      fpQuestions: "",
      fpImages: "",
      fpSounds: "",
      fpColors: "",
      fpText: "",
    };
  }

  if (typeof document !== "undefined" && typeof window !== "undefined") {
    const state = defaultState();
    const corpora = Object.assign({}, FALLBACK_CORPORA);
    let activeParaId = null;
    let activeNoteDrawerOpen = false;

    function loadState() {
      try {
        const raw =
          localStorage.getItem(STORAGE_KEY) ||
          localStorage.getItem(PREV_STORAGE_KEY) ||
          localStorage.getItem(LEGACY_STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === "object") {
            Object.assign(state, parsed);
            if (!SECTIONS.some((s) => s.id === state.activeSectionId)) state.activeSectionId = "sec-1";
            if (!["overview", "read", "explore", "notes"].includes(state.activeView)) state.activeView = "overview";
            if (!["single", "full"].includes(state.sectionMode)) state.sectionMode = "single";
          }
        }
        const hwRaw = localStorage.getItem("week12-text-studio:homework:v1");
        if (hwRaw) {
          const hw = JSON.parse(hwRaw);
          if (hw && typeof hw === "object") {
            const fillIfEmpty = (targetField, val) => {
              if (!String(state[targetField] || "").trim() && String(val || "").trim()) {
                state[targetField] = String(val).trim();
              }
            };
            fillIfEmpty("theory", hw.theory);
            fillIfEmpty("understandNote", hw.understandHighlight);
            fillIfEmpty("unclearNote", hw.questionHighlight);
            fillIfEmpty("understandingAnswer", hw.meaningAnswer);
            fillIfEmpty("fpQuestions", hw.fpQuestions);
            fillIfEmpty("fpImages", hw.fpImages);
            fillIfEmpty("fpSounds", hw.fpSounds);
            fillIfEmpty("fpColors", hw.fpColors);
            fillIfEmpty("fpText", hw.fpText);
          }
        }
      } catch (_err) {
        // Keep clean defaults if storage is restricted.
      }
    }

    function saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
      } catch (_err) {
        // Best-effort offline persistence.
      }
    }

    function setActiveView(viewName, focusSectionId, focusParaId) {
      if (!["overview", "read", "explore", "notes"].includes(viewName)) return;
      state.activeView = viewName;
      if (focusSectionId && SECTIONS.some((s) => s.id === focusSectionId)) {
        state.activeSectionId = focusSectionId;
      }
      saveState();

      document.querySelectorAll(".view-tab").forEach((tab) => {
        const selected = tab.dataset.view === viewName;
        tab.setAttribute("aria-selected", selected ? "true" : "false");
      });
      document.querySelectorAll(".mobile-tab-btn").forEach((btn) => {
        const selected = btn.dataset.mobileView === viewName;
        btn.setAttribute("aria-pressed", selected ? "true" : "false");
      });
      document.querySelectorAll(".view-panel").forEach((panel) => {
        panel.hidden = panel.id !== `view-${viewName}`;
      });

      if (viewName === "read") {
        applySectionView();
        if (focusParaId) {
          const target = document.querySelector(`.readable-para[data-para-id="${focusParaId}"]`);
          if (target) {
            selectParagraph(focusParaId, false);
            target.scrollIntoView({ behavior: "smooth", block: "center" });
          }
        }
      } else {
        window.scrollTo({ top: 0, behavior: "instant" });
      }

      if (viewName === "notes") {
        renderNotesSync();
      }
      updateChecklistAndOverview();
    }

    function applySectionView() {
      const idx = SECTIONS.findIndex((s) => s.id === state.activeSectionId);
      const currentIdx = idx >= 0 ? idx : 0;
      const currentSec = SECTIONS[currentIdx];

      document.querySelectorAll(".sec-pill").forEach((btn) => {
        btn.setAttribute("aria-pressed", btn.dataset.sectionBtn === currentSec.id ? "true" : "false");
      });

      const secModeBtn = document.getElementById("mode-section-btn");
      const fullModeBtn = document.getElementById("mode-full-btn");
      if (secModeBtn) secModeBtn.setAttribute("aria-pressed", state.sectionMode === "single" ? "true" : "false");
      if (fullModeBtn) fullModeBtn.setAttribute("aria-pressed", state.sectionMode === "full" ? "true" : "false");

      document.querySelectorAll(".article-section").forEach((secEl) => {
        if (state.sectionMode === "full") {
          secEl.hidden = false;
        } else {
          secEl.hidden = secEl.id !== currentSec.id;
        }
      });

      const progressEl = document.getElementById("reading-progress-label");
      if (progressEl) {
        progressEl.textContent =
          state.sectionMode === "full"
            ? "Full essay (§1–§5 visible)"
            : `Section ${currentSec.number} of 5 · ${currentSec.title}`;
      }

      const prevBtn = document.getElementById("prev-sec-btn");
      const nextBtn = document.getElementById("next-sec-btn");
      if (prevBtn) {
        prevBtn.disabled = currentIdx === 0 || state.sectionMode === "full";
        if (currentIdx > 0) {
          const prevSec = SECTIONS[currentIdx - 1];
          prevBtn.textContent = `← Previous (§${prevSec.number} ${prevSec.title})`;
        } else {
          prevBtn.textContent = "← Previous Section";
        }
      }
      if (nextBtn) {
        if (currentIdx < SECTIONS.length - 1 && state.sectionMode === "single") {
          const nextSec = SECTIONS[currentIdx + 1];
          nextBtn.hidden = false;
          nextBtn.textContent = `Next Section (§${nextSec.number} ${nextSec.title}) →`;
        } else {
          nextBtn.hidden = true;
        }
      }
    }

    function applyPreferences() {
      document.documentElement.style.setProperty("--reader-size", `${state.textSize}px`);
      document.body.classList.toggle("focus-mode", Boolean(state.focusMode));
      document.body.classList.toggle("guides-hidden", !state.showGuides);

      document.querySelectorAll("[data-size-choice]").forEach((btn) => {
        btn.setAttribute("aria-pressed", Number(btn.dataset.sizeChoice) === state.textSize ? "true" : "false");
      });

      const focusBtn = document.getElementById("toggle-focus-btn");
      if (focusBtn) {
        focusBtn.setAttribute("aria-pressed", state.focusMode ? "true" : "false");
        focusBtn.textContent = state.focusMode ? "Exit Focus" : "Focus";
      }

      const guidesBtn = document.getElementById("toggle-guides-btn");
      if (guidesBtn) guidesBtn.setAttribute("aria-pressed", state.showGuides ? "true" : "false");
    }

    function updateContextualBarButtons() {
      const bar = document.getElementById("contextual-para-bar");
      const drawer = document.getElementById("contextual-note-drawer");
      const textarea = document.getElementById("ctx-note-textarea");
      const noteToggle = document.getElementById("ctx-note-toggle");
      if (!bar || !drawer) return;

      if (!activeParaId) {
        bar.hidden = true;
        drawer.hidden = true;
        return;
      }

      const hl = state.highlights[activeParaId];
      const existingNote = (state.paraNotes[activeParaId] || "").trim();

      bar.querySelectorAll("[data-kind]").forEach((btn) => {
        btn.setAttribute("aria-pressed", hl && hl.kind === btn.dataset.kind ? "true" : "false");
      });
      if (noteToggle) {
        noteToggle.classList.toggle("has-note", Boolean(existingNote));
        noteToggle.textContent = existingNote ? "✎ Edit Note" : "✎ Add Note";
      }
      if (textarea) textarea.value = existingNote;
      bar.hidden = false;
      drawer.hidden = !activeNoteDrawerOpen;
    }

    function selectParagraph(paraId, toggleIfSame) {
      if (toggleIfSame && activeParaId === paraId && !activeNoteDrawerOpen) {
        activeParaId = null;
        renderParagraphDecorations();
        updateContextualBarButtons();
        return;
      }
      const paraEl = document.querySelector(`.readable-para[data-para-id="${paraId}"]`);
      if (!paraEl) return;

      activeParaId = paraId;
      activeNoteDrawerOpen = false;

      const bar = document.getElementById("contextual-para-bar");
      const drawer = document.getElementById("contextual-note-drawer");
      if (bar) paraEl.appendChild(bar);
      if (drawer) paraEl.appendChild(drawer);

      renderParagraphDecorations();
      updateContextualBarButtons();
    }

    function renderParagraphDecorations() {
      document.querySelectorAll(".readable-para").forEach((paraEl) => {
        const pid = paraEl.dataset.paraId;
        const hl = state.highlights[pid];
        const note = (state.paraNotes[pid] || "").trim();

        paraEl.classList.toggle("is-selected", pid === activeParaId);
        paraEl.classList.toggle("is-understand", Boolean(hl && hl.kind === "understand"));
        paraEl.classList.toggle("is-unclear", Boolean(hl && hl.kind === "unclear"));
        paraEl.classList.toggle("has-note", Boolean(note));

        const pTextEl = paraEl.querySelector(".para-text");
        if (pTextEl) {
          const oldBadge = pTextEl.querySelector(".para-badge-inline");
          if (oldBadge) oldBadge.remove();
          if (hl) {
            const badge = document.createElement("span");
            badge.className = `para-badge-inline ${hl.kind === "understand" ? "is-understand" : "is-unclear"}`;
            badge.textContent = hl.kind === "understand" ? "[✓ UNDERSTOOD]" : "[? QUESTION]";
            pTextEl.prepend(badge);
          }
        }

        let previewEl = paraEl.querySelector(".margin-note-preview");
        if (note) {
          if (!previewEl) {
            previewEl = document.createElement("div");
            previewEl.className = "margin-note-preview";
            const bar = paraEl.querySelector("#contextual-para-bar");
            if (bar) paraEl.insertBefore(previewEl, bar);
            else paraEl.appendChild(previewEl);
          }
          previewEl.textContent = `✎ Note: ${note}`;
        } else if (previewEl) {
          previewEl.remove();
        }
      });

      const grouped = findHighlightsByKind(state.highlights);
      const noteCount = Object.values(state.paraNotes).filter((v) => String(v || "").trim().length > 0).length;

      const cOk = document.getElementById("chip-understand-count");
      const cWarn = document.getElementById("chip-unclear-count");
      const cNote = document.getElementById("chip-note-count");
      if (cOk) cOk.textContent = `${grouped.understand.length} ✓ understood`;
      if (cWarn) cWarn.textContent = `${grouped.unclear.length} ? questions`;
      if (cNote) cNote.textContent = `${noteCount} ✎ notes`;

      renderNotesSync();
    }

    function renderNotesSync() {
      const grouped = findHighlightsByKind(state.highlights);
      const uPreview = document.getElementById("preview-understand-quote");
      const qPreview = document.getElementById("preview-unclear-quote");

      if (uPreview) {
        uPreview.textContent =
          grouped.understand.length > 0
            ? `${grouped.understand[0].id}: "${grouped.understand[0].text}"`
            : "No ✓ passage selected yet (click any paragraph in Read).";
      }
      if (qPreview) {
        qPreview.textContent =
          grouped.unclear.length > 0
            ? `${grouped.unclear[0].id}: "${grouped.unclear[0].text}"`
            : "No ? passage selected yet (click any paragraph in Read).";
      }

      const container = document.getElementById("grouped-notes-container");
      if (!container) return;
      const groups = groupNotesBySection(state.paraNotes);
      container.innerHTML = "";
      if (groups.length === 0) {
        container.textContent = "No margin notes saved yet. Click any paragraph in the Reading Room and choose ✎ Add Note.";
        return;
      }

      groups.forEach((group) => {
        const block = document.createElement("div");
        block.className = "rollup-group";
        const heading = document.createElement("h4");
        heading.textContent = `§${group.number} · ${group.title}`;
        block.appendChild(heading);

        const ul = document.createElement("ul");
        ul.className = "rollup-list";
        group.items.forEach((item) => {
          const li = document.createElement("li");
          const jump = document.createElement("button");
          jump.type = "button";
          jump.className = "checklist-jump";
          jump.textContent = item.id;
          jump.addEventListener("click", () => setActiveView("read", group.sectionId, item.id));
          li.appendChild(jump);
          li.appendChild(document.createTextNode(` — ${item.note}`));
          ul.appendChild(li);
        });
        block.appendChild(ul);
        container.appendChild(block);
      });
    }

    function updateChecklistAndOverview() {
      let done = 0;
      document.querySelectorAll(".week12-check").forEach((box) => {
        const id = box.dataset.checkId;
        box.checked = Boolean(state.checks[id]);
        if (box.checked) done += 1;
      });
      const pill = document.getElementById("checklist-progress");
      if (pill) pill.textContent = `${done} / 6 done`;

      const startBtn = document.getElementById("start-reading-btn");
      if (startBtn) {
        const currentSec = SECTIONS.find((s) => s.id === state.activeSectionId) || SECTIONS[0];
        startBtn.textContent =
          currentSec.number === 1
            ? "Begin Section 1: Introduction →"
            : `Resume §${currentSec.number}: ${currentSec.title} →`;
      }
    }

    function renderComparison() {
      const c = root.Week12Core;
      const sOut = document.getElementById("reader-scramble-out");
      const mOut = document.getElementById("reader-markov-out");
      if (!c || !sOut || !mOut) return;
      const text = corpora[state.selectedCorpus] || FALLBACK_CORPORA.turkey;
      const tokens = c.tokenize(text);
      const scrambled = c.scrambleWords(tokens, { seed: 20, length: 16 });
      const chain = c.buildMarkovChain(tokens, { order: 1 });
      const markov = c.generateMarkov(chain, { seed: 20, length: 16 });
      sOut.textContent = `${scrambled.join(" ")}…`;
      mOut.textContent = `${markov.join(" ")}…`;
    }

    function renderOrderDemo() {
      const out = document.getElementById("order-demo-output");
      if (!out) return;
      const isManFirst = state.orderSentence === "a man bit the dog";
      out.innerHTML = isManFirst
        ? '<strong>"a man bit the dog"</strong> — Pre-2018 word embeddings see the same 5 words as the reversed sentence. Self-Attention links <em>bit &rarr; man</em> (subject) and <em>bit &rarr; dog</em> (object) distinctly.'
        : '<strong>"a dog bit the man"</strong> — Exact same 5 words, opposite reality! Self-Attention reverses subject/object edges cleanly around <em>bit</em>.';
      document.querySelectorAll(".order-choice-btn").forEach((btn) => {
        btn.setAttribute("aria-pressed", btn.dataset.sentence === state.orderSentence ? "true" : "false");
      });
    }

    function renderSketchWalkthrough() {
      const sketch = SKETCHES[state.activeSketch] || SKETCHES.scramble;
      const idx = Math.max(0, Math.min(sketch.lines.length - 1, state.activeLineIndex));
      state.activeLineIndex = idx;

      document.querySelectorAll("[data-sketch]").forEach((btn) => {
        btn.setAttribute("aria-pressed", btn.dataset.sketch === state.activeSketch ? "true" : "false");
      });

      const titleEl = document.getElementById("sketch-title");
      const sumEl = document.getElementById("sketch-summary");
      const listEl = document.getElementById("sketch-code-lines");
      const expTitle = document.getElementById("line-explain-title");
      const expText = document.getElementById("line-explain-text");

      if (titleEl) titleEl.textContent = sketch.title;
      if (sumEl) sumEl.textContent = sketch.summary;
      if (expTitle) expTitle.textContent = `Line ${idx + 1} / ${sketch.lines.length}`;
      if (expText) expText.textContent = sketch.lines[idx].note;

      if (listEl) {
        listEl.innerHTML = "";
        sketch.lines.forEach((lineObj, i) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = `code-line-btn${i === idx ? " is-active" : ""}`;
          btn.innerHTML = `<span class="muted" style="min-width:22px">${i + 1}</span><span>${lineObj.code.replace(/</g, "&lt;")}</span>`;
          btn.addEventListener("click", () => {
            state.activeLineIndex = i;
            saveState();
            renderSketchWalkthrough();
          });
          listEl.appendChild(btn);
        });
      }
    }

    function wireGlossaryChips() {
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
    }

    async function loadCorpora() {
      if (root.__PORTABLE_CORPORA__ && typeof root.__PORTABLE_CORPORA__ === "object") {
        Object.assign(corpora, root.__PORTABLE_CORPORA__);
        renderComparison();
        return;
      }
      for (const name of ["turkey", "virgeon"]) {
        try {
          const res = await fetch(`./corpora/${name}.txt`);
          if (res.ok) corpora[name] = await res.text();
        } catch (_err) {
          // Retain fallback corpus offline.
        }
      }
      renderComparison();
    }

    function wireControls() {
      document.querySelectorAll(".view-tab").forEach((tab) => {
        tab.addEventListener("click", () => setActiveView(tab.dataset.view));
      });
      document.querySelectorAll(".mobile-tab-btn").forEach((btn) => {
        btn.addEventListener("click", () => setActiveView(btn.dataset.mobileView));
      });

      document.querySelectorAll("[data-jump-view]").forEach((btn) => {
        btn.addEventListener("click", () => setActiveView(btn.dataset.jumpView));
      });

      document.querySelectorAll("[data-size-choice]").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.textSize = Number(btn.dataset.sizeChoice) || 18;
          applyPreferences();
          saveState();
        });
      });

      document.getElementById("toggle-focus-btn")?.addEventListener("click", () => {
        state.focusMode = !state.focusMode;
        applyPreferences();
        saveState();
      });

      document.getElementById("toggle-guides-btn")?.addEventListener("click", () => {
        state.showGuides = !state.showGuides;
        applyPreferences();
        saveState();
      });

      document.querySelectorAll(".sec-pill").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.activeSectionId = btn.dataset.sectionBtn;
          state.sectionMode = "single";
          activeParaId = null;
          saveState();
          applySectionView();
          updateContextualBarButtons();
          updateChecklistAndOverview();
        });
      });

      document.getElementById("mode-section-btn")?.addEventListener("click", () => {
        state.sectionMode = "single";
        saveState();
        applySectionView();
      });

      document.getElementById("mode-full-btn")?.addEventListener("click", () => {
        state.sectionMode = "full";
        saveState();
        applySectionView();
      });

      document.getElementById("prev-sec-btn")?.addEventListener("click", () => {
        const idx = SECTIONS.findIndex((s) => s.id === state.activeSectionId);
        if (idx > 0) {
          state.activeSectionId = SECTIONS[idx - 1].id;
          activeParaId = null;
          saveState();
          applySectionView();
          updateContextualBarButtons();
          updateChecklistAndOverview();
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });

      document.getElementById("next-sec-btn")?.addEventListener("click", () => {
        const idx = SECTIONS.findIndex((s) => s.id === state.activeSectionId);
        if (idx >= 0 && idx < SECTIONS.length - 1) {
          state.activeSectionId = SECTIONS[idx + 1].id;
          activeParaId = null;
          saveState();
          applySectionView();
          updateContextualBarButtons();
          updateChecklistAndOverview();
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      });

      document.querySelectorAll(".week12-check").forEach((box) => {
        box.addEventListener("change", () => {
          state.checks[box.dataset.checkId] = box.checked;
          saveState();
          updateChecklistAndOverview();
        });
      });

      // Contextual click-to-mark inside clean reading prose
      document.querySelectorAll(".readable-para").forEach((paraEl) => {
        paraEl.addEventListener("click", (evt) => {
          if (evt.target.closest("#contextual-para-bar, #contextual-note-drawer")) return;
          selectParagraph(paraEl.dataset.paraId, true);
        });
        paraEl.addEventListener("keydown", (evt) => {
          if (evt.target !== paraEl) return;
          if (evt.key === "Enter" || evt.key === " ") {
            evt.preventDefault();
            selectParagraph(paraEl.dataset.paraId, true);
          }
        });
      });

      document.querySelectorAll("#contextual-para-bar [data-kind]").forEach((btn) => {
        btn.addEventListener("click", (evt) => {
          evt.stopPropagation();
          if (!activeParaId) return;
          const paraText = document.querySelector(`.readable-para[data-para-id="${activeParaId}"] .para-text`)?.textContent || "";
          const cleanText = paraText.replace(/^\[(?:✓ UNDERSTOOD|\? QUESTION)\]\s*/, "").trim();
          state.highlights = toggleHighlightState(state.highlights, activeParaId, btn.dataset.kind, cleanText);
          saveState();
          renderParagraphDecorations();
          updateContextualBarButtons();
        });
      });

      document.getElementById("ctx-note-toggle")?.addEventListener("click", (evt) => {
        evt.stopPropagation();
        activeNoteDrawerOpen = !activeNoteDrawerOpen;
        updateContextualBarButtons();
        if (activeNoteDrawerOpen) document.getElementById("ctx-note-textarea")?.focus();
      });

      document.getElementById("ctx-close-bar")?.addEventListener("click", (evt) => {
        evt.stopPropagation();
        activeParaId = null;
        activeNoteDrawerOpen = false;
        renderParagraphDecorations();
        updateContextualBarButtons();
      });

      document.getElementById("ctx-note-save")?.addEventListener("click", (evt) => {
        evt.stopPropagation();
        if (!activeParaId) return;
        const val = document.getElementById("ctx-note-textarea")?.value || "";
        state.paraNotes = setParagraphNote(state.paraNotes, activeParaId, val);
        activeNoteDrawerOpen = false;
        saveState();
        renderParagraphDecorations();
        updateContextualBarButtons();
      });

      document.getElementById("ctx-note-clear")?.addEventListener("click", (evt) => {
        evt.stopPropagation();
        if (!activeParaId) return;
        state.paraNotes = setParagraphNote(state.paraNotes, activeParaId, "");
        activeNoteDrawerOpen = false;
        saveState();
        renderParagraphDecorations();
        updateContextualBarButtons();
      });

      document.getElementById("ctx-note-cancel")?.addEventListener("click", (evt) => {
        evt.stopPropagation();
        activeNoteDrawerOpen = false;
        updateContextualBarButtons();
      });

      const corpusSel = document.getElementById("reader-corpus-select");
      if (corpusSel) {
        corpusSel.value = state.selectedCorpus;
        corpusSel.addEventListener("change", () => {
          state.selectedCorpus = corpusSel.value;
          saveState();
          renderComparison();
        });
      }

      document.getElementById("compare-scramble-btn")?.addEventListener("click", renderComparison);

      document.querySelectorAll(".order-choice-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.orderSentence = btn.dataset.sentence;
          saveState();
          renderOrderDemo();
        });
      });

      document.querySelectorAll("[data-sketch]").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.activeSketch = btn.dataset.sketch;
          state.activeLineIndex = 0;
          saveState();
          renderSketchWalkthrough();
        });
      });

      document.getElementById("prev-code-line-btn")?.addEventListener("click", () => {
        if (state.activeLineIndex > 0) {
          state.activeLineIndex -= 1;
          saveState();
          renderSketchWalkthrough();
        }
      });

      document.getElementById("next-code-line-btn")?.addEventListener("click", () => {
        const sketch = SKETCHES[state.activeSketch] || SKETCHES.scramble;
        if (state.activeLineIndex < sketch.lines.length - 1) {
          state.activeLineIndex += 1;
          saveState();
          renderSketchWalkthrough();
        }
      });

      const theoryEl = document.getElementById("theory-input");
      const mirrorEl = document.getElementById("notes-theory-mirror");
      function bindText(id, field, syncEl) {
        const el = document.getElementById(id);
        if (!el) return;
        el.value = state[field] || "";
        el.addEventListener("input", () => {
          state[field] = el.value;
          if (syncEl) syncEl.value = el.value;
          saveState();
        });
      }
      bindText("theory-input", "theory", mirrorEl);
      bindText("notes-theory-mirror", "theory", theoryEl);
      bindText("understand-note-input", "understandNote");
      bindText("unclear-note-input", "unclearNote");
      bindText("understanding-answer-input", "understandingAnswer");
      bindText("fp-questions-input", "fpQuestions");
      bindText("fp-images-input", "fpImages");
      bindText("fp-sounds-input", "fpSounds");
      bindText("fp-colors-input", "fpColors");
      bindText("fp-text-input", "fpText");

      document.getElementById("download-notes-md-btn")?.addEventListener("click", () => {
        const md = formatObsidianMarkdown(state);
        const preview = document.getElementById("markdown-export-preview");
        const statusEl = document.getElementById("export-status");
        if (preview) {
          preview.hidden = false;
          preview.value = md;
        }
        const blob = new Blob([md], { type: "text/markdown;charset=utf-8" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "Week-12-Reading-Notes.md";
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
        if (statusEl) statusEl.textContent = "Downloaded Week-12-Reading-Notes.md (Obsidian ready).";
      });

      document.getElementById("copy-notes-md-btn")?.addEventListener("click", async () => {
        const md = formatHomeworkMarkdown(state);
        const preview = document.getElementById("markdown-export-preview");
        const statusEl = document.getElementById("export-status");
        if (preview) {
          preview.hidden = false;
          preview.value = md;
        }
        try {
          await navigator.clipboard.writeText(md);
          if (statusEl) statusEl.textContent = "Copied clean English Markdown to clipboard.";
        } catch (_err) {
          if (statusEl) statusEl.textContent = "Markdown ready in preview box below — select and copy.";
        }
      });

      document.getElementById("export-progress-json-btn")?.addEventListener("click", () => {
        const payload = JSON.stringify(state, null, 2);
        const blob = new Blob([payload], { type: "application/json;charset=utf-8" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "week12-reading-progress.json";
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
        const statusEl = document.getElementById("export-status");
        if (statusEl) statusEl.textContent = "Downloaded week12-reading-progress.json backup.";
      });

      const importBtn = document.getElementById("import-progress-json-btn");
      const importInput = document.getElementById("import-progress-file-input");
      importBtn?.addEventListener("click", () => importInput?.click());
      importInput?.addEventListener("change", async () => {
        const file = importInput.files && importInput.files[0];
        const statusEl = document.getElementById("export-status");
        if (!file) return;
        try {
          const parsed = JSON.parse(await file.text());
          const merged = mergeImportedState(state, parsed);
          Object.assign(state, merged);
          saveState();
          applyPreferences();
          [
            ["theory-input", "theory"],
            ["notes-theory-mirror", "theory"],
            ["understand-note-input", "understandNote"],
            ["unclear-note-input", "unclearNote"],
            ["understanding-answer-input", "understandingAnswer"],
            ["fp-questions-input", "fpQuestions"],
            ["fp-images-input", "fpImages"],
            ["fp-sounds-input", "fpSounds"],
            ["fp-colors-input", "fpColors"],
            ["fp-text-input", "fpText"],
          ].forEach(([elId, field]) => {
            const el = document.getElementById(elId);
            if (el) el.value = state[field] || "";
          });
          renderParagraphDecorations();
          updateContextualBarButtons();
          updateChecklistAndOverview();
          applySectionView();
          if (statusEl) statusEl.textContent = `Imported notes from ${file.name}.`;
        } catch (_err) {
          if (statusEl) statusEl.textContent = "Could not parse progress JSON file.";
        } finally {
          importInput.value = "";
        }
      });

      document.getElementById("share-notes-btn")?.addEventListener("click", async () => {
        const md = formatHomeworkMarkdown(state);
        const statusEl = document.getElementById("export-status");
        if (navigator.share) {
          try {
            await navigator.share({ title: "Week 12 Reading Notes", text: md });
            if (statusEl) statusEl.textContent = "Shared Week 12 notes.";
            return;
          } catch (_err) {
            // Fall through to clipboard/preview fallback.
          }
        }
        try {
          await navigator.clipboard.writeText(md);
          if (statusEl) statusEl.textContent = "Copied Week 12 notes for sharing.";
        } catch (_err) {
          const preview = document.getElementById("markdown-export-preview");
          if (preview) {
            preview.hidden = false;
            preview.value = md;
          }
          if (statusEl) statusEl.textContent = "Notes opened below for copying.";
        }
      });

      document.addEventListener("keydown", (evt) => {
        if (state.activeView !== "read" || state.sectionMode !== "single") return;
        const tag = (document.activeElement?.tagName || "").toUpperCase();
        if (["INPUT", "TEXTAREA", "SELECT"].includes(tag)) return;
        const idx = SECTIONS.findIndex((s) => s.id === state.activeSectionId);
        if (evt.key === "ArrowRight" && idx >= 0 && idx < SECTIONS.length - 1) {
          document.getElementById("next-sec-btn")?.click();
        } else if (evt.key === "ArrowLeft" && idx > 0) {
          document.getElementById("prev-sec-btn")?.click();
        }
      });
    }

    window.addEventListener("DOMContentLoaded", () => {
      loadState();
      const rawHash = (window.location.hash || "").replace(/^#/, "").trim();
      let initialView = state.activeView || "overview";
      let initialSection = null;
      if (rawHash === "read") {
        initialView = "read";
      } else if (/^read-(sec-[1-5])$/.test(rawHash)) {
        initialView = "read";
        initialSection = /^read-(sec-[1-5])$/.exec(rawHash)[1];
        state.sectionMode = "single";
      } else if (rawHash === "explore" || rawHash === "notes" || rawHash === "overview") {
        initialView = rawHash;
      }
      applyPreferences();
      wireGlossaryChips();
      wireControls();
      renderParagraphDecorations();
      updateContextualBarButtons();
      renderOrderDemo();
      renderSketchWalkthrough();
      renderComparison();
      setActiveView(initialView, initialSection);
      loadCorpora();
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
  }

  return {
    SECTIONS,
    GLOSSARY_TERMS,
    SKETCHES,
    getSectionForParagraph,
    toggleHighlightState,
    setParagraphNote,
    findHighlightsByKind,
    groupNotesBySection,
    mergeImportedState,
    formatHomeworkMarkdown,
    formatObsidianMarkdown,
  };
});
