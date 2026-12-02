"""Deterministically compile week12-studio.html (Tufte + Distill.pub Explorable Reading Manifest) and seal MANIFEST.json."""

from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
LIVE_BASE = "https://noesis-atelier.github.io/week12-text-studio"

DIAGRAM_FILES = (
    ("week12-big-idea", "Week 12 Core Synthesis Map", "part-1", "diagrams/week12-big-idea.svg"),
    ("sec1-glue-leap-chart", "§1 GLUE Benchmark Jump (69 -> 80.5 -> 87+)", "part-2", "diagrams/sec1-glue-leap-chart.svg"),
    ("sec2-word-order-syntax", "§2 Tal Linzen's Word-Order Test", "part-2", "diagrams/sec2-word-order-syntax.svg"),
    ("sec3-bert-treelike-mask", "§3 Treelike Attention + Both-Ways Masking", "part-2", "diagrams/sec3-bert-treelike-mask.svg"),
    ("sec4-recipe-vs-science", "§4 Pie-Baking Recipe vs. Science Check", "part-2", "diagrams/sec4-recipe-vs-science.svg"),
    ("clever-hans-vs-understanding", "§5 Clever Hans Effect (77 -> 53)", "part-2", "diagrams/clever-hans-vs-understanding.svg"),
    ("llm-foundation-pipeline", "Modern LLM 5-Stage Pipeline", "part-3", "diagrams/llm-foundation-pipeline.svg"),
    ("llm-tokenization-geometry", "BPE Subwords & Semantic Vector Geometry", "part-3", "diagrams/llm-tokenization-geometry.svg"),
    ("encoder-vs-decoder", "Encoder (BERT) vs. Decoder (GPT / Claude / Gemini)", "part-3", "diagrams/encoder-vs-decoder.svg"),
    ("scramble-to-attention", "Evolution: Word Scramble -> Markov -> Self-Attention", "part-3", "diagrams/scramble-to-attention.svg"),
    ("llm-training-alignment", "Pretraining -> SFT -> RLHF & Hallucination Shield", "part-3", "diagrams/llm-training-alignment.svg"),
    ("p5-async-and-ml5-pipeline", "p5.js 2.x + ml5.js 1.x Async Image Classifier Flow", "part-4", "diagrams/p5-async-and-ml5-pipeline.svg"),
    ("week12-homework-flow", "5-Step Homework Roadmap", "part-5", "diagrams/week12-homework-flow.svg"),
    ("reading-manifest-map", "4-Stage Reading Workflow", "part-6", "diagrams/reading-manifest-map.svg"),
)

CORPORA_NAMES = ("turkey", "america", "virgeon", "bang")


def encode_svg_data_uri(svg_path: Path) -> str:
    payload = base64.b64encode(svg_path.read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{payload}"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_inline_js(js_source: str) -> str:
    return js_source.replace("</script>", "<\\/script>").replace("</SCRIPT>", "<\\/SCRIPT>")


def build_css() -> str:
    return """
:root, html[data-theme="dark"] {
  color-scheme: dark;
  --bg: #0f1012;
  --wash: #16181c;
  --wash-2: #1c1f25;
  --hairline: rgba(234, 230, 223, 0.13);
  --hairline-strong: rgba(234, 230, 223, 0.28);
  --ink: #eae6df;
  --ink-2: #b4b6ba;
  --ink-3: #838790;
  --accent: #5fb8a6;
  --accent-bg: rgba(95, 184, 166, 0.11);
  --amber: #d8a35a;
  --amber-bg: rgba(216, 163, 90, 0.11);
  --blue: #7aa7d9;
  --blue-bg: rgba(122, 167, 217, 0.11);
  --link-rule: rgba(234, 230, 223, 0.34);
  --masthead-bg: rgba(15, 16, 18, 0.90);
}

html[data-theme="paper"] {
  color-scheme: light;
  --bg: #f7f4ec;
  --wash: #efeae0;
  --wash-2: #e7e1d4;
  --hairline: rgba(28, 27, 25, 0.14);
  --hairline-strong: rgba(28, 27, 25, 0.30);
  --ink: #1c1b19;
  --ink-2: #4b4943;
  --ink-3: #6e6a61;
  --accent: #1f6e5f;
  --accent-bg: rgba(31, 110, 95, 0.09);
  --amber: #9c5c12;
  --amber-bg: rgba(156, 92, 18, 0.10);
  --blue: #2c5885;
  --blue-bg: rgba(44, 88, 133, 0.10);
  --link-rule: rgba(28, 27, 25, 0.34);
  --masthead-bg: rgba(247, 244, 236, 0.92);
}

:root {
  --font-serif: Charter, "Iowan Old Style", "Palatino Linotype", Georgia, "Songti SC", "Noto Serif SC", serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", Roboto, sans-serif;
  --font-mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
}

*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }

html {
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-sans);
  font-size: 16px;
  line-height: 1.72;
  scroll-behavior: smooth;
  -webkit-text-size-adjust: 100%;
  transition: background-color 0.2s ease, color 0.2s ease;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  min-height: 100vh;
  font-feature-settings: "kern" 1, "liga" 1;
}

/* Restraint Editorial Links — Inherit prose ink with quiet underline */
a {
  color: inherit;
  text-decoration: underline;
  text-decoration-color: var(--link-rule);
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
  overflow-wrap: anywhere;
  transition: color 0.14s ease, text-decoration-color 0.14s ease;
}
a:hover {
  color: var(--accent);
  text-decoration-color: var(--accent);
}

code {
  font-family: var(--font-mono);
  font-size: 0.84em;
  background: var(--wash);
  border: 1px solid var(--hairline);
  border-radius: 3px;
  padding: 1px 5px;
  color: var(--ink);
  overflow-wrap: anywhere;
}

.metric {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums;
}

/* Language Visibility Rules across Parallel / EN / ZH */
html[data-lang-mode="en"] .lang-zh,
html[data-lang-mode="en"] .zh-sidenote,
html[data-lang-mode="en"] .zh-main-prose { display: none !important; }

html[data-lang-mode="both"] .zh-main-prose { display: none !important; }

html[data-lang-mode="zh"] .en-main-prose { display: none !important; }
html[data-lang-mode="zh"] .zh-sidenote { display: none !important; }

.skip-link {
  position: absolute; left: -9999px; top: auto; width: 1px; height: 1px; overflow: hidden;
}
.skip-link:focus {
  position: fixed; left: 16px; top: 12px; width: auto; height: auto; z-index: 999;
  background: var(--accent); color: var(--bg); padding: 6px 12px; border-radius: 5px; font-weight: 700;
}

/* Whisper-Quiet 44px Masthead */
.masthead {
  position: sticky;
  top: 0;
  z-index: 50;
  height: 44px;
  background: var(--masthead-bg);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--hairline);
}

.masthead-inner {
  max-width: 1020px;
  margin: 0 auto;
  height: 100%;
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}

.masthead-left {
  display: flex;
  align-items: center;
  gap: 18px;
  min-width: 0;
}

.masthead-mark {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--accent);
  white-space: nowrap;
  text-decoration: none;
}

.masthead-jumps {
  display: flex;
  align-items: center;
  gap: 14px;
  font-size: 0.77rem;
  color: var(--ink-3);
  overflow: hidden;
}
.masthead-jumps a {
  text-decoration: none;
  color: var(--ink-3);
  white-space: nowrap;
}
.masthead-jumps a:hover { color: var(--ink); }

.masthead-controls {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.pill-switch {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--hairline);
  border-radius: 5px;
  padding: 1px;
  background: var(--wash);
}
.pill-btn {
  appearance: none;
  background: transparent;
  border: none;
  color: var(--ink-3);
  font-family: var(--font-mono);
  font-size: 0.69rem;
  font-weight: 600;
  padding: 2px 7px;
  border-radius: 3px;
  cursor: pointer;
}
.pill-btn:hover { color: var(--ink); }
.pill-btn[aria-pressed="true"] {
  background: var(--wash-2);
  color: var(--ink);
}

.read-progress-track {
  position: absolute;
  left: 0;
  right: 0;
  bottom: -1px;
  height: 1px;
  pointer-events: none;
}
.read-progress-bar {
  height: 1px;
  width: 0%;
  background: var(--accent);
  transition: width 0.08s linear;
}

/* True Tufte Publication Container & Asymmetric Margin Grid */
.pub-container {
  max-width: 1020px;
  margin: 0 auto;
  padding: 44px 24px 96px;
}

.tufte-row {
  display: grid;
  grid-template-columns: minmax(0, 620px) 288px;
  gap: 0 56px;
  align-items: start;
}

.prose-col {
  grid-column: 1;
  min-width: 0;
}

.margin-col {
  grid-column: 2;
  min-width: 0;
  padding-top: 2px;
}

.full-plate {
  grid-column: 1 / -1;
  margin: 26px 0 28px;
  padding: 18px 0 14px;
  border-top: 1px solid var(--hairline);
  border-bottom: 1px solid var(--hairline);
}

/* Typography Hierarchy */
.eyebrow {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 10px;
}

h1 {
  margin: 0 0 14px;
  font-family: var(--font-serif);
  font-size: clamp(2.05rem, 3.8vw, 2.85rem);
  line-height: 1.12;
  font-weight: 600;
  letter-spacing: -0.02em;
  text-wrap: balance;
}

.deck {
  font-family: var(--font-serif);
  font-size: 1.15rem;
  line-height: 1.56;
  color: var(--ink-2);
  margin: 0 0 18px;
  max-width: 60ch;
}

h2 {
  margin: 42px 0 14px;
  padding-top: 22px;
  border-top: 1px solid var(--hairline);
  font-family: var(--font-serif);
  font-size: 1.65rem;
  line-height: 1.24;
  font-weight: 600;
  letter-spacing: -0.012em;
  text-wrap: balance;
}

h3 {
  margin: 30px 0 10px;
  font-family: var(--font-serif);
  font-size: 1.28rem;
  line-height: 1.3;
  font-weight: 600;
  color: var(--ink);
  text-wrap: balance;
}

.prose-col p {
  font-family: var(--font-serif);
  font-size: 1.07rem;
  line-height: 1.78;
  letter-spacing: 0.004em;
  margin: 0 0 16px;
  color: var(--ink);
  text-wrap: pretty;
}

.part-numeral {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.71rem;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--ink-3);
  margin-bottom: 4px;
}

/* Right-Margin Tufte Sidenotes */
.sidenote {
  font-family: var(--font-sans);
  font-size: 0.83rem;
  line-height: 1.56;
  color: var(--ink-2);
  margin: 0 0 14px;
  padding-left: 11px;
  border-left: 1px solid var(--hairline);
}

.sidenote-num {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  color: var(--accent);
  font-weight: 700;
  margin-right: 4px;
}

.zh-sidenote {
  border-left-color: var(--blue);
  color: var(--ink-2);
}

.zh-tag {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  letter-spacing: 0.06em;
  color: var(--blue);
  text-transform: uppercase;
  margin-right: 6px;
}

.fact-sidenote {
  border-left-color: var(--amber);
}
.fact-tag {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  letter-spacing: 0.06em;
  color: var(--amber);
  text-transform: uppercase;
  margin-right: 6px;
}

/* Inline Dotted Concept Terms */
.term-trigger {
  appearance: none;
  background: none;
  border: none;
  padding: 0;
  margin: 0;
  font: inherit;
  color: var(--ink);
  border-bottom: 1px dotted var(--accent);
  cursor: pointer;
}
.term-trigger:hover { color: var(--accent); }

.inline-glossary-note {
  margin-top: 8px;
  padding: 7px 10px;
  background: var(--wash);
  border-left: 2px solid var(--accent);
  font-size: 0.81rem;
  line-height: 1.5;
  color: var(--ink);
}

/* Tap-to-Mark Marginalia */
.markable-p {
  position: relative;
  border-radius: 4px;
  padding: 4px 7px;
  margin-left: -7px;
  margin-right: -7px;
  cursor: pointer;
  transition: background-color 0.15s ease;
}
.markable-p:hover { background: var(--wash); }
.markable-p[data-selected="true"] {
  outline: 1px dashed var(--hairline-strong);
  background: var(--wash);
}
.markable-p[data-mark-kind="understand"] {
  background: var(--tint-understand);
  border-left: 2px solid var(--accent);
  padding-left: 10px;
}
.markable-p[data-mark-kind="question"] {
  background: var(--tint-question);
  border-left: 2px solid var(--amber);
  padding-left: 10px;
}

.mark-floating-bar {
  position: fixed;
  left: 50%;
  bottom: 18px;
  transform: translateX(-50%);
  z-index: 60;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  background: var(--wash-2);
  border: 1px solid var(--hairline-strong);
  border-radius: 999px;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
  font-size: 0.78rem;
}

.bar-btn {
  appearance: none;
  border: 1px solid var(--hairline);
  background: var(--bg);
  color: var(--ink);
  border-radius: 999px;
  padding: 4px 10px;
  font-size: 0.76rem;
  font-weight: 600;
  cursor: pointer;
}
.bar-btn:hover { border-color: var(--accent); }
.bar-btn.is-understand { color: var(--accent); border-color: var(--accent); }
.bar-btn.is-question { color: var(--amber); border-color: var(--amber); }

/* Simplified Typographic Manifest List */
.manifest-index {
  width: 100%;
  border-collapse: collapse;
  margin: 14px 0 8px;
  font-size: 0.92rem;
}
.manifest-index th, .manifest-index td {
  padding: 10px 10px 10px 0;
  border-bottom: 1px solid var(--hairline);
  vertical-align: top;
  text-align: left;
}
.manifest-index th {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink-3);
  font-weight: 600;
}
.manifest-index tr:last-child td { border-bottom: none; }
.step-num {
  font-family: var(--font-mono);
  font-size: 0.76rem;
  color: var(--accent);
  white-space: nowrap;
  padding-right: 14px;
}

/* Explorable Plates Styling (Theme-Aware SVG Custom Properties) */
.plate-header {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 12px;
}
.plate-kicker {
  font-family: var(--font-mono);
  font-size: 0.71rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
}
.plate-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
}
.plate-btn {
  appearance: none;
  background: var(--wash);
  color: var(--ink-2);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  padding: 3px 9px;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 600;
  cursor: pointer;
}
.plate-btn:hover { border-color: var(--accent); color: var(--ink); }
.plate-btn[aria-pressed="true"] {
  background: var(--accent-bg);
  color: var(--accent);
  border-color: var(--accent);
}

.editorial-plate {
  display: block;
  width: 100%;
  height: auto;
  overflow: visible;
}

.plate-caption {
  margin-top: 10px;
  font-family: var(--font-sans);
  font-size: 0.84rem;
  line-height: 1.54;
  color: var(--ink-3);
}
.plate-caption strong { color: var(--ink-2); }

/* Explorable Streams / Micro Controls Inside Full Plates */
.stream-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  margin-top: 10px;
}
.stream-panel {
  border-left: 2px solid var(--hairline-strong);
  padding-left: 14px;
}
.stream-panel.is-accent { border-left-color: var(--accent); }
.stream-title {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  color: var(--ink-3);
  margin-bottom: 6px;
}
.stream-words {
  font-family: var(--font-serif);
  font-size: 1rem;
  line-height: 1.68;
  color: var(--ink);
  min-height: 54px;
}

.token-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 10px 0;
}
.token-unit {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  padding: 4px 10px;
  border-bottom: 2px solid var(--accent);
  background: var(--wash);
}
.token-unit strong {
  font-family: var(--font-mono);
  font-size: 0.9rem;
  color: var(--ink);
}
.token-unit span {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  color: var(--ink-3);
}

.scrubber-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 14px;
  margin: 8px 0 4px;
  font-family: var(--font-mono);
  font-size: 0.78rem;
}
input[type="range"] {
  accent-color: var(--accent);
  width: 240px;
  max-width: 100%;
  cursor: pointer;
}

/* Collapsible Recall & Homework Sheet Appendix */
details.editorial-fold {
  margin: 16px 0;
  border-top: 1px dashed var(--hairline);
  border-bottom: 1px dashed var(--hairline);
  padding: 9px 0;
}
details.editorial-fold summary {
  cursor: pointer;
  font-family: var(--font-sans);
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--accent);
}
details.editorial-fold .fold-body {
  padding-top: 12px;
}

.hw-form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin: 12px 0;
}
label.field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 0.8rem;
  color: var(--ink-2);
}
input[type="text"], input[type="url"], input[type="number"], select, textarea {
  width: 100%;
  background: var(--wash);
  color: var(--ink);
  border: 1px solid var(--hairline-strong);
  border-radius: 4px;
  padding: 7px 10px;
  font-family: var(--font-sans);
  font-size: 0.88rem;
}
textarea { resize: vertical; line-height: 1.55; }
input:focus, select:focus, textarea:focus {
  outline: 2px solid var(--accent);
  border-color: var(--accent);
}
.hw-check-row {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  margin: 8px 0;
  font-size: 0.86rem;
  color: var(--ink-2);
  cursor: pointer;
}
.hw-check-row input { width: auto; margin-top: 4px; }
.hw-step-badge {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  padding: 1px 7px;
  border-radius: 999px;
  border: 1px solid var(--hairline);
  color: var(--ink-3);
}
.hw-step-badge.is-done { color: var(--accent); border-color: var(--accent); }
.hw-progress-inline { margin: 10px 0 14px; }
.hw-progress-top { display: flex; justify-content: space-between; font-size: 0.82rem; margin-bottom: 5px; }
.hw-progress-track { height: 4px; background: var(--wash); border-radius: 999px; overflow: hidden; }
.hw-progress-fill { height: 100%; width: 0%; background: var(--accent); transition: width 0.2s ease; }
.hw-wiki-box {
  font-family: var(--font-mono); font-size: 0.8rem; background: var(--wash);
  border: 1px solid var(--hairline); padding: 8px 10px; border-radius: 4px; margin: 6px 0 10px; overflow-x: auto;
}
.hw-swatches { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }
.hw-swatch-chip {
  display: inline-flex; align-items: center; gap: 5px; padding: 2px 7px;
  border: 1px solid var(--hairline); border-radius: 999px; font-family: var(--font-mono); font-size: 0.72rem;
}
.hw-swatch-dot { width: 9px; height: 9px; border-radius: 50%; }

.reading-sec { scroll-margin-top: 58px; }
.colophon {
  margin-top: 48px;
  padding-top: 24px;
  border-top: 1px solid var(--hairline);
  font-size: 0.85rem;
  color: var(--ink-3);
}

@media (max-width: 1020px) {
  .masthead-inner { padding: 0 14px; gap: 8px; }
  .masthead-mark { font-size: 0.68rem; letter-spacing: 0.06em; overflow: visible; }
  .pill-btn { padding: 2px 5px; font-size: 0.65rem; }
  .pub-container { padding: 26px 16px 84px; }
  .masthead-jumps { display: none; }
  .tufte-row { grid-template-columns: 1fr; gap: 0; }
  .prose-col, .margin-col { grid-column: 1; padding-top: 0 !important; }
  .margin-col { margin: -4px 0 16px; }
  .stream-grid, .hw-form-grid { grid-template-columns: 1fr; }
}
""".strip()


def build_corpora_json() -> str:
    data = {name: (ROOT_DIR / "corpora" / f"{name}.txt").read_text(encoding="utf-8") for name in CORPORA_NAMES}
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build_plate_0_hero() -> str:
    return """
<figure class="full-plate" aria-label="Plate 0: Syntax Order versus Clever Hans Shortcuts">
  <div class="plate-header">
    <span class="plate-kicker">Plate 0 · Core Paradox of Week 12</span>
  </div>
  <svg class="editorial-plate" viewBox="0 0 920 218" role="img" aria-label="Typographic syntax arcs comparing man bit dog vs dog bit man beside BERT 77 to 53 drop">
    <!-- Center Subtle Vertical Hairline Divider -->
    <line x1="468" y1="16" x2="468" y2="198" stroke="var(--hairline)" stroke-width="1"/>

    <!-- LEFT: Syntax Arcs Over Words -->
    <text x="8" y="24" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.9">WORDS ARE IDENTICAL · MEANING FLIPS WITH ORDER</text>

    <!-- Sentence A arcs (Subject -> Verb -> Object) -->
    <path d="M 106 86 C 106 44, 174 44, 174 86" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
    <path d="M 174 86 C 174 40, 294 40, 294 86" fill="none" stroke="var(--blue)" stroke-width="1.8" stroke-dasharray="4 3"/>
    <text x="140" y="50" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">agent</text>
    <text x="234" y="46" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">target</text>

    <text x="48" y="106" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="19">a</text>
    <text x="106" y="106" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="20" font-weight="700">man</text>
    <text x="174" y="106" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="20" font-style="italic">bit</text>
    <text x="234" y="106" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="19">the</text>
    <text x="294" y="106" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="20" font-weight="700">dog</text>
    <text x="342" y="104" fill="var(--ink-2)" font-family="sans-serif" font-size="12">≠</text>

    <!-- Sentence B reversed -->
    <text x="48" y="154" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="19">a</text>
    <text x="106" y="154" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="20" font-weight="700">dog</text>
    <text x="174" y="154" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="20" font-style="italic">bit</text>
    <text x="234" y="154" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="19">the</text>
    <text x="294" y="154" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="20" font-weight="700">man</text>

    <path d="M 106 164 C 106 196, 174 196, 174 164" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
    <path d="M 174 164 C 174 200, 294 200, 294 164" fill="none" stroke="var(--blue)" stroke-width="1.8" stroke-dasharray="4 3"/>
    <text x="220" y="210" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Bag-of-words sees 0 difference · Syntax attention flips weights</text>

    <!-- RIGHT: Tufte Mini Slope of the Clever Hans Discovery -->
    <text x="498" y="24" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.9">HIGH SCORE ON GLUE vs. SCRUBBING SPURIOUS "NOT" CUES</text>

    <line x1="560" y1="62" x2="820" y2="62" stroke="var(--hairline)" stroke-width="1" stroke-dasharray="3 4"/>
    <text x="830" y="66" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">80 Human</text>

    <line x1="560" y1="168" x2="820" y2="168" stroke="var(--hairline-strong)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="830" y="172" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">50 Coin flip</text>

    <!-- Human flat trajectory -->
    <line x1="585" y1="62" x2="775" y2="62" stroke="var(--accent)" stroke-width="2"/>
    <circle cx="585" cy="62" r="4" fill="var(--accent)"/>
    <circle cx="775" cy="62" r="4" fill="var(--accent)"/>
    <text x="572" y="66" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">80</text>
    <text x="786" y="66" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">80</text>

    <!-- BERT 77 -> 53 drop slope -->
    <line x1="585" y1="74" x2="775" y2="157" stroke="var(--amber)" stroke-width="2.8"/>
    <circle cx="585" cy="74" r="4.5" fill="var(--amber)"/>
    <circle cx="775" cy="157" r="4.5" fill="var(--amber)"/>
    <text x="572" y="80" text-anchor="end" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12.5" font-weight="700">77</text>
    <text x="786" y="161" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12.5" font-weight="700">53</text>
    <text x="682" y="106" text-anchor="middle" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">-24 pts</text>

    <text x="585" y="196" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">With "not"</text>
    <text x="775" y="196" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Cues scrubbed</text>
  </svg>
  <figcaption class="plate-caption">
    <strong>Plate 0 · Why Week 12 Asks Two Questions at Once:</strong> How do computers reconstruct grammatical order across words (<em>left</em>), and how do scientists prove high benchmark accuracy isn't merely Clever Hans cue-guessing (<em>right</em>)?
  </figcaption>
</figure>
""".strip()


def build_plate_1_scramble() -> str:
    return """
<figure id="plate-scramble" class="full-plate" aria-label="Plate I: Explorable Scramble vs Markov Chain">
  <div class="plate-header">
    <span class="plate-kicker">Plate I · Explorable Comparison — Random Bag vs. Markov Chain</span>
    <div class="plate-controls">
      <select id="lab-corpus-select" aria-label="Select class text corpus" style="width:auto; padding:3px 8px; font-size:0.74rem;">
        <option value="virgeon">virgeon.txt</option>
        <option value="turkey">turkey.txt</option>
        <option value="america">america.txt</option>
        <option value="bang">bang.txt</option>
      </select>
      <button type="button" class="plate-btn" data-markov-order-btn="1" aria-pressed="true">1-Word Chain</button>
      <button type="button" class="plate-btn" data-markov-order-btn="2" aria-pressed="false">2-Word Window</button>
      <button type="button" id="lab-run-markov-btn" class="plate-btn">Resample Seed</button>
      <input id="lab-seed-input" type="hidden" value="42">
      <input id="lab-markov-order" type="hidden" value="1">
    </div>
  </div>
  <div class="stream-grid">
    <div class="stream-panel">
      <div class="stream-title">0-Memory Word Scramble (<code>cgHx2OeKd</code>)</div>
      <div id="lab-scramble-out" class="stream-words"></div>
    </div>
    <div class="stream-panel is-accent">
      <div class="stream-title">Seeded Markov Chain (<code>gqA1THrae</code>)</div>
      <div id="lab-markov-out" class="stream-words"></div>
    </div>
  </div>
  <div id="lab-top-words" class="plate-caption" style="margin-top:10px;"></div>
  <figcaption class="plate-caption">
    <strong>Plate I:</strong> Toggle between corpora and compare uniform random draws against sequences constrained to follow real adjacent transitions from the text. Powered offline by <code>Week12Core</code>.
  </figcaption>
</figure>
""".strip()


def build_plate_2_glue() -> str:
    return """
<figure class="full-plate" aria-label="Plate II: The 2018-2019 GLUE Benchmark Trajectory">
  <div class="plate-header">
    <span class="plate-kicker">Plate II (§1) · Tufte Trajectory — GLUE Reading Benchmark (2018–2019)</span>
  </div>
  <svg class="editorial-plate" viewBox="0 0 920 230" role="img" aria-label="GLUE Benchmark trajectory rising from 69.0 in Apr 2018 through GPT 72.8, BERT 80.5, past 87 human baseline to RoBERTa 88.5 in 2019">
    <!-- Horizontal Reference Horizons -->
    <line x1="72" y1="190" x2="868" y2="190" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="72" y1="68" x2="868" y2="68" stroke="var(--accent)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="64" y="72" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">87</text>
    <text x="868" y="58" text-anchor="end" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="12.5" font-style="italic">Human Reading Baseline (~87 / 100)</text>

    <text x="64" y="194" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">60</text>
    <line x1="72" y1="145" x2="868" y2="145" stroke="var(--hairline)" stroke-width="1"/>
    <text x="64" y="149" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">70</text>
    <line x1="72" y1="100" x2="868" y2="100" stroke="var(--hairline)" stroke-width="1"/>
    <text x="64" y="104" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">80</text>

    <!-- Data Trajectory: (120,150)=69.0 -> (275,132)=72.8 -> (490,98)=80.5 -> (685,68)=87.0 -> (830,61)=88.5 -->
    <polyline points="120,150 275,132 490,98 685,68 830,61" fill="none" stroke="var(--ink)" stroke-width="2.2"/>

    <!-- Point 1: Pre-BERT -->
    <circle cx="120" cy="150" r="4.5" fill="var(--amber)"/>
    <text x="120" y="138" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">69.0 (D+)</text>
    <text x="120" y="210" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Apr 2018 · Pre-BERT</text>

    <!-- Point 2: GPT-1 -->
    <circle cx="275" cy="132" r="4" fill="var(--blue)"/>
    <text x="275" y="118" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="600">72.8</text>
    <text x="275" y="210" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Jun 2018 · GPT</text>

    <!-- Point 3: BERT -->
    <circle cx="490" cy="98" r="5" fill="var(--accent)"/>
    <text x="490" y="84" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">80.5 (B-)</text>
    <text x="490" y="210" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Oct 2018 · BERT</text>

    <!-- Point 4: Past Human -->
    <circle cx="685" cy="68" r="4.5" fill="var(--ink)"/>
    <text x="685" y="210" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Early 2019 · Surpassed</text>

    <!-- Point 5: RoBERTa / ALBERT -->
    <circle cx="830" cy="61" r="5" fill="var(--amber)"/>
    <text x="830" y="45" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">88.5+</text>
    <text x="830" y="210" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Mid 2019 · RoBERTa</text>

    <!-- Callout note along steepest climb -->
    <text x="380" y="160" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">6 months: Pretraining + Transformer + Masked LM</text>
  </svg>
  <figcaption class="plate-caption">
    <strong>Plate II · Sam Bowman's GLUE Benchmark Jump:</strong> Built to show where AI failed, GLUE went from <code>69.0</code> to beating human baselines within a single year — forcing researchers to ask whether models read meaning or exploit Clever Hans cues.
  </figcaption>
</figure>
""".strip()


def build_plate_3_word_order() -> str:
    return """
<figure id="plate-word-order" class="full-plate" aria-label="Plate III: Explorable Syntax Attention Arcs">
  <div class="plate-header">
    <span class="plate-kicker">Plate III (§2) · Explorable Word-Order Attention — Tal Linzen's Minimal Pair</span>
    <div class="plate-controls">
      <button type="button" class="plate-btn" data-attn-sentence="a man bit the dog" aria-pressed="true">"a man bit the dog"</button>
      <button type="button" class="plate-btn" data-attn-sentence="a dog bit the man" aria-pressed="false">"a dog bit the man"</button>
    </div>
  </div>
  <svg id="svg-word-order" class="editorial-plate" viewBox="0 0 920 205" role="img" aria-label="Interactive syntax dependency arcs showing verb attention switching subject and object when word order flips">
    <!-- Left Column: Bag of Words Static Embeddings (always identical) -->
    <text x="8" y="24" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.7">PRE-2018 BAG (ORDER-BLIND)</text>
    <circle cx="96" cy="102" r="52" fill="none" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="4 4"/>
    <text x="78" y="90" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="15">man</text>
    <text x="112" y="102" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="15">dog</text>
    <text x="86" y="126" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="15" font-style="italic">bit</text>
    <text x="58" y="108" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="13">a</text>
    <text x="118" y="130" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="13">the</text>
    <text x="96" y="180" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Identical bag = confused</text>

    <line x1="220" y1="24" x2="220" y2="188" stroke="var(--hairline)" stroke-width="1"/>

    <!-- Right Column: Dynamic Syntax Attention Arcs populated by Week12Core -->
    <text x="248" y="24" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.7">TRANSFORMER Q·K SYNTAX ARCS FROM VERB "BIT"</text>
    <path id="arc-subj" d="M 520 140 C 520 80, 390 80, 390 140" fill="none" stroke="var(--accent)" stroke-width="3.5"/>
    <path id="arc-obj" d="M 520 140 C 520 70, 780 70, 780 140" fill="none" stroke="var(--blue)" stroke-width="2.2"/>
    <text id="arc-subj-label" x="455" y="72" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">subject (man): 58%</text>
    <text id="arc-obj-label" x="650" y="60" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">object (dog): 23%</text>

    <text id="tok-0" x="285" y="164" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="22">a</text>
    <text id="tok-1" x="390" y="164" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="25" font-weight="700">man</text>
    <text id="tok-2" x="520" y="164" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="25" font-style="italic">bit</text>
    <text id="tok-3" x="650" y="164" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="22">the</text>
    <text id="tok-4" x="780" y="164" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="25" font-weight="700">dog</text>

    <text id="svg-attn-summary" x="530" y="192" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">Subject = man · Verb = bit · Object = dog</text>
  </svg>
  <div id="lab-attn-note" class="plate-caption" style="color:var(--ink-2);"></div>
  <figcaption class="plate-caption">
    <strong>Plate III · Interactive Syntax Sensitivity:</strong> Toggle the sentence above to watch query-key weights invert agent and patient roles in real time via <code>Week12Core.computeSyntaxAttention()</code>.
  </figcaption>
</figure>
""".strip()


def build_plate_4_bert_recipe() -> str:
    return """
<figure class="full-plate" aria-label="Plate IV: BERT's Treelike Attention & Bidirectional Masking">
  <div class="plate-header">
    <span class="plate-kicker">Plate IV (§3) · BERT's Three-Part Recipe — Parallel Treelike Syntax + Both-Ways Masking</span>
  </div>
  <svg class="editorial-plate" viewBox="0 0 920 218" role="img" aria-label="Treelike attention arcs across a long clause above bidirectional Mad-Libs masked prediction on George Bush was born in Connecticut in 1946">
    <!-- Top Half: Long-Distance Treelike Syntax Arcs ignoring filler words -->
    <text x="8" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">1. TREELIKE SELF-ATTENTION LINKS DISTANT SUBJECT &amp; VERB AT ONCE</text>
    <path d="M 118 82 C 118 34, 488 34, 488 82" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
    <path d="M 488 82 C 488 42, 742 42, 742 82" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="303" y="42" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">long-range subject link</text>
    <text x="615" y="48" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11">object link</text>

    <text x="48" y="102" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="18">The</text>
    <text x="118" y="102" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="19" font-weight="700">dog</text>
    <text x="235" y="102" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="16" font-style="italic">(which chased squirrels)</text>
    <text x="488" y="102" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="19" font-weight="700">chased</text>
    <text x="612" y="102" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="18">the</text>
    <text x="742" y="102" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="19" font-weight="700">cat</text>

    <line x1="8" y1="126" x2="912" y2="126" stroke="var(--hairline)" stroke-width="1"/>

    <!-- Bottom Half: Bidirectional Masked LM ("Mad-Libs") -->
    <text x="8" y="148" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">2. BIDIRECTIONAL MASKED LANGUAGE MODEL (READS LEFT ↔ RIGHT SIMULTANEOUSLY)</text>

    <text x="275" y="186" text-anchor="end" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="20">George Bush was</text>
    <line x1="292" y1="180" x2="358" y2="180" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="352,175 359,180 352,185" fill="none" stroke="var(--blue)" stroke-width="2"/>

    <line x1="376" y1="162" x2="508" y2="162" stroke="var(--accent)" stroke-width="1" stroke-dasharray="3 3"/>
    <text x="442" y="187" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="18" font-weight="700">[ born ]</text>
    <line x1="376" y1="196" x2="508" y2="196" stroke="var(--accent)" stroke-width="1" stroke-dasharray="3 3"/>

    <line x1="592" y1="180" x2="526" y2="180" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="532,175 525,180 532,185" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="608" y="186" text-anchor="start" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="20">in Connecticut in 1946.</text>
  </svg>
  <figcaption class="plate-caption">
    <strong>Plate IV · Why Omer Levy Calls BERT a Recipe:</strong> Stacked self-attention resolves nested syntax directly (<em>top</em>), while bidirectional Mad-Libs masking forces both left and right phrasing cues to inform the hidden token (<em>bottom</em>).
  </figcaption>
</figure>
""".strip()


def build_plate_5_slopegraph() -> str:
    return """
<figure id="plate-clever-hans" class="full-plate" aria-label="Plate V: Explorable Tufte Slopegraph of Scrubbing Spurious 'not' Cues">
  <div class="plate-header">
    <span class="plate-kicker">Plate V (§4–§5) · Explorable Tufte Slopegraph — Scrubbing Spurious <code>"not"</code> Cues</span>
    <div class="scrubber-row">
      <label for="lab-cue-slider">Scrub Spurious Cues: <strong id="lab-cue-pct" class="metric" style="color:var(--amber);">100%</strong></label>
      <input id="lab-cue-slider" type="range" min="0" max="100" value="100" aria-label="Percentage of spurious not cues removed">
    </div>
  </div>
  <svg id="svg-slopegraph" class="editorial-plate" viewBox="0 0 920 245" role="img" aria-label="Paired slopegraph comparing untrained human score 80 against BERT score collapsing from 77 to 53 when accidental not cues are scrubbed">
    <!-- Left Axis (With Cues Intact) & Right Axis (After Scrubbing) -->
    <line x1="250" y1="36" x2="250" y2="210" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="650" y1="36" x2="650" y2="210" stroke="var(--hairline-strong)" stroke-width="1"/>

    <text x="250" y="22" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">WITH "NOT" CUE INTACT</text>
    <text x="650" y="22" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" id="slope-right-axis">100% CUES SCRUBBED</text>

    <!-- 50% Chance Baseline Horizon (y = 200 -> 50%, y = 50 -> 80%: scale = 5px per point) -->
    <line x1="170" y1="200" x2="750" y2="200" stroke="var(--hairline-strong)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="760" y="204" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">50 · Random Coin Flip</text>

    <!-- 61% "not" cue-only heuristic mark (61 -> y = 200 - 11*5 = 145) -->
    <line x1="220" y1="145" x2="250" y2="145" stroke="var(--blue)" stroke-width="1.5"/>
    <circle cx="250" cy="145" r="3.5" fill="var(--blue)"/>
    <text x="212" y="149" text-anchor="end" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">61 · Matching "not" alone</text>

    <!-- Human Line: 80 -> 80 (y = 50) -->
    <line x1="250" y1="50" x2="650" y2="50" stroke="var(--accent)" stroke-width="2.2"/>
    <circle cx="250" cy="50" r="4.5" fill="var(--accent)"/>
    <circle cx="650" cy="50" r="4.5" fill="var(--accent)"/>
    <text x="236" y="54" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="13" font-weight="700">80 · Human Baseline</text>
    <text x="664" y="54" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="13" font-weight="700">80 · Human Unaffected</text>

    <!-- BERT Dynamic Line: 77 (y = 65) -> rightScore (100% scrub => 53, y = 185) -->
    <line id="slope-bert-line" x1="250" y1="65" x2="650" y2="185" stroke="var(--amber)" stroke-width="3.2"/>
    <circle cx="250" cy="65" r="5" fill="var(--amber)"/>
    <circle id="slope-bert-dot" cx="650" cy="185" r="5.5" fill="var(--amber)"/>
    <text x="236" y="72" text-anchor="end" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="13" font-weight="700">77 · Fine-Tuned BERT</text>
    <text id="slope-bert-right-label" x="664" y="189" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="13.5" font-weight="700">53.0 · BERT (-24.0)</text>

    <text id="slope-callout" x="450" y="176" text-anchor="middle" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="13.5" font-style="italic">Clever Hans Drop: -24.0 pts to coin-flip chance</text>
  </svg>
  <figcaption class="plate-caption">
    <strong>Plate V · Interactive Adversarial Filter:</strong> Slide from <code>0%</code> (<em>spurious cues intact</em>) to <code>100%</code> (<em>cues scrubbed</em>) to watch BERT drop 24 points while human comprehension remains flat — illustrating why Tal Linzen's <strong>HANS</strong> and Yejin Choi's adversarial filtering matter.
  </figcaption>
</figure>
""".strip()


def build_plate_6_modern_llm() -> str:
    return """
<figure id="plate-llm" class="full-plate" aria-label="Plate VI: Explorable Modern LLM Pipeline">
  <div class="plate-header">
    <span class="plate-kicker">Plate VI (Part III) · From Week 12 Text to Modern LLMs (GPT · Claude · Gemini)</span>
    <div class="plate-controls">
      <button type="button" class="plate-btn" data-bpe-preset="strawberry">strawberry</button>
      <button type="button" class="plate-btn" data-bpe-preset="understanding">understanding</button>
      <button type="button" class="plate-btn" data-bpe-preset="transformers">transformers</button>
      <button type="button" class="plate-btn" data-bpe-preset="hallucination">hallucination</button>
    </div>
  </div>

  <!-- Live Interactive BPE Slicer -->
  <div style="margin-bottom:18px;">
    <div class="scrubber-row" style="margin-bottom:8px;">
      <label for="lab-bpe-input">1. Interactive BPE Tokenizer:</label>
      <input id="lab-bpe-input" type="text" value="strawberry" style="width:220px; padding:3px 8px; font-family:ui-monospace, Menlo, monospace; font-size:0.84rem;">
      <span id="lab-bpe-summary" class="metric" style="color:var(--ink-2);"></span>
    </div>
    <div id="lab-bpe-tokens" class="token-strip"></div>
  </div>

  <svg class="editorial-plate" viewBox="0 0 920 226" role="img" aria-label="Modern LLM transformation across Vector Parallelogram geometry, Encoder vs Decoder attention masks, and Pretraining SFT RLHF grounding">
    <line x1="290" y1="16" x2="290" y2="210" stroke="var(--hairline)" stroke-width="1"/>
    <line x1="628" y1="16" x2="628" y2="210" stroke="var(--hairline)" stroke-width="1"/>

    <!-- Panel A: Embedding Vector Parallelogram -->
    <text x="6" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.8">2. EMBEDDINGS AS GEOMETRY</text>
    <line x1="46" y1="146" x2="128" y2="72" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="120,73 128,72 126,80" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <line x1="128" y1="166" x2="210" y2="92" stroke="var(--accent)" stroke-width="2"/>
    <polyline points="202,93 210,92 208,100" fill="none" stroke="var(--accent)" stroke-width="2"/>
    <line x1="46" y1="146" x2="128" y2="166" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="3 3"/>
    <line x1="128" y1="72" x2="210" y2="92" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="3 3"/>

    <circle cx="46" cy="146" r="3.5" fill="var(--blue)"/>
    <text x="38" y="164" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="14">man</text>
    <circle cx="128" cy="72" r="3.5" fill="var(--blue)"/>
    <text x="128" y="58" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="15" font-weight="700">king</text>
    <circle cx="128" cy="166" r="3.5" fill="var(--accent)"/>
    <text x="134" y="184" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="14">woman</text>
    <circle cx="210" cy="92" r="4" fill="var(--accent)"/>
    <text x="218" y="84" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="15" font-weight="700">queen</text>
    <text x="140" y="212" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">king − man + woman ≈ queen</text>

    <!-- Panel B: Encoder (Full Bidirectional Grid) vs Decoder (Lower-Triangular Causal Mask) -->
    <text x="314" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.8">3. ENCODER vs. DECODER ATTENTION MASK</text>
    <!-- 4x4 Encoder -->
    <text x="378" y="48" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">BERT (Left ↔ Right)</text>
    <g transform="translate(334,62)">
      <rect x="0" y="0" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="22" y="0" width="20" height="20" fill="var(--blue)" opacity="0.45"/><rect x="44" y="0" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="66" y="0" width="20" height="20" fill="var(--blue)" opacity="0.35"/>
      <rect x="0" y="22" width="20" height="20" fill="var(--blue)" opacity="0.45"/><rect x="22" y="22" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="44" y="22" width="20" height="20" fill="var(--blue)" opacity="0.55"/><rect x="66" y="22" width="20" height="20" fill="var(--blue)" opacity="0.65"/>
      <rect x="0" y="44" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="22" y="44" width="20" height="20" fill="var(--blue)" opacity="0.55"/><rect x="44" y="44" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="66" y="44" width="20" height="20" fill="var(--blue)" opacity="0.45"/>
      <rect x="0" y="66" width="20" height="20" fill="var(--blue)" opacity="0.35"/><rect x="22" y="66" width="20" height="20" fill="var(--blue)" opacity="0.65"/><rect x="44" y="66" width="20" height="20" fill="var(--blue)" opacity="0.45"/><rect x="66" y="66" width="20" height="20" fill="var(--blue)" opacity="0.72"/>
    </g>
    <text x="378" y="170" text-anchor="middle" fill="var(--ink-3)" font-family="sans-serif" font-size="11">All tokens see</text>
    <text x="378" y="185" text-anchor="middle" fill="var(--ink-3)" font-family="sans-serif" font-size="11">full sentence</text>

    <!-- 4x4 Causal Decoder -->
    <text x="536" y="48" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">GPT/Claude (Causal)</text>
    <g transform="translate(492,62)">
      <rect x="0" y="0" width="20" height="20" fill="var(--accent)" opacity="0.78"/><rect x="22" y="0" width="20" height="20" fill="var(--wash)"/><rect x="44" y="0" width="20" height="20" fill="var(--wash)"/><rect x="66" y="0" width="20" height="20" fill="var(--wash)"/>
      <rect x="0" y="22" width="20" height="20" fill="var(--accent)" opacity="0.55"/><rect x="22" y="22" width="20" height="20" fill="var(--accent)" opacity="0.78"/><rect x="44" y="22" width="20" height="20" fill="var(--wash)"/><rect x="66" y="22" width="20" height="20" fill="var(--wash)"/>
      <rect x="0" y="44" width="20" height="20" fill="var(--accent)" opacity="0.45"/><rect x="22" y="44" width="20" height="20" fill="var(--accent)" opacity="0.60"/><rect x="44" y="44" width="20" height="20" fill="var(--accent)" opacity="0.78"/><rect x="66" y="44" width="20" height="20" fill="var(--wash)"/>
      <rect x="0" y="66" width="20" height="20" fill="var(--accent)" opacity="0.70"/><rect x="22" y="66" width="20" height="20" fill="var(--accent)" opacity="0.50"/><rect x="44" y="66" width="20" height="20" fill="var(--accent)" opacity="0.62"/><rect x="66" y="66" width="20" height="20" fill="var(--accent)" opacity="0.78"/>
    </g>
    <text x="536" y="170" text-anchor="middle" fill="var(--ink-3)" font-family="sans-serif" font-size="11">Masks future;</text>
    <text x="536" y="185" text-anchor="middle" fill="var(--ink-3)" font-family="sans-serif" font-size="11">writes Left → Right</text>

    <!-- Panel C: Pretraining -> SFT -> RLHF -> Grounding Horizon -->
    <text x="652" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.8">4. TRAINING &amp; GROUNDING</text>
    <line x1="670" y1="54" x2="670" y2="196" stroke="var(--hairline-strong)" stroke-width="1.4"/>
    <circle cx="670" cy="64" r="4.5" fill="var(--blue)"/>
    <text x="684" y="68" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">Pretraining (10¹³ tokens)</text>
    <text x="684" y="84" fill="var(--ink-3)" font-family="sans-serif" font-size="11.5">Induces syntax &amp; knowledge via next token</text>

    <circle cx="670" cy="112" r="4.5" fill="var(--accent)"/>
    <text x="684" y="116" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">Post-Training (SFT + RLHF)</text>
    <text x="684" y="132" fill="var(--ink-3)" font-family="sans-serif" font-size="11.5">Shapes helpfulness &amp; step-by-step form</text>

    <circle cx="670" cy="162" r="4.5" fill="var(--amber)"/>
    <text x="684" y="166" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">Tool Grounding (Truth Check)</text>
    <text x="684" y="182" fill="var(--ink-3)" font-family="sans-serif" font-size="11.5">Resists hallucination &amp; sycophancy bias</text>
  </svg>
  <figcaption class="plate-caption">
    <strong>Plate VI · Continuous Bridge to Frontier Models:</strong> Type above to inspect BPE chunking (<em>explaining why LLMs stumble when counting letters inside <code>"strawberry"</code></em>), compare bidirectional vs. causal attention masks, and trace post-training alignment.
  </figcaption>
</figure>
""".strip()


def build_plate_7_ml5_timeline() -> str:
    return """
<figure class="full-plate" aria-label="Plate VII: Asynchronous p5.js 2.x and ml5.js 1.x Lifecycle">
  <div class="plate-header">
    <span class="plate-kicker">Plate VII (Part IV) · <code>p5.js 2.x</code> + <code>ml5.js 1.x</code> Asynchronous Lifecycle</span>
  </div>
  <svg class="editorial-plate" viewBox="0 0 920 128" role="img" aria-label="Async lifecycle ribbon: Export Teachable Machine model.json, await ml5.imageClassifier in async setup, stream camera frames via classifyStart, render top label">
    <line x1="60" y1="62" x2="860" y2="62" stroke="var(--hairline-strong)" stroke-width="1.5"/>

    <circle cx="96" cy="62" r="6" fill="var(--blue)"/>
    <text x="96" y="38" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="700">1. model.json</text>
    <text x="96" y="88" text-anchor="middle" fill="var(--ink-2)" font-family="sans-serif" font-size="11.5">Teachable Machine export</text>

    <circle cx="348" cy="62" r="6" fill="var(--accent)"/>
    <text x="348" y="38" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="700">2. async setup()</text>
    <text x="348" y="88" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">await ml5.imageClassifier(url)</text>

    <circle cx="624" cy="62" r="6" fill="var(--amber)"/>
    <text x="624" y="38" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="700">3. classifyStart(video)</text>
    <text x="624" y="88" text-anchor="middle" fill="var(--ink-2)" font-family="sans-serif" font-size="11.5">Streams frames into gotResult()</text>

    <circle cx="842" cy="62" r="5" fill="var(--ink)"/>
    <text x="842" y="38" text-anchor="middle" fill="var(--ink)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="700">4. results[0].label</text>
    <text x="842" y="88" text-anchor="middle" fill="var(--ink-2)" font-family="sans-serif" font-size="11.5">Confidence + canvas output</text>
  </svg>
  <figcaption class="plate-caption">
    <strong>Plate VII:</strong> In modern <code>p5.js 2.x</code>, replace legacy <code>preload()</code> with <code>await</code> inside <code>async setup()</code> so models finish loading before canvas frames stream to <code>classifyStart()</code>.
  </figcaption>
</figure>
""".strip()


def build_masthead() -> str:
    return """
<header class="masthead">
  <div class="masthead-inner">
    <div class="masthead-left">
      <a href="#top" class="masthead-mark">WEEK 12</a>
      <nav class="masthead-jumps" aria-label="Jump to reading sections">
        <a href="#part-2-main-reading">Reading (§1–§5)</a>
        <a href="#part-3-modern-llms">Modern LLMs</a>
        <a href="#part-4-code-and-ml5">Code &amp; ml5</a>
        <a href="#part-5-homework-notes">Homework</a>
      </nav>
    </div>
    <div class="masthead-controls">
      <div class="pill-switch" role="group" aria-label="Language reading mode">
        <button type="button" class="pill-btn" data-lang-btn="both" aria-pressed="true">Parallel</button>
        <button type="button" class="pill-btn" data-lang-btn="en" aria-pressed="false">EN</button>
        <button type="button" class="pill-btn" data-lang-btn="zh" aria-pressed="false">中文</button>
      </div>
      <div class="pill-switch" role="group" aria-label="Surface theme">
        <button type="button" class="pill-btn" data-theme-btn="dark" aria-pressed="true">Darkroom</button>
        <button type="button" class="pill-btn" data-theme-btn="paper" aria-pressed="false">Paper</button>
      </div>
    </div>
  </div>
  <div class="read-progress-track" aria-hidden="true"><div id="read-progress-bar" class="read-progress-bar"></div></div>
</header>
""".strip()


def build_opening_spread() -> str:
    return f"""
<section id="top" class="tufte-row">
  <div class="prose-col">
    <span class="eyebrow">NYU ITP ICM-2026-Media · Week 12 · Homework-Mimi-04</span>
    <h1>Do Machines Understand Language?</h1>
    <p class="deck en-main-prose">
      From Mimi Yin's <em>Random Word Scramble</em> to the <em>Quanta Magazine</em> reading test investigation and frontier language models — a single-file explorable reading manifest designed for calm comprehension.
    </p>
    <p class="deck zh-main-prose">
      从课堂“随机打乱单词”算法，深入本周《科学美国人 / Quanta》主阅读作业（“机器考得过人类，但算真懂了吗？”）与现代大语言模型原理——一份无仪表盘干扰的双语图解阅读手稿。
    </p>

    <table class="manifest-index" aria-label="Week 12 Homework Manifest">
      <thead>
        <tr><th>Step</th><th>Homework Task &amp; Primary Destination</th></tr>
      </thead>
      <tbody>
        <tr>
          <td class="step-num">01 · Before Read</td>
          <td><a href="#part-1-before-reading">Formulate Word Scramble Improvement Theory</a> — inspect <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer"><code>cgHx2OeKd</code> ↗</a> and see why 0-memory picking fails.</td>
        </tr>
        <tr>
          <td class="step-num">02 · Main Task</td>
          <td><a href="#part-2-main-reading"><strong>Full Reading (§1–§5):</strong> <em>Machines Beat Humans on a Reading Test</em></a> (<a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Google Doc ↗</a>) — mark <strong>1 ✓</strong> understand, <strong>1 ?</strong> unclear, and define understanding.</td>
        </tr>
        <tr>
          <td class="step-num">03 · Watch &amp; Code</td>
          <td><a href="#part-4-code-and-ml5">Watch Coding Train Teachable Machine (<code>kwcillcWOg0</code>)</a> &amp; review p5 text sketches.</td>
        </tr>
        <tr>
          <td class="step-num">04 · Do &amp; Submit</td>
          <td><a href="#part-5-homework-notes">NYU Worksheet + Final Project Seeds + Wiki Link</a> (<code>Name -- [Title](URL)</code> on <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Wiki ↗</a>).</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">双语阅读手稿</span>右栏随正文段落实时对照中文导读、研究者背景与冷知识；顶部可随时切换 <code>Parallel</code> / <code>EN</code> / <code>中文</code> 或 <code>Darkroom</code> / <code>Paper</code> 纸感阅读模式。
    </p>
    <p class="sidenote">
      <span class="sidenote-num">¹</span> Click any key paragraph inside <strong>§1–§5</strong> to mark <code>✓</code> (understood) or <code>?</code> (open question) — your selection automatically populates the <a href="#part-5-homework-notes">Homework Exporter</a> below.
    </p>
  </div>

  {build_plate_0_hero()}
</section>
""".strip()


def build_part_1_before_reading() -> str:
    return f"""
<section id="part-1-before-reading" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral">Part I · Before Reading (~5 min)</span>
    <h2>From Bag-of-Words Scramble to Sequence Memory</h2>
    <div class="en-main-prose">
      <p>
        Before opening the essay, examine <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble (<code>cgHx2OeKd</code>) ↗</a>. Its tokenization step breaks an input text at whitespace and strips punctuation into a flat array of words, then calls <code>random(words)</code> repeatedly. Every word has an equal, context-free chance of appearing after any other word — producing charming surrealist soup rather than grammar.
      </p>
      <p>
        How do we nudge those generated strings toward <em>"sensical"</em> English? The immediate algorithmic leap (<a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer"><code>gqA1THrae</code> ↗</a>) is keeping a <strong>transition table</strong>: instead of one global word jar, build one lookup list per unique word storing only words that actually followed it in the corpus (a <strong>Markov chain</strong>). Expanding memory to the previous 2 words keeps multi-word idioms intact, while <strong>self-attention</strong> leaps ahead by tracking syntactic roles across an entire sentence.
      </p>
    </div>
    <div class="zh-main-prose">
      <p>
        在打开精读长文前，先仔细看课堂的 <code>Random Word Scramble</code> 代码：它先用空格切词、剥掉标点，把整篇文章揉进同一个乱序数组里，然后靠 <code>random(words)</code> 每次毫无记忆地盲抽。既然“完全没有上文记忆”，写出来的句子必然支离破碎。
      </p>
      <p>
        要让生成的词串开始“像人话”，最核心的改进假说就是<strong>引入马尔可夫转移链（<code>word_chain</code>）</strong>：为每个出现过的词记录“原文紧跟在它后面的真实候选词”。哪怕只往前看 1 到 2 个词并保留句号边界，语法连贯度就会立刻提升——而这正是大语言模型“预测下一个词”的思想源头。
      </p>
    </div>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">I · 课前算法假设</span><code>Random Word Scramble</code> 相当于“零记忆词袋”。改成 <strong>Markov 链</strong>（跟踪紧邻后继词）和 <strong>双词窗口</strong> 后，词语衔接自然很多；现代 Transformer 更进一步，在整句话范围内对齐主谓宾关系。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag">1913 Origin</span> Andrey Markov invented Markov chains in 1913 by tallying vowel-to-consonant transitions across 20,000 letters of Pushkin's <em>Eugene Onegin</em> by hand.
    </p>
  </div>

  {build_plate_1_scramble()}
</section>
""".strip()


def build_part_2_main_reading() -> str:
    return f"""
<section id="part-2-main-reading" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral">Part II · Main Homework Task (~20 min)</span>
    <h2>Machines Beat Humans on a Reading Test. But Do They Understand?</h2>
    <p class="en-main-prose" style="color:var(--ink-2);">
      Complete illustrated guide through sections <strong>§1–§5</strong> alongside the <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Official Quanta Essay ↗</a> and <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google Doc ↗</a>. Click any paragraph below to mark your <strong>1 ✓</strong> or <strong>1 ?</strong>.
    </p>
    <p class="zh-main-prose" style="color:var(--ink-2);">
      与 <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta 原文 ↗</a> 及 <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU 共享文档 ↗</a> 配套精读。点击任意核心段落即可轻标 <code>✓</code>（看懂处）或 <code>?</code>（疑问点），自动同步到底部作业生成表。
    </p>
  </div>
  <div class="margin-col">
    <p class="sidenote">
      <span class="sidenote-num">†</span> <strong>Rule check:</strong> Read classmates' highlights in the Google Doc first so you highlight one genuinely distinct insight (✓) and one genuine question (?).
    </p>
  </div>

  <!-- §1 -->
  <article id="sec-1" class="reading-sec prose-col">
    <h3>§1 · Introduction — The GLUE Benchmark Leap</h3>
    <div class="en-main-prose">
      <p class="markable-p" data-sec="sec-1" tabindex="0">
        In 2018, NYU linguist <strong>Sam Bowman</strong> and collaborators introduced <span role="button" tabindex="0" class="term-trigger" data-term="glue">GLUE</span> — a suite of nine diverse English reading tests built specifically to expose how brittle statistical machines remained at comprehension. At launch, leading neural systems scored no higher than <strong>69.0 / 100</strong> (a rough D+ grade), confirming researchers' suspicion that algorithms still failed real reading.
      </p>
      <p class="markable-p" data-sec="sec-1" tabindex="0">
        Yet within six months, Google released <span role="button" tabindex="0" class="term-trigger" data-term="bert">BERT</span>, shooting top performance to <strong>80.5</strong>. When teams added human baselines in 2019 (hovering around <strong>87</strong>), improved BERT descendants rapidly overtook humans on the public leaderboard. Rather than declaring reading solved, scientists invoked <span role="button" tabindex="0" class="term-trigger" data-term="clever-hans">Clever Hans</span> — the early-1900s Berlin horse that seemed to solve math while secretly reading involuntary trainer cues. Were networks truly comprehending sentences, or gaming accidental hints in the test?
      </p>
    </div>
    <div class="zh-main-prose">
      <p class="markable-p" data-sec="sec-1" tabindex="0">
        2018 年纽约大学学者 Sam Bowman 发布包含 9 项英语理解测试的基准集 <strong>GLUE</strong>，初衷是“让机器原形毕露”——当时最强神经网络最高只考出 <strong>69.0 分（勉强 D+）</strong>，印证了“统计模型离真实理解还远”。
      </p>
      <p class="markable-p" data-sec="sec-1" tabindex="0">
        然而短短半年后谷歌推出 <strong>BERT</strong>，分数跃升到 <strong>80.5</strong>，到 2019 年一众 BERT 变体直接超越约 <strong>87 分</strong> 的人类基线。但语言学家们没有因此欢呼，反而立刻用二十世纪初“<strong>聪明汉斯</strong>（看似会做算术、其实偷看提问者表情微动作的马）”敲响警钟：如此突飞猛进，究竟算理解语言，还是发现了考卷漏洞？
      </p>
    </div>
    <details class="editorial-fold">
      <summary>Self-Check (§1): Why did overtaking humans so quickly make linguists suspicious?</summary>
      <div class="fold-body" style="font-size:0.9rem; color:var(--ink-2);">Jumping from D+ to superhuman inside one year without architectural breakthroughs in world grounding looked uncannily like Clever Hans exploiting subtle dataset hints rather than genuine reasoning.</div>
    </details>
  </article>
  <aside class="margin-col" style="padding-top:34px;">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">§1 · 导读</span>GLUE 从 69 → 80.5 → 87+ 人类基准的戏剧性逆转，提出了全文核心悬念：<strong>高分是否等于理解？</strong> 还是像马一样捕捉了提问线索？
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag">Historical Check</span> Psychologist Oskar Pfungst disproved Clever Hans simply by putting blinders on the horse: once human cue-leaks vanished, accuracy dropped to chance.
    </p>
    <div class="inline-glossary-note" data-margin-glossary="sec-1" hidden></div>
  </aside>

  {build_plate_2_glue()}

  <!-- §2 -->
  <article id="sec-2" class="reading-sec prose-col">
    <h3>§2 · Writing Their Own Rules — Word Order &amp; Pretraining</h3>
    <div class="en-main-prose">
      <p class="markable-p" data-sec="sec-2" tabindex="0">
        Philosopher John Searle's <span role="button" tabindex="0" class="term-trigger" data-term="chinese-room">Chinese Room</span> asked whether blindly following flawless syntax rules amounts to understanding. Engineers first hit a humbler barrier: human prose is far too open-ended to hand-author every grammatical rule in code. Pre-2018 systems relied on static <span role="button" tabindex="0" class="term-trigger" data-term="embeddings">word embeddings</span> — numeric word dictionaries capturing broad similarity while ignoring where words sit inside a sentence.
      </p>
      <p class="markable-p" data-sec="sec-2" tabindex="0">
        Linguist <strong>Tal Linzen</strong> highlighted the fatal flaw: without word order, an embedding bag treats <em>"a man bit the dog"</em> and <em>"a dog bit the man"</em> as identical even though roles invert completely. Two-step <span role="button" tabindex="0" class="term-trigger" data-term="pretraining">pretraining + fine-tuning</span> broke through by letting neural networks predict missing words across billions of real sentences — forcing them to induce syntax on their own before specializing on GLUE tasks (as OpenAI's first <strong>GPT</strong> showed at <strong>72.8</strong>).
      </p>
    </div>
    <div class="zh-main-prose">
      <p class="markable-p" data-sec="sec-2" tabindex="0">
        哲学家 Searle 用“中文屋”争论“照规则查表算不算懂”，而工程师发现英语本就多变到根本无法人工写死所有规则。2018 年前的<strong>静态词向量</strong>像是一本“不看语序的词典”：词汇相似度算得准，一进长句就抓瞎。
      </p>
      <p class="markable-p" data-sec="sec-2" tabindex="0">
        语言学家 Tal Linzen 一针见血：若无语序，“人咬狗（a man bit the dog）”与“狗咬人（a dog bit the man）”词袋完全一致，含义却截然相反。<strong>先预训练、后微调</strong>解决了这个问题——让模型在几十亿句原文里做“猜词填空”，迫使它在无人工标注的情况下自学出主谓宾与句法结构。
      </p>
    </div>
    <details class="editorial-fold">
      <summary>Self-Check (§2): Why did Mimi's Random Word Scramble fail for the exact same reason embeddings failed?</summary>
      <div class="fold-body" style="font-size:0.9rem; color:var(--ink-2);">Both treat a sentence as an unordered collection of individual words, stripping away subject-verb-object positional relationships.</div>
    </details>
  </article>
  <aside class="margin-col" style="padding-top:34px;">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">§2 · 导读</span>静态词向量分不清“人咬狗”还是“狗咬人”；<strong>大规模预训练</strong>靠海量“猜词练习”让神经网络自主归纳出语法。
    </p>
    <p class="sidenote">
      <span class="sidenote-num">²</span> Try flipping the minimal pair inside <strong>Plate III</strong> directly below — watch how attention weights reassign who acted on whom.
    </p>
    <div class="inline-glossary-note" data-margin-glossary="sec-2" hidden></div>
  </aside>

  {build_plate_3_word_order()}

  <!-- §3 -->
  <article id="sec-3" class="reading-sec prose-col">
    <h3>§3 · A Powerful Recipe — BERT, Treelike Attention &amp; Masking</h3>
    <div class="en-main-prose">
      <p class="markable-p" data-sec="sec-3" tabindex="0">
        Think of <strong>BERT</strong> less as a single narrow program and more as a <strong>reusable pretraining recipe</strong> — like a prebaked pie crust researchers download and adapt to many tasks cleanly. As <strong>Omer Levy</strong> emphasized, BERT assembled three existing ingredients at scale: deep unsupervised pretraining, <strong>Jakob Uszkoreit's</strong> <span role="button" tabindex="0" class="term-trigger" data-term="transformer">Transformer</span>, and two-way <span role="button" tabindex="0" class="term-trigger" data-term="masked-lm">masked language modeling</span>.
      </p>
      <p class="markable-p" data-sec="sec-3" tabindex="0">
        Previous sequential networks crept strictly left-to-right one token at a time, losing long-distance context. Transformer self-attention processes every token in parallel, letting verbs connect directly to distant subjects and objects across stacked <span role="button" tabindex="0" class="term-trigger" data-term="treelike">treelike links</span> while ignoring filler words. Meanwhile, hiding roughly 15% of middle tokens (such as predicting <em>[born]</em> inside <em>"George Bush was [MASK] in Connecticut in 1946"</em>) forced BERT to read both left and right context simultaneously.
      </p>
    </div>
    <div class="zh-main-prose">
      <p class="markable-p" data-sec="sec-3" tabindex="0">
        正如学者 Omer Levy 所言，<strong>BERT</strong> 更像一套“现成的派皮通用配方”——它并非凭空发明全新积木，而是将三项已有的强力思路大尺度合体：① 深度预训练；② <strong>Transformer 架构</strong>；③ <strong>双向掩码语言模型（Masked LM）</strong>。
      </p>
      <p class="markable-p" data-sec="sec-3" tabindex="0">
        传统循环网络逐词左向右扫描，长句前面读过后面就忘；Transformer 通过并行自注意力，像“多层语法树”一样让动词直接牵手远处的真正主语与宾语。再配合“双向 Mad-Libs 完形填空”，挖掉句子中间大约 15% 的词，逼着模型同时从左、右两侧推理缺口。
      </p>
    </div>
    <details class="editorial-fold">
      <summary>Self-Check (§3): What are the 3 ingredients combined inside BERT's recipe?</summary>
      <div class="fold-body" style="font-size:0.9rem; color:var(--ink-2);">1) Deep pretraining across billions of tokens, 2) Parallel Transformer self-attention forming treelike links, and 3) Bidirectional Mad-Libs masked prediction.</div>
    </details>
  </article>
  <aside class="margin-col" style="padding-top:34px;">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">§3 · 导读</span><strong>Transformer 并行注意 + 双向挖空猜词</strong>：不再逐字遗忘，能够同时借助左边与右边的语境锁定中间空缺的精准词义。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag">Trivia</span> All eight Google authors on <em>Attention Is All You Need</em> (2017) later left to co-found or lead major AI labs (Cohere, Character.AI, Adept, Essential AI).
    </p>
    <div class="inline-glossary-note" data-margin-glossary="sec-3" hidden></div>
  </aside>

  {build_plate_4_bert_recipe()}

  <!-- §4 & §5 -->
  <article id="sec-4" class="reading-sec prose-col">
    <h3>§4 · Refining the Recipe vs. The Deeper Scientific Puzzle</h3>
    <div class="en-main-prose">
      <p class="markable-p" data-sec="sec-4" tabindex="0">
        Through 2019, research groups traded GLUE's top rank almost weekly using tuned BERT descendants like <span role="button" tabindex="0" class="term-trigger" data-term="roberta">RoBERTa</span> (led by Meta's <strong>Myle Ott</strong> — scaling data tenfold and training longer cleanly) and shared-parameter <strong>ALBERT</strong>. Yet Tal Linzen urged caution: tweaking training schedules to squeeze higher benchmark accuracy resembles perfecting a pie-baking crust. It verifies that more data and compute win leaderboards, <span role="button" tabindex="0" class="term-trigger" data-term="linzen">not whether the model answers right for the right reasons</span>.
      </p>
    </div>
    <div class="zh-main-prose">
      <p class="markable-p" data-sec="sec-4" tabindex="0">
        2019 年各大机构用 <strong>RoBERTa</strong>（扩大十倍语料与训练时长）与 <strong>ALBERT</strong> 轮流占领排行榜首。但 Tal Linzen 冷静泼冷水：反复调整超参数冲榜，就像是改良“烤派手艺”，只能证明堆更多算力和数据能刷高分，却并未解答<strong>模型究竟是因为看懂逻辑而答对，还是靠投机取巧</strong>。
      </p>
    </div>
  </article>
  <aside class="margin-col" style="padding-top:34px;">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">§4 · 导读</span>工程上刷榜提升 2 分，不等于科学上搞懂了理解机制——当分数成了直接追逐的目标，模型就会竭力迎合试卷偏见（Goodhart 定律）。
    </p>
    <div class="inline-glossary-note" data-margin-glossary="sec-4" hidden></div>
  </aside>

  <article id="sec-5" class="reading-sec prose-col">
    <h3>§5 · Clever but Not Smart — When Scrubbing <code>"not"</code> Collapses BERT</h3>
    <div class="en-main-prose">
      <p class="markable-p" data-sec="sec-5" tabindex="0">
        Investigators soon caught BERT playing Clever Hans on an argument-reasoning benchmark. Untrained humans scored <strong>80</strong> and fine-tuned BERT scored <strong>77</strong> — until scientists probed what signal drove its predictions. A simple <span role="button" tabindex="0" class="term-trigger" data-term="spurious">spurious heuristic</span> — picking whichever candidate warrant contained the accidental word <code>"not"</code> — succeeded <strong>61% of the time alone</strong>. Once researchers scrubbed those cue giveaways from the dataset cleanly, human accuracy held steady at 80 while <strong>BERT plunged 24 points from 77 down to 53</strong> (virtually random 50% coin-flip guessing).
      </p>
      <p class="markable-p" data-sec="sec-5" tabindex="0">
        Diagnostic benchmarks like Tal Linzen's <span role="button" tabindex="0" class="term-trigger" data-term="hans">HANS</span> and <strong>Yejin Choi's</strong> <span role="button" tabindex="0" class="term-trigger" data-term="adv-filter">adversarial filtering</span> consistently confirm the pattern: stripping predictable dataset clues devastates statistical shortcuts while leaving genuine human understanding intact. As <strong>Anna Rogers</strong> and Sam Bowman noted when designing the tougher <span role="button" tabindex="0" class="term-trigger" data-term="superglue">SuperGLUE</span> test, leaderboard fluency captures adaptation to one narrow test distribution — sharpening Week 12's core philosophical prompt: <em>what does it truly mean to understand something?</em>
      </p>
    </div>
    <div class="zh-main-prose">
      <p class="markable-p" data-sec="sec-5" tabindex="0">
        语言学家很快抓住确凿证据：在一项论证推理测验中人类拿 <strong>80 分</strong>、微调 BERT 拿 <strong>77 分</strong>，但研究者拆解模型注意焦点后发现，只靠死盯题目里的偶然提示词 <code>"not"</code> 就能蒙对 <strong>61%</strong>！把这类表面线索从数据集中干净清洗掉之后，人类依然拿 80 分，<strong>BERT 却从 77 分瞬间跌落 24 分至 53 分</strong>（和盲猜 50% 没两样）。
      </p>
      <p class="markable-p" data-sec="sec-5" tabindex="0">
        随后的 <strong>HANS</strong> 对抗诊断集、Yejin Choi 团队的<strong>对抗过滤（Adversarial Filtering）</strong>以及 Bowman 打造的更难基准 <strong>SuperGLUE</strong> 反复揭示同一个现实：在单一数据集表现出色并不等于拥有跨场景理解力。这也正是本周你要回答的终极追问——<strong>到底什么才算“真正理解”？</strong>
      </p>
    </div>
    <details class="editorial-fold">
      <summary>Self-Check (§5): What separates Clever Hans accuracy from true comprehension?</summary>
      <div class="fold-body" style="font-size:0.9rem; color:var(--ink-2);">True comprehension survives when accidental wording shortcuts are scrubbed and agent-patient roles reverse cleanly — instead of collapsing toward 50% coin-flip guessing.</div>
    </details>
  </article>
  <aside class="margin-col" style="padding-top:34px;">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">§5 · 关键实验</span>洗掉题干中偶然出现的 <code>"not"</code> 提示后，BERT 从 <strong>77 → 53</strong>（退回抛硬币水平）。这证明：仅靠数据集分布捷径，不堪一击。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag">Interactive Slope</span> Drag the scrubber in <strong>Plate V</strong> below from <code>0%</code> to <code>100%</code> to watch BERT's 24-point collapse against flat human performance.
    </p>
    <div class="inline-glossary-note" data-margin-glossary="sec-5" hidden></div>
  </aside>

  {build_plate_5_slopegraph()}
</section>
""".strip()


def build_part_3_modern_llms() -> str:
    return f"""
<section id="part-3-modern-llms" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral">Part III · Beyond Week 12</span>
    <h2>Modern LLM Foundations: From BERT to ChatGPT, Claude &amp; Gemini</h2>
    <div class="en-main-prose">
      <p>
        Modern frontier language models build directly on the pillars from §1–§5. Instead of splitting text strictly on spaces like Mimi's sketches, today's pipelines begin with <strong>Byte-Pair Encoding (BPE)</strong> — chopping rare strings into common subword integer chunks (<code>"strawberry" → ["str", "aw", "berry"]</code>) — then projecting every token ID into geometric <strong>vector embeddings</strong> (<code>king − man + woman ≈ queen</code>).
      </p>
      <p>
        Whereas BERT is an <strong>Encoder</strong> using bidirectional attention to fill in <code>[MASK]</code> blanks, generative assistants like GPT, Claude, and Gemini are <strong>Decoders</strong> applying a causal staircase mask so tokens generate cleanly left-to-right. Three training phases — trillions of <strong>Pretraining</strong> tokens, helpful <strong>SFT</strong> Q&amp;A examples, and <strong>RLHF</strong> preference tuning — turn raw autocomplete into reasoning partners. Yet because the core engine predicts linguistic plausibility rather than ground truth, ungrounded models still hallucinate — the direct modern echo of Clever Hans unless verified against files, search, or running tests.
      </p>
    </div>
    <div class="zh-main-prose">
      <p>
        今天 ChatGPT、Claude 与 Gemini 的底层骨架正是第 12 周概念的全面放大：首先用 <strong>BPE 子词分词</strong>把文字拆成常用片段编号（如 <code>"strawberry"</code> 变成 3 个整数 ID，而非字母列表，这也是为何早年大模型不会数几个 r），再映射成具有语义方向的几何向量空间。
      </p>
      <p>
        BERT 属于左右双向通看的<strong>编码器（Encoder）</strong>，而对话大模型采用遮挡未来词、从左往右逐词生成的<strong>解码器（Decoder）</strong>，经过<strong>海量预训练 → 监督微调（SFT）→ 人类偏好对齐（RLHF）</strong>三步蜕变为智能助手。正因其底层仍是“概率预测下一个最像真的词”，脱离外部工具核查时仍会自信“幻觉”，宛如现代版的聪明汉斯。
      </p>
    </div>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">III · 现代大模型</span><code>"strawberry"</code> 数不对字母，是因为分词器送进神经网络的是 3 个子词 ID 而非 10 个单独字母。Decoder 加 SFT/RLHF 造就了现代对话能力，仍需工具校验防幻觉。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag">6-Year Scale</span> BERT (2018) had a <code>512</code>-token window (~1 page); modern decoders attend across <code>1,000,000+</code> tokens using KV caching.
    </p>
  </div>

  {build_plate_6_modern_llm()}
</section>
""".strip()


def build_part_4_code_and_ml5() -> str:
    return f"""
<section id="part-4-code-and-ml5" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral">Part IV · Watch &amp; Class Code (~10 min)</span>
    <h2>p5.js Sketches, Teachable Machine &amp; Official Resources</h2>
    <div class="en-main-prose">
      <p>
        Watch Coding Train's <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Teachable Machine: Image Classification ↗</a> and inspect all four class text sketches alongside <a href="https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md" target="_blank" rel="noopener noreferrer"><code>05_text.md</code> ↗</a>. Notice how <code>p5.js 2.x</code> replaces legacy <code>preload()</code> with clean <code>await</code> calls inside <code>async function setup()</code>.
      </p>
    </div>
    <div class="zh-main-prose">
      <p>
        配合观看 Coding Train 图像分类教程（导出 <code>model.json</code> 后在 <code>async setup()</code> 中用 <code>await ml5.imageClassifier()</code> 加载并通过 <code>classifyStart()</code> 持续识别摄像头画面），并浏览下方本周全部 16 项官方课堂代码与扩展链接。
      </p>
    </div>

    <table class="manifest-index" aria-label="Complete Official Week 12 Resources">
      <thead><tr><th>Category</th><th>Class Links &amp; References</th></tr></thead>
      <tbody>
        <tr>
          <td class="step-num">p5.js Text</td>
          <td>
            <a href="https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z" target="_blank" rel="noopener noreferrer">Display Strings (<code>Bx95ZWp2z</code>) ↗</a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Scramble (<code>cgHx2OeKd</code>) ↗</a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU" target="_blank" rel="noopener noreferrer">Count Words (<code>-mE9aOLiU</code>) ↗</a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer">Word Chain (<code>gqA1THrae</code>) ↗</a>
          </td>
        </tr>
        <tr>
          <td class="step-num">Docs &amp; Data</td>
          <td>
            <a href="https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md" target="_blank" rel="noopener noreferrer"><code>05_text.md</code> ↗</a> ·
            <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String" target="_blank" rel="noopener noreferrer">MDN String ↗</a> ·
            <a href="https://regex101.com/substitution" target="_blank" rel="noopener noreferrer">Regex Builder ↗</a> ·
            <a href="https://drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m?usp=sharing" target="_blank" rel="noopener noreferrer">Text Samples Drive ↗</a>
          </td>
        </tr>
        <tr>
          <td class="step-num">ml5 &amp; Watch</td>
          <td>
            <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Teachable Machine Video ↗</a> ·
            <a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">ml5 Examples ↗</a> ·
            <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer">ml5-next-gen Docs ↗</a> ·
            <a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer">What is a transformer? ↗</a>
          </td>
        </tr>
        <tr>
          <td class="step-num">Submit &amp; Do</td>
          <td>
            <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">Shared Quanta Google Doc ↗</a> ·
            <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">NYU Worksheet Doc ↗</a> ·
            <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 Wiki ↗</a> ·
            <a href="{LIVE_BASE}/studio.html">Interactive Webcam Studio</a>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">IV · 代码与资源</span>保留了完整 16 项原作业官方资源：四个 p5.js 文本草稿、MDN String/Regex 文档、语料库、Teachable Machine 视频与交作业 Wiki。
    </p>
  </div>

  {build_plate_7_ml5_timeline()}
</section>
""".strip()


def build_part_5_homework_appendix() -> str:
    return """
<section id="part-5-homework-notes" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral">Part V · Quiet Homework Sheet &amp; Exporter</span>
    <h2>Assemble &amp; Submit Your Week 12 Notes</h2>
    <p class="en-main-prose">
      Everything you marked in Part II already feeds into this appendix. Open the fold below when you are ready to draft your response, auto-fill a starter outline, collect Final Project ingredients, or copy your Markdown &amp; Wiki line.
    </p>
    <p class="zh-main-prose">
      你在精读正文点击标记的 <code>✓</code> 与 <code>?</code> 已自动填入下方折叠作业表。准备整理输出时再展开，一键生成完整博客草稿与课程 Wiki 链接，日常阅读时保持收起不占视线。
    </p>

    <details id="hw-drawer" class="editorial-fold">
      <summary>Open 5-Step Homework Draft &amp; Wiki Exporter (<span id="hw-overall-pill" class="metric">0 / 5 done · 0%</span>)</summary>
      <div class="fold-body">
        <div class="hw-progress-inline" aria-live="polite">
          <div class="hw-progress-top">
            <strong>Completion</strong>
            <span id="hw-action-status" style="color:var(--accent);"></span>
          </div>
          <div class="hw-progress-track"><div id="hw-progress-fill" class="hw-progress-fill"></div></div>
        </div>

        <div class="plate-controls" style="margin-bottom:14px;">
          <button type="button" id="hw-autofill-btn" class="plate-btn" aria-pressed="true">Auto-Fill Concise Draft</button>
          <button type="button" id="hw-reset-btn" class="plate-btn">Reset</button>
        </div>

        <div id="step-1" style="margin-bottom:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
            <strong style="font-size:0.88rem;">Step 1 · Random Scramble Theory</strong>
            <span class="hw-step-badge" data-step-badge="1">To Do</span>
          </div>
          <div class="plate-controls" style="margin-bottom:6px;">
            <button type="button" class="plate-btn" data-theory-id="markov-1">Markov Pairs</button>
            <button type="button" class="plate-btn" data-theory-id="window-2">2-Word + Punct</button>
            <button type="button" class="plate-btn" data-theory-id="syntax-role">Grammar Roles</button>
          </div>
          <textarea id="hw-theory-input" rows="2" placeholder="How to improve Random Word Scramble..."></textarea>
        </div>

        <div id="step-2" style="margin-bottom:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
            <strong style="font-size:0.88rem;">Step 2 · 1 ✓ Understand, 1 ? Question &amp; Meaning</strong>
            <span class="hw-step-badge" data-step-badge="2">To Do</span>
          </div>
          <div class="hw-form-grid">
            <label class="field">✓ 1 Thing I Understand
              <textarea id="hw-understand-input" rows="2" placeholder="Tap any §1–§5 paragraph above or type here..."></textarea>
            </label>
            <label class="field">? 1 Thing I Don't Understand
              <textarea id="hw-question-input" rows="2" placeholder="Tap any §1–§5 paragraph above or ask a question..."></textarea>
            </label>
          </div>
          <div class="plate-controls" style="margin-bottom:6px;">
            <button type="button" class="plate-btn" data-understanding-id="causal-test">Angle: Resists Cue Scrub</button>
            <button type="button" class="plate-btn" data-understanding-id="generalize">Angle: Generalizes</button>
            <button type="button" class="plate-btn" data-understanding-id="grounding">Angle: Form → Meaning</button>
          </div>
          <textarea id="hw-meaning-input" rows="2" placeholder="What does it mean to understand something?"></textarea>
          <label class="hw-check-row"><input type="checkbox" id="hw-gdoc-check"><span>Highlighted 1 ✓ and 1 ? in the shared NYU Google Doc.</span></label>
        </div>

        <div id="step-3" style="margin-bottom:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
            <strong style="font-size:0.88rem;">Step 3 · Teachable Machine + ml5.js</strong>
            <span class="hw-step-badge" data-step-badge="3">To Do</span>
          </div>
          <textarea id="hw-ml5-input" rows="2" placeholder="Key takeaway on model.json + ml5.imageClassifier..."></textarea>
          <label class="hw-check-row"><input type="checkbox" id="hw-ml5-check"><span>Watched Coding Train Teachable Machine video.</span></label>
        </div>

        <div id="step-4" style="margin-bottom:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
            <strong style="font-size:0.88rem;">Step 4 · Worksheet &amp; Final Project Seeds</strong>
            <span class="hw-step-badge" data-step-badge="4">To Do</span>
          </div>
          <textarea id="hw-worksheet-input" rows="2" placeholder="Worksheet notes..."></textarea>
          <div class="plate-controls" style="margin:6px 0;">
            <button type="button" class="plate-btn" data-code-seed="week9-pixel-studio (RGBA grids)">+ Week 9 Pixel</button>
            <button type="button" class="plate-btn" data-code-seed="week10-sound-studio (p5.sound + FFT)">+ Week 10 Sound</button>
            <button type="button" class="plate-btn" data-code-seed="week11-sound-lab (Markov composition)">+ Week 11 Markov</button>
            <button type="button" class="plate-btn" data-code-seed="cgHx2OeKd + gqA1THrae + ml5.imageClassifier">+ Week 12 Text &amp; ml5</button>
          </div>
          <div class="hw-form-grid">
            <label class="field">Questions <input id="hw-fp-questions" type="text"></label>
            <label class="field">Code Samples <input id="hw-fp-code" type="text"></label>
            <label class="field">Images <input id="hw-fp-images" type="text"></label>
            <label class="field">Sounds <input id="hw-fp-sounds" type="text"></label>
            <label class="field">Colors <input id="hw-fp-colors" type="text" placeholder="#0f1012, #5fb8a6, #d8a35a"></label>
            <label class="field">Text Corpora <input id="hw-fp-text" type="text"></label>
          </div>
          <div id="hw-color-swatches" class="hw-swatches"></div>
          <label class="hw-check-row"><input type="checkbox" id="hw-worksheet-check"><span>Completed NYU Worksheet copy.</span></label>
        </div>

        <div id="step-5">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
            <strong style="font-size:0.88rem;">Step 5 · Export Post &amp; Wiki Link</strong>
            <span class="hw-step-badge" data-step-badge="5">To Do</span>
          </div>
          <div class="hw-form-grid">
            <label class="field">Your Name <input id="hw-student-name" type="text" placeholder="Your Name"></label>
            <label class="field">Post Title <input id="hw-post-title" type="text" placeholder="Week 12 Reflection"></label>
            <label class="field" style="grid-column:1 / -1;">Published Post URL <input id="hw-blog-url" type="url" placeholder="https://docs.google.com/..."></label>
          </div>
          <div id="hw-wiki-preview" class="hw-wiki-box">Your Name -- [Week 12](https://link-to-your-blog-post)</div>
          <textarea id="hw-blog-preview" rows="8" readonly aria-label="Assembled Markdown Post"></textarea>
          <div class="plate-controls" style="margin-top:8px;">
            <button type="button" id="hw-copy-blog-btn" class="plate-btn" aria-pressed="true">Copy Complete Post</button>
            <button type="button" id="hw-copy-wiki-btn" class="plate-btn">Copy Wiki Line</button>
            <button type="button" id="hw-download-md-btn" class="plate-btn">Download .md</button>
            <button type="button" id="hw-share-btn" class="plate-btn">Share</button>
          </div>
          <label class="hw-check-row"><input type="checkbox" id="hw-wiki-check"><span>Posted link on Homework-Mimi-04 Wiki.</span></label>
        </div>
      </div>
    </details>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">V · 作业表单</span>默认收起不打扰精读；点开后会自动接收上方高亮段落，并支持一键生成提交行。
    </p>
  </div>
</section>
""".strip()


def build_colophon() -> str:
    return f"""
<footer id="part-6-manifest" class="tufte-row colophon">
  <div class="prose-col">
    <span class="part-numeral">Part VI · Colophon &amp; Sealed Artifacts</span>
    <p>
      <strong>Single-HTML Source of Truth:</strong> Zero external scripts or stylesheets; works identically at the live front page (<a href="{LIVE_BASE}/">{LIVE_BASE}/</a>), directly as <code>week12-studio.html</code>, and offline via AirDrop (<code>file://</code>).
    </p>
    <p>
      <strong>Companion Formats:</strong>
      <a href="{LIVE_BASE}/portal/">Multi-Page Zensical Portal (<code>/portal/</code>)</a> ·
      <a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub">Readest EPUB3</a> ·
      <a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf">Typst PDF</a> ·
      <a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg">Anki FSRS-6 (24 cards)</a> ·
      <a href="{LIVE_BASE}/studio.html">p5/ml5 Webcam Studio</a> ·
      <a href="{LIVE_BASE}/MANIFEST.json">Sealed <code>MANIFEST.json</code></a>
    </p>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">VI · 版权与版本</span>单文件版零外链依赖，可与多页检索版 <code>/portal/</code>、EPUB3 电子书及 Anki 卡片库互为补充。
    </p>
    <p class="sidenote">
      Design philosophy: Tufte asymmetric margin notes + Distill.pub explorable SVG plates + Obsidian Darkroom &amp; Warm Paper book contrast.
    </p>
  </div>
</footer>
""".strip()


def build_controller_js() -> str:
    return r"""
(function () {
  "use strict";

  const THEME_KEY = "week12-text-studio:theme:v1";
  const LANG_KEY = "week12-text-studio:lang-mode:v1";

  const MARGIN_GLOSSARY = {
    glue: "GLUE (2018): 9-task English reading comprehension benchmark created by NYU linguist Sam Bowman.",
    bert: "BERT (Oct 2018): Google's bidirectional Transformer encoder recipe raising GLUE from 69.0 to 80.5.",
    "clever-hans": "Clever Hans: Berlin horse that faked math by reading involuntary human posture micro-cues.",
    "chinese-room": "Chinese Room: John Searle's thought experiment contrasting syntactic symbol rules with real understanding.",
    embeddings: "Word Embeddings: Static vector word dictionaries blind to sentence-level word order.",
    pretraining: "Pretraining & Fine-Tuning: Self-supervised word prediction across billions of words before task specialization.",
    transformer: "Transformer (2017): Jakob Uszkoreit's non-sequential architecture processing all words via parallel self-attention.",
    treelike: "Treelike Attention: Stacked attention heads linking verbs directly to distant subjects and objects.",
    "masked-lm": "Masked LM: Bidirectional Mad-Libs prediction hiding ~15% of words and reading both left and right context.",
    roberta: "RoBERTa & ALBERT: Scaled/refined BERT variants trading #1 GLUE rankings in 2019.",
    linzen: "Tal Linzen: Distinguishes benchmark scaling tricks from scientifically testing syntactic understanding.",
    spurious: "Spurious Cues: Accidental dataset patterns (like picking warrants containing 'not' for 61% accuracy).",
    hans: "HANS: Diagnostic NLI suite designed by Tal Linzen's group to punish shallow word-overlap heuristics.",
    "adv-filter": "Adversarial Filtering (Yejin Choi): Scrubbing predictable surface patterns while preserving human solvability.",
    superglue: "SuperGLUE (2019): Harder follow-up comprehension suite built after BERT beat GLUE human baselines.",
  };

  function setTheme(theme) {
    const valid = theme === "paper" ? "paper" : "dark";
    document.documentElement.dataset.theme = valid;
    document.querySelectorAll("[data-theme-btn]").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.themeBtn === valid));
    });
    try { window.localStorage.setItem(THEME_KEY, valid); } catch (_e) {}
  }

  function setLangMode(mode) {
    const valid = mode === "en" || mode === "zh" || mode === "both" ? mode : "both";
    document.documentElement.dataset.langMode = valid;
    document.querySelectorAll("[data-lang-btn]").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.langBtn === valid));
    });
    try { window.localStorage.setItem(LANG_KEY, valid); } catch (_e) {}
  }

  function renderPlateScramble() {
    const core = window.Week12Core;
    const corpora = window.__W12_CORPORA__ || {};
    if (!core) return;
    const corpusEl = document.getElementById("lab-corpus-select");
    const orderEl = document.getElementById("lab-markov-order");
    const seedEl = document.getElementById("lab-seed-input");
    const scrambleOut = document.getElementById("lab-scramble-out");
    const markovOut = document.getElementById("lab-markov-out");
    const topOut = document.getElementById("lab-top-words");
    if (!corpusEl || !orderEl || !seedEl || !scrambleOut || !markovOut) return;

    const text = corpora[corpusEl.value] || corpora.virgeon || "";
    const order = Number(orderEl.value) === 2 ? 2 : 1;
    const seed = Number(seedEl.value) || 42;
    const scrambled = core.scrambleWords(text, { length: 22, seed });
    const chain = core.buildMarkovChain(text, { order });
    const markov = core.generateMarkov(chain, { length: 22, seed });
    const freqs = core.sortedWordFrequencies(text).slice(0, 7);

    scrambleOut.textContent = scrambled.join(" ");
    markovOut.textContent = markov.join(" ");
    if (topOut) {
      topOut.innerHTML = "<strong>Most frequent corpus tokens:</strong> " + freqs.map((e) => `<code>${e.word} (${e.count})</code>`).join(" ");
    }
  }

  function renderPlateWordOrder(sentence) {
    const core = window.Week12Core;
    if (!core) return;
    const res = core.computeSyntaxAttention(sentence);
    const tokIds = ["tok-0", "tok-1", "tok-2", "tok-3", "tok-4"];
    res.tokens.forEach((tok, idx) => {
      const el = document.getElementById(tokIds[idx]);
      if (el) el.textContent = tok;
    });
    const subjPct = Math.round(res.subjectWeight * 100);
    const objPct = Math.round(res.objectWeight * 100);
    const subjName = res.subject ? res.subject.token : "man";
    const objName = res.object ? res.object.token : "dog";

    const subjLabel = document.getElementById("arc-subj-label");
    const objLabel = document.getElementById("arc-obj-label");
    const subjArc = document.getElementById("arc-subj");
    const objArc = document.getElementById("arc-obj");
    const svgSum = document.getElementById("svg-attn-summary");
    const capNote = document.getElementById("lab-attn-note");

    if (subjLabel) subjLabel.textContent = `subject (${subjName}): ${subjPct}%`;
    if (objLabel) objLabel.textContent = `object (${objName}): ${objPct}%`;
    if (subjArc) subjArc.setAttribute("stroke-width", String((1.8 + res.subjectWeight * 4.2).toFixed(1)));
    if (objArc) objArc.setAttribute("stroke-width", String((1.4 + res.objectWeight * 4.2).toFixed(1)));
    if (svgSum) svgSum.textContent = `Subject = ${subjName} · Verb = ${res.verbToken || "bit"} · Object = ${objName}`;
    if (capNote) capNote.textContent = `Verb "${res.verbToken || "bit"}" -> Subject "${subjName}" (${subjPct}%) vs. Object "${objName}" (${objPct}%).`;
  }

  function renderPlateSlope(pctValue) {
    const core = window.Week12Core;
    if (!core) return;
    const res = core.simulateCueScrub(Number(pctValue));
    const pctEl = document.getElementById("lab-cue-pct");
    const axisEl = document.getElementById("slope-right-axis");
    const lineEl = document.getElementById("slope-bert-line");
    const dotEl = document.getElementById("slope-bert-dot");
    const labelEl = document.getElementById("slope-bert-right-label");
    const calloutEl = document.getElementById("slope-callout");

    const yPos = 200 - (res.bertScore - 50) * 5;
    const delta = (res.bertScore - 77).toFixed(1);
    if (pctEl) pctEl.textContent = `${res.scrubPercent}%`;
    if (axisEl) axisEl.textContent = res.scrubPercent === 0 ? "WITH CUES (0% SCRUBBED)" : `${res.scrubPercent}% CUES SCRUBBED`;
    if (lineEl) lineEl.setAttribute("y2", String(yPos.toFixed(1)));
    if (dotEl) dotEl.setAttribute("cy", String(yPos.toFixed(1)));
    if (labelEl) {
      labelEl.setAttribute("y", String((yPos + 4).toFixed(1)));
      labelEl.textContent = `${res.bertScore.toFixed(1)} · BERT (${delta})`;
    }
    if (calloutEl) {
      calloutEl.textContent = res.scrubPercent === 0
        ? "Surface 'not' cue intact — BERT appears near human"
        : `Clever Hans Drop: ${delta} pts toward coin-flip baseline`;
    }
  }

  function renderPlateBpe(raw) {
    const core = window.Week12Core;
    if (!core) return;
    const tokensEl = document.getElementById("lab-bpe-tokens");
    const sumEl = document.getElementById("lab-bpe-summary");
    if (!tokensEl || !sumEl) return;
    const res = core.bpeToyTokenize(String(raw || ""));
    tokensEl.innerHTML = "";
    res.tokens.forEach((tok, idx) => {
      const unit = document.createElement("span");
      unit.className = "token-unit";
      unit.innerHTML = `<strong>${tok.replace(/</g, "&lt;")}</strong><span>id ${res.ids[idx]}</span>`;
      tokensEl.appendChild(unit);
    });
    sumEl.textContent = `${res.charCount} chars -> ${res.tokenCount} subwords [${res.ids.join(", ")}]`;
  }

  function initTapToMarkMarginalia() {
    let selectedP = null;
    const bar = document.getElementById("mark-floating-bar");
    const uBtn = document.getElementById("bar-mark-understand");
    const qBtn = document.getElementById("bar-mark-question");
    const cBtn = document.getElementById("bar-mark-clear");
    if (!bar) return;

    function clearSelection() {
      if (selectedP) selectedP.removeAttribute("data-selected");
      selectedP = null;
      bar.hidden = true;
    }

    document.querySelectorAll(".markable-p").forEach((p) => {
      p.addEventListener("click", (evt) => {
        if (evt.target && evt.target.closest("button, a")) return;
        if (selectedP === p) {
          clearSelection();
          return;
        }
        if (selectedP) selectedP.removeAttribute("data-selected");
        selectedP = p;
        p.dataset.selected = "true";
        bar.hidden = false;
      });
    });

    function applyMark(kind) {
      if (!selectedP) return;
      selectedP.dataset.markKind = kind;
      const text = selectedP.innerText.replace(/\s+/g, " ").trim();
      const targetId = kind === "understand" ? "hw-understand-input" : "hw-question-input";
      const target = document.getElementById(targetId);
      if (target) {
        target.value = kind === "understand" ? text : `Question on ${selectedP.dataset.sec || "reading"}: ${text}`;
        target.dispatchEvent(new Event("input", { bubbles: true }));
      }
      clearSelection();
    }

    uBtn?.addEventListener("click", () => applyMark("understand"));
    qBtn?.addEventListener("click", () => applyMark("question"));
    cBtn?.addEventListener("click", () => {
      if (selectedP) selectedP.removeAttribute("data-mark-kind");
      clearSelection();
    });
  }

  function initProgressHairline() {
    const bar = document.getElementById("read-progress-bar");
    if (!bar) return;
    const update = () => {
      const h = document.documentElement;
      const max = Math.max(1, h.scrollHeight - window.innerHeight);
      const pct = Math.min(100, Math.max(0, (window.scrollY / max) * 100));
      bar.style.width = `${pct.toFixed(1)}%`;
    };
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  window.addEventListener("DOMContentLoaded", () => {
    try {
      const t = window.localStorage.getItem(THEME_KEY);
      if (t) setTheme(t);
      const l = window.localStorage.getItem(LANG_KEY);
      if (l) setLangMode(l);
    } catch (_e) {}

    document.querySelectorAll("[data-theme-btn]").forEach((b) => {
      b.addEventListener("click", () => setTheme(b.dataset.themeBtn));
    });
    document.querySelectorAll("[data-lang-btn]").forEach((b) => {
      b.addEventListener("click", () => setLangMode(b.dataset.langBtn));
    });

    // Glossary term inline margin reveal
    document.querySelectorAll(".term-trigger").forEach((btn) => {
      const toggleTerm = (evt) => {
        evt.stopPropagation();
        const art = btn.closest("article");
        const secId = art ? art.id : "";
        const box = secId ? document.querySelector(`[data-margin-glossary="${secId}"]`) : null;
        if (!box) return;
        const term = btn.dataset.term;
        if (!box.hidden && box.dataset.activeTerm === term) {
          box.hidden = true;
          box.dataset.activeTerm = "";
          return;
        }
        box.dataset.activeTerm = term;
        box.textContent = MARGIN_GLOSSARY[term] || "";
        box.hidden = !box.textContent;
      };
      btn.addEventListener("click", toggleTerm);
      btn.addEventListener("keydown", (evt) => {
        if (evt.key === "Enter" || evt.key === " ") {
          evt.preventDefault();
          toggleTerm(evt);
        }
      });
    });

    // Plate I
    document.getElementById("lab-corpus-select")?.addEventListener("change", renderPlateScramble);
    document.getElementById("lab-run-markov-btn")?.addEventListener("click", () => {
      const seedEl = document.getElementById("lab-seed-input");
      if (seedEl) seedEl.value = String((Number(seedEl.value) || 42) + 7);
      renderPlateScramble();
    });
    document.querySelectorAll("[data-markov-order-btn]").forEach((b) => {
      b.addEventListener("click", () => {
        document.querySelectorAll("[data-markov-order-btn]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        const ord = document.getElementById("lab-markov-order");
        if (ord) ord.value = b.dataset.markovOrderBtn;
        renderPlateScramble();
      });
    });
    renderPlateScramble();

    // Plate III
    document.querySelectorAll("[data-attn-sentence]").forEach((b) => {
      b.addEventListener("click", () => {
        document.querySelectorAll("[data-attn-sentence]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        renderPlateWordOrder(b.dataset.attnSentence);
      });
    });
    renderPlateWordOrder("a man bit the dog");

    // Plate V
    const slider = document.getElementById("lab-cue-slider");
    slider?.addEventListener("input", () => renderPlateSlope(slider.value));
    renderPlateSlope(slider ? slider.value : 100);

    // Plate VI
    const bpeInput = document.getElementById("lab-bpe-input");
    bpeInput?.addEventListener("input", () => renderPlateBpe(bpeInput.value));
    document.querySelectorAll("[data-bpe-preset]").forEach((b) => {
      b.addEventListener("click", () => {
        if (bpeInput) bpeInput.value = b.dataset.bpePreset;
        renderPlateBpe(b.dataset.bpePreset);
      });
    });
    renderPlateBpe(bpeInput ? bpeInput.value : "strawberry");

    initTapToMarkMarginalia();
    initProgressHairline();
  });
})();
""".strip()


def build_master_html() -> Path:
    corpora_json = build_corpora_json()
    css = build_css()
    icon_uri = encode_svg_data_uri(ROOT_DIR / "icons" / "icon.svg")
    core_js = safe_inline_js((ROOT_DIR / "text-core.js").read_text(encoding="utf-8"))
    hw_js = safe_inline_js((ROOT_DIR / "homework-app.js").read_text(encoding="utf-8"))
    controller_js = safe_inline_js(build_controller_js())

    html_doc = f"""<!DOCTYPE html>
<html lang="en" data-ssot="true" data-portable="true" data-manifest-doc="true" data-philosophy="tufte-distill-explorable" data-theme="dark" data-lang-mode="both">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="color-scheme" content="dark light">
  <meta name="theme-color" content="#0f1012">
  <link rel="icon" type="image/svg+xml" href="{icon_uri}">
  <title>Do Machines Understand Language? — Week 12 Explorable Reading Manifest</title>
  <style>
{css}
  </style>
</head>
<body>
  <a class="skip-link" href="#part-2-main-reading">Skip to Main Reading (§1–§5)</a>
  {build_masthead()}

  <main class="pub-container">
    {build_opening_spread()}
    {build_part_1_before_reading()}
    {build_part_2_main_reading()}
    {build_part_3_modern_llms()}
    {build_part_4_code_and_ml5()}
    {build_part_5_homework_appendix()}
    {build_colophon()}
  </main>

  <div id="mark-floating-bar" class="mark-floating-bar" role="toolbar" aria-label="Mark paragraph for homework" hidden>
    <button type="button" id="bar-mark-understand" class="bar-btn is-understand">✓ Understand</button>
    <button type="button" id="bar-mark-question" class="bar-btn is-question">? Question</button>
    <button type="button" id="bar-mark-clear" class="bar-btn">Clear</button>
  </div>

  <script>window.__W12_CORPORA__ = {corpora_json};</script>
  <script>
{core_js}
  </script>
  <script>
{hw_js}
  </script>
  <script>
{controller_js}
  </script>
</body>
</html>
"""
    out_path = ROOT_DIR / "week12-studio.html"
    out_path.write_text(html_doc, encoding="utf-8")
    dist_dir = ROOT_DIR / "dist"
    if dist_dir.is_dir():
        (dist_dir / "week12-studio.html").write_text(html_doc, encoding="utf-8")
        (dist_dir / "index.html").write_text(html_doc, encoding="utf-8")
    return out_path


def seal_master_manifest(ssot_path: Path) -> Path:
    deliverable_specs: list[tuple[str, str, str, str]] = [
        ("week12-studio-ssot", "Single-HTML Tufte + Distill.pub Front Page Manifest", "week12-studio.html", "html"),
        ("zensical-portal-home", "Multi-Page Zensical Portal Entry (/portal/)", "portal/index.md", "md"),
        ("epub3-book", "Readest EPUB3 Bilingual Book", "downloads/week12-modern-llm-guide.epub", "epub"),
        ("typst-handout-pdf", "Typst Print & iPad Handout PDF", "downloads/week12-modern-llm-handout.pdf", "pdf"),
        ("anki-fsrs6-deck", "24-Card Anki FSRS-6 Spaced-Recall Deck", "downloads/week12-modern-llm-cards.apkg", "apkg"),
        ("homework-hub", "Standalone 5-Step Homework Hub", "homework.html", "html"),
        ("interactive-studio", "Interactive p5.js + ml5.js Studio + Tab 5 LLM Lab", "studio.html", "html"),
        ("classic-reader", "Classic Single-Page Reading Room", "index.html", "html"),
        ("portable-reader", "Portable Reader Copy", "portable.html", "html"),
    ]
    for key, label, _part, rel_path in DIAGRAM_FILES:
        deliverable_specs.append((f"diagram-{key}", label, rel_path, "svg"))
    for name in CORPORA_NAMES:
        deliverable_specs.append((f"corpus-{name}", f"Class Text Corpus ({name}.txt)", f"corpora/{name}.txt", "txt"))

    deliverables = []
    for item_id, role, rel_path, kind in sorted(deliverable_specs, key=lambda r: r[2]):
        file_path = ROOT_DIR / rel_path
        deliverables.append(
            {
                "id": item_id,
                "role": role,
                "path": rel_path,
                "kind": kind,
                "sha256": sha256_file(file_path),
                "size_bytes": file_path.stat().st_size,
            }
        )

    payload = {
        "schema_version": "week12.master-manifest.v1",
        "id": "week12-homework-mimi-04",
        "title": "Week 12 · Text Deconstruction, Understanding & Modern LLMs",
        "course": "NYU ITP ICM-2026-Media (Homework-Mimi-04)",
        "theme": "tufte-darkroom-and-warm-paper",
        "languages": ["en", "zh-Hans"],
        "single_html_ssot": {
            "path": "week12-studio.html",
            "front_page_url": f"{LIVE_BASE}/",
            "live_url": f"{LIVE_BASE}/week12-studio.html",
            "sha256": sha256_file(ssot_path),
            "size_bytes": ssot_path.stat().st_size,
            "layout": "tufte-distill-explorable-manifest",
            "themes": ["dark", "paper"],
            "inline_plates": 8,
            "embedded_corpora": len(CORPORA_NAMES),
            "offline_zero_external_deps": True,
            "sections": [
                "0. Opening Spread & Simplified Manifest",
                "I. Before Reading (Scramble vs. Markov)",
                "II. Main Reading (§1–§5)",
                "III. Modern LLM Foundations",
                "IV. Watch, Code & Official Resources",
                "V. Quiet Homework Sheet & Export",
                "VI. Colophon & Sealed Artifacts",
            ],
        },
        "companion_endpoints": {
            "front_page_url": f"{LIVE_BASE}/",
            "portal_url": f"{LIVE_BASE}/portal/",
            "manifest_url": f"{LIVE_BASE}/MANIFEST.json",
            "homework_url": f"{LIVE_BASE}/homework.html",
            "studio_url": f"{LIVE_BASE}/studio.html",
            "reader_url": f"{LIVE_BASE}/reader.html",
            "portable_url": f"{LIVE_BASE}/portable.html",
            "epub_url": f"{LIVE_BASE}/downloads/week12-modern-llm-guide.epub",
            "pdf_url": f"{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf",
            "apkg_url": f"{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg",
        },
        "sota_upstreams": [
            {"name": "zensical", "version": "0.1.4", "spdx": "MIT"},
            {"name": "pandoc", "version": "3.14", "spdx": "GPL-2.0-or-later"},
            {"name": "typst", "version": "0.15.1", "spdx": "Apache-2.0"},
            {"name": "genanki", "version": "0.13.1", "spdx": "MIT"},
            {"name": "fsrs", "version": "6.3.4", "spdx": "MIT"},
            {"name": "p5.js", "version": "2.3.4", "spdx": "LGPL-2.1"},
            {"name": "ml5.js", "version": "1.4.0", "spdx": "MIT"},
            {"name": "Readest", "version": "0.12.26", "spdx": "AGPL-3.0"},
        ],
        "deliverables": deliverables,
        "manifest_sha256": "",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    payload["manifest_sha256"] = hashlib.sha256(canonical).hexdigest()

    manifest_path = ROOT_DIR / "MANIFEST.json"
    serialized = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    manifest_path.write_text(serialized, encoding="utf-8")
    dist_dir = ROOT_DIR / "dist"
    if dist_dir.is_dir():
        (dist_dir / "MANIFEST.json").write_text(serialized, encoding="utf-8")
    return manifest_path


def main() -> int:
    ssot_path = build_master_html()
    manifest_path = seal_master_manifest(ssot_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    print(
        f"Built {ssot_path.name} ({ssot_path.stat().st_size} bytes) & sealed "
        f"{manifest_path.name} (manifest_sha256={manifest['manifest_sha256']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
