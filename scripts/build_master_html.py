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
    ("week12-homework-flow", "8-Component Homework Roadmap", "part-5", "diagrams/week12-homework-flow.svg"),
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
  --tint-understand: rgba(95, 184, 166, 0.11);
  --amber: #d8a35a;
  --amber-bg: rgba(216, 163, 90, 0.11);
  --tint-question: rgba(216, 163, 90, 0.11);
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
  --tint-understand: rgba(31, 110, 95, 0.09);
  --amber: #9c5c12;
  --amber-bg: rgba(156, 92, 18, 0.10);
  --tint-question: rgba(156, 92, 18, 0.10);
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

h2 code, h3 code, a code, .plate-kicker code {
  background: transparent;
  border: none;
  border-radius: 0;
  padding: 0 1px;
  color: inherit;
}

.no-orphan, .ext-arrow { white-space: nowrap; }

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
html[data-lang-mode="zh"] .lang-en { display: none !important; }

.starter-box[data-active-starter="en"] .lang-zh { display: none !important; }
.starter-box[data-active-starter="zh"] .lang-en { display: none !important; }
html[data-lang-mode="en"] .starter-box[data-active-starter="zh"] .lang-zh,
html[data-lang-mode="zh"] .starter-box[data-active-starter="en"] .lang-en { display: block !important; }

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

.part-band {
  margin: 0;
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

.tufte-row > .tufte-row {
  grid-column: 1 / -1;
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
  margin: 42px 0 6px;
  padding-top: 22px;
  border-top: 1px solid var(--hairline);
  font-family: var(--font-mono);
  font-size: 0.71rem;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--ink-3);
}
.part-numeral + h2 {
  margin-top: 2px;
  padding-top: 0;
  border-top: none;
}
.colophon .part-numeral {
  margin-top: 0;
  padding-top: 0;
  border-top: none;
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
  margin-bottom: 14px;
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
.plate-controls, .distill-inline-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: baseline;
}
.distill-inline-controls {
  font-family: var(--font-mono);
  font-size: 0.74rem;
  color: var(--ink-3);
}
.distill-sep {
  color: var(--hairline-strong);
  user-select: none;
}
.distill-inline-btn {
  appearance: none;
  background: transparent;
  border: none;
  border-bottom: 1px solid transparent;
  border-radius: 0;
  padding: 2px 4px;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 600;
  color: var(--ink-3);
  cursor: pointer;
  transition: color 0.14s ease, border-color 0.14s ease;
}
.distill-inline-btn:hover {
  color: var(--ink);
  border-bottom-color: var(--hairline-strong);
}
.distill-inline-btn[aria-pressed="true"] {
  color: var(--accent);
  border-bottom-color: var(--accent);
}
.distill-inline-btn:not([aria-pressed]) {
  border: 1px solid var(--hairline);
  border-radius: 4px;
  padding: 3px 8px;
  background: var(--wash);
  color: var(--ink-2);
}
.distill-inline-btn:not([aria-pressed]):hover {
  border-color: var(--accent);
  color: var(--accent);
}
select.distill-select, input[type="text"].distill-input {
  width: auto;
  background: transparent;
  color: var(--ink);
  border: none;
  border-bottom: 1px solid var(--hairline-strong);
  border-radius: 0;
  padding: 2px 4px;
  font-family: var(--font-mono);
  font-size: 0.78rem;
}
select.distill-select:focus, input[type="text"].distill-input:focus {
  outline: none;
  border-bottom-color: var(--accent);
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
.plate-mobile { display: none; }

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
  padding: 3px 8px;
  border-bottom: 1.5px solid var(--accent);
  background: transparent;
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
.notebook-sheet {
  border-left: 1px solid var(--hairline-strong);
  padding-left: 16px;
  margin-top: 8px;
}
.notebook-step {
  padding: 14px 0;
  border-top: 1px dashed var(--hairline);
}
.notebook-step:first-of-type {
  border-top: none;
  padding-top: 4px;
}
.notebook-step-title {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.76rem;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 8px;
}
.notebook-sheet input[type="text"],
.notebook-sheet input[type="url"],
.notebook-sheet textarea {
  background: transparent;
  color: var(--ink);
  border: 1px solid var(--hairline);
  border-radius: 2px;
  padding: 6px 8px;
}
.notebook-sheet input[type="text"],
.notebook-sheet input[type="url"] {
  border: none;
  border-bottom: 1px solid var(--hairline-strong);
  border-radius: 0;
  padding: 5px 2px;
}
.hw-wiki-box {
  font-family: var(--font-mono); font-size: 0.8rem; background: var(--wash);
  border-left: 2px solid var(--accent); padding: 8px 10px; margin: 6px 0 10px; overflow-x: auto;
}
.hw-swatches { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }
.hw-swatch-chip {
  display: inline-flex; align-items: center; gap: 5px; padding: 2px 7px;
  border: 1px solid var(--hairline); border-radius: 999px; font-family: var(--font-mono); font-size: 0.72rem;
}
.hw-swatch-dot { width: 9px; height: 9px; border-radius: 50%; }

/* Essential Concept Notes, Walkthroughs, Checklists & Bilingual Starters */
.concept-note {
  margin: 18px 0;
  padding: 13px 16px;
  background: var(--wash);
  border-left: 2px solid var(--accent);
  border-radius: 0 4px 4px 0;
}
.concept-note.is-amber { border-left-color: var(--amber); }
.concept-note.is-blue { border-left-color: var(--blue); }
.concept-note-title {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 6px;
}
.concept-note.is-amber .concept-note-title { color: var(--amber); }
.concept-note.is-blue .concept-note-title { color: var(--blue); }
.concept-note p:last-child { margin-bottom: 0; }
.code-walkthrough {
  margin: 14px 0;
  padding: 12px 14px;
  background: var(--wash);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  font-family: var(--font-mono);
  font-size: 0.79rem;
  line-height: 1.56;
  overflow-x: auto;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  color: var(--ink);
}
pre.code-walkthrough code { background: transparent; border: none; padding: 0; font-size: inherit; }
.guide-checklist {
  list-style: none;
  margin: 12px 0 16px;
  padding: 0 0 0 14px;
  border-left: 1px solid var(--hairline-strong);
}
.guide-checklist li {
  margin: 7px 0;
  font-size: 0.94rem;
  color: var(--ink-2);
}
.starter-box {
  margin: 18px 0;
  padding: 14px 16px;
  background: var(--wash);
  border: 1px dashed var(--hairline-strong);
  border-radius: 4px;
}
.starter-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  margin-bottom: 6px;
}
.starter-badge {
  display: inline-block;
  font-family: var(--font-mono);
  font-size: 0.69rem;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--amber);
  margin-bottom: 6px;
}
.starter-head .starter-badge { margin-bottom: 0; }
.starter-field-label {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  color: var(--ink-3);
  margin: 8px 0 4px;
}
.starter-textarea,
.starter-bucket-textarea {
  margin-bottom: 8px;
  font-size: 0.86rem;
  background: var(--bg);
}
.starter-bucket-textarea {
  margin-bottom: 0;
  font-size: 0.82rem;
  line-height: 1.45;
  padding: 6px 8px;
}
.starter-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-top: 6px;
}
.starter-status {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  color: var(--accent);
}

#top, [id^="part-"], .reading-sec, figure.full-plate[id], #hw-drawer { scroll-margin-top: 58px; }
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
  .masthead-jumps { display: flex; gap: 10px; font-size: 0.72rem; }
  .masthead-jumps .jump-desktop { display: none; }
  .tufte-row { grid-template-columns: 1fr; gap: 0; }
  .prose-col, .margin-col { grid-column: 1; padding-top: 0 !important; }
  .margin-col { margin: -4px 0 16px; }
  .stream-grid, .hw-form-grid { grid-template-columns: 1fr; }
}

@media (max-width: 720px) {
  .plate-desktop { display: none; }
  .plate-mobile { display: block; }
}

@media (max-width: 640px) {
  .manifest-index thead { display: none; }
  .manifest-index, .manifest-index tbody, .manifest-index tr, .manifest-index td {
    display: block;
    width: 100%;
  }
  .manifest-index tr {
    padding: 10px 0;
    border-bottom: 1px solid var(--hairline);
  }
  .manifest-index tr:last-child { border-bottom: none; }
  .manifest-index td {
    padding: 0;
    border-bottom: none;
  }
  .manifest-index .step-num {
    white-space: normal;
    padding-right: 0;
    margin-bottom: 4px;
  }
}

@media (max-width: 480px) {
  .masthead { height: 48px; }
  .masthead-inner { padding: 0 8px; gap: 4px; }
  .masthead-left { gap: 6px; }
  .masthead-mark { font-size: 0.60rem; letter-spacing: 0.03em; }
  .masthead-jumps { gap: 6px; font-size: 0.64rem; }
  .masthead-controls { gap: 4px; }
  .pill-btn {
    min-height: 29px;
    padding: 4px 5px;
    font-size: 0.60rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }
}
""".strip()


def build_corpora_json() -> str:
    data = {name: (ROOT_DIR / "corpora" / f"{name}.txt").read_text(encoding="utf-8") for name in CORPORA_NAMES}
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build_plate_0_hero() -> str:
    return """
<figure class="full-plate" aria-label="Plate 0: Syntax Order versus Clever Hans Shortcuts">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate 0 · Core Paradox of Week 12</span><span class="zh-main-prose">图版 0 · 第十二周核心悖论</span></span>
  </div>
  <svg class="editorial-plate plate-desktop" viewBox="0 0 920 218" role="img" aria-label="Typographic syntax arcs comparing man bit dog vs dog bit man beside BERT 77 to 53 drop">
    <!-- Center Subtle Vertical Hairline Divider -->
    <line x1="468" y1="16" x2="468" y2="198" stroke="var(--hairline)" stroke-width="1"/>

    <!-- LEFT: Syntax Arcs Over Words -->
    <text x="8" y="24" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.9">WORDS ARE IDENTICAL · MEANING FLIPS WITH ORDER</text>

    <!-- Sentence A arcs (Subject -> Verb -> Object) -->
    <path d="M 106 86 C 106 44, 174 44, 174 86" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
    <path d="M 174 86 C 174 40, 294 40, 294 86" fill="none" stroke="var(--blue)" stroke-width="1.8" stroke-dasharray="4 3"/>
    <text x="140" y="50" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">agent</text>
    <text x="234" y="45" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11">target</text>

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
    <text x="220" y="210" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">Bag-of-words sees 0 difference · Syntax attention flips weights</text>

    <!-- RIGHT: Tufte Mini Slope of the Clever Hans Discovery -->
    <text x="498" y="24" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.9">HIGH SCORE ON GLUE vs. SCRUBBING SPURIOUS "NOT" CUES</text>

    <line x1="560" y1="56" x2="820" y2="56" stroke="var(--hairline)" stroke-width="1" stroke-dasharray="3 4"/>
    <text x="830" y="60" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">80 Human</text>

    <line x1="560" y1="168" x2="820" y2="168" stroke="var(--hairline-strong)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="830" y="172" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">50 Coin flip</text>

    <!-- Human flat trajectory -->
    <line x1="585" y1="56" x2="775" y2="56" stroke="var(--accent)" stroke-width="2"/>
    <circle cx="585" cy="56" r="4" fill="var(--accent)"/>
    <circle cx="775" cy="56" r="4" fill="var(--accent)"/>
    <text x="572" y="60" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">80</text>
    <text x="786" y="60" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">80</text>

    <!-- BERT 77 -> 53 drop slope -->
    <line x1="585" y1="74" x2="775" y2="157" stroke="var(--amber)" stroke-width="2.8"/>
    <circle cx="585" cy="74" r="4.5" fill="var(--amber)"/>
    <circle cx="775" cy="157" r="4.5" fill="var(--amber)"/>
    <text x="572" y="81" text-anchor="end" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12.5" font-weight="700">77</text>
    <text x="786" y="161" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12.5" font-weight="700">53</text>
    <text x="682" y="106" text-anchor="middle" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">-24 pts</text>

    <text x="585" y="196" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">With "not"</text>
    <text x="775" y="196" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Cues scrubbed</text>
  </svg>
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 326" role="img" aria-label="Mobile view of syntax arcs and Clever Hans slope">
    <text x="8" y="18" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.6">ORDER FLIPS MEANING</text>
    <path d="M 90 68 C 90 36, 152 36, 152 68" fill="none" stroke="var(--accent)" stroke-width="2"/>
    <path d="M 152 68 C 152 30, 272 30, 272 68" fill="none" stroke="var(--blue)" stroke-width="1.8" stroke-dasharray="4 3"/>
    <text x="121" y="40" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">agent</text>
    <text x="212" y="34" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11">target</text>

    <text x="36" y="88" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="17">a</text>
    <text x="90" y="88" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="18" font-weight="700">man</text>
    <text x="152" y="88" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="18" font-style="italic">bit</text>
    <text x="212" y="88" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="17">the</text>
    <text x="272" y="88" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="18" font-weight="700">dog</text>
    <text x="318" y="88" text-anchor="middle" fill="var(--ink-2)" font-family="sans-serif" font-size="13">≠</text>

    <text x="36" y="130" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="17">a</text>
    <text x="90" y="130" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="18" font-weight="700">dog</text>
    <text x="152" y="130" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="18" font-style="italic">bit</text>
    <text x="212" y="130" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="17">the</text>
    <text x="272" y="130" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="18" font-weight="700">man</text>
    <text x="180" y="158" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Identical word bag · Syntax flips roles</text>

    <line x1="8" y1="172" x2="352" y2="172" stroke="var(--hairline)" stroke-width="1"/>
    <text x="8" y="192" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="10.5" letter-spacing="0.6">CLEVER HANS DROP ("NOT" SCRUBBED)</text>

    <line x1="78" y1="210" x2="250" y2="210" stroke="var(--accent)" stroke-width="2"/>
    <circle cx="84" cy="210" r="4" fill="var(--accent)"/>
    <circle cx="240" cy="210" r="4" fill="var(--accent)"/>
    <text x="68" y="214" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="700">80</text>
    <text x="256" y="214" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">80 Human</text>

    <line x1="78" y1="302" x2="250" y2="302" stroke="var(--hairline-strong)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="256" y="306" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">50 Coin flip</text>

    <line x1="84" y1="230" x2="240" y2="292" stroke="var(--amber)" stroke-width="2.6"/>
    <circle cx="84" cy="230" r="4.5" fill="var(--amber)"/>
    <circle cx="240" cy="292" r="4.5" fill="var(--amber)"/>
    <text x="68" y="235" text-anchor="end" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">77</text>
    <text x="256" y="290" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">53 BERT</text>
    <text x="162" y="248" text-anchor="middle" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">-24 pts</text>

    <text x="84" y="320" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">With "not"</text>
    <text x="240" y="320" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Scrubbed</text>
  </svg>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate 0 · Why Week 12 Asks Two Questions at Once:</strong> How do computers reconstruct grammatical order across words (<em>left</em>), and how do scientists prove high benchmark accuracy isn't merely Clever Hans cue-guessing (<em>right</em>)?</span>
    <span class="zh-main-prose"><strong>图版 0 · 为什么本周同时追问两个问题：</strong>机器如何重建词序背后的语法结构（<em>左</em>），科学家又如何验证高分不是“聪明汉斯”式的表面猜词漏洞（<em>右</em>）？</span>
  </figcaption>
</figure>
""".strip()


def build_plate_1_scramble() -> str:
    return """
<figure id="plate-scramble" class="full-plate" aria-label="Plate I: Explorable Scramble vs Markov Chain">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate I · Explorable Comparison — Random Bag vs. Markov Chain</span><span class="zh-main-prose">图版 I · 交互对照 — 无记忆随机词袋 vs. 马尔可夫词链</span></span>
    <div class="distill-inline-controls">
      <select id="lab-corpus-select" class="distill-select" aria-label="Select class text corpus">
        <option value="virgeon">virgeon.txt</option>
        <option value="turkey">turkey.txt</option>
        <option value="america">america.txt</option>
        <option value="bang">bang.txt</option>
      </select>
      <span class="distill-sep" aria-hidden="true">·</span>
      <button type="button" class="distill-inline-btn" data-markov-order-btn="1" aria-pressed="true">1-Word Chain</button>
      <span class="distill-sep" aria-hidden="true">·</span>
      <button type="button" class="distill-inline-btn" data-markov-order-btn="2" aria-pressed="false">2-Word Window</button>
      <span class="distill-sep" aria-hidden="true">·</span>
      <button type="button" id="lab-run-markov-btn" class="distill-inline-btn"><span class="en-main-prose">Resample Seed</span><span class="zh-main-prose">重抽种子</span></button>
      <span id="lab-seed-readout" class="metric" style="color:var(--ink-3); font-size:0.72rem;" aria-live="polite">seed 42</span>
      <input id="lab-seed-input" type="hidden" value="42">
      <input id="lab-markov-order" type="hidden" value="1">
    </div>
  </div>
  <div class="stream-grid">
    <div class="stream-panel">
      <div class="stream-title"><span class="en-main-prose">0-Memory Word Scramble (<code>cgHx2OeKd</code>)</span><span class="zh-main-prose">零记忆随机抽词（<code>cgHx2OeKd</code>）</span></div>
      <div id="lab-scramble-out" class="stream-words"></div>
    </div>
    <div class="stream-panel is-accent">
      <div class="stream-title"><span class="en-main-prose">Seeded Markov Chain (<code>gqA1THrae</code>)</span><span class="zh-main-prose">定种子马尔可夫词链（<code>gqA1THrae</code>）</span></div>
      <div id="lab-markov-out" class="stream-words"></div>
    </div>
  </div>
  <div id="lab-top-words" class="plate-caption" style="margin-top:10px;"></div>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate I:</strong> Toggle between corpora and compare uniform random draws against sequences constrained to follow real adjacent transitions from the text. Powered offline by <code>Week12Core</code>.</span>
    <span class="zh-main-prose"><strong>图版 I：</strong>切换不同课堂语料，直接对比“无记忆均匀随机抽词”与“遵循原文真实相邻转移”的词链生成效果（由 <code>Week12Core</code> 离线驱动）。</span>
  </figcaption>
</figure>
""".strip()


def build_plate_2_glue() -> str:
    return """
<figure class="full-plate" aria-label="Plate II: The 2018-2019 GLUE Benchmark Trajectory">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate II (§1) · Tufte Trajectory — GLUE Reading Benchmark (2018–2019)</span><span class="zh-main-prose">图版 II (§1) · Tufte 轨迹图 — GLUE 阅读理解基准演进（2018–2019）</span></span>
  </div>
  <svg class="editorial-plate plate-desktop" viewBox="0 0 920 242" role="img" aria-label="GLUE Benchmark trajectory rising from 69.0 in Apr 2018 through GPT 72.8, BERT 80.5, past 87 human baseline to RoBERTa 88.5 in 2019">
    <!-- Hairline Left Y-Axis + Horizontal Reference Horizons (y = 196 - (score - 60) * 4.5) -->
    <line x1="72" y1="42" x2="72" y2="196" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="68" y1="196" x2="72" y2="196" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="68" y1="151" x2="72" y2="151" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="68" y1="106" x2="72" y2="106" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="68" y1="74" x2="72" y2="74" stroke="var(--accent)" stroke-width="1"/>

    <line x1="72" y1="196" x2="868" y2="196" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="72" y1="74" x2="868" y2="74" stroke="var(--accent)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="64" y="78" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">87</text>
    <text x="84" y="64" text-anchor="start" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">Human Reading Baseline (~87 / 100)</text>

    <text x="64" y="200" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">60</text>
    <line x1="72" y1="151" x2="868" y2="151" stroke="var(--hairline)" stroke-width="1"/>
    <text x="64" y="155" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">70</text>
    <line x1="72" y1="106" x2="868" y2="106" stroke="var(--hairline)" stroke-width="1"/>
    <text x="64" y="110" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">80</text>

    <!-- Data Trajectory: (120,155.5)=69.0 -> (275,138.4)=72.8 -> (490,103.8)=80.5 -> (685,74.5)=87.0 -> (830,67.8)=88.5 -->
    <polyline points="120,155.5 275,138.4 490,103.8 685,74.5 830,67.8" fill="none" stroke="var(--ink)" stroke-width="2.2"/>

    <!-- Point 1: Pre-BERT -->
    <circle cx="120" cy="155.5" r="4.5" fill="var(--amber)"/>
    <text x="120" y="142" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">69.0 (D+)</text>
    <text x="120" y="218" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Apr 2018 · Pre-BERT</text>

    <!-- Point 2: GPT-1 -->
    <circle cx="275" cy="138.4" r="4" fill="var(--blue)"/>
    <text x="275" y="124" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11.5" font-weight="600">72.8</text>
    <text x="275" y="218" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Jun 2018 · GPT</text>

    <!-- Point 3: BERT -->
    <circle cx="490" cy="103.8" r="5" fill="var(--accent)"/>
    <text x="490" y="90" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">80.5 (B-)</text>
    <text x="490" y="218" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Oct 2018 · BERT</text>

    <!-- Point 4: Past Human -->
    <circle cx="685" cy="74.5" r="4.5" fill="var(--ink)"/>
    <text x="685" y="59" text-anchor="middle" fill="var(--ink)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">87.0</text>
    <text x="685" y="218" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Early 2019 · Surpassed</text>

    <!-- Point 5: RoBERTa / ALBERT -->
    <circle cx="830" cy="67.8" r="5" fill="var(--amber)"/>
    <text x="830" y="52" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">88.5+</text>
    <text x="830" y="218" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Mid 2019 · RoBERTa</text>

    <!-- Callout note along steepest climb -->
    <text x="385" y="176" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">6 months: Pretraining + Transformer + Masked LM</text>
  </svg>
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 226" role="img" aria-label="Mobile view of GLUE benchmark jump from 69.0 to 88.5+">
    <line x1="34" y1="32" x2="34" y2="178" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="34" y1="178" x2="348" y2="178" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="34" y1="136" x2="348" y2="136" stroke="var(--hairline)" stroke-width="1"/>
    <line x1="34" y1="94" x2="348" y2="94" stroke="var(--hairline)" stroke-width="1"/>
    <line x1="34" y1="65" x2="348" y2="65" stroke="var(--accent)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="28" y="182" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">60</text>
    <text x="28" y="140" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">70</text>
    <text x="28" y="98" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">80</text>
    <text x="28" y="69" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">87</text>
    <text x="42" y="54" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="11.5" font-style="italic">Human Baseline (~87)</text>

    <polyline points="64,140 130,124 202,92 268,65 326,58" fill="none" stroke="var(--ink)" stroke-width="2"/>
    <circle cx="64" cy="140" r="4" fill="var(--amber)"/>
    <text x="64" y="128" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">69.0</text>
    <text x="64" y="198" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">Apr 18</text>

    <circle cx="130" cy="124" r="3.8" fill="var(--blue)"/>
    <text x="130" y="112" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="600">72.8</text>
    <text x="130" y="198" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">GPT</text>

    <circle cx="202" cy="92" r="4.5" fill="var(--accent)"/>
    <text x="202" y="80" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">80.5</text>
    <text x="202" y="198" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">BERT</text>

    <circle cx="268" cy="65" r="4" fill="var(--ink)"/>
    <text x="268" y="51" text-anchor="middle" fill="var(--ink)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">87.0</text>
    <text x="268" y="198" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">2019</text>

    <circle cx="326" cy="58" r="4.5" fill="var(--amber)"/>
    <text x="326" y="44" text-anchor="middle" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">88.5+</text>
    <text x="326" y="198" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">RoBERTa</text>
  </svg>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate II · Sam Bowman's GLUE Benchmark Jump:</strong> Built to show where AI failed, GLUE went from <code>69.0</code> to beating human baselines within a single year — forcing researchers to ask whether models read meaning or exploit Clever Hans cues.</span>
    <span class="zh-main-prose"><strong>图版 II · Sam Bowman 的 GLUE 基准跃升曲线：</strong>原本用来揭示 AI 阅读短板的 GLUE，在一年内就从 <code>69.0</code> 冲破人类平均线——迫使研究者追问：模型究竟是真懂了，还是学会了“聪明汉斯”考场投机？</span>
  </figcaption>
</figure>
""".strip()


def build_plate_3_word_order() -> str:
    return """
<figure id="plate-word-order" class="full-plate" aria-label="Plate III: Explorable Syntax Attention Arcs">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate III (§2) · Explorable Word-Order Attention — Tal Linzen's Minimal Pair</span><span class="zh-main-prose">图版 III (§2) · 交互词序自注意力 — Tal Linzen 极简对比句对</span></span>
    <div class="distill-inline-controls">
      <button type="button" class="distill-inline-btn" data-attn-sentence="a man bit the dog" aria-pressed="true">"a man bit the dog"</button>
      <span class="distill-sep" aria-hidden="true">·</span>
      <button type="button" class="distill-inline-btn" data-attn-sentence="a dog bit the man" aria-pressed="false">"a dog bit the man"</button>
    </div>
  </div>
  <svg id="svg-word-order" class="editorial-plate plate-desktop" viewBox="0 0 920 205" role="img" aria-label="Interactive syntax dependency arcs showing verb attention switching subject and object when word order flips">
    <!-- Left Column: Bag of Words Static Embeddings (always identical) -->
    <text x="8" y="24" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.7">PRE-2018 BAG (ORDER-BLIND)</text>
    <circle cx="96" cy="102" r="52" fill="none" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="4 4"/>
    <text x="78" y="90" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="15">man</text>
    <text x="112" y="102" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="15">dog</text>
    <text x="86" y="126" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="15" font-style="italic">bit</text>
    <text x="58" y="108" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="13">a</text>
    <text x="118" y="130" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="13">the</text>
    <text x="96" y="180" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">Identical bag = confused</text>

    <line x1="220" y1="24" x2="220" y2="188" stroke="var(--hairline)" stroke-width="1"/>

    <!-- Right Column: Dynamic Syntax Attention Arcs populated by Week12Core -->
    <text x="248" y="24" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.7">TRANSFORMER Q·K SYNTAX ARCS FROM VERB "BIT"</text>
    <path id="arc-subj" data-p3="arc-subj" d="M 520 140 C 520 80, 390 80, 390 140" fill="none" stroke="var(--accent)" stroke-width="3.5"/>
    <path id="arc-obj" data-p3="arc-obj" d="M 520 140 C 520 70, 780 70, 780 140" fill="none" stroke="var(--blue)" stroke-width="2.2"/>
    <text id="arc-subj-label" data-p3="arc-subj-label" x="455" y="72" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">subject (man): 58%</text>
    <text id="arc-obj-label" data-p3="arc-obj-label" x="650" y="60" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">object (dog): 23%</text>

    <text id="tok-0" data-p3="tok-0" x="285" y="164" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="22">a</text>
    <text id="tok-1" data-p3="tok-1" x="390" y="164" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="25" font-weight="700">man</text>
    <text id="tok-2" data-p3="tok-2" x="520" y="164" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="25" font-style="italic">bit</text>
    <text id="tok-3" data-p3="tok-3" x="650" y="164" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="22">the</text>
    <text id="tok-4" data-p3="tok-4" x="780" y="164" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="25" font-weight="700">dog</text>

    <text id="svg-attn-summary" data-p3="svg-attn-summary" x="530" y="192" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">Subject = man · Verb = bit · Object = dog</text>
  </svg>
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 298" role="img" aria-label="Mobile view of word-order attention arcs">
    <text x="8" y="18" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.5">PRE-2018 BAG (ORDER-BLIND)</text>
    <circle cx="180" cy="68" r="36" fill="none" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="4 4"/>
    <text x="162" y="55" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="12">a</text>
    <text x="188" y="55" text-anchor="middle" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="13">man</text>
    <text x="180" y="71" text-anchor="middle" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="13" font-style="italic">bit</text>
    <text x="162" y="86" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="12">the</text>
    <text x="194" y="86" text-anchor="middle" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="13">dog</text>
    <text x="180" y="120" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">Identical bag = confused</text>

    <line x1="8" y1="132" x2="352" y2="132" stroke="var(--hairline)" stroke-width="1"/>
    <text x="8" y="150" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.4">TRANSFORMER Q·K ARCS FROM "BIT"</text>

    <path data-p3="arc-subj" d="M 180 228 C 180 192, 102 192, 102 228" fill="none" stroke="var(--accent)" stroke-width="3.2"/>
    <path data-p3="arc-obj" d="M 180 228 C 180 176, 326 176, 326 228" fill="none" stroke="var(--blue)" stroke-width="2.2"/>
    <text data-p3="arc-subj-label" x="110" y="188" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">subject (man): 58%</text>
    <text data-p3="arc-obj-label" x="260" y="176" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">object (dog): 23%</text>

    <text data-p3="tok-0" x="34" y="254" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="18">a</text>
    <text data-p3="tok-1" x="102" y="254" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="21" font-weight="700">man</text>
    <text data-p3="tok-2" x="180" y="254" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="21" font-style="italic">bit</text>
    <text data-p3="tok-3" x="258" y="254" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="18">the</text>
    <text data-p3="tok-4" x="326" y="254" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="21" font-weight="700">dog</text>

    <text data-p3="svg-attn-summary" x="180" y="284" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">Subject = man · Verb = bit · Object = dog</text>
  </svg>
  <div id="lab-attn-note" class="plate-caption" style="color:var(--ink-2);"></div>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate III · Interactive Syntax Sensitivity:</strong> Toggle the sentence above to watch query-key weights invert agent and patient roles in real time via <code>Week12Core.computeSyntaxAttention()</code>.</span>
    <span class="zh-main-prose"><strong>图版 III · 词序敏感度交互验证：</strong>点击上方句对按钮，实时观察动词 <code>bit</code> 的 Query-Key 注意力权重如何随语序调换主语与宾语角色。</span>
  </figcaption>
</figure>
""".strip()


def build_plate_4_bert_recipe() -> str:
    return """
<figure class="full-plate" aria-label="Plate IV: BERT's Treelike Attention & Bidirectional Masking">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate IV (§3) · BERT's Three-Part Recipe — Parallel Treelike Syntax + Both-Ways Masking</span><span class="zh-main-prose">图版 IV (§3) · BERT 三重配方 — 并行树状句法连线 + 双向完形掩码</span></span>
  </div>
  <svg class="editorial-plate plate-desktop" viewBox="0 0 920 236" role="img" aria-label="Treelike attention arcs across a long clause above bidirectional Mad-Libs masked prediction on George Bush was born in Connecticut in 1946">
    <!-- Top Half: Long-Distance Treelike Syntax Arcs ignoring filler words -->
    <text x="8" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">1. TREELIKE SELF-ATTENTION LINKS DISTANT SUBJECT &amp; VERB AT ONCE</text>
    <path d="M 118 100 C 118 42, 488 42, 488 100" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
    <path d="M 488 100 C 488 52, 742 52, 742 100" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="303" y="46" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">long-range subject link</text>
    <text x="615" y="54" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11">object link</text>

    <text x="48" y="120" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="18">The</text>
    <text x="118" y="120" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="19" font-weight="700">dog</text>
    <text x="298" y="120" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="16" font-style="italic">(which chased squirrels)</text>
    <text x="488" y="120" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="19" font-weight="700">chased</text>
    <text x="615" y="120" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="18">the</text>
    <text x="742" y="120" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="19" font-weight="700">cat</text>

    <line x1="8" y1="144" x2="912" y2="144" stroke="var(--hairline)" stroke-width="1"/>

    <!-- Bottom Half: Bidirectional Masked LM ("Mad-Libs") -->
    <text x="8" y="166" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">2. BIDIRECTIONAL MASKED LANGUAGE MODEL (READS LEFT ↔ RIGHT SIMULTANEOUSLY)</text>

    <text x="275" y="204" text-anchor="end" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="20">George Bush was</text>
    <line x1="292" y1="198" x2="358" y2="198" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="352,193 359,198 352,203" fill="none" stroke="var(--blue)" stroke-width="2"/>

    <line x1="376" y1="180" x2="508" y2="180" stroke="var(--accent)" stroke-width="1" stroke-dasharray="3 3"/>
    <text x="442" y="205" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="18" font-weight="700">[ born ]</text>
    <line x1="376" y1="214" x2="508" y2="214" stroke="var(--accent)" stroke-width="1" stroke-dasharray="3 3"/>

    <line x1="592" y1="198" x2="526" y2="198" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="532,193 525,198 532,203" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="608" y="204" text-anchor="start" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="20">in Connecticut in 1946.</text>
  </svg>
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 282" role="img" aria-label="Mobile view of BERT treelike attention and bidirectional masking">
    <text x="8" y="18" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.5">1. TREELIKE SELF-ATTENTION</text>
    <path d="M 60 96 C 60 40, 242 40, 242 96" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
    <path d="M 242 96 C 242 52, 332 52, 332 96" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="151" y="42" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11">subject link</text>
    <text x="287" y="52" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11">object</text>

    <text x="20" y="116" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="14">The</text>
    <text x="60" y="116" text-anchor="middle" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="15" font-weight="700">dog</text>
    <text x="150" y="116" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="11.5" font-style="italic">(which chased...)</text>
    <text x="242" y="116" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="15" font-weight="700">chased</text>
    <text x="294" y="116" text-anchor="middle" fill="var(--ink-3)" font-family="Charter, Georgia, serif" font-size="14">the</text>
    <text x="332" y="116" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="15" font-weight="700">cat</text>

    <line x1="8" y1="142" x2="352" y2="142" stroke="var(--hairline)" stroke-width="1"/>
    <text x="8" y="166" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.5">2. BIDIRECTIONAL MASKED LM</text>

    <text x="180" y="198" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="16">George Bush was</text>
    <line x1="82" y1="226" x2="118" y2="226" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="112,221 119,226 112,231" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="180" y="232" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="16" font-weight="700">[ born ]</text>
    <line x1="278" y1="226" x2="242" y2="226" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="248,221 241,226 248,231" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <text x="180" y="264" text-anchor="middle" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="16">in Connecticut in 1946.</text>
  </svg>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate IV · Why Omer Levy Calls BERT a Recipe:</strong> Stacked self-attention resolves nested syntax directly (<em>top</em>), while bidirectional Mad-Libs masking forces both left and right phrasing cues to inform the hidden token (<em>bottom</em>).</span>
    <span class="zh-main-prose"><strong>图版 IV · Omer Levy 为何称 BERT 为“配方”：</strong>多层自注意力跳过插入修饰语直连主谓宾（<em>上</em>），双向 Mad-Libs 掩码迫使模型同时参考左右两侧上下文来补全空缺（<em>下</em>）。</span>
  </figcaption>
</figure>
""".strip()


def build_plate_5_slopegraph() -> str:
    return """
<figure id="plate-clever-hans" class="full-plate" aria-label="Plate V: Explorable Tufte Slopegraph of Scrubbing Spurious 'not' Cues">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate V (§4–§5) · Explorable Tufte Slopegraph — Scrubbing Spurious <code>"not"</code> Cues</span><span class="zh-main-prose">图版 V (§4–§5) · Tufte 斜率实验 — 清洗表面线索词 <code>"not"</code></span></span>
    <div class="scrubber-row">
      <label for="lab-cue-slider"><span class="en-main-prose">Scrub Spurious Cues:</span><span class="zh-main-prose">清洗表面线索比例：</span> <strong id="lab-cue-pct" class="metric" style="color:var(--amber);">100%</strong></label>
      <input id="lab-cue-slider" type="range" min="0" max="100" value="100" aria-label="Percentage of spurious not cues removed">
    </div>
  </div>
  <svg id="svg-slopegraph" class="editorial-plate plate-desktop" viewBox="0 0 920 264" role="img" aria-label="Paired slopegraph comparing untrained human score 80 against BERT score collapsing from 77 to 53 when accidental not cues are scrubbed">
    <!-- Left Axis (With Cues Intact) & Right Axis (After Scrubbing) -->
    <line x1="250" y1="30" x2="250" y2="222" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="650" y1="30" x2="650" y2="222" stroke="var(--hairline-strong)" stroke-width="1"/>

    <text x="250" y="18" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">WITH "NOT" CUE INTACT</text>
    <text id="slope-right-axis" data-plate5="right-axis" x="650" y="18" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">100% CUES SCRUBBED</text>

    <!-- 50% Chance Baseline Horizon (y = 215 - (score - 50) * 5.7) -->
    <line x1="242" y1="215" x2="720" y2="215" stroke="var(--hairline-strong)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="236" y="219" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">50 · Random Coin Flip</text>

    <!-- 61% "not" cue-only heuristic mark (y = 215 - 11 * 5.7 = 152.3) -->
    <line x1="220" y1="152.3" x2="250" y2="152.3" stroke="var(--blue)" stroke-width="1.5"/>
    <circle cx="250" cy="152.3" r="3.5" fill="var(--blue)"/>
    <text x="212" y="156.3" text-anchor="end" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11.5">61 · Matching "not" alone</text>

    <!-- Human Line: 80 -> 80 (y = 44.0) -->
    <line x1="250" y1="44" x2="650" y2="44" stroke="var(--accent)" stroke-width="2.2"/>
    <circle cx="250" cy="44" r="4.5" fill="var(--accent)"/>
    <circle cx="650" cy="44" r="4.5" fill="var(--accent)"/>
    <text x="236" y="48" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="13" font-weight="700">80 · Human Baseline</text>
    <text x="664" y="48" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="13" font-weight="700">80 · Human Unaffected</text>

    <!-- BERT Dynamic Line: 77 (y = 61.1) -> 53 (y = 197.9) -->
    <line id="slope-bert-line" data-plate5="bert-line" x1="250" y1="61.1" x2="650" y2="197.9" stroke="var(--amber)" stroke-width="3.2"/>
    <circle cx="250" cy="61.1" r="5" fill="var(--amber)"/>
    <circle id="slope-bert-dot" data-plate5="bert-dot" cx="650" cy="197.9" r="5.5" fill="var(--amber)"/>
    <text x="236" y="66" text-anchor="end" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="13" font-weight="700">77 · Fine-Tuned BERT</text>
    <text id="slope-bert-right-label" data-plate5="right-label" x="664" y="201.9" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="13.5" font-weight="700">53.0 · BERT (-24.0)</text>

    <text id="slope-callout" data-plate5="callout" x="450" y="248" text-anchor="middle" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="13.5" font-style="italic">Clever Hans Drop: -24.0 pts to coin-flip chance</text>
  </svg>
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 264" role="img" aria-label="Mobile slopegraph showing BERT collapse from 77 to 53">
    <line x1="124" y1="30" x2="124" y2="222" stroke="var(--hairline-strong)" stroke-width="1"/>
    <line x1="236" y1="30" x2="236" y2="222" stroke="var(--hairline-strong)" stroke-width="1"/>
    <text x="124" y="18" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">WITH "NOT"</text>
    <text data-plate5="right-axis" x="236" y="18" text-anchor="middle" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="10.5">100% SCRUBBED</text>

    <line x1="120" y1="215" x2="260" y2="215" stroke="var(--hairline-strong)" stroke-width="1" stroke-dasharray="4 4"/>
    <text x="116" y="219" text-anchor="end" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">50 Coin flip</text>

    <line x1="118" y1="152.3" x2="124" y2="152.3" stroke="var(--blue)" stroke-width="1.5"/>
    <circle cx="124" cy="152.3" r="3.2" fill="var(--blue)"/>
    <text x="114" y="156.3" text-anchor="end" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11">61 "not"</text>

    <line x1="124" y1="44" x2="236" y2="44" stroke="var(--accent)" stroke-width="2.2"/>
    <circle cx="124" cy="44" r="4" fill="var(--accent)"/>
    <circle cx="236" cy="44" r="4" fill="var(--accent)"/>
    <text x="116" y="48" text-anchor="end" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">80 Human</text>
    <text x="244" y="48" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">80 Unaffected</text>

    <line data-plate5="bert-line" x1="124" y1="61.1" x2="236" y2="197.9" stroke="var(--amber)" stroke-width="3"/>
    <circle cx="124" cy="61.1" r="4.5" fill="var(--amber)"/>
    <circle data-plate5="bert-dot" cx="236" cy="197.9" r="5" fill="var(--amber)"/>
    <text x="116" y="66" text-anchor="end" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">77 BERT</text>
    <text data-plate5="right-label" x="244" y="201.9" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">53.0 (-24.0)</text>

    <text data-plate5="callout" x="180" y="248" text-anchor="middle" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="12" font-style="italic">Clever Hans Drop: -24.0 pts</text>
  </svg>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate V · Interactive Adversarial Filter:</strong> Slide from <code>0%</code> (<em>spurious cues intact</em>) to <code>100%</code> (<em>cues scrubbed</em>) to watch BERT drop 24 points while human comprehension remains flat — illustrating why Tal Linzen's <strong>HANS</strong> and Yejin Choi's adversarial filtering matter.</span>
    <span class="zh-main-prose"><strong>图版 V · 对抗过滤滑动实验：</strong>将滑块从 <code>0%</code>（<em>保留表面线索</em>）拖至 <code>100%</code>（<em>彻底清洗线索</em>），直观观察人类稳守 80 分时 BERT 暴跌 24 分跌回抛硬币水平——印证 Tal Linzen <strong>HANS</strong> 与 Yejin Choi 对抗过滤的重要性。</span>
  </figcaption>
</figure>
""".strip()


def build_plate_6_modern_llm() -> str:
    return """
<figure id="plate-llm" class="full-plate" aria-label="Plate VI: Explorable Modern LLM Pipeline">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate VI (Part III) · From Week 12 Text to Modern LLMs (GPT · Claude · Gemini)</span><span class="zh-main-prose">图版 VI (第三部分) · 从第 12 周文本算法到现代大模型（GPT · Claude · Gemini）</span></span>
  </div>

  <!-- Live Interactive BPE Slicer -->
  <div style="margin-bottom:18px;">
    <div class="scrubber-row" style="margin-bottom:8px;">
      <label for="lab-bpe-input"><span class="en-main-prose">1. Interactive BPE Tokenizer:</span><span class="zh-main-prose">1. 交互式 BPE 子词切分器：</span></label>
      <input id="lab-bpe-input" class="distill-input" type="text" value="strawberry" style="width:200px; font-size:0.84rem;">
      <span class="distill-inline-controls">
        <span><span class="en-main-prose">Try:</span><span class="zh-main-prose">试试：</span></span>
        <button type="button" class="distill-inline-btn" data-bpe-preset="strawberry" aria-pressed="true">strawberry</button>
        <span class="distill-sep" aria-hidden="true">·</span>
        <button type="button" class="distill-inline-btn" data-bpe-preset="understanding" aria-pressed="false">understanding</button>
        <span class="distill-sep" aria-hidden="true">·</span>
        <button type="button" class="distill-inline-btn" data-bpe-preset="transformers" aria-pressed="false">transformers</button>
        <span class="distill-sep" aria-hidden="true">·</span>
        <button type="button" class="distill-inline-btn" data-bpe-preset="hallucination" aria-pressed="false">hallucination</button>
      </span>
      <span id="lab-bpe-summary" class="metric" style="color:var(--ink-2);"></span>
    </div>
    <div id="lab-bpe-tokens" class="token-strip"></div>
  </div>

  <svg class="editorial-plate plate-desktop" viewBox="0 0 920 226" role="img" aria-label="Modern LLM transformation across Vector Parallelogram geometry, Encoder vs Decoder attention masks, and Pretraining SFT RLHF grounding">
    <line x1="290" y1="16" x2="290" y2="210" stroke="var(--hairline)" stroke-width="1"/>
    <line x1="628" y1="16" x2="628" y2="210" stroke="var(--hairline)" stroke-width="1"/>

    <!-- Panel A: Embedding Vector Parallelogram -->
    <text x="6" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">2. EMBEDDINGS AS GEOMETRY</text>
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
    <text x="140" y="212" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">king − man + woman ≈ queen</text>

    <!-- Panel B: Encoder (Full Bidirectional Grid) vs Decoder (Lower-Triangular Causal Mask) -->
    <text x="314" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">3. ENCODER vs. DECODER ATTENTION MASK</text>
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
    <text x="652" y="22" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.8">4. TRAINING &amp; GROUNDING</text>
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
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 520" role="img" aria-label="Mobile stacked Modern LLM diagram">
    <!-- Panel 2 -->
    <text x="8" y="20" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.6">2. EMBEDDINGS AS GEOMETRY</text>
    <line x1="88" y1="112" x2="156" y2="54" stroke="var(--blue)" stroke-width="2"/>
    <polyline points="148,55 156,54 154,62" fill="none" stroke="var(--blue)" stroke-width="2"/>
    <line x1="172" y1="130" x2="240" y2="72" stroke="var(--accent)" stroke-width="2"/>
    <polyline points="232,73 240,72 238,80" fill="none" stroke="var(--accent)" stroke-width="2"/>
    <line x1="88" y1="112" x2="172" y2="130" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="3 3"/>
    <line x1="156" y1="54" x2="240" y2="72" stroke="var(--hairline-strong)" stroke-width="1.2" stroke-dasharray="3 3"/>
    <circle cx="88" cy="112" r="3.5" fill="var(--blue)"/>
    <text x="72" y="128" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="13">man</text>
    <circle cx="156" cy="54" r="3.5" fill="var(--blue)"/>
    <text x="156" y="42" text-anchor="middle" fill="var(--blue)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">king</text>
    <circle cx="172" cy="130" r="3.5" fill="var(--accent)"/>
    <text x="180" y="140" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="13">woman</text>
    <circle cx="240" cy="72" r="4" fill="var(--accent)"/>
    <text x="248" y="68" fill="var(--accent)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">queen</text>
    <text x="180" y="160" text-anchor="middle" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11">king − man + woman ≈ queen</text>

    <line x1="8" y1="174" x2="352" y2="174" stroke="var(--hairline)" stroke-width="1"/>
    <!-- Panel 3 -->
    <text x="8" y="196" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.6">3. ENCODER vs. DECODER MASK</text>
    <text x="82" y="220" text-anchor="middle" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">BERT (Both)</text>
    <g transform="translate(38,230)">
      <rect x="0" y="0" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="22" y="0" width="20" height="20" fill="var(--blue)" opacity="0.45"/><rect x="44" y="0" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="66" y="0" width="20" height="20" fill="var(--blue)" opacity="0.35"/>
      <rect x="0" y="22" width="20" height="20" fill="var(--blue)" opacity="0.45"/><rect x="22" y="22" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="44" y="22" width="20" height="20" fill="var(--blue)" opacity="0.55"/><rect x="66" y="22" width="20" height="20" fill="var(--blue)" opacity="0.65"/>
      <rect x="0" y="44" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="22" y="44" width="20" height="20" fill="var(--blue)" opacity="0.55"/><rect x="44" y="44" width="20" height="20" fill="var(--blue)" opacity="0.72"/><rect x="66" y="44" width="20" height="20" fill="var(--blue)" opacity="0.45"/>
      <rect x="0" y="66" width="20" height="20" fill="var(--blue)" opacity="0.35"/><rect x="22" y="66" width="20" height="20" fill="var(--blue)" opacity="0.65"/><rect x="44" y="66" width="20" height="20" fill="var(--blue)" opacity="0.45"/><rect x="66" y="66" width="20" height="20" fill="var(--blue)" opacity="0.72"/>
    </g>
    <text x="82" y="336" text-anchor="middle" fill="var(--ink-3)" font-family="sans-serif" font-size="11">All tokens visible</text>

    <text x="260" y="220" text-anchor="middle" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="11" font-weight="700">GPT (Causal)</text>
    <g transform="translate(216,230)">
      <rect x="0" y="0" width="20" height="20" fill="var(--accent)" opacity="0.78"/><rect x="22" y="0" width="20" height="20" fill="var(--wash)"/><rect x="44" y="0" width="20" height="20" fill="var(--wash)"/><rect x="66" y="0" width="20" height="20" fill="var(--wash)"/>
      <rect x="0" y="22" width="20" height="20" fill="var(--accent)" opacity="0.55"/><rect x="22" y="22" width="20" height="20" fill="var(--accent)" opacity="0.78"/><rect x="44" y="22" width="20" height="20" fill="var(--wash)"/><rect x="66" y="22" width="20" height="20" fill="var(--wash)"/>
      <rect x="0" y="44" width="20" height="20" fill="var(--accent)" opacity="0.45"/><rect x="22" y="44" width="20" height="20" fill="var(--accent)" opacity="0.60"/><rect x="44" y="44" width="20" height="20" fill="var(--accent)" opacity="0.78"/><rect x="66" y="44" width="20" height="20" fill="var(--wash)"/>
      <rect x="0" y="66" width="20" height="20" fill="var(--accent)" opacity="0.70"/><rect x="22" y="66" width="20" height="20" fill="var(--accent)" opacity="0.50"/><rect x="44" y="66" width="20" height="20" fill="var(--accent)" opacity="0.62"/><rect x="66" y="66" width="20" height="20" fill="var(--accent)" opacity="0.78"/>
    </g>
    <text x="260" y="336" text-anchor="middle" fill="var(--ink-3)" font-family="sans-serif" font-size="11">Masks future tokens</text>

    <line x1="8" y1="352" x2="352" y2="352" stroke="var(--hairline)" stroke-width="1"/>
    <!-- Panel 4 -->
    <text x="8" y="374" fill="var(--ink-3)" font-family="ui-monospace, Menlo, monospace" font-size="11" letter-spacing="0.6">4. TRAINING &amp; GROUNDING</text>
    <line x1="24" y1="396" x2="24" y2="504" stroke="var(--hairline-strong)" stroke-width="1.4"/>
    <circle cx="24" cy="404" r="4.5" fill="var(--blue)"/>
    <text x="38" y="408" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">Pretraining (10¹³ tokens)</text>
    <text x="38" y="424" fill="var(--ink-3)" font-family="sans-serif" font-size="11.5">Induces syntax &amp; world patterns</text>

    <circle cx="24" cy="450" r="4.5" fill="var(--accent)"/>
    <text x="38" y="454" fill="var(--ink)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">Post-Training (SFT + RLHF)</text>
    <text x="38" y="470" fill="var(--ink-3)" font-family="sans-serif" font-size="11.5">Shapes helpfulness &amp; instruction form</text>

    <circle cx="24" cy="496" r="4.5" fill="var(--amber)"/>
    <text x="38" y="500" fill="var(--amber)" font-family="Charter, Georgia, serif" font-size="14" font-weight="700">Tool Grounding (Truth Check)</text>
    <text x="38" y="515" fill="var(--ink-3)" font-family="sans-serif" font-size="11.5">Resists hallucination &amp; Clever Hans</text>
  </svg>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate VI · Continuous Bridge to Frontier Models:</strong> Type above to inspect BPE chunking (<em>explaining why LLMs stumble when counting letters inside <code>"strawberry"</code></em>), compare bidirectional vs. causal attention masks, and trace post-training alignment.</span>
    <span class="zh-main-prose"><strong>图版 VI · 通往前沿大模型的连续桥梁：</strong>在上方输入单词查看 BPE 子词切分（<em>直观解释为什么早期大模型数不清 <code>"strawberry"</code> 里的字母 r</em>），并对照双向掩码与因果遮罩及后训练对齐流程。</span>
  </figcaption>
</figure>
""".strip()


def build_plate_7_ml5_timeline() -> str:
    return """
<figure class="full-plate" aria-label="Plate VII: Asynchronous p5.js 2.x and ml5.js 1.x Lifecycle">
  <div class="plate-header">
    <span class="plate-kicker"><span class="en-main-prose">Plate VII (Part IV) · <code>p5.js 2.x</code> + <code>ml5.js 1.x</code> Asynchronous Lifecycle</span><span class="zh-main-prose">图版 VII (第四部分) · <code>p5.js 2.x</code> + <code>ml5.js 1.x</code> 异步生命周期</span></span>
  </div>
  <svg class="editorial-plate plate-desktop" viewBox="0 0 920 128" role="img" aria-label="Async lifecycle ribbon: Export Teachable Machine model.json, await ml5.imageClassifier in async setup, stream camera frames via classifyStart, render top label">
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
  <svg class="editorial-plate plate-mobile" viewBox="0 0 360 236" role="img" aria-label="Mobile view of p5.js 2.x and ml5.js 1.x asynchronous lifecycle">
    <line x1="24" y1="32" x2="24" y2="206" stroke="var(--hairline-strong)" stroke-width="1.5"/>
    <circle cx="24" cy="32" r="5.5" fill="var(--blue)"/>
    <text x="42" y="30" fill="var(--blue)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">1. model.json</text>
    <text x="42" y="48" fill="var(--ink-2)" font-family="sans-serif" font-size="11.5">Teachable Machine export</text>

    <circle cx="24" cy="90" r="5.5" fill="var(--accent)"/>
    <text x="42" y="88" fill="var(--accent)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">2. async setup()</text>
    <text x="42" y="106" fill="var(--ink-2)" font-family="ui-monospace, Menlo, monospace" font-size="11">await ml5.imageClassifier(url)</text>

    <circle cx="24" cy="148" r="5.5" fill="var(--amber)"/>
    <text x="42" y="146" fill="var(--amber)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">3. classifyStart(video)</text>
    <text x="42" y="164" fill="var(--ink-2)" font-family="sans-serif" font-size="11.5">Streams frames into gotResult()</text>

    <circle cx="24" cy="206" r="5" fill="var(--ink)"/>
    <text x="42" y="204" fill="var(--ink)" font-family="ui-monospace, Menlo, monospace" font-size="12" font-weight="700">4. results[0].label</text>
    <text x="42" y="222" fill="var(--ink-2)" font-family="sans-serif" font-size="11.5">Confidence + canvas output</text>
  </svg>
  <figcaption class="plate-caption">
    <span class="en-main-prose"><strong>Plate VII:</strong> In modern <code>p5.js 2.x</code>, replace legacy <code>preload()</code> with <code>await</code> inside <code>async setup()</code> so models finish loading before canvas frames stream to <code>classifyStart()</code>.</span>
    <span class="zh-main-prose"><strong>图版 VII：</strong>在现代 <code>p5.js 2.x</code> 中，用 <code>async setup()</code> 里的 <code>await</code> 取代旧版 <code>preload()</code>，确保模型加载完成后再通过 <code>classifyStart()</code> 持续识别画面。</span>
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
        <a href="#part-2-main-reading"><span class="en-main-prose">Reading<span class="jump-desktop"> (§1–§5)</span></span><span class="zh-main-prose">精读<span class="jump-desktop"> (§1–§5)</span></span></a>
        <a href="#part-3-modern-llms" class="jump-desktop"><span class="en-main-prose">Modern LLMs</span><span class="zh-main-prose">现代大模型</span></a>
        <a href="#part-4-code-and-ml5" class="jump-desktop"><span class="en-main-prose">Code &amp; ml5</span><span class="zh-main-prose">代码与 ml5</span></a>
        <a href="#part-5-homework-notes"><span class="en-main-prose">Homework</span><span class="zh-main-prose">作业手记</span></a>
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
    <span class="eyebrow"><span class="en-main-prose">NYU ITP ICM-2026-Media · Week 12 · Homework-Mimi-04</span><span class="zh-main-prose">NYU ITP ICM-2026-Media · 第 12 周 · Homework-Mimi-04</span></span>
    <h1><span class="en-main-prose">Do Machines Understand Language?</span><span class="zh-main-prose">机器真的理解语言吗？</span></h1>
    <p class="deck en-main-prose">
      From Mimi Yin's <em>Random Word Scramble</em> to the <em>Quanta Magazine</em> reading test investigation and frontier language models — a single-file explorable reading manifest organized around the main reading assignment.
    </p>
    <p class="deck zh-main-prose">
      从课堂“随机打乱单词”算法出发，围绕本周主阅读任务（《机器考得过人类，但算真懂了吗？》）与现代大语言模型原理展开——一份无仪表盘干扰的双语图解阅读手稿。
    </p>

    <table class="manifest-index en-main-prose" aria-label="Week 12 Homework Manifest">
      <thead>
        <tr><th>Step</th><th>Homework Task &amp; Primary Destination</th></tr>
      </thead>
      <tbody>
        <tr>
          <td class="step-num">01 · Before Read</td>
          <td><a href="#part-1-before-reading">Formulate Word Scramble Improvement Theory</a> — inspect <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>cgHx2OeKd</code>&nbsp;↗</span></a> vs. <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>gqA1THrae</code>&nbsp;↗</span></a> in Plate I.</td>
        </tr>
        <tr>
          <td class="step-num">02 · MAIN TASK</td>
          <td><a href="#part-2-main-reading"><strong>Full Reading (§1–§5) + 1✓ / 1? + Meaning</strong></a> — read <em>Machines Beat Humans on a Reading Test</em> (<a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Google <span class="no-orphan">Doc&nbsp;↗</span></a> · <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Quanta&nbsp;↗</span></a>), mark <strong>1 ✓</strong> understand + <strong>1 ?</strong> unclear (no repeats), and explain what understanding means.</td>
        </tr>
        <tr>
          <td class="step-num">03 · Optional &amp; LLM Bridge</td>
          <td><a href="#part-3-modern-llms"><strong>Optional:</strong> <em>What is a transformer?</em> &amp; Modern LLM Foundations</a> — offline <code>Q·K/√d_k</code> walkthrough (<a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>b.terryjack</code>&nbsp;↗</span></a>), BPE tokenizer &amp; Encoder vs. Decoder masks in Plate VI.</td>
        </tr>
        <tr>
          <td class="step-num">04 · Watch, Code &amp; Worksheet</td>
          <td><a href="#part-4-code-and-ml5"><strong>Watch, Code &amp; All 8 Class Resources</strong></a> + <a href="#part-4-ml5-worksheet"><strong>Worksheet (<code>16xsTwD2</code>)</strong></a> — <em>Teachable Machine: Image Classification</em> (<a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>kwcillcWOg0</code>&nbsp;↗</span></a>), <a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">More ml5 <span class="no-orphan">Examples&nbsp;↗</span></a> | <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Documentation&nbsp;↗</span></a>, and <code>05_text.md</code> String/Regex pitfalls.</td>
        </tr>
        <tr>
          <td class="step-num">05 · Seeds, Blog &amp; Wiki</td>
          <td><a href="#part-5-homework-notes"><strong>Gather Final Project 6 Buckets &amp; Submit Wiki</strong></a> — collect <em>Questions, Code Samples, Images, Sounds, Colors, Text</em> and post <code>Your Name -- [Title](URL)</code> under <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Homework Links&nbsp;↗</span></a> (inspect Siyin &amp; Yuyuan examples first).</td>
        </tr>
      </tbody>
    </table>

    <table class="manifest-index zh-main-prose" aria-label="第 12 周作业总览清单">
      <thead>
        <tr><th>步骤</th><th>作业任务与对应章节</th></tr>
      </thead>
      <tbody>
        <tr>
          <td class="step-num">01 · 读前假设</td>
          <td><a href="#part-1-before-reading">提出改进“随机打乱单词”的假说</a> — 对照 <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>cgHx2OeKd</code>&nbsp;↗</span></a> 与 <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>gqA1THrae</code>&nbsp;↗</span></a>，并在 Plate I 实时对比。</td>
        </tr>
        <tr>
          <td class="step-num">02 · 主任务 MAIN TASK</td>
          <td><a href="#part-2-main-reading"><strong>完整精读 (§1–§5) + 1✓ / 1? + 理解之义</strong></a> — 阅读《机器在阅读测验胜过人类，但它们真懂了吗？》（<a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU <span class="no-orphan">共享文档&nbsp;↗</span></a> · <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta <span class="no-orphan">原文&nbsp;↗</span></a>），标出 <strong>1 处懂了 (✓)</strong> 与 <strong>1 处困惑 (?)</strong>（勿与同学重复），回答“理解”的含义。</td>
        </tr>
        <tr>
          <td class="step-num">03 · 选读与大模型桥接</td>
          <td><a href="#part-3-modern-llms"><strong>选读：</strong><em>What is a transformer?</em> 与现代大模型原理</a> — 离线四步精讲 <code>Q·K/√d_k</code> 推导（<a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>b.terryjack</code>&nbsp;↗</span></a>），并在 Plate VI 体验 BPE 与编码/解码器差异。</td>
        </tr>
        <tr>
          <td class="step-num">04 · 视频、代码与练习表</td>
          <td><a href="#part-4-code-and-ml5"><strong>观看教程与全部 8 项课堂资源</strong></a> + <a href="#part-4-ml5-worksheet"><strong>Worksheet 练习表 (<code>16xsTwD2</code>)</strong></a> — <em>Teachable Machine</em>（<a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>kwcillcWOg0</code>&nbsp;↗</span></a>）、<a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">More ml5 <span class="no-orphan">Examples&nbsp;↗</span></a> | <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Documentation&nbsp;↗</span></a> 与 <code>05_text.md</code> 边界避坑。</td>
        </tr>
        <tr>
          <td class="step-num">05 · 素材、博文与 Wiki 提交</td>
          <td><a href="#part-5-homework-notes"><strong>整理期末 6 类素材并提交 Wiki 链接</strong></a> — 收集 <em>问题、代码样例、图像、声音、色彩、文本</em>，按 <code>Your Name -- [Title](URL)</code> 发至 <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Homework Links&nbsp;↗</span></a>（先参考 Siyin 与 Yuyuan 范例）。</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">双语阅读手稿</span>右栏随正文段落实时对照中文导读、研究者背景与冷知识；顶部可随时切换 <code>Parallel</code> / <code>EN</code> / <code>中文</code> 或 <code>Darkroom</code> / <code>Paper</code> 纸感阅读模式。
    </p>
    <p class="sidenote">
      <span class="sidenote-num">¹</span>
      <span class="en-main-prose">Click any key paragraph inside <strong>§1–§5</strong> to mark <code>✓</code> (understood) or <code>?</code> (open question) — your selection automatically populates the <a href="#part-5-homework-notes">5-Section Notebook</a> below.</span>
      <span class="zh-main-prose">点击 <strong>§1–§5</strong> 任意核心段落即可轻标 <code>✓</code>（已理解）或 <code>?</code>（我的疑问）——所选内容会自动填入底部 <a href="#part-5-homework-notes">5 步作业手记</a>。</span>
    </p>
  </div>

  {build_plate_0_hero()}
</section>
""".strip()


def build_part_1_before_reading() -> str:
    return f"""
<section id="part-1-before-reading" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral"><span class="en-main-prose">Part I · Before Reading (~5 min)</span><span class="zh-main-prose">第一部分 · 读前假说（约 5 分钟）</span></span>
    <h2><span class="en-main-prose">From Bag-of-Words Scramble to Sequence Memory</span><span class="zh-main-prose">从无记忆词袋乱抽到序列转移记忆</span></h2>
    <div class="en-main-prose">
      <p>
        Before opening the essay, examine <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble (<span class="no-orphan"><code>cgHx2OeKd</code>)&nbsp;↗</span></a>. Its tokenization step breaks an input text at whitespace and strips punctuation into a flat array of words, then calls <code>random(words)</code> repeatedly. Every word has an equal, context-free chance of appearing after any other word — producing charming surrealist soup rather than grammar.
      </p>
      <p>
        How do we nudge those generated strings toward <em>"sensical"</em> English? The immediate algorithmic leap (<a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer"><span class="no-orphan"><code>gqA1THrae</code>&nbsp;↗</span></a>) is keeping a <strong>transition table</strong>: instead of one global word jar, build one lookup list per unique word storing only words that actually followed it in the corpus (a <strong>Markov chain</strong>). Expanding memory to the previous 2 words keeps multi-word idioms intact, while <strong>self-attention</strong> leaps ahead by tracking syntactic roles across an entire sentence.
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

    <div class="concept-note en-main-prose">
      <span class="concept-note-title">Step-by-Step Pre-Reading Checklist</span>
      <ul class="guide-checklist">
        <li><strong>1. Inspect <code>cgHx2OeKd</code>:</strong> Trace <code>async setup()</code> → <code>await loadStrings('turkey.txt', process)</code> → <code>splitTokens(line)</code> → <code>random(words)</code>.</li>
        <li><strong>2. Compare in Plate I below:</strong> Toggle between <code>virgeon.txt</code> and <code>turkey.txt</code> comparing <em>0-Memory Word Scramble</em> against <em>Seeded Markov Chain</em>, switching <code>1-Word Chain</code> vs. <code>2-Word Window</code> and clicking <code>Resample Seed</code>.</li>
        <li><strong>3. Formulate a 2–3 sentence theory:</strong> Explain why unigram bag-of-words breaks grammar and how memory (Markov pairs, punctuation stops, or subject–verb roles) makes output more "sensical."</li>
      </ul>
    </div>
    <div class="concept-note zh-main-prose">
      <span class="concept-note-title">读前步骤清单（无需改代码）</span>
      <ul class="guide-checklist">
        <li><strong>1. 读懂 <code>cgHx2OeKd</code>：</strong> 跟踪 <code>async setup()</code> → <code>await loadStrings('turkey.txt', process)</code> → <code>splitTokens(line)</code> → <code>random(words)</code> 的数据流。</li>
        <li><strong>2. 在下方图版 I 对照实验：</strong> 切换 <code>virgeon.txt</code> 与 <code>turkey.txt</code>，对照 <em>零记忆随机抽词</em> 与 <em>定种子马尔可夫词链</em>，切换 <code>1-Word Chain</code> / <code>2-Word Window</code> 并点击 <code>重抽种子</code>。</li>
        <li><strong>3. 写出 2–3 句改进假说：</strong> 指出“无记忆词袋”为什么失真，并说明如何用紧邻转移、句末标点或句法角色让序列更自然。</li>
      </ul>
    </div>

    <div class="starter-box" data-active-starter="en" aria-label="Pre-Reading Hypothesis Editable Starter">
      <div class="starter-head">
        <span class="starter-badge">[Editable Starter · EN / 中文] · <span class="en-main-prose">Pre-Reading Hypothesis</span><span class="zh-main-prose">读前假说草稿</span></span>
        <div class="distill-inline-controls starter-lang-switch" role="group" aria-label="Starter draft language">
          <button type="button" class="distill-inline-btn" data-starter-tab="en" aria-pressed="true">EN</button>
          <span class="distill-sep" aria-hidden="true">·</span>
          <button type="button" class="distill-inline-btn" data-starter-tab="zh" aria-pressed="false">中文</button>
        </div>
      </div>
      <div class="lang-en">
        <label class="starter-field-label" for="inline-theory-en">English Starter (syncs with Step 1 Notebook — edit into your own voice)</label>
        <textarea id="inline-theory-en" class="starter-textarea" rows="3" data-sync-hw-field="theory" data-starter-lang="en"></textarea>
        <div class="starter-actions">
          <button type="button" class="distill-inline-btn" data-apply-starter="theory" data-starter-lang="en">Sync EN Hypothesis to Notebook</button>
          <span class="starter-status" data-starter-status="theory-en" aria-live="polite"></span>
        </div>
      </div>
      <div class="lang-zh">
        <label class="starter-field-label" for="inline-theory-zh">中文可编辑草稿（自动同步至作业手记 Step 1）</label>
        <textarea id="inline-theory-zh" class="starter-textarea" rows="3" data-sync-hw-field="theory" data-starter-lang="zh"></textarea>
        <div class="starter-actions">
          <button type="button" class="distill-inline-btn" data-apply-starter="theory" data-starter-lang="zh">同步中文假说到手记</button>
          <span class="starter-status" data-starter-status="theory-zh" aria-live="polite"></span>
        </div>
      </div>
    </div>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">I · 课前算法假设</span><code>Random Word Scramble</code> 相当于“零记忆词袋”。改成 <strong>Markov 链</strong>（跟踪紧邻后继词）和 <strong>双词窗口</strong> 后，词语衔接自然很多；现代 Transformer 更进一步，在整句话范围内对齐主谓宾关系。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag"><span class="en-main-prose">No Code Edit Needed</span><span class="zh-main-prose">无需改代码</span></span>
      <span class="en-main-prose">Step 1 asks only for your conceptual diagnosis and 2–3 sentence hypothesis—you do not need to rewrite <code>cgHx2OeKd</code> yet.</span>
      <span class="zh-main-prose">第 1 步只需写出概念诊断与 2–3 句改进假说，暂不需要改写 <code>cgHx2OeKd</code> 源码。</span>
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag"><span class="en-main-prose">1913 Origin</span><span class="zh-main-prose">1913 年起源</span></span>
      <span class="en-main-prose">Andrey Markov invented Markov chains in 1913 by tallying vowel-to-consonant transitions across 20,000 letters of Pushkin's <em>Eugene Onegin</em> by hand.</span>
      <span class="zh-main-prose">马尔可夫于 1913 年手工统计普希金《叶甫盖尼·奥涅金》两万个字母的元辅音转移概率，首次提出马尔可夫链。</span>
    </p>
  </div>

  {build_plate_1_scramble()}
</section>
""".strip()


def build_part_2_main_reading() -> str:
    return f"""
<section id="part-2-main-reading" class="part-band">
  <div class="tufte-row">
    <div class="prose-col">
      <span class="part-numeral"><span class="en-main-prose">Part II · Main Homework Task (~20 min)</span><span class="zh-main-prose">第二部分 · 主线精读任务（约 20 分钟）</span></span>
      <h2><span class="en-main-prose">Machines Beat Humans on a Reading Test. But Do They Understand?</span><span class="zh-main-prose">机器在阅读测验胜过人类，但它们真懂了吗？</span></h2>
      <p class="en-main-prose" style="color:var(--ink-2);">
        Complete illustrated reading across sections <strong>§1–§5</strong> alongside the <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Official Quanta <span class="no-orphan">Essay&nbsp;↗</span></a> and <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google <span class="no-orphan">Doc&nbsp;↗</span></a>. Tap any paragraph below to mark your <strong>1 ✓</strong> or <strong>1 ?</strong>.
      </p>
      <p class="zh-main-prose" style="color:var(--ink-2);">
        与 <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta <span class="no-orphan">原文&nbsp;↗</span></a> 及 <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU <span class="no-orphan">共享文档&nbsp;↗</span></a> 配套精读。点击任意核心段落即可轻标 <code>✓</code>（看懂处）或 <code>?</code>（疑问点），自动同步到底部作业手记；点击虚线术语可展开中文词解。
      </p>
    </div>
    <div class="margin-col">
      <p class="sidenote">
        <span class="sidenote-num">†</span>
        <span class="en-main-prose"><strong>Rule check:</strong> Read classmates' highlights in the Google Doc first so you highlight one genuinely distinct insight (✓) and one genuine question (?).</span>
        <span class="zh-main-prose"><strong>批注提醒：</strong>先在共享 Google Doc 查看同学已标内容，确保你的 <code>1✓</code> 与 <code>1?</code> 不与他人重复。</span>
      </p>
    </div>
  </div>

  <!-- §1 -->
  <article id="sec-1" class="reading-sec">
    <div class="tufte-row">
      <div class="prose-col"><h3><span class="en-main-prose">§1 · Introduction — The GLUE Benchmark Leap</span><span class="zh-main-prose">§1 · 引言 — GLUE 阅读理解基准的跃升</span></h3></div>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            In early 2018, New York University computational linguist <strong>Sam Bowman</strong> and collaborators released <span role="button" tabindex="0" class="term-trigger" data-term="glue">GLUE</span> (<em>General Language Understanding Evaluation</em>), assembling nine distinct English inference, paraphrase, sentiment, and grammatical acceptability tests into a single benchmark. Their goal was deliberately diagnostic: expose how brittle statistical machines still were when asked to follow implied meaning rather than count surface keywords.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            2018 年初，纽约大学计算语言学家 <strong>Sam Bowman</strong> 与合作者发布了涵盖九项英语推理、复述判断、情感分析与语法可接受性测验的综合基准 <span role="button" tabindex="0" class="term-trigger" data-term="glue">GLUE</span>。团队的初衷很明确：用多样化的阅读任务照出统计模型在真实语义理解上的短板，证明计算机远未摆脱“关键词匹配”。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§1.1 · 基准初衷</span>9 项任务涵盖蕴含推理、语义等价与句法判断，检验机器能否读懂言外之意。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">¹</span>
          <span class="en-main-prose">Wang et al., 2018, <em>GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding</em>, ICLR 2019.</span>
          <span class="zh-main-prose">Wang 等（2018），《GLUE：多任务自然语言理解基准与分析平台》，ICLR 2019。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-1" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            At launch, the strongest neural systems topped out near <strong>69.0 out of 100</strong>—roughly a D+ classroom grade. Across multi-sentence entailment and pronoun resolution tasks, models stumbled whenever paraphrasing separated a question from its source passage, reinforcing the consensus that deep reading comprehension remained years out of reach.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            基准发布之初，表现最好的神经网络平均分也只有 <strong>69.0 / 100</strong>（大致相当于 D+ 的及格边缘）。只要题干更换措辞或涉及跨句指代，模型就会频频失误，似乎再次印证了“机器真正读懂文章仍遥遥无期”。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§1.2 · 初始成绩</span>69.0 分的 D+ 起跑线，暴露出早期模型在跨句指代与同义改写面前的脆弱性。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">²</span>
          <span class="en-main-prose">April 2018 GLUE launch baseline: single-task BiLSTM + ELMo baselines scored ≤ 69.0.</span>
          <span class="zh-main-prose">2018 年 4 月 GLUE 首发基线：单任务 BiLSTM + ELMo 得分不超过 69.0。</span>
        </p>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            That expectation unraveled inside a single year. In October 2018, Google researchers unveiled <span role="button" tabindex="0" class="term-trigger" data-term="bert">BERT</span>, propelling GLUE performance from 69.0 to <strong>80.5</strong> within six months. When Bowman's group added calibrated human scores in 2019 (averaging roughly <strong>87</strong>), a wave of fine-tuned BERT descendants swiftly overtook the human benchmark on the public leaderboard.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            然而这一判断在一年内被彻底颠覆。2018 年 10 月谷歌推出 <span role="button" tabindex="0" class="term-trigger" data-term="bert">BERT</span>，在短短半年内将 GLUE 成绩拉升至 <strong>80.5</strong>；2019 年研究团队补测人类答题基线（约 <strong>87 分</strong>）后，多款经过微调的 BERT 衍生模型更是在榜单上迅速反超人类。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§1.3 · 半年逆转</span>BERT 从 69 跃至 80.5，2019 年更反超约 87 分的人类平均基线。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">³</span>
          <span class="en-main-prose">Devlin et al., Oct 2018, <em>BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding</em>, NAACL 2019.</span>
          <span class="zh-main-prose">Devlin 等（2018 年 10 月），《BERT：深度双向 Transformer 语言理解预训练》，NAACL 2019。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-1" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            Instead of celebrating comprehension solved, linguists raised an urgent counter-hypothesis named for <span role="button" tabindex="0" class="term-trigger" data-term="clever-hans">Clever Hans</span>—the early-twentieth-century Berlin horse that astonished spectators by tapping out arithmetic sums while actually reading subtle posture cues from its questioners. Had neural networks finally learned to read English, or had they simply mastered involuntary statistical tells hidden inside the exam?
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-1" tabindex="0">
            面对突飞猛进的分数，语言学家没有急于宣布胜利，反而提出“<span role="button" tabindex="0" class="term-trigger" data-term="clever-hans">聪明汉斯</span>”警讯——二十世纪初柏林一匹看似会做算术的马，实则靠偷看提问者微小的身体姿态线索蒙对答案。神经网络究竟是真的看懂了英语，还是悄然学会了利用考卷里的统计漏洞？
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§1.4 · 核心悬念</span>高分究竟代表语义理解，还是“聪明汉斯”式的线索投机？
        </p>
        <p class="sidenote fact-sidenote">
          <span class="fact-tag"><span class="en-main-prose">Historical Check</span><span class="zh-main-prose">历史考证</span></span>
          <span class="en-main-prose">Psychologist Oskar Pfungst disproved Clever Hans in 1907 using blinders: once human cue-leaks vanished, accuracy fell to chance.</span>
          <span class="zh-main-prose">心理学家 Oskar Pfungst 于 1907 年用眼罩实验揭穿了“聪明汉斯”：一旦遮住提问者微表情，马的准确率立刻跌回随机猜测。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-1" hidden></div>
      </aside>
    </div>
  </article>

  {build_plate_2_glue()}

  <!-- §2 -->
  <article id="sec-2" class="reading-sec">
    <div class="tufte-row">
      <div class="prose-col"><h3><span class="en-main-prose">§2 · Writing Their Own Rules — Word Order &amp; Pretraining</span><span class="zh-main-prose">§2 · 自写语法规则 — 词序盲区与无监督预训练</span></h3></div>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            Long before neural benchmarks, philosopher John Searle's <span role="button" tabindex="0" class="term-trigger" data-term="chinese-room">Chinese Room</span> thought experiment challenged whether manipulating symbols by a flawless lookup manual could ever count as genuine understanding. Yet early language engineers encountered an even more practical roadblock: natural English is so saturated with ambiguity, idiom, and world context that writing an explicit rulebook for every grammatical edge case proved impossible.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            早在深度学习兴起前，哲学家 John Searle 就以“<span role="button" tabindex="0" class="term-trigger" data-term="chinese-room">中文屋</span>”思想实验质疑：照着完美符号规则手册查表应答，是否等同于真正理解？而工程界最先撞上的却是更现实的南墙——日常英语充满歧义、习语与语境依赖，人工根本无法穷尽所有语法规则。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§2.1 · 规则困境</span>中文屋之问之外，人工语法规则库也无法覆盖真实语言的开放变化。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">⁴</span>
          <span class="en-main-prose">Searle, 1980, <em>Minds, Brains, and Programs</em>, Behavioral and Brain Sciences 3(3).</span>
          <span class="zh-main-prose">Searle（1980），《心智、大脑与程序》（中文屋思想实验出处）。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-2" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            Prior to 2018, systems sidestepped hand-written rules with <span role="button" tabindex="0" class="term-trigger" data-term="embeddings">word embeddings</span>—dense geometric dictionaries learned from co-occurrence statistics that placed synonyms and analogies near one another. Useful as those vectors were for topic similarity, they treated a sentence primarily as an unordered inventory of vocabulary items rather than a structured grammatical event.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            2018 年之前，主流系统改用从共现统计中学得的<span role="button" tabindex="0" class="term-trigger" data-term="embeddings">静态词向量</span>——它像一本高维几何词典，能把近义词排在相近位置，却往往把整句话简化为无序词汇的集合，无法刻画句法结构。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§2.2 · 静态词向量</span>能捕捉词义相似性，却丢失句子内部的主谓宾结构关系。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">⁵</span>
          <span class="en-main-prose">Mikolov et al., 2013 <em>Word2Vec</em>; Pennington et al., 2014 <em>GloVe</em>.</span>
          <span class="zh-main-prose">Mikolov 等（2013）<em>Word2Vec</em>；Pennington 等（2014）<em>GloVe</em>。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-2" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            Linguist <strong>Tal Linzen</strong> pinpointed why bag-of-words representations collapse on comprehension: <em>"a man bit the dog"</em> and <em>"a dog bit the man"</em> contain the exact same five words, yet reversing word order completely inverts who acted and who suffered. Through targeted syntax probing—checking whether models track subject-verb agreement across distracting nested clauses—Linzen showed that grasping meaning requires recovering hierarchical grammatical roles, not merely tallying word frequencies.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            语言学家 <strong>Tal Linzen</strong> 用极简对比点破词袋模型的盲区：“人咬狗（a man bit the dog）”与“狗咬人（a dog bit the man）”包含完全相同的五个词，仅因语序调换就使施事与受事彻底反转。通过主谓一致等句法探针测试，Linzen 证明：真正理解句子必须重建层层嵌套的语法角色。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§2.3 · 语序探针</span>相同五词因语序翻转语义截然相反，迫使模型必须识别主谓宾结构。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">⁶</span>
          <span class="en-main-prose">Linzen, Dupoux &amp; Goldberg, 2016, <em>Assessing the Ability of LSTMs to Learn Syntax-Sensitive Dependencies</em>, TACL; inspect Plate III below.</span>
          <span class="zh-main-prose">Linzen 等（2016）句法依存探针研究；可在下方图版 III 交互验证。</span>
        </p>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            <span role="button" tabindex="0" class="term-trigger" data-term="pretraining">Pretraining and fine-tuning</span> broke that stalemate without human-labeled grammar trees. First, a network reads billions of raw sentences predicting upcoming or missing words, compelling its weights to induce syntax and word-order dependencies on its own; next, teams adapt that general foundation onto a smaller downstream task like GLUE—a paradigm OpenAI's first <strong>GPT</strong> demonstrated by lifting GLUE to <strong>72.8</strong> in June 2018.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-2" tabindex="0">
            “<span role="button" tabindex="0" class="term-trigger" data-term="pretraining">先预训练、后微调</span>”的两段式范式无需人工标注语法树便打破了僵局：模型先在数十亿句原生文本里反复练习预测下一个词或填补空词，迫使内部权重自主归纳语序与句法规律；随后再针对 GLUE 等具体任务做轻量微调——2018 年 6 月 OpenAI 的初代 <strong>GPT</strong> 便借此将成绩推至 <strong>72.8</strong>。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§2.4 · 自主学语法</span>靠海量无标注“猜词”自学句法，再微调适配下游任务。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">⁷</span>
          <span class="en-main-prose">Radford et al., Jun 2018, <em>Improving Language Understanding by Generative Pre-Training</em>.</span>
          <span class="zh-main-prose">Radford 等（2018 年 6 月），《通过生成式预训练提升语言理解》（GPT-1）。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-2" hidden></div>
      </aside>
    </div>
  </article>

  {build_plate_3_word_order()}

  <!-- §3 -->
  <article id="sec-3" class="reading-sec">
    <div class="tufte-row">
      <div class="prose-col"><h3><span class="en-main-prose">§3 · A Powerful Recipe — BERT, Treelike Attention &amp; Masking</span><span class="zh-main-prose">§3 · 强大的配方 — BERT、树状注意力与双向掩码</span></h3></div>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            Rather than inventing an exotic new learning primitive from scratch, <strong>BERT</strong> succeeded as an unusually potent <strong>recipe</strong>—and an open, downloadable foundation. Researcher <strong>Omer Levy</strong> compared BERT's pretrained weights to a <strong>prebaked pie crust</strong>: instead of every research group baking computational infrastructure from flour and butter, anyone could download the shared base and fine-tune it with their own task filling.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            <strong>BERT</strong> 的惊艳并非源于某项孤立的全新算法，而在于把已有积木组合成一份可复用的“<strong>通用配方</strong>”。研究者 <strong>Omer Levy</strong> 将其预训练权重比作“<strong>预先烤好的派皮</strong>”：各实验室无需从零耗费巨资训练底座，只需下载现成底座，填入各自任务的数据即可微调上线。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§3.1 · 派皮配方</span>Omer Levy 将 BERT 比作可下载复用的“预烤派皮”，大幅降低迁移学习门槛。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">⁸</span>
          <span class="en-main-prose">BERT fused three existing ingredients at scale: deep pretraining, Transformer attention, and masked prediction.</span>
          <span class="zh-main-prose">BERT 大规模融合了三味既有积木：深度预训练、Transformer 注意力与掩码填空。</span>
        </p>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            The architectural centerpiece was <strong>Jakob Uszkoreit</strong> and colleagues' <span role="button" tabindex="0" class="term-trigger" data-term="transformer">Transformer</span>. Older recurrent networks processed text strictly one token after another from left to right, losing signal across long intervening clauses. By contrast, Transformer self-attention lets every token weigh every other token simultaneously in parallel—forming overlaid <span role="button" tabindex="0" class="term-trigger" data-term="treelike">treelike</span> connections that link a verb directly to its distant subject and object while routing around filler phrases.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            配方中的架构核心是 <strong>Jakob Uszkoreit</strong> 等人提出的 <span role="button" tabindex="0" class="term-trigger" data-term="transformer">Transformer</span>。传统循环网络只能逐词从左向右扫描，遇到长定语就容易遗忘开头；而自注意力机制让句中每个词同时直接关联其余所有词，在多层网络中自发编织出跳过修饰废话、直连远距离主谓宾的“<span role="button" tabindex="0" class="term-trigger" data-term="treelike">树状语法关联</span>”。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§3.2 · 树状注意力</span>告别逐词遗忘，并行连线让动词直达远处的真正主语与宾语。
        </p>
        <p class="sidenote fact-sidenote">
          <span class="fact-tag"><span class="en-main-prose">Trivia</span><span class="zh-main-prose">冷知识</span></span>
          <span class="en-main-prose">Vaswani, Shazeer, Parmar, Uszkoreit et al. (2017) <em>Attention Is All You Need</em>—all 8 authors later founded or led major AI labs.</span>
          <span class="zh-main-prose">2017 年论文《Attention Is All You Need》的 8 位作者后来几乎全部创立或领衔了主流大模型实验室。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-3" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            BERT's third ingredient was bidirectional <span role="button" tabindex="0" class="term-trigger" data-term="masked-lm">masked language modeling</span>. Whereas unidirectional models like GPT-1 read strictly left-to-right and could not peek ahead at disambiguating clues (<em>"river bank"</em> vs. <em>"credit bank"</em>), BERT hid roughly 15% of tokens inside each training sentence—such as masking <em>born</em> in <em>"George Bush was <code>[MASK]</code> in Connecticut in 1946"</em>—forcing the network to fuse evidence from both left and right context at once.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            第三味关键原料是<span role="button" tabindex="0" class="term-trigger" data-term="masked-lm">双向掩码语言建模（Masked LM）</span>。早期的单向模型只能从左往右猜，读到“bank”时看不到后面是“river”还是“credit”；BERT 则像做双向“Mad-Libs 完形填空”，随机遮盖句中约 15% 的词（例如在 <em>"George Bush was [MASK] in Connecticut in 1946"</em> 中猜出 <em>born</em>），逼着模型同时融合左右两侧语境。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§3.3 · 双向填空</span>遮掉约 15% 中间词，迫使模型左右互参才能锁定词义。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">⁹</span>
          <span class="en-main-prose">Devlin et al. masked 15% of WordPiece tokens per sequence so bidirectional attention stayed uncheated.</span>
          <span class="zh-main-prose">Devlin 等在每条序列随机掩盖约 15% 的 WordPiece 子词，防止双向模型偷看答案。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-3" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            Crucially, Google released BERT's pretrained checkpoints openly rather than keeping them behind an API. Within weeks, university labs and domain teams adapted that single recipe to biomedical abstracts, legal contracts, and multilingual question answering—proving that general syntactic representations transferred cleanly far beyond GLUE's nine original tasks.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-3" tabindex="0">
            更具深远影响的是谷歌公开了预训练权重而非仅留内部调用。几周之内，高校与各领域团队便将同一套底座迁移至生物医学文献、法律合同与多语问答中，证明通用句法表征能够迅速泛化到 GLUE 九项测试之外的广泛场景。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§3.4 · 开源扩散</span>预训练权重开放使中小团队无需百万算力也能微调前沿模型。
        </p>
      </aside>
    </div>
  </article>

  {build_plate_4_bert_recipe()}

  <!-- §4 -->
  <article id="sec-4" class="reading-sec">
    <div class="tufte-row">
      <div class="prose-col"><h3><span class="en-main-prose">§4 · Refining the Recipe vs. The Deeper Scientific Puzzle</span><span class="zh-main-prose">§4 · 打磨配方 vs. 更深层的科学追问</span></h3></div>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-4" tabindex="0">
            Throughout 2019, research groups traded GLUE's top slot almost weekly by tuning BERT's training recipe rather than altering its core premise. Meta's <span role="button" tabindex="0" class="term-trigger" data-term="roberta">RoBERTa</span> (led by <strong>Myle Ott</strong>) showed the original model had been undertrained—scaling clean web corpora tenfold, enlarging batches, dropping the next-sentence objective, and training longer—while Google's parameter-sharing <strong>ALBERT</strong> pushed efficiency and scores higher still.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-4" tabindex="0">
            整个 2019 年，各大实验室几乎每周都在刷新 GLUE 榜首，但靠的主要不是重构底层机制，而是不断打磨训练配方：Meta 团队（由 <strong>Myle Ott</strong> 领衔）的 <span role="button" tabindex="0" class="term-trigger" data-term="roberta">RoBERTa</span> 发现原版 BERT 远未训透，遂将数据扩充十倍、加大批次并去掉下一句预测任务；随后谷歌 <strong>ALBERT</strong> 又通过跨层参数共享再度冲顶。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§4.1 · 刷榜竞赛</span>RoBERTa 扩充十倍语料与训练时长，ALBERT 共享参数，轮流登顶榜单。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">¹⁰</span>
          <span class="en-main-prose">Liu et al., Jul 2019 <em>RoBERTa</em>; Lan et al., Sep 2019 <em>ALBERT</em>.</span>
          <span class="zh-main-prose">Liu 等（2019 年 7 月）<em>RoBERTa</em>；Lan 等（2019 年 9 月）<em>ALBERT</em>。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-4" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-4" tabindex="0">
            Yet <strong>Tal Linzen</strong> cautioned against mistaking leaderboard engineering for scientific clarity. Adjusting batch sizes, masking schedules, and corpus volume resembles refining a pie-baking recipe: discovering that colder butter and a hotter oven yield a flakier crust improves the pastry without explaining the underlying chemistry. Likewise, <span role="button" tabindex="0" class="term-trigger" data-term="linzen">higher GLUE accuracy alone cannot tell us whether a model got answers right for the right reasons</span>.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-4" tabindex="0">
            然而 <strong>Tal Linzen</strong> 提醒学界：切勿把工程刷榜误当成科学解释。调节批次大小、训练步数与语料规模，好比不断改良“烤派手艺”——知道黄油更冷、火候更足能让派皮更酥脆，并不等于搞懂了背后的热力学与化学机理；同理，<span role="button" tabindex="0" class="term-trigger" data-term="linzen">分数上涨本身无法证明模型究竟是“靠真懂答对”，还是“靠投机答对”</span>。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§4.2 · 烤派 vs. 科学</span>调大算力与数据能刷高分，却并未回答模型是否“因理解而答对”。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">¹¹</span>
          <span class="en-main-prose">Linzen, 2020, <em>How Can We Accelerate Progress Towards Human-like Linguistic Generalization?</em>, ACL.</span>
          <span class="zh-main-prose">Linzen（2020），《如何推动类人语言泛化能力的科学进展？》，ACL。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-4" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-4" tabindex="0">
            Economists call the resulting trap <strong>Goodhart's Law</strong>: once a benchmark score becomes the primary optimization target, it ceases to be a trustworthy measure of the underlying capability. Whenever neural networks are tuned repeatedly against a fixed public test distribution, they become extraordinarily skilled at exploiting subtle stylistic patterns shared between training examples and test prompts—setting the stage for probing experiments that strip those surface clues away.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-4" tabindex="0">
            经济学将其称为<strong>古德哈特定律</strong>：当一项评估指标本身变成直接追逐的目标，它便不再是可靠的衡量尺度。模型在固定公开测试分布上被反复微调优化时，会极其敏锐地捕捉训练集与测试题之间隐含的风格偏见，这也促使研究者转而设计“剥离表面线索”的对抗性检验。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§4.3 · 古德哈特定律</span>一旦分数成为优化目标，模型就会迎合考卷偏见；2024 年 GSM-Symbolic 改写措辞后大模型同样大幅掉分。
        </p>
        <p class="sidenote fact-sidenote">
          <span class="fact-tag"><span class="en-main-prose">Goodhart Echo</span><span class="zh-main-prose">古德哈特回响</span></span>
          <span class="en-main-prose">In 2024, Apple's GSM-Symbolic study showed modern LLMs drop noticeably when names or clauses in familiar math benchmarks are perturbed.</span>
          <span class="zh-main-prose">2024 年苹果 GSM-Symbolic 研究表明，哪怕只替换数学基准里的人名或条件子句，前沿大模型的准确率也会明显下滑。</span>
        </p>
      </aside>
    </div>
  </article>

  <!-- §5 -->
  <article id="sec-5" class="reading-sec">
    <div class="tufte-row">
      <div class="prose-col"><h3><span class="en-main-prose">§5 · Clever but Not Smart — When Scrubbing <code>"not"</code> Collapses BERT</span><span class="zh-main-prose">§5 · 聪明却不真懂 — 洗掉 <code>"not"</code> 后 BERT 的瞬间崩塌</span></h3></div>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            Investigators caught BERT playing Clever Hans on an argument-reasoning comprehension task where readers must pick which implicit warrant justifies a claim. Untrained humans averaged <strong>80</strong> and fine-tuned BERT scored <strong>77</strong>—an apparently near-human result until researchers audited what signal drove the network's choices. Because crowdworkers who authored valid warrants happened to use negation unevenly, a trivial <span role="button" tabindex="0" class="term-trigger" data-term="spurious">spurious heuristic</span>—blindly choosing whichever candidate contained the word <code>"not"</code>—achieved <strong>61%</strong> accuracy on its own.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            语言学家很快在一项“论证推理理解”测验中抓到了 BERT 的现行。任务要求选出支撑论点的隐含前提，未经训练的人类平均拿 <strong>80 分</strong>，微调 BERT 拿 <strong>77 分</strong>，看似难分伯仲；但研究者拆解模型依据后发现，由于众包出题人在撰写正确选项时无意间更常使用否定词，仅仅依靠这种<span role="button" tabindex="0" class="term-trigger" data-term="spurious">表面统计捷径</span>（死盯 <code>"not"</code> 一词）就能独自蒙对 <strong>61%</strong>！
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§5.1 · 抓住漏洞</span>仅靠匹配无关逻辑的 <code>"not"</code> 一词就能拿到 61%，暴露出众包数据里的隐形泄露。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">¹²</span>
          <span class="en-main-prose">Niven &amp; Kao, 2019, <em>Probing Neural Network Comprehension of Natural Language Arguments</em>, ACL 2019.</span>
          <span class="zh-main-prose">Niven &amp; Kao（2019），《探测神经网络对自然语言论证的理解》，ACL 2019。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-5" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            To separate genuine reasoning from accidental wording leaks, the researchers constructed an adversarially balanced test set where <code>"not"</code> and similar lexical giveaways appeared symmetrically in both right and wrong answers. Under that scrubbed condition, human readers still scored <strong>80</strong>, while <strong>BERT collapsed 24 points from 77 down to 53</strong>—barely distinguishable from flipping a 50/50 coin.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            为了剥离语言投机、检验真实推理，研究者构造了彻底平衡的对照组，使 <code>"not"</code> 等表面提示词在正误选项中均等出现。结果，人类读者依然稳拿 <strong>80 分</strong>，<strong>BERT 却瞬间暴跌 24 分，从 77 跌至 53 分</strong>——几乎退化到 50% 抛硬币瞎猜的水平。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§5.2 · 77 → 53 崩塌</span>洗去偶然词频偏见后人类稳守 80 分，BERT 跌回抛硬币。
        </p>
        <p class="sidenote fact-sidenote">
          <span class="fact-tag"><span class="en-main-prose">Interactive Slope</span><span class="zh-main-prose">交互斜率图</span></span>
          <span class="en-main-prose">Scrub cues from <code>0%</code> to <code>100%</code> in <strong>Plate V</strong> below to see the 24-point collapse against flat human comprehension.</span>
          <span class="zh-main-prose">在下方<strong>图版 V</strong>将清洗比例从 <code>0%</code> 拖至 <code>100%</code>，即可亲眼见证这 24 分断崖下跌。</span>
        </p>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            Parallel diagnostics revealed the same fragility across inference benchmarks. Tal Linzen's group built <span role="button" tabindex="0" class="term-trigger" data-term="hans">HANS</span> (<em>Heuristic Analysis for NLI Systems</em>) to test sentences with overlapping words and flipped roles—such as <em>"The doctor was paid by the actor"</em> versus <em>"The actor paid the doctor"</em>—where models relying on word overlap failed catastrophically. Meanwhile, <strong>Yejin Choi's</strong> team developed <span role="button" tabindex="0" class="term-trigger" data-term="adv-filter">adversarial filtering</span> to systematically scrub predictable dataset artifacts while keeping tasks cleanly solvable for human readers.
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            多项独立诊断工具印证了同一种脆弱性。Tal Linzen 团队设计了 <span role="button" tabindex="0" class="term-trigger" data-term="hans">HANS</span> 对抗集，专测词面高度重合但主客反转的陷阱（如“医生被演员付钱”是否蕴含“演员付钱给医生”）；<strong>Yejin Choi</strong> 团队则提出<span role="button" tabindex="0" class="term-trigger" data-term="adv-filter">对抗过滤（Adversarial Filtering）</span>，在不降低人类答题正确率的前提下系统清除容易被算法投机利用的统计偏见。
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§5.3 · 诊断工具</span>Linzen 的 HANS 专打词袋重叠捷径，Choi 的对抗过滤清除数据集人工痕迹。
        </p>
        <p class="sidenote">
          <span class="sidenote-num">¹³</span>
          <span class="en-main-prose">McCoy, Pavlick &amp; Linzen, 2019 <em>HANS</em>; Zellers et al. / Choi, 2018–2019 <em>SWAG / Adversarial Filtering</em>.</span>
          <span class="zh-main-prose">McCoy, Pavlick &amp; Linzen（2019）<em>HANS</em>；Zellers / Yejin Choi（2018–2019）对抗过滤。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-5" hidden></div>
      </aside>
    </div>

    <div class="tufte-row">
      <div class="prose-col">
        <div class="en-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            Recognizing that narrow test distributions hide brittle reasoning, <strong>Anna Rogers</strong>, <strong>Sam Bowman</strong>, and collaborators introduced <span role="button" tabindex="0" class="term-trigger" data-term="superglue">SuperGLUE</span>—a tougher suite demanding multi-sentence commonsense and causal consistency. Even there, the overarching lesson endures: fine-tuned models excel at adapting to specific statistical distributions without acquiring grounded, open-world understanding, bringing us face-to-face with Week 12's central question: <em>what does it truly mean to understand something?</em>
          </p>
        </div>
        <div class="zh-main-prose">
          <p class="markable-p" data-sec="sec-5" tabindex="0">
            意识到窄分布高分容易掩盖脆弱推理，<strong>Anna Rogers</strong> 与 <strong>Sam Bowman</strong> 等人推出了难度更高的 <span role="button" tabindex="0" class="term-trigger" data-term="superglue">SuperGLUE</span> 基准。即便榜单不断升级，核心科学结论依然清醒：微调模型擅长适应特定数据集分布，却不等于具备扎实、可迁移的真实世界理解——这也把我们直接带回本周作业的哲学终问：<strong>到底什么才算“真正理解”一件事？</strong>
          </p>
        </div>
      </div>
      <aside class="margin-col">
        <p class="sidenote zh-sidenote">
          <span class="zh-tag">§5.4 · SuperGLUE 与哲学终问</span>Rogers 与 Bowman 推出更难的 SuperGLUE，最终把问题交还给你：何为“理解”？
        </p>
        <p class="sidenote">
          <span class="sidenote-num">¹⁴</span>
          <span class="en-main-prose">Wang et al., 2019 <em>SuperGLUE</em>; Rogers, Kovaleva &amp; Rumshisky, 2020 <em>A Primer in BERTology</em>.</span>
          <span class="zh-main-prose">Wang 等（2019）<em>SuperGLUE</em>；Rogers 等（2020）《BERTology 综述》。</span>
        </p>
        <div class="inline-glossary-note" data-margin-glossary="sec-5" hidden></div>
      </aside>
    </div>
  </article>

  {build_plate_5_slopegraph()}

  <div id="part-2-understanding-guide" class="tufte-row">
    <div class="prose-col">
      <div class="concept-note is-amber en-main-prose">
        <span class="concept-note-title">Essential Concept Notes · What Does It Mean to Understand?</span>
        <p>
          Synthesizing §1–§5 gives four concrete tests that separate <strong>statistical pattern-matching</strong> from <strong>genuine comprehension</strong>:
        </p>
        <ul class="guide-checklist">
          <li><strong>1. John Searle's Chinese Room (Syntax vs. Semantics):</strong> Manipulating symbols by formal rules can pass surface fluency checks without grounding words in real-world meaning or intent.</li>
          <li><strong>2. Clever Hans Effect (<code>77 → 53</code>):</strong> When accidental cues such as <code>"not"</code> were scrubbed from the Argument Reasoning Comprehension Task, BERT fell from <code>77</code> to near-chance <code>53</code> while humans stayed at <code>80</code>.</li>
          <li><strong>3. Tal Linzen's Role-Binding (<code>HANS</code>):</strong> Bag-of-words embeddings collapse <code>"a man bit the dog"</code> and <code>"a dog bit the man"</code>; true comprehension tracks who acted on whom even under reversed phrasing.</li>
          <li><strong>4. Goodhart's Law:</strong> Once a benchmark score (GLUE <code>80.5+</code>) becomes the optimization target, systems overfit dataset artifacts unless checked by adversarial filtering and <code>SuperGLUE</code>.</li>
        </ul>
      </div>
      <div class="concept-note is-amber zh-main-prose">
        <span class="concept-note-title">核心概念笔记 · “理解”究竟意味着什么？</span>
        <p>
          综合 §1–§5，可以用四个标尺区分<strong>表面统计拟合</strong>与<strong>真正理解</strong>：
        </p>
        <ul class="guide-checklist">
          <li><strong>1. John Searle“中文屋”（句法 ≠ 语义）：</strong> 仅按形式规则搬运符号，即使输出流畅，也未必理解词语指向的现实世界对象与意图。</li>
          <li><strong>2. 聪明汉斯效应（<code>77 → 53</code>）：</strong> 论证推理任务中清除 <code>"not"</code> 等偶然线索后，BERT 准确率从 <code>77</code> 暴跌至接近猜硬币的 <code>53</code>，而人类仍稳在 <code>80</code>。</li>
          <li><strong>3. Tal Linzen 句法角色测试（<code>HANS</code>）：</strong> 词袋模型分不清“人咬狗”和“狗咬人”；真正理解必须在词序反转后依然分清施事与受事。</li>
          <li><strong>4. 古德哈特定律：</strong> 当排行榜分数成为目标时，模型往往靠数据集捷径刷分，必须靠对抗过滤与 <code>SuperGLUE</code> 才能检验真能力。</li>
        </ul>
      </div>

      <div class="concept-note en-main-prose">
        <span class="concept-note-title">NYU Shared Google Doc (1✓ / 1?) Non-Duplication Checklist</span>
        <ul class="guide-checklist">
          <li><strong>Step A:</strong> Open the <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google Doc&nbsp;↗</a> and scan existing classmate highlights first (most peers cluster in §1—try §3–§5 or Plate II–V).</li>
          <li><strong>Step B:</strong> Highlight <strong>1 thing you understand (<code>1✓</code>)</strong> on an unclaimed passage and add a short comment explaining <em>why</em> it clicked.</li>
          <li><strong>Step C:</strong> Highlight <strong>1 thing you don't understand (<code>1?</code>)</strong> and pose one concrete question rather than a vague "I'm confused."</li>
          <li><strong>Step D:</strong> Summarize your answer to <em>"What does it mean to understand something?"</em> in your blog reflection.</li>
        </ul>
      </div>
      <div class="concept-note zh-main-prose">
        <span class="concept-note-title">NYU 共享 Google Doc（1✓ / 1?）防撞车清单</span>
        <ul class="guide-checklist">
          <li><strong>步骤 A：</strong> 打开共享文档先浏览同学已批注的位置（多数人集中在 §1，建议优先挑选 §3–§5 段落）。</li>
          <li><strong>步骤 B：</strong> 挑选尚未被占用的句子标记 <strong>1✓（我理解的点）</strong>，并用 1–2 句话写清理由。</li>
          <li><strong>步骤 C：</strong> 标记 <strong>1?（我的疑问）</strong>，提出可讨论的具体问题，避免笼统写“没看懂”。</li>
          <li><strong>步骤 D：</strong> 结合“聪明汉斯”与“中文屋”，写下你对“什么是理解”的个人回答。</li>
        </ul>
      </div>

      <div class="starter-box" data-active-starter="en" aria-label="Reading 1 Check 1 Question and Meaning Editable Starters">
        <div class="starter-head">
          <span class="starter-badge">[Editable Starter · EN / 中文] · <span class="en-main-prose">1✓ Understand, 1? Question &amp; Meaning (Do Not Copy Classmates Verbatim)</span><span class="zh-main-prose">1✓ 理解点、1? 疑问与“理解之义”（请改写为个人表述）</span></span>
          <div class="distill-inline-controls starter-lang-switch" role="group" aria-label="Starter draft language">
            <button type="button" class="distill-inline-btn" data-starter-tab="en" aria-pressed="true">EN</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-starter-tab="zh" aria-pressed="false">中文</button>
          </div>
        </div>
        <div class="lang-en">
          <label class="starter-field-label" for="inline-understand-en">1✓ Thing I Understand (EN Starter)</label>
          <textarea id="inline-understand-en" class="starter-textarea" rows="3" data-sync-hw-field="understandHighlight" data-starter-lang="en"></textarea>
          <label class="starter-field-label" for="inline-question-en">1? Thing I Don't Understand (EN Starter)</label>
          <textarea id="inline-question-en" class="starter-textarea" rows="3" data-sync-hw-field="questionHighlight" data-starter-lang="en"></textarea>
          <label class="starter-field-label" for="inline-meaning-en">What Does It Mean to Understand? (EN Starter)</label>
          <textarea id="inline-meaning-en" class="starter-textarea" rows="3" data-sync-hw-field="meaningAnswer" data-starter-lang="en"></textarea>
          <div class="starter-actions">
            <button type="button" class="distill-inline-btn" data-apply-starter="reading" data-starter-lang="en">Sync EN Reading Starters to Notebook</button>
            <span class="starter-status" data-starter-status="reading-en" aria-live="polite"></span>
          </div>
        </div>
        <div class="lang-zh">
          <label class="starter-field-label" for="inline-understand-zh">1✓ 我理解的要点（中文草稿）</label>
          <textarea id="inline-understand-zh" class="starter-textarea" rows="3" data-sync-hw-field="understandHighlight" data-starter-lang="zh"></textarea>
          <label class="starter-field-label" for="inline-question-zh">1? 我想深究的问题（中文草稿）</label>
          <textarea id="inline-question-zh" class="starter-textarea" rows="3" data-sync-hw-field="questionHighlight" data-starter-lang="zh"></textarea>
          <label class="starter-field-label" for="inline-meaning-zh">理解意味着什么？（中文草稿）</label>
          <textarea id="inline-meaning-zh" class="starter-textarea" rows="3" data-sync-hw-field="meaningAnswer" data-starter-lang="zh"></textarea>
          <div class="starter-actions">
            <button type="button" class="distill-inline-btn" data-apply-starter="reading" data-starter-lang="zh">同步中文阅读笔记到手记</button>
            <span class="starter-status" data-starter-status="reading-zh" aria-live="polite"></span>
          </div>
        </div>
      </div>
    </div>
    <div class="margin-col">
      <p class="sidenote zh-sidenote">
        <span class="zh-tag">II · 共享文档提示</span>NYU <code>1WF1r</code> 共享文档需登录学校账号；尽量挑选 §3–§5 段落做 <code>1✓</code> 与 <code>1?</code>，既避免与同学重复，也更容易写出深刻对比。
      </p>
      <p class="sidenote fact-sidenote">
        <span class="fact-tag"><span class="en-main-prose">Pro Tip</span><span class="zh-main-prose">快捷操作</span></span>
        <span class="en-main-prose">Remember that you can still tap any paragraph in §1–§5 above to mark <code>✓</code> or <code>?</code> directly into your Notebook.</span>
        <span class="zh-main-prose">仍可直接点击上方 §1–§5 任意正文段落，一键标出 <code>✓</code> 或 <code>?</code> 并同步至底部手记。</span>
      </p>
    </div>
  </div>
</section>
""".strip()


def build_part_3_modern_llms() -> str:
    return f"""
<section id="part-3-modern-llms" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral"><span class="en-main-prose">Part III · Optional Transformer Reading &amp; Beyond Week 12</span><span class="zh-main-prose">第三部分 · 选读 Transformer 进阶与现代大模型</span></span>
    <h2><span class="en-main-prose">Modern LLM Foundations: From BERT to ChatGPT, Claude &amp; Gemini</span><span class="zh-main-prose">现代大语言模型基础：从 BERT 到 ChatGPT、Claude 与 Gemini</span></h2>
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

    <div class="concept-note is-blue en-main-prose">
      <span class="concept-note-title">Offline Concept Bridge · Optional Transformer Reading (<code>b.terryjack</code>)</span>
      <p>
        The syllabus optional essay (<a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer"><em>What is a transformer?</em>&nbsp;↗</a>) is frequently Cloudflare-gated. Everything needed to grasp the Transformer architecture is synthesized below:
      </p>
      <ul class="guide-checklist">
        <li><strong>1. Why RNN / Seq2Seq Hit a Bottleneck:</strong> Recurrent networks read token-by-token, squeezing an entire long paragraph into one fixed hidden vector where early clauses fade out.</li>
        <li><strong>2. Scaled Dot-Product Attention (<code>Q, K, V</code>):</strong> Every token projects a <em>Query</em> (what it seeks), <em>Key</em> (what it advertises), and <em>Value</em> (what content it passes) via <code>Attention(Q, K, V) = softmax(Q · Kᵀ / √d_k) · V</code>. Dividing by <code>√d_k</code> prevents dot products from saturating Softmax (e.g., resolving whether <code>she</code> refers to <code>student</code> or <code>book</code>).</li>
        <li><strong>3. Multi-Head Attention &amp; Positional Encoding (<code>RoPE</code> / Sinusoidal):</strong> Multiple parallel heads track syntax, coreference, and tone at once; because pure attention is permutation-invariant, <strong>Positional Encoding</strong> injects word order so <code>"man bit dog"</code> never collapses into <code>"dog bit man"</code>.</li>
        <li><strong>4. Residual Connections (<code>x + Sublayer(x)</code>) + <code>LayerNorm</code>:</strong> Skip pathways and per-token normalization keep gradients healthy across dozens of stacked Transformer blocks.</li>
        <li><strong>5. Encoder vs. Decoder, Chinchilla Scaling, Sycophancy &amp; Reversal Curse:</strong> Encoders (<code>BERT</code>) mask blanks bidirectionally; Decoders (<code>GPT/Claude/Gemini</code>) apply causal masks left-to-right. <strong>Chinchilla</strong> (~20 training tokens per parameter) showed models need data balanced with size; <strong>RLHF</strong> can introduce <em>sycophancy</em> (agreeing with wrong user premises), and causal training causes the <em>Reversal Curse</em> (knowing <code>A is B</code> without generalizing to <code>B is A</code>).</li>
      </ul>
    </div>
    <div class="concept-note is-blue zh-main-prose">
      <span class="concept-note-title">离线概念桥 · 选读《What is a transformer?》核心精讲</span>
      <p>
        由于原 Medium 文章（<code>b.terryjack</code>）常受 Cloudflare 访问限制，下面直接用完整双语笔记补齐 Transformer 的五大核心机制：
      </p>
      <ul class="guide-checklist">
        <li><strong>1. 为何 RNN / Seq2Seq 遇瓶颈：</strong> 循环网络只能逐词顺序读取，被迫把长句压缩进单个隐藏状态向量，前文信息极易遗忘。</li>
        <li><strong>2. 缩放点积自注意力（<code>Q, K, V</code>）：</strong> 每个词生成查询 <code>Q</code>、键 <code>K</code>、值 <code>V</code>，按 <code>softmax(Q · Kᵀ / √d_k) · V</code> 并行计算全句关联；除以 <code>√d_k</code> 防止点积过大导致梯度消失（例如精准把代词 <code>she</code> 连向主语而非名词干扰项）。</li>
        <li><strong>3. 多头注意力与位置编码（<code>RoPE</code> / 正弦编码）：</strong> 多头注意力同时捕获主谓宾、指代与语气；由于纯注意力本身无视顺序，必须注入 <strong>Positional Encoding</strong> 区分“人咬狗”与“狗咬人”。</li>
        <li><strong>4. 残差连接（<code>x + Sublayer(x)</code>）与 <code>LayerNorm</code>：</strong> 跳跃连接与层归一化让几十甚至上百层的深度网络保持梯度稳定。</li>
        <li><strong>5. 编码器 vs. 解码器、Chinchilla 缩放与失败模式：</strong> 编码器（<code>BERT</code>）双向完形填空，解码器（<code>GPT/Claude/Gemini</code>）单向自回归生成；<strong>Chinchilla 定律</strong>指出约每参数需配 <code>20</code> 个训练 token；<code>RLHF</code> 会带来迎合谬误（<em>Sycophancy</em>），单向预测会造成<em>反转诅咒</em>（<code>A is B</code> 推不出 <code>B is A</code>）。</li>
      </ul>
    </div>

    <div class="concept-note en-main-prose">
      <span class="concept-note-title">Worked 4-Step Intuition · How Attention Resolves <code>"it"</code> / <code>"she"</code> &amp; Extends <code>word_chain</code></span>
      <p>
        Trace a single sentence — <em>"The animal didn't cross the street because <strong>it</strong> was too tired"</em> — to see how <code>BPE → Vector → Causal Attention → Logits</code> directly generalizes Mimi's <code>word_chain</code>:
      </p>
      <ul class="guide-checklist">
        <li><strong>Step 1 (BPE → Vector + Position):</strong> <code>didn't</code> splits into subword tokens <code>["didn", "'t"]</code>; each token maps to a vector plus positional code (upgrading Mimi's plain word strings so order is preserved).</li>
        <li><strong>Step 2 (Query–Key Scoring <code>Q · K / √d_k</code>):</strong> The pronoun <code>"it"</code> (or <code>"she"</code>) emits a Query vector asking <em>"which earlier noun can be tired?"</em> — dot-product against <code>"animal"</code>'s Key beats <code>"street"</code>, and dividing by <code>√d_k</code> keeps Softmax weights sharp instead of flat.</li>
        <li><strong>Step 3 (Causal Attention Weighted Blend <code>· V</code>):</strong> Whereas <code>word_chain[w]</code> only remembers 1–2 trailing words, causal attention blends <code>"animal"</code> and <code>"tired"</code> directly into <code>"it"</code>'s representation while masking future words.</li>
        <li><strong>Step 4 (FFN → Next-Token Logits):</strong> An MLP + Softmax converts that context-rich vector into probabilities over the entire vocabulary — turning Mimi's uniform <code>random(word_chain[w])</code> into context-aware prediction.</li>
      </ul>
    </div>
    <div class="concept-note zh-main-prose">
      <span class="concept-note-title">四步实例推演 · <code>Q·K/√d_k</code> 如何把 <code>"it"</code> / <code>"she"</code> 指回主语并升级 <code>word_chain</code></span>
      <p>
        以经典歧义句 <em>"The animal didn't cross the street because <strong>it</strong> was too tired"</em> 为例，跟踪 <code>BPE → 向量 → 因果注意力 → Logits</code> 如何把 Mimi 的 <code>word_chain</code> 升级为现代大模型：
      </p>
      <ul class="guide-checklist">
        <li><strong>第 1 步（BPE 子词 → 语义向量 + 位置）：</strong> <code>didn't</code> 先切为 <code>["didn", "'t"]</code>，每个子词映射为向量并叠加位置编码（比课堂纯字符串数组多了“位置坐标”）。</li>
        <li><strong>第 2 步（查询-键打分 <code>Q · K / √d_k</code>）：</strong> 代词 <code>"it"</code>（或 <code>"she"</code>）发出查询向量 <code>Q</code> 寻找“会感到疲惫的主语”；与 <code>"animal"</code> 的键 <code>K</code> 点积远高于 <code>"street"</code>，除以 <code>√d_k</code> 保证 Softmax 概率分布清晰锐利。</li>
        <li><strong>第 3 步（因果注意力加权求和 <code>· V</code>）：</strong> 不同于只看前 1–2 个词的 <code>word_chain[w]</code>，因果自注意力把 <code>"animal"</code> 与 <code>"tired"</code> 的值向量 <code>V</code> 跨距离融合进 <code>"it"</code>，同时遮挡后续未读词。</li>
        <li><strong>第 4 步（前馈网络 → 下一词概率 Logits）：</strong> 经过前馈网络与 Softmax，模型输出整部词表上的概率分布——相当于把 <code>random(word_chain[w])</code> 升级为结合全文语境的概率预测。</li>
      </ul>
    </div>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">III · 离线 Transformer 桥</span><code>b.terryjack</code> 选读受限时直接看这里：<code>Q/K/V</code> 解决长距离依赖，<strong>Positional Encoding</strong> 守住词序，<strong>Residual + LayerNorm</strong> 稳住深层训练，<strong>Chinchilla</strong> 平衡算力与数据量。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag"><span class="en-main-prose">6-Year Scale</span><span class="zh-main-prose">六年尺度跃迁</span></span>
      <span class="en-main-prose">BERT (2018) had a <code>512</code>-token window (~1 page); modern decoders attend across <code>1,000,000+</code> tokens using KV caching.</span>
      <span class="zh-main-prose">2018 年 BERT 的上下文窗口仅 <code>512</code> 个 token（约一页纸）；如今借助 KV 缓存，现代解码器已能跨 <code>1,000,000+</code> token 进行注意力计算。</span>
    </p>
  </div>

  {build_plate_6_modern_llm()}
</section>
""".strip()


def build_part_4_code_and_ml5() -> str:
    return f"""
<section id="part-4-code-and-ml5" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral"><span class="en-main-prose">Part IV · Watch, Code &amp; Class Resources (~10 min)</span><span class="zh-main-prose">第四部分 · 教程视频、课堂代码与全部官方资源（约 10 分钟）</span></span>
    <h2><span class="en-main-prose">Resources from Class, Teachable Machine &amp; Worksheet</span><span class="zh-main-prose">课堂 8 项资源、Teachable Machine 与 Worksheet 精讲</span></h2>
    <div class="en-main-prose">
      <p>
        Watch Coding Train's <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Teachable Machine: Image <span class="no-orphan">Classification&nbsp;↗</span></a> and inspect the class text pipeline: break strings via <code>splitTokens()</code>, strip punctuation with regex <code>.replace()</code>, tally frequencies in <code>word_count</code>, and record transitions in <code>word_chain</code>. Notice how <code>p5.js 2.x</code> replaces legacy <code>preload()</code> with <code>await</code> inside <code>async function setup()</code>.
      </p>
    </div>
    <div class="zh-main-prose">
      <p>
        配合观看 Coding Train 图像分类教程（导出 <code>model.json</code> 后在 <code>async setup()</code> 中用 <code>await ml5.imageClassifier()</code> 加载并通过 <code>classifyStart()</code> 持续识别摄像头画面），并掌握本周文本处理流水线：用 <code>splitTokens()</code> 切分字符串、用正则 <code>.replace()</code> 清洗标点、用 <code>word_count</code> 统计词频，再用 <code>word_chain</code> 构建马尔可夫转移表。
      </p>
    </div>

    <table class="manifest-index en-main-prose" aria-label="Complete Official Week 12 Resources">
      <thead><tr><th>Assignment Group</th><th>Links &amp; Class References</th></tr></thead>
      <tbody>
        <tr>
          <td class="step-num">Resources from Class</td>
          <td>
            <a href="https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md" target="_blank" rel="noopener noreferrer">Text <span class="no-orphan">(<code>05_text.md</code>)&nbsp;↗</span></a> ·
            <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String" target="_blank" rel="noopener noreferrer">String <span class="no-orphan">documentation&nbsp;↗</span></a> ·
            <a href="https://regex101.com/substitution" target="_blank" rel="noopener noreferrer">Regular Expression <span class="no-orphan">Builder&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z" target="_blank" rel="noopener noreferrer">Display Strings <span class="no-orphan">(<code>Bx95ZWp2z</code>)&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble <span class="no-orphan">(<code>cgHx2OeKd</code>)&nbsp;↗</span></a> ·
            <a href="https://drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m?usp=sharing" target="_blank" rel="noopener noreferrer">Text <span class="no-orphan">Samples&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU" target="_blank" rel="noopener noreferrer">Count Words <span class="no-orphan">(<code>-mE9aOLiU</code>)&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer">Markov / Word Chain <span class="no-orphan">(<code>gqA1THrae</code>)&nbsp;↗</span></a>
          </td>
        </tr>
        <tr>
          <td class="step-num">Read &amp; Watch</td>
          <td>
            <strong>Main Reading:</strong> <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google <span class="no-orphan">Doc&nbsp;↗</span></a> (<a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta <span class="no-orphan">Essay&nbsp;↗</span></a>) ·
            <strong>Optional:</strong> <a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer">What is a <span class="no-orphan">transformer?&nbsp;↗</span></a> ·
            <strong>Watch:</strong> <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Teachable Machine: Image <span class="no-orphan">Classification&nbsp;↗</span></a> ·
            <strong>Extra:</strong> <a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">More ml5 <span class="no-orphan">Examples&nbsp;↗</span></a> | <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Documentation&nbsp;↗</span></a> (<a href="https://docs.ml5js.org/reference/image-classifier-tm" target="_blank" rel="noopener noreferrer">Live <span class="no-orphan">docs.ml5js.org&nbsp;↗</span></a>)
          </td>
        </tr>
        <tr>
          <td class="step-num">Do: Worksheet &amp; Studio</td>
          <td>
            <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">Complete this <span class="no-orphan">Worksheet&nbsp;↗</span></a> (practice <code>splitTokens()</code>, regex punctuation cleanup, <code>word_count</code>, and <code>word_chain</code>) ·
            <a href="{LIVE_BASE}/studio.html">Interactive Webcam Studio</a>
          </td>
        </tr>
      </tbody>
    </table>

    <table class="manifest-index zh-main-prose" aria-label="第 12 周完整官方课堂资源">
      <thead><tr><th>作业分组</th><th>课堂链接与官方参考</th></tr></thead>
      <tbody>
        <tr>
          <td class="step-num">课堂资源 Resources</td>
          <td>
            <a href="https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md" target="_blank" rel="noopener noreferrer">Text <span class="no-orphan">(<code>05_text.md</code>)&nbsp;↗</span></a> ·
            <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String" target="_blank" rel="noopener noreferrer">MDN String <span class="no-orphan">文档&nbsp;↗</span></a> ·
            <a href="https://regex101.com/substitution" target="_blank" rel="noopener noreferrer">正则表达式<span class="no-orphan">构建器&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z" target="_blank" rel="noopener noreferrer">Display Strings <span class="no-orphan">(<code>Bx95ZWp2z</code>)&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble <span class="no-orphan">(<code>cgHx2OeKd</code>)&nbsp;↗</span></a> ·
            <a href="https://drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m?usp=sharing" target="_blank" rel="noopener noreferrer">Text Samples <span class="no-orphan">语料库&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU" target="_blank" rel="noopener noreferrer">Count Words <span class="no-orphan">(<code>-mE9aOLiU</code>)&nbsp;↗</span></a> ·
            <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer">Markov / Word Chain <span class="no-orphan">(<code>gqA1THrae</code>)&nbsp;↗</span></a>
          </td>
        </tr>
        <tr>
          <td class="step-num">阅读与视频</td>
          <td>
            <strong>主阅读：</strong> <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU <span class="no-orphan">共享文档&nbsp;↗</span></a> (<a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta <span class="no-orphan">原文&nbsp;↗</span></a>) ·
            <strong>选读：</strong> <a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer">What is a <span class="no-orphan">transformer?&nbsp;↗</span></a> ·
            <strong>观看：</strong> <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Teachable Machine: Image <span class="no-orphan">Classification&nbsp;↗</span></a> ·
            <strong>扩展：</strong> <a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">More ml5 <span class="no-orphan">Examples&nbsp;↗</span></a> | <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer"><span class="no-orphan">Documentation&nbsp;↗</span></a>（<a href="https://docs.ml5js.org/reference/image-classifier-tm" target="_blank" rel="noopener noreferrer">新版在线文档 <span class="no-orphan">docs.ml5js.org&nbsp;↗</span></a>）
          </td>
        </tr>
        <tr>
          <td class="step-num">实践与实验台</td>
          <td>
            <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">完成 Worksheet <span class="no-orphan">练习&nbsp;↗</span></a>（练习 <code>splitTokens()</code>、正则清洗标点、<code>word_count</code> 与 <code>word_chain</code>）·
            <a href="{LIVE_BASE}/studio.html">Interactive Webcam Studio</a>
          </td>
        </tr>
      </tbody>
    </table>

    <div class="concept-note">
      <span class="concept-note-title"><span class="en-main-prose">All 8 Class Resources · Concept Notes &amp; Code Walkthrough</span><span class="zh-main-prose">课堂全部 8 项资源 · 概念笔记与代码精讲</span></span>
      <ul class="guide-checklist en-main-prose">
        <li><strong>1. <code>05_text.md</code>:</strong> Guiding studio question — <em>"To what extent can we deconstruct language and put it back together again?"</em> (Note: older Coding Train videos use <code>var</code>; modern p5.js uses <code>let</code> and <code>async setup()</code>.)</li>
        <li><strong>2. MDN <code>String</code> + 3. Regex101 Substitution:</strong> Master <code>length</code>, <code>charAt()</code>, <code>indexOf() === -1</code>, <code>substring()</code>, and <code>replace(/.../g, "")</code>. Strip punctuation cleanly with <code>word.replace(/[-_:;.,!?()]/g, "").toLowerCase().trim()</code>.</li>
        <li><strong>4. Display Strings (<code>Bx95ZWp2z</code>):</strong> Iterates <code>"Ted fed Fred bread. Fred fed Ted bread."</code> char-by-char using <code>st.charAt(floor(c))</code>, horizontal advance <code>textWidth(character) + 5</code>, vertical line wrap <code>textAscent() + textDescent()</code>, and wraparound <code>c %= st.length</code>.</li>
        <li><strong>5. Random Word Scramble (<code>cgHx2OeKd</code>) &amp; 6. Text Samples (<code>corpora/*.txt</code>):</strong> Loads <code>turkey.txt</code>, <code>america.txt</code>, <code>virgeon.txt</code>, or <code>bang.txt</code> inside <code>async function setup()</code> via <code>await loadStrings(...)</code>, splits tokens with <code>splitTokens(line)</code>, and appends <code>random(words)</code> every <code>frameCount % 30 == 1</code>.</li>
        <li><strong>7. Count Words (<code>-mE9aOLiU</code>):</strong> Reads <code>america.txt</code> and tallies <code>word_count[word] = (word_count[word] || 0) + 1</code>, mapping frequency directly to typography size via <code>textSize(word_count[word] * 10)</code>.</li>
        <li><strong>8. Simple Markov (<code>gqA1THrae</code>):</strong> Sets <code>randomSeed(20)</code> on <code>virgeon.txt</code>, records successor lists <code>word_chain[word].push(next_word)</code> (wrapping <code>last_word</code> back to <code>[first_word]</code>), and walks transitions via <code>random(word_chain[current_word])</code>.</li>
      </ul>
      <ul class="guide-checklist zh-main-prose">
        <li><strong>1. <code>05_text.md</code>：</strong> 核心创作问题——“我们能在多大程度上把语言拆解开，再重新拼装回去？”（老教程用 <code>var</code>，新版 p5 推荐 <code>let</code> 与 <code>async setup()</code>。）</li>
        <li><strong>2. MDN <code>String</code> 与 3. Regex101 正则替换：</strong> 掌握 <code>length</code>、<code>charAt()</code>、<code>indexOf() === -1</code> 判空、<code>substring()</code> 与全局标志 <code>replace(/.../g, "")</code>，并用 <code>.replace(/[-_:;.,!?()]/g, "").toLowerCase().trim()</code> 清洗标点。</li>
        <li><strong>4. Display Strings（<code>Bx95ZWp2z</code>）：</strong> 逐字渲染 <code>"Ted fed Fred bread..."</code>：用 <code>st.charAt(floor(c))</code> 取字符、<code>textWidth(character) + 5</code> 算字宽、<code>textAscent() + textDescent()</code> 算换行行高，并用 <code>c %= st.length</code> 循环。</li>
        <li><strong>5. Random Word Scramble（<code>cgHx2OeKd</code>）与 6. 文本语料（<code>corpora/*.txt</code>）：</strong> 在 <code>async function setup()</code> 中用 <code>await loadStrings('turkey.txt', process)</code> 读取文本，经 <code>splitTokens(line)</code> 切词后每隔 30 帧随机抽取 <code>random(words)</code>。</li>
        <li><strong>7. Count Words（<code>-mE9aOLiU</code>）：</strong> 读取 <code>america.txt</code> 统计词频表 <code>word_count[word]</code>，并用 <code>textSize(word_count[word] * 10)</code> 把出现次数变成字号。</li>
        <li><strong>8. Simple Markov（<code>gqA1THrae</code>）：</strong> 对 <code>virgeon.txt</code> 设 <code>randomSeed(20)</code>，建立 <code>word_chain[word].push(next_word)</code>（末词回绕到首词），每 30 帧按 <code>random(word_chain[current_word])</code> 跳转。</li>
      </ul>
      <pre class="code-walkthrough"><code>// Core Week 12 Pipeline (p5.js 2.x · cgHx2OeKd / -mE9aOLiU / gqA1THrae)
async function setup() &#123;
  await loadStrings("virgeon.txt", (lines) =&gt; &#123;
    for (let line of lines) words.push(...splitTokens(line));
    for (let i = words.length - 1; i &gt;= 0; i--) &#123;
      words[i] = words[i].replace(/[-_:;.,!?()]/g, "").toLowerCase().trim();
      if (words[i].length &lt; 1) words.splice(i, 1);
    &#125;
  &#125;);
&#125;</code></pre>
    </div>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">IV · 代码与资源</span>按原作业结构完整收录全部 8 项课堂资源与 4 个 p5 2.x 范例代码差异：<code>Bx95ZWp2z</code> 管逐字排版，<code>cgHx2OeKd</code> 管随机词袋，<code>-mE9aOLiU</code> 管词频统计，<code>gqA1THrae</code> 管马尔可夫词链。
    </p>
    <p class="sidenote fact-sidenote">
      <span class="fact-tag"><span class="en-main-prose">Corpus Files</span><span class="zh-main-prose">离线语料库</span></span>
      <span class="en-main-prose">All 4 bundled corpora (<code>turkey.txt</code>, <code>america.txt</code>, <code>virgeon.txt</code>, <code>bang.txt</code>) are embedded offline in Plate I and <code>corpora/</code>.</span>
      <span class="zh-main-prose">课堂 4 份文本语料（<code>turkey.txt</code>、<code>america.txt</code>、<code>virgeon.txt</code>、<code>bang.txt</code>）已全量内嵌在图版 I 与 <code>corpora/</code> 中。</span>
    </p>
  </div>

  {build_plate_7_ml5_timeline()}
</section>

<section id="part-4-ml5-worksheet" class="tufte-row">
    <div class="prose-col">
      <div class="concept-note is-amber en-main-prose">
        <span class="concept-note-title">Conceptual Bridge · Teachable Machine ↔ BERT &amp; Clever Hans</span>
        <p>
          Why does Week 12 pair an image classifier video (<code>kwcillcWOg0</code>) with a reading-comprehension essay? Both Teachable Machine and BERT are <strong>statistical pattern learners</strong> that minimize training error using whichever cues separate classes fastest. Just as BERT exploited <code>"not"</code> as a Clever Hans shortcut in text (collapsing <code>77 → 53</code> once scrubbed), a webcam classifier trained with Class A against a sunlit window and Class B against a dark wall memorizes <strong>background brightness or shirt color</strong> instead of your hand gesture—test it by switching rooms or toggling <code>&#123; flipped: true &#125;</code>!
        </p>
      </div>
      <div class="concept-note is-amber zh-main-prose">
        <span class="concept-note-title">核心概念桥 · Teachable Machine 如何呼应 BERT 与“聪明汉斯”？</span>
        <p>
          为什么第 12 周把图像分类教程（<code>kwcillcWOg0</code>）与阅读理解论文放在同一周？因为 Teachable Machine 与 BERT 本质上都是<strong>靠统计相关性区分类别的学习器</strong>。正如 BERT 在文本里走捷径死盯 <code>"not"</code>（洗掉后从 <code>77</code> 跌到 <code>53</code>），如果录制样本时类别 A 背对亮窗、类别 B 背对暗墙，模型记住的往往是<strong>背景亮度或衣服颜色</strong>，而非你的真实手势——换个房间或检查 <code>&#123; flipped: true &#125;</code> 就能立刻测出它是否真“看懂”了！
        </p>
      </div>

      <div class="concept-note is-blue">
        <span class="concept-note-title"><span class="en-main-prose">Teachable Machine (<code>kwcillcWOg0</code>) + <code>ml5.js 1.x</code> 5-Step Walkthrough</span><span class="zh-main-prose">Teachable Machine 与 <code>ml5.js 1.x</code> 五步实操（含 <code>0.x → 1.x</code> 升级对照）</span></span>
        <p class="en-main-prose">
          <strong>Version Bridge (<code>ml5 0.x</code> vs. <code>1.x</code>):</strong> Coding Train video <code>kwcillcWOg0</code> was recorded on legacy <code>ml5 0.x</code> (<code>preload()</code>, <code>classifier.classify()</code>, error-first <code>gotResults(error, results)</code>). Current NYU <code>p5.js 2.x</code> + <code>ml5.js 1.x</code> (<a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer"><code>pUzWMkdmE</code>&nbsp;↗</a> · <a href="https://docs.ml5js.org/reference/image-classifier-tm" target="_blank" rel="noopener noreferrer"><code>docs.ml5js.org</code>&nbsp;↗</a>) uses five clean steps:
        </p>
        <p class="zh-main-prose">
          <strong>版本对照（<code>ml5 0.x</code> vs. <code>1.x</code>）：</strong> Coding Train 视频 <code>kwcillcWOg0</code> 录于旧版 <code>ml5 0.x</code>（使用 <code>preload()</code>、<code>classify()</code> 与错误优先回调 <code>gotResults(error, results)</code>）。新版 <code>p5 2.x + ml5 1.x</code>（<a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer"><code>pUzWMkdmE</code>&nbsp;↗</a> · <a href="https://docs.ml5js.org/reference/image-classifier-tm" target="_blank" rel="noopener noreferrer"><code>docs.ml5js.org</code>&nbsp;↗</a>）只需五步：
        </p>
        <ul class="guide-checklist en-main-prose">
          <li><strong>Step 1 — Train &amp; Export:</strong> Train 2+ image classes on Teachable Machine and copy your hosted <code>model.json</code> URL.</li>
          <li><strong>Step 2 — Async Setup:</strong> Load the model inside <code>async function setup()</code> using <code>classifier = await ml5.imageClassifier(modelURL + "model.json", &#123; flipped: true &#125;);</code>.</li>
          <li><strong>Step 3 — Mirror-Flip Gotcha:</strong> Pass <code>&#123; flipped: true &#125;</code> to <code>createCapture(VIDEO, &#123; flipped: true &#125;)</code> because Teachable Machine mirrors webcam training frames by default; unflipped inference lowers accuracy on left/right gestures.</li>
          <li><strong>Step 4 — Continuous Stream:</strong> Call <code>classifier.classifyStart(video, gotResult);</code> instead of recursive <code>classify()</code> loops.</li>
          <li><strong>Step 5 — Results-First Callback:</strong> Define <code>function gotResult(results)</code> (results come first—no <code>error</code> param—sorted by <code>confidence</code>) and display <code>results[0].label</code> + <code>nf(results[0].confidence, 1, 2)</code>.</li>
        </ul>
        <ul class="guide-checklist zh-main-prose">
          <li><strong>第 1 步（训练导出）：</strong> 在 Teachable Machine 训练至少 2 类样本并复制 <code>model.json</code> 链接。</li>
          <li><strong>第 2 步（异步加载）：</strong> 在 <code>async function setup()</code> 中用 <code>await ml5.imageClassifier(modelURL + "model.json", &#123; flipped: true &#125;)</code> 加载模型。</li>
          <li><strong>第 3 步（镜像翻转避坑）：</strong> <code>createCapture(VIDEO, &#123; flipped: true &#125;)</code> 务必加 <code>flipped: true</code>，否则摄像头与 Teachable Machine 训练时的左右镜像方向不一致。</li>
          <li><strong>第 4 步（持续识别）：</strong> 用 <code>classifier.classifyStart(video, gotResult)</code> 替代旧版递归调用。</li>
          <li><strong>第 5 步（结果优先回调）：</strong> <code>gotResult(results)</code> 第一个参数直接是按置信度排序的数组（不再有 <code>error</code> 参数），读取 <code>results[0].label</code> 与 <code>nf(results[0].confidence, 1, 2)</code> 即可。</li>
        </ul>
        <pre class="code-walkthrough"><code>// ml5.js 1.x + p5.js 2.x Teachable Machine Pattern
let classifier, video, label = "loading...";
async function setup() &#123;
  createCanvas(640, 480);
  classifier = await ml5.imageClassifier(modelURL + "model.json", &#123; flipped: true &#125;);
  video = createCapture(VIDEO, &#123; flipped: true &#125;);
  video.hide();
  classifier.classifyStart(video, gotResult);
&#125;
function gotResult(results) &#123;
  if (results &amp;&amp; results[0]) label = results[0].label;
&#125;</code></pre>
      </div>

      <div class="starter-box" data-active-starter="en" aria-label="ml5 Takeaway Editable Starter">
        <div class="starter-head">
          <span class="starter-badge">[Editable Starter · EN / 中文] · <span class="en-main-prose">Step 3 Teachable Machine &amp; ml5.js Note</span><span class="zh-main-prose">第 3 步 Teachable Machine 与 ml5.js 笔记</span></span>
          <div class="distill-inline-controls starter-lang-switch" role="group" aria-label="Starter draft language">
            <button type="button" class="distill-inline-btn" data-starter-tab="en" aria-pressed="true">EN</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-starter-tab="zh" aria-pressed="false">中文</button>
          </div>
        </div>
        <div class="lang-en">
          <label class="starter-field-label" for="inline-ml5-en">English Starter (syncs with Step 3 Notebook)</label>
          <textarea id="inline-ml5-en" class="starter-textarea" rows="4" data-sync-hw-field="ml5Takeaway" data-starter-lang="en"></textarea>
          <div class="starter-actions">
            <button type="button" class="distill-inline-btn" data-apply-starter="ml5" data-starter-lang="en">Sync EN ml5 Note to Notebook</button>
            <span class="starter-status" data-starter-status="ml5-en" aria-live="polite"></span>
          </div>
        </div>
        <div class="lang-zh">
          <label class="starter-field-label" for="inline-ml5-zh">中文可编辑草稿（自动同步至 Step 3）</label>
          <textarea id="inline-ml5-zh" class="starter-textarea" rows="4" data-sync-hw-field="ml5Takeaway" data-starter-lang="zh"></textarea>
          <div class="starter-actions">
            <button type="button" class="distill-inline-btn" data-apply-starter="ml5" data-starter-lang="zh">同步中文 ml5 笔记到手记</button>
            <span class="starter-status" data-starter-status="ml5-zh" aria-live="polite"></span>
          </div>
        </div>
      </div>

      <div class="concept-note en-main-prose">
        <span class="concept-note-title">NYU Worksheet (<code>16xsTwD2</code>) Completion Checklist &amp; Worked Edge Cases</span>
        <ul class="guide-checklist">
          <li><strong>1. Sign In &amp; Copy:</strong> Open the <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">NYU Worksheet&nbsp;↗</a> with your NYU Google account and choose <em>File → Make a copy</em> (never edit the shared master).</li>
          <li><strong>2. Edge Case — <code>indexOf() === -1</code> &amp; <code>substring()</code>:</strong> <code>"hello".indexOf("z")</code> returns <code>-1</code> (not <code>false</code>!). Passing <code>-1</code> straight into <code>substring()</code> silently treats it as <code>0</code>—always guard <code>if (idx !== -1)</code>, and remember <code>str.substring(0, str.length - 1)</code> returns a new string without mutating <code>str</code>.</li>
          <li><strong>3. Edge Case — Regex <code>/g</code> Flag &amp; Apostrophes:</strong> <code>"cat, dog!".replace(/[,!]/, "")</code> without <code>/g</code> strips only the comma and leaves <code>"dog!"</code> dirty; with <code>/[-_:;.,!?()]/g</code> it cleans both, while contractions like <code>"i'll"</code> keep their apostrophe unless <code>'</code> is included.</li>
          <li><strong>4. Edge Case — <code>splitTokens()</code> Empty Strings &amp; <code>word_count</code> Sort:</strong> Double spaces or punctuation-only tokens become <code>""</code> after cleaning—filter with <code>if (w.length &gt; 0)</code> before counting, then rank frequencies via <code>Object.entries(word_count).sort((a, b) =&gt; b[1] - a[1])</code>.</li>
          <li><strong>5. Edge Case — <code>word_chain</code> Wraparound:</strong> In <code>gqA1THrae</code>, the final token <code>words[words.length - 1]</code> has no next token unless wrapped back to <code>words[0]</code> (<code>tokens[(i + 1) % tokens.length]</code>); otherwise <code>random(word_chain[cur])</code> hits <code>undefined</code>.</li>
        </ul>
      </div>
      <div class="concept-note zh-main-prose">
        <span class="concept-note-title">NYU Worksheet（<code>16xsTwD2</code>）完成清单与 4 大高频边界坑</span>
        <ul class="guide-checklist">
          <li><strong>1. 登录并建立个人副本：</strong> 用 NYU 账号打开 <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">NYU Worksheet&nbsp;↗</a>，点击<em>文件 → 创建副本</em>后作答。</li>
          <li><strong>2. 边界坑一（<code>indexOf() === -1</code> 与 <code>substring()</code>）：</strong> 找不到子串时 <code>indexOf</code> 返回 <code>-1</code> 而非 <code>false</code>；若直接传给 <code>substring(-1, ...)</code> 会被悄悄当成 <code>0</code>！务必写 <code>if (idx !== -1)</code>，且记住 <code>substring</code> 不修改原字符串。</li>
          <li><strong>3. 边界坑二（正则 <code>/g</code> 全局标志与撇号）：</strong> <code>replace(/[,!]/, "")</code> 漏掉 <code>/g</code> 只会删掉第一个逗号，留下 <code>"dog!"</code>；用 <code>/[-_:;.,!?()]/g</code> 可清全部标点，同时保留 <code>"i'll"</code> 中的撇号 <code>'</code>。</li>
          <li><strong>4. 边界坑三（空字符串与 <code>word_count</code> 排序）：</strong> 连续空格或纯标点清洗后会变成 <code>""</code>，计数前务必过滤 <code>if (w.length &gt; 0)</code>；对象无固定顺序，排序须用 <code>Object.entries(word_count).sort((a, b) =&gt; b[1] - a[1])</code>。</li>
          <li><strong>5. 边界坑四（<code>word_chain</code> 末词回绕）：</strong> 语料最后一个词 <code>words[words.length - 1]</code> 后面没有下个词，必须回绕连接到首词 <code>tokens[(i + 1) % tokens.length]</code>，否则抽样会报 <code>undefined</code>。</li>
        </ul>
      </div>

      <div class="starter-box" data-active-starter="en" aria-label="Worksheet Notes Editable Starter">
        <div class="starter-head">
          <span class="starter-badge">[Editable Starter · EN / 中文] · <span class="en-main-prose">Step 4 Worksheet Takeaways</span><span class="zh-main-prose">第 4 步 Worksheet 练习体会</span></span>
          <div class="distill-inline-controls starter-lang-switch" role="group" aria-label="Starter draft language">
            <button type="button" class="distill-inline-btn" data-starter-tab="en" aria-pressed="true">EN</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-starter-tab="zh" aria-pressed="false">中文</button>
          </div>
        </div>
        <div class="lang-en">
          <label class="starter-field-label" for="inline-worksheet-en">English Worksheet Starter (syncs with Step 4 Notebook)</label>
          <textarea id="inline-worksheet-en" class="starter-textarea" rows="4" data-sync-hw-field="worksheetNotes" data-starter-lang="en"></textarea>
          <div class="starter-actions">
            <button type="button" class="distill-inline-btn" data-apply-starter="worksheet" data-starter-lang="en">Sync EN Worksheet Note</button>
            <span class="starter-status" data-starter-status="worksheet-en" aria-live="polite"></span>
          </div>
        </div>
        <div class="lang-zh">
          <label class="starter-field-label" for="inline-worksheet-zh">中文 Worksheet 可编辑草稿（自动同步至 Step 4）</label>
          <textarea id="inline-worksheet-zh" class="starter-textarea" rows="4" data-sync-hw-field="worksheetNotes" data-starter-lang="zh"></textarea>
          <div class="starter-actions">
            <button type="button" class="distill-inline-btn" data-apply-starter="worksheet" data-starter-lang="zh">同步中文 Worksheet 笔记</button>
            <span class="starter-status" data-starter-status="worksheet-zh" aria-live="polite"></span>
          </div>
        </div>
      </div>
    </div>
    <div class="margin-col">
      <p class="sidenote zh-sidenote">
        <span class="zh-tag">IV · ml5 1.x 与练习表</span>旧视频里的 <code>gotResults(err, res)</code> 在新版 <code>ml5 1.x</code> 已改为 <code>gotResult(results)</code>；记得同时在模型和摄像头上开启 <code>&#123; flipped: true &#125;</code>。
      </p>
      <p class="sidenote fact-sidenote">
        <span class="fact-tag"><span class="en-main-prose">Auth-Gated Doc</span><span class="zh-main-prose">需 NYU 账号登录</span></span>
        <span class="en-main-prose"><code>16xsTwD2</code> requires NYU Google login; this checklist mirrors only the public syllabus skills and worked String/Regex edge cases.</span>
        <span class="zh-main-prose"><code>16xsTwD2</code> 需使用 NYU Google 账号登录查看；本清单完全基于公开课纲技能与 String/Regex 常见边界坑编写。</span>
      </p>
    </div>
</section>
""".strip()


def build_part_5_homework_appendix() -> str:
    return """
<section id="part-5-homework-notes" class="tufte-row">
  <div class="prose-col">
    <span class="part-numeral"><span class="en-main-prose">Part V · Final Project Seeds, Wiki Submission &amp; Quiet Notebook Sheet</span><span class="zh-main-prose">第五部分 · 期末项目素材库、Wiki 提交规范与 5 步作业手记</span></span>
    <h2><span class="en-main-prose">Assemble &amp; Submit Your Week 12 Notes</span><span class="zh-main-prose">汇总并导出你的第 12 周作业博文与 Wiki 链接</span></h2>
    <div class="en-main-prose">
      <p>
        <strong>Final Project Gathering (6 Categories):</strong> Begin collecting source material across six concrete buckets before next studio — <strong>Questions</strong> (open curiosities worth prototyping), <strong>Code Samples</strong> (p5.js / ml5.js sketches you want to remix), <strong>Images</strong> (sprites, photographs, or training classes), <strong>Sounds</strong> (voice clips, field recordings, or synth loops), <strong>Colors</strong> (calibrated hex palettes), and <strong>Text</strong> (corpora, poems, or dialogue transcripts).
      </p>
      <p>
        <strong>Homework Links Submission Format:</strong> Publish your reflection and post under <code>Homework Links</code> on the <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 <span class="no-orphan">Wiki&nbsp;↗</span></a> using <code>Your Name -- [Title of Blog Post](Link to Blog Post)</code>. Inspect <strong>Siyin</strong> and <strong>Yuyuan's</strong> examples on the Wiki first before formatting yours.
      </p>
      <p>
        Everything you marked in Part II already feeds into the quiet 5-section notebook below (covering all 8 syllabus components). Open it when you are ready to draft your response or export your Markdown &amp; Wiki line.
      </p>
    </div>
    <div class="zh-main-prose">
      <p>
        <strong>期末项目素材收集（六大类别）：</strong>现在就开始为期末创作收集原始素材——<strong>Questions</strong>（值得实验的核心问题）、<strong>Code Samples</strong>（可复用的 p5.js / ml5.js 代码样例）、<strong>Images</strong>（图像或训练样本）、<strong>Sounds</strong>（声音片段或合成音效）、<strong>Colors</strong>（配色色板）以及 <strong>Text</strong>（语料、诗歌或对话文本）。
      </p>
      <p>
        <strong>Wiki 提交格式（<code>Homework Links</code>）：</strong>将你的博客文章链接按 <code>Your Name -- [Title of Blog Post](Link to Blog Post)</code> 格式发布在 <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 <span class="no-orphan">Wiki&nbsp;↗</span></a> 的 <code>Homework Links</code> 下——动笔前请先参考页面上 <strong>Siyin</strong> 与 <strong>Yuyuan</strong> 的提交范例。
      </p>
      <p>
        你在 Part II 精读正文点击标记的 <code>✓</code> 与 <code>?</code> 已自动填入下方 5 步手记草稿纸（涵盖全部 8 项作业要求）。准备整理输出时再展开，日常阅读时保持收起不占视线。
      </p>
    </div>

    <div class="concept-note en-main-prose">
      <span class="concept-note-title">Final Project 6-Bucket Gathering Guide &amp; Checklist</span>
      <table class="manifest-index" aria-label="Final Project Six Material Buckets">
        <thead><tr><th>Bucket</th><th>Creative Coding Prompt &amp; Starter Example</th></tr></thead>
        <tbody>
          <tr><td class="step-num">1. Questions</td><td>One driving question (e.g., <em>"How can Markov word transitions drive live visual &amp; sound feedback?"</em>).</td></tr>
          <tr><td class="step-num">2. Code Samples</td><td>Working p5/ml5 prototypes (<code>cgHx2OeKd</code>, <code>gqA1THrae</code>, <code>ml5.imageClassifier</code>, Week 9–11 labs).</td></tr>
          <tr><td class="step-num">3. Images</td><td>Reference stills, sprites, or labeled Teachable Machine webcam snapshots.</td></tr>
          <tr><td class="step-num">4. Sounds</td><td>Voice lines, ambient field recordings, or p5.sound synth loops synced to punctuation.</td></tr>
          <tr><td class="step-num">5. Colors</td><td>A calibrated 3–5 hex palette (e.g., <code>#111214, #5fb8a6, #d9a45b, #7aa7d9</code>).</td></tr>
          <tr><td class="step-num">6. Text</td><td>Clean <code>.txt</code> corpora (<code>virgeon.txt</code>, <code>bang.txt</code>, personal interviews, or poetry).</td></tr>
        </tbody>
      </table>
    </div>
    <div class="concept-note zh-main-prose">
      <span class="concept-note-title">期末项目 6 类素材收集清单</span>
      <table class="manifest-index" aria-label="期末项目六类素材清单">
        <thead><tr><th>素材类别</th><th>收集指南与示例</th></tr></thead>
        <tbody>
          <tr><td class="step-num">1. Questions（问题）</td><td>提炼一个想探索的核心问题（如“如何让词链概率实时驱动声音与视觉节奏？”）。</td></tr>
          <tr><td class="step-num">2. Code Samples（代码）</td><td>收集可混剪的原型代码（<code>cgHx2OeKd</code>、<code>gqA1THrae</code>、<code>ml5.imageClassifier</code>、第 9–11 周实验）。</td></tr>
          <tr><td class="step-num">3. Images（图像）</td><td>参考剧照、视觉素材或 Teachable Machine 摄像头分类样本。</td></tr>
          <tr><td class="step-num">4. Sounds（声音）</td><td>人声采样、环境录音或随句末标点触发的合成器铺底音色。</td></tr>
          <tr><td class="step-num">5. Colors（配色）</td><td>3–5 个十六进制主色（如 <code>#111214, #5fb8a6, #d9a45b, #7aa7d9</code>）。</td></tr>
          <tr><td class="step-num">6. Text（文本）</td><td>干净的 <code>.txt</code> 语料库（<code>virgeon.txt</code>、<code>bang.txt</code>、访谈记录或诗歌）。</td></tr>
        </tbody>
      </table>
    </div>

    <div class="starter-box" data-active-starter="en" aria-label="Final Project Six Buckets Editable Starter">
      <div class="starter-head">
        <span class="starter-badge">[Editable Starter · EN / 中文] · <span class="en-main-prose">Final Project 6-Bucket Inventory</span><span class="zh-main-prose">期末项目 6 类素材可编辑清单</span></span>
        <div class="distill-inline-controls starter-lang-switch" role="group" aria-label="Starter draft language">
          <button type="button" class="distill-inline-btn" data-starter-tab="en" aria-pressed="true">EN</button>
          <span class="distill-sep" aria-hidden="true">·</span>
          <button type="button" class="distill-inline-btn" data-starter-tab="zh" aria-pressed="false">中文</button>
        </div>
      </div>
      <div class="lang-en">
        <div class="hw-form-grid">
          <label class="starter-field-label">1. Questions <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpQuestions" data-starter-lang="en"></textarea></label>
          <label class="starter-field-label">2. Code Samples <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpCodeSamples" data-starter-lang="en"></textarea></label>
          <label class="starter-field-label">3. Images <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpImages" data-starter-lang="en"></textarea></label>
          <label class="starter-field-label">4. Sounds <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpSounds" data-starter-lang="en"></textarea></label>
          <label class="starter-field-label">5. Colors <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpColors" data-starter-lang="en"></textarea></label>
          <label class="starter-field-label">6. Text <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpText" data-starter-lang="en"></textarea></label>
        </div>
        <div class="starter-actions">
          <button type="button" class="distill-inline-btn" data-apply-starter="project" data-starter-lang="en">Sync EN 6-Bucket Inventory to Notebook</button>
          <span class="starter-status" data-starter-status="project-en" aria-live="polite"></span>
        </div>
      </div>
      <div class="lang-zh">
        <div class="hw-form-grid">
          <label class="starter-field-label">1. Questions（问题） <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpQuestions" data-starter-lang="zh"></textarea></label>
          <label class="starter-field-label">2. Code Samples（代码） <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpCodeSamples" data-starter-lang="zh"></textarea></label>
          <label class="starter-field-label">3. Images（图像） <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpImages" data-starter-lang="zh"></textarea></label>
          <label class="starter-field-label">4. Sounds（声音） <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpSounds" data-starter-lang="zh"></textarea></label>
          <label class="starter-field-label">5. Colors（配色） <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpColors" data-starter-lang="zh"></textarea></label>
          <label class="starter-field-label">6. Text（文本） <textarea class="starter-bucket-textarea" rows="2" data-sync-hw-field="fpText" data-starter-lang="zh"></textarea></label>
        </div>
        <div class="starter-actions">
          <button type="button" class="distill-inline-btn" data-apply-starter="project" data-starter-lang="zh">同步中文 6 类素材到手记</button>
          <span class="starter-status" data-starter-status="project-zh" aria-live="polite"></span>
        </div>
      </div>
      <div id="inline-color-swatches" class="hw-swatches" aria-label="Live color palette preview"></div>
    </div>

    <div class="concept-note is-amber en-main-prose">
      <span class="concept-note-title">Blog Post Reflection Template &amp; Siyin / Yuyuan Wiki Checklist</span>
      <ul class="guide-checklist">
        <li><strong>5-Part Blog Outline:</strong> (1) Scramble improvement theory (<code>cgHx2OeKd</code>) → (2) Quanta <code>1✓</code> / <code>1?</code> &amp; "What does understanding mean?" → (3) Teachable Machine + <code>ml5.js 1.x</code> (<code>{ flipped: true }</code>) → (4) Worksheet &amp; 6-bucket Final Project seeds → (5) Canonical Wiki link.</li>
        <li><strong>Wiki Syntax Check:</strong> Paste <code>Your Name -- [Title of Blog Post](Link to Blog Post)</code> under <code>Homework Links</code>.</li>
        <li><strong>Avoid Siyin's Pitfall:</strong> In <code>Homework-Mimi-04</code>, <code>Siyin-- [blog post] (https://...)</code> has a space between <code>]</code> and <code>(</code>, which breaks the Markdown hyperlink—keep <code>](</code> tightly joined!</li>
        <li><strong>Check Permissions Like Yuyuan:</strong> Yuyuan's entry <code>Yuyuan--[Week12](https://app.notion.com/...)</code> keeps <code>](</code> tight; also verify your Google Doc ("Anyone with the link can view") or Notion page is publicly readable before saving the Wiki.</li>
      </ul>
    </div>
    <div class="concept-note is-amber zh-main-prose">
      <span class="concept-note-title">博文结构模板与 Siyin / Yuyuan Wiki 提交避坑清单</span>
      <ul class="guide-checklist">
        <li><strong>博文五段结构：</strong> （1）词袋改进理论 → （2）Quanta <code>1✓</code> / <code>1?</code> 与“理解”反思 → （3）Teachable Machine + <code>ml5 1.x</code>（<code>flipped: true</code>）→ （4）Worksheet 与 6 类期末素材 → （5）Wiki 提交行。</li>
        <li><strong>标准语法：</strong> 严格按 <code>Your Name -- [Title of Blog Post](Link to Blog Post)</code> 粘贴到 <code>Homework Links</code> 下。</li>
        <li><strong>避开 Siyin 常见笔误：</strong> <code>[blog post] (https://...)</code> 在 <code>]</code> 与 <code>(</code> 之间多了一个空格，会导致 Markdown 超链接失效，务必写成 <code>](</code>。</li>
        <li><strong>对齐 Yuyuan 规范并查权限：</strong> 确保 <code>](</code> 紧连无空格，并将 Google Doc（设为知道链接即可查看）或 Notion 设为公开可读后再提交。</li>
      </ul>
    </div>

    <div class="starter-box" data-active-starter="en" aria-label="Blog Post Template Preview">
      <div class="starter-head">
        <span class="starter-badge"><span class="en-main-prose">[Outline Preview · Edit in Notebook Below] · Complete Blog Post Outline &amp; Wiki Draft</span><span class="zh-main-prose">[大纲预览 · 请在下方折叠手记编辑导出] · 博文结构大纲与 Wiki 提交模板</span></span>
        <div class="distill-inline-controls starter-lang-switch" role="group" aria-label="Outline preview language">
          <button type="button" class="distill-inline-btn" data-starter-tab="en" aria-pressed="true">EN</button>
          <span class="distill-sep" aria-hidden="true">·</span>
          <button type="button" class="distill-inline-btn" data-starter-tab="zh" aria-pressed="false">中文</button>
        </div>
      </div>
      <div class="lang-en">
        <pre class="code-walkthrough"><code># Week 12: Text Deconstruction, Understanding &amp; ml5.js
## 1. Before Reading: Improving Random Word Scramble
- Why uniform random(words) fails &amp; how 1-word Markov word_chain[w] + punctuation stops restore grammar.
## 2. Quanta Reading: What Does It Mean to Understand?
- Contrast Clever Hans (77 -&gt; 53) &amp; Searle's Chinese Room; include your 1✓ and 1? without repeating classmates.
## 3. Teachable Machine &amp; ml5.js 1.x
- model.json -&gt; async setup() -&gt; createCapture(VIDEO, { flipped: true }) -&gt; classifyStart(video, gotResult).
## 4. Worksheet &amp; 6-Bucket Final Project Seeds
- String / Regex / word_count / word_chain + Questions, Code Samples, Images, Sounds, Colors, Text.
## 5. Wiki Line
Your Name -- [Week 12 Reflection](https://link-to-your-blog-post)</code></pre>
      </div>
      <div class="lang-zh">
        <pre class="code-walkthrough"><code># 第 12 周作业：文本解构、语言理解与 ml5.js
## 1. 读前思考：如何改进 Random Word Scramble
- 说明无记忆 random(words) 为何破碎，以及一阶马尔可夫 word_chain[w] 与标点句界如何改善语法。
## 2. Quanta 阅读：什么是“理解”？
- 结合聪明汉斯（77 -&gt; 53）与中文屋谈理解；附上你的 1✓ 与 1?（勿与同学重复）。
## 3. Teachable Machine 与 ml5.js 1.x 要点
- model.json -&gt; async setup() -&gt; createCapture(VIDEO, { flipped: true }) -&gt; classifyStart(video, gotResult)。
## 4. Worksheet 与期末项目 6 类素材
- String / 正则 / word_count / word_chain 体会 + Questions/Code Samples/Images/Sounds/Colors/Text。
## 5. Wiki 提交行
Your Name -- [第 12 周作业反思](https://link-to-your-blog-post)</code></pre>
      </div>
      <div class="starter-actions">
        <button type="button" id="jump-open-hw-drawer-btn" class="distill-inline-btn"><span class="en-main-prose">Open &amp; Edit in 5-Section Notebook Below ↓</span><span class="zh-main-prose">展开并在下方 5 步作业手记中编辑导出 ↓</span></button>
      </div>
    </div>

    <details id="hw-drawer" class="editorial-fold">
      <summary><span class="en-main-prose">Open 5-Section Notebook &amp; Exporter (All 8 Syllabus Components · </span><span class="zh-main-prose">展开 5 步作业手记与 Wiki 导出器（覆盖全部 8 项要求 · </span><span id="hw-overall-pill" class="metric">0 / 5 done · 0%</span><span class="en-main-prose">)</span><span class="zh-main-prose">）</span></summary>
      <div class="fold-body notebook-sheet">
        <div class="distill-inline-controls" style="margin-bottom:10px;">
          <button type="button" id="hw-autofill-btn" class="distill-inline-btn"><span class="en-main-prose">Auto-Fill Concise Draft</span><span class="zh-main-prose">一键填入英文精简草稿</span></button>
          <span class="distill-sep" aria-hidden="true">·</span>
          <button type="button" id="hw-autofill-zh-btn" class="distill-inline-btn"><span class="en-main-prose">Auto-Fill 中文 Draft</span><span class="zh-main-prose">一键填入中文完整草稿</span></button>
          <span class="distill-sep" aria-hidden="true">·</span>
          <button type="button" id="hw-reset-btn" class="distill-inline-btn"><span class="en-main-prose">Reset</span><span class="zh-main-prose">清空重填</span></button>
        </div>

        <div id="step-1" class="notebook-step">
          <span class="notebook-step-title"><span class="en-main-prose">Step 1 · Random Scramble Theory</span><span class="zh-main-prose">第 1 步 · Random Word Scramble 改进假说</span></span>
          <div class="distill-inline-controls" style="margin-bottom:8px;">
            <button type="button" class="distill-inline-btn" data-theory-id="markov-1"><span class="en-main-prose">Markov Pairs</span><span class="zh-main-prose">一阶马尔可夫对</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-theory-id="window-2"><span class="en-main-prose">2-Word + Punct</span><span class="zh-main-prose">双词窗口 + 句号</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-theory-id="syntax-role"><span class="en-main-prose">Grammar Roles</span><span class="zh-main-prose">句法角色记忆</span></button>
          </div>
          <textarea id="hw-theory-input" rows="3" placeholder="How to improve Random Word Scramble..."></textarea>
        </div>

        <div id="step-2" class="notebook-step">
          <span class="notebook-step-title"><span class="en-main-prose">Step 2 · 1 ✓ Understand, 1 ? Question &amp; Meaning</span><span class="zh-main-prose">第 2 步 · 1 ✓ 已理解、1 ? 疑问与“理解”思考</span></span>
          <div class="distill-inline-controls" style="margin-bottom:8px;">
            <span><span class="en-main-prose">Curated 1✓/1? Pair:</span><span class="zh-main-prose">精选 1✓/1? 组合：</span></span>
            <button type="button" class="distill-inline-btn" data-load-sec-pair="sec-1">§1</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-load-sec-pair="sec-2">§2</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-load-sec-pair="sec-3">§3</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-load-sec-pair="sec-4">§4</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-load-sec-pair="sec-5">§5</button>
          </div>
          <div class="hw-form-grid">
            <label class="field"><span class="en-main-prose">✓ 1 Thing I Understand</span><span class="zh-main-prose">✓ 1 处我理解的要点</span>
              <textarea id="hw-understand-input" rows="3" placeholder="Tap any §1–§5 paragraph above or type here..."></textarea>
            </label>
            <label class="field"><span class="en-main-prose">? 1 Thing I Don't Understand</span><span class="zh-main-prose">? 1 个我想深究的问题</span>
              <textarea id="hw-question-input" rows="3" placeholder="Tap any §1–§5 paragraph above or ask a question..."></textarea>
            </label>
          </div>
          <div class="distill-inline-controls" style="margin-bottom:8px;">
            <button type="button" class="distill-inline-btn" data-understanding-id="causal-test"><span class="en-main-prose">Angle: Resists Cue Scrub</span><span class="zh-main-prose">视角：抗线索清洗</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-understanding-id="generalize"><span class="en-main-prose">Angle: Generalizes</span><span class="zh-main-prose">视角：跨集泛化</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-understanding-id="grounding"><span class="en-main-prose">Angle: Form → Meaning</span><span class="zh-main-prose">视角：符号连语义</span></button>
          </div>
          <textarea id="hw-meaning-input" rows="3" placeholder="What does it mean to understand something?"></textarea>
          <label class="hw-check-row"><input type="checkbox" id="hw-gdoc-check"><span class="en-main-prose">Highlighted 1 ✓ and 1 ? in the shared NYU Google Doc.</span><span class="zh-main-prose">已在共享 NYU Google Doc 中无重复标出 1 ✓ 与 1 ?。</span></label>
        </div>

        <div id="step-3" class="notebook-step">
          <span class="notebook-step-title"><span class="en-main-prose">Step 3 · Teachable Machine + ml5.js</span><span class="zh-main-prose">第 3 步 · Teachable Machine 与 ml5.js</span></span>
          <div class="distill-inline-controls" style="margin-bottom:8px;">
            <button type="button" class="distill-inline-btn" data-ml5-starter="en">Load EN ml5 Starter</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-ml5-starter="zh">载入中文 ml5 草稿</button>
          </div>
          <textarea id="hw-ml5-input" rows="4" placeholder="Key takeaway on model.json + ml5.imageClassifier..."></textarea>
          <label class="hw-check-row"><input type="checkbox" id="hw-ml5-check"><span class="en-main-prose">Watched Coding Train Teachable Machine video.</span><span class="zh-main-prose">已观看 Coding Train Teachable Machine 教程视频。</span></label>
        </div>

        <div id="step-4" class="notebook-step">
          <span class="notebook-step-title"><span class="en-main-prose">Step 4 · Worksheet &amp; Final Project Seeds</span><span class="zh-main-prose">第 4 步 · Worksheet 练习与期末项目 6 类素材</span></span>
          <div class="distill-inline-controls" style="margin-bottom:8px;">
            <button type="button" class="distill-inline-btn" data-worksheet-starter="en">Load EN Worksheet Starter</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-worksheet-starter="zh">载入中文 Worksheet 草稿</button>
          </div>
          <textarea id="hw-worksheet-input" rows="4" placeholder="Worksheet notes..."></textarea>
          <div class="distill-inline-controls" style="margin:8px 0;">
            <button type="button" class="distill-inline-btn" data-code-seed="week9-pixel-studio (RGBA grids)">+ Week 9 Pixel</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-code-seed="week10-sound-studio (p5.sound + FFT)">+ Week 10 Sound</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-code-seed="week11-sound-lab (Markov composition)">+ Week 11 Markov</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-code-seed="cgHx2OeKd + gqA1THrae + ml5.imageClassifier">+ Week 12 Text &amp; ml5</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-fp-starter="en">6-Bucket EN</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-fp-starter="zh">6 类素材 中文</button>
          </div>
          <div class="hw-form-grid">
            <label class="field"><span class="en-main-prose">Questions</span><span class="zh-main-prose">问题 Questions</span> <input id="hw-fp-questions" type="text"></label>
            <label class="field"><span class="en-main-prose">Code Samples</span><span class="zh-main-prose">代码样例 Code Samples</span> <input id="hw-fp-code" type="text"></label>
            <label class="field"><span class="en-main-prose">Images</span><span class="zh-main-prose">图像 Images</span> <input id="hw-fp-images" type="text"></label>
            <label class="field"><span class="en-main-prose">Sounds</span><span class="zh-main-prose">声音 Sounds</span> <input id="hw-fp-sounds" type="text"></label>
            <label class="field"><span class="en-main-prose">Colors</span><span class="zh-main-prose">配色 Colors</span> <input id="hw-fp-colors" type="text" placeholder="#0f1012, #5fb8a6, #d8a35a"></label>
            <label class="field"><span class="en-main-prose">Text Corpora</span><span class="zh-main-prose">文本语料 Text</span> <input id="hw-fp-text" type="text"></label>
          </div>
          <div id="hw-color-swatches" class="hw-swatches"></div>
          <label class="hw-check-row"><input type="checkbox" id="hw-worksheet-check"><span class="en-main-prose">Completed NYU Worksheet copy.</span><span class="zh-main-prose">已完成个人 NYU Worksheet 副本练习。</span></label>
        </div>

        <div id="step-5" class="notebook-step">
          <span class="notebook-step-title"><span class="en-main-prose">Step 5 · Export Post &amp; Wiki Link</span><span class="zh-main-prose">第 5 步 · 导出完整博文与 Wiki 提交行</span></span>
          <div class="distill-inline-controls" style="margin-bottom:8px;">
            <button type="button" class="distill-inline-btn" data-blog-lang="en" aria-pressed="true">Preview EN</button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" class="distill-inline-btn" data-blog-lang="zh" aria-pressed="false">切换 中文 模板</button>
          </div>
          <div class="hw-form-grid">
            <label class="field"><span class="en-main-prose">Your Name</span><span class="zh-main-prose">你的名字</span> <input id="hw-student-name" type="text" placeholder="Your Name"></label>
            <label class="field"><span class="en-main-prose">Post Title</span><span class="zh-main-prose">博文标题</span> <input id="hw-post-title" type="text" placeholder="Week 12 Reflection"></label>
            <label class="field" style="grid-column:1 / -1;"><span class="en-main-prose">Published Post URL</span><span class="zh-main-prose">已发布博文链接</span> <input id="hw-blog-url" type="url" placeholder="https://docs.google.com/..."></label>
          </div>
          <div id="hw-wiki-preview" class="hw-wiki-box">Your Name -- [Week 12](https://link-to-your-blog-post)</div>
          <textarea id="hw-blog-preview" rows="8" readonly aria-label="Assembled Markdown Post"></textarea>
          <div class="distill-inline-controls" style="margin-top:8px;">
            <button type="button" id="hw-copy-blog-btn" class="distill-inline-btn"><span class="en-main-prose">Copy Complete Post</span><span class="zh-main-prose">复制完整博文</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" id="hw-copy-wiki-btn" class="distill-inline-btn"><span class="en-main-prose">Copy Wiki Line</span><span class="zh-main-prose">复制 Wiki 行</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" id="hw-download-md-btn" class="distill-inline-btn"><span class="en-main-prose">Download .md</span><span class="zh-main-prose">下载 .md</span></button>
            <span class="distill-sep" aria-hidden="true">·</span>
            <button type="button" id="hw-share-btn" class="distill-inline-btn"><span class="en-main-prose">Share</span><span class="zh-main-prose">分享</span></button>
            <span id="hw-action-status" class="metric" style="color:var(--accent); margin-left:6px;" aria-live="polite"></span>
          </div>
          <label class="hw-check-row"><input type="checkbox" id="hw-wiki-check"><span class="en-main-prose">Posted link on Homework-Mimi-04 Wiki.</span><span class="zh-main-prose">已将提交行发布到 Homework-Mimi-04 Wiki。</span></label>
        </div>
      </div>
    </details>
  </div>
  <div class="margin-col">
    <p class="sidenote zh-sidenote">
      <span class="zh-tag">V · 作业手记与 Wiki</span>六类期末素材与 Siyin / Yuyuan 提交格式一目了然；折叠手记纸默认收起，不干扰主线精读。
    </p>
  </div>
</section>
""".strip()


def build_colophon() -> str:
    return f"""
<footer id="part-6-manifest" class="tufte-row colophon">
  <div class="prose-col">
    <span class="part-numeral"><span class="en-main-prose">Part VI · Colophon &amp; Sealed Artifacts</span><span class="zh-main-prose">第六部分 · 版权声明与全量配套产物</span></span>
    <div class="en-main-prose">
      <p>
        <strong>Single-HTML Source of Truth:</strong> Zero external scripts or stylesheets; works identically at the live front page (<a href="{LIVE_BASE}/">{LIVE_BASE}/</a>), directly as <code>week12-studio.html</code>, and offline via AirDrop (<code>file://</code>).
      </p>
      <p>
        <strong>Companion Formats:</strong>
        <a href="{LIVE_BASE}/portal/">Multi-Page Zensical Portal (<code>/portal/</code>)</a> ·
        <a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub">Readest EPUB3</a> ·
        <a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf">Typst PDF</a> ·
        <a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg">Anki FSRS-6 (32 cards)</a> ·
        <a href="{LIVE_BASE}/studio.html">p5/ml5 Webcam Studio</a> ·
        <a href="{LIVE_BASE}/MANIFEST.json">Sealed <code>MANIFEST.json</code></a>
      </p>
    </div>
    <div class="zh-main-prose">
      <p>
        <strong>单文件唯一真源（SSOT）：</strong>零外部脚本或样式表依赖；无论是访问线上首页（<a href="{LIVE_BASE}/">{LIVE_BASE}/</a>）、本地打开 <code>week12-studio.html</code>，还是通过 AirDrop 离线双开（<code>file://</code>），体验完全一致。
      </p>
      <p>
        <strong>配套格式与交付物：</strong>
        <a href="{LIVE_BASE}/portal/">Zensical 多页导览（<code>/portal/</code>）</a> ·
        <a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub">Readest EPUB3 电子书</a> ·
        <a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf">Typst PDF 讲义</a> ·
        <a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg">Anki FSRS-6 记忆卡（32 张）</a> ·
        <a href="{LIVE_BASE}/studio.html">p5/ml5 摄像头实验台</a> ·
        <a href="{LIVE_BASE}/MANIFEST.json">校验清单 <code>MANIFEST.json</code></a>
      </p>
    </div>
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
  let currentPlate3Sentence = "a man bit the dog";
  let currentPlate6Bpe = "strawberry";

  const MARGIN_GLOSSARY = {
    glue: {
      en: "GLUE (2018): 9-task English reading comprehension benchmark created by NYU linguist Sam Bowman.",
      zh: "GLUE（2018）：纽约大学语言学家 Sam Bowman 团队构建的 9 项英语阅读理解综合基准。",
    },
    bert: {
      en: "BERT (Oct 2018): Google's bidirectional Transformer encoder recipe raising GLUE from 69.0 to 80.5.",
      zh: "BERT（2018 年 10 月）：谷歌推出的双向 Transformer 编码器配方，半年内将 GLUE 从 69.0 提升至 80.5。",
    },
    "clever-hans": {
      en: "Clever Hans: Berlin horse that faked math by reading involuntary human posture micro-cues.",
      zh: "聪明汉斯：二十世纪初柏林一匹靠观察提问者微动作线索“假装会算术”的马。",
    },
    "chinese-room": {
      en: "Chinese Room: John Searle's thought experiment contrasting syntactic symbol rules with real understanding.",
      zh: "中文屋：哲学家 John Searle 提出的思想实验，区分“按规则搬运符号”与“真正理解语义”。",
    },
    embeddings: {
      en: "Word Embeddings: Static vector word dictionaries blind to sentence-level word order.",
      zh: "静态词向量：记录词义相似度的高维词典，却对整句话的词序和主谓宾结构视而不见。",
    },
    pretraining: {
      en: "Pretraining & Fine-Tuning: Self-supervised word prediction across billions of words before task specialization.",
      zh: "先预训练、后微调：先在数十亿句文本上自学“猜词”归纳句法，再针对具体任务轻量适配。",
    },
    transformer: {
      en: "Transformer (2017): Jakob Uszkoreit's non-sequential architecture processing all words via parallel self-attention.",
      zh: "Transformer（2017）：Jakob Uszkoreit 等提出，用并行自注意力替代逐词扫描的架构。",
    },
    treelike: {
      en: "Treelike Attention: Stacked attention heads linking verbs directly to distant subjects and objects.",
      zh: "树状注意力：多层注意力头跳过修饰语，直接把动词连向远处的真正主语与宾语。",
    },
    "masked-lm": {
      en: "Masked LM: Bidirectional Mad-Libs prediction hiding ~15% of words and reading both left and right context.",
      zh: "双向掩码语言建模：遮盖句中约 15% 的词做完形填空，迫使模型同时读取左右两侧语境。",
    },
    roberta: {
      en: "RoBERTa & ALBERT: Scaled/refined BERT variants trading #1 GLUE rankings in 2019.",
      zh: "RoBERTa 与 ALBERT：2019 年通过扩充语料、去掉下一句预测或共享参数轮流登顶的 BERT 改进版。",
    },
    linzen: {
      en: "Tal Linzen: Distinguishes benchmark scaling tricks from scientifically testing syntactic understanding.",
      zh: "Tal Linzen：指出刷高榜分不等同于科学证明，必须设计对照探针检验模型是否真正掌握句法。",
    },
    spurious: {
      en: "Spurious Cues: Accidental dataset patterns (like picking warrants containing 'not' for 61% accuracy).",
      zh: "表面统计捷径：数据集中无意残留的泄露线索（如死盯 'not' 就能蒙对 61%）。",
    },
    hans: {
      en: "HANS: Diagnostic NLI suite designed by Tal Linzen's group to punish shallow word-overlap heuristics.",
      zh: "HANS：Tal Linzen 团队构建的诊断数据集，专门惩罚只靠词面重合偷懒的推理模型。",
    },
    "adv-filter": {
      en: "Adversarial Filtering (Yejin Choi): Scrubbing predictable surface patterns while preserving human solvability.",
      zh: "对抗过滤（Yejin Choi）：系统清洗易被模型投机的表面线索，同时保持人类答题正确率。",
    },
    superglue: {
      en: "SuperGLUE (2019): Harder follow-up comprehension suite built after BERT beat GLUE human baselines.",
      zh: "SuperGLUE（2019）：BERT 攻破 GLUE 人类基线后 Bowman 团队推出的更高难度推理测试集。",
    },
  };

  function glossaryTextFor(term) {
    const entry = MARGIN_GLOSSARY[term];
    if (!entry) return "";
    if (typeof entry === "string") return entry;
    const mode = document.documentElement.dataset.langMode || "both";
    return mode === "zh" ? (entry.zh || entry.en) : (entry.en || entry.zh);
  }

  function autoGrowTextarea(el) {
    if (!el || el.tagName !== "TEXTAREA" || el.id === "hw-blog-preview") return;
    if (typeof el.scrollHeight !== "number" || !el.style) return;
    const minH = el.classList && el.classList.contains("starter-bucket-textarea") ? 48 : 72;
    el.style.height = "auto";
    if (el.scrollHeight > 0) {
      el.style.height = `${Math.max(el.scrollHeight + 2, minH)}px`;
    }
  }

  function autoGrowAll(scope) {
    const root = scope || document;
    root.querySelectorAll("textarea").forEach((ta) => autoGrowTextarea(ta));
  }

  function setStarterBoxLang(box, lang) {
    if (!box || !box.dataset) return;
    const valid = lang === "zh" ? "zh" : "en";
    box.dataset.activeStarter = valid;
    box.querySelectorAll("[data-starter-tab]").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.dataset.starterTab === valid));
    });
    autoGrowAll(box);
  }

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
    const defaultStarterLang = valid === "zh" ? "zh" : "en";
    document.querySelectorAll(".starter-box").forEach((box) => {
      setStarterBoxLang(box, defaultStarterLang);
    });
    document.querySelectorAll("[data-margin-glossary]").forEach((box) => {
      if (!box.hidden && box.dataset && box.dataset.activeTerm) {
        box.textContent = glossaryTextFor(box.dataset.activeTerm);
      }
    });
    renderPlateScramble();
    renderPlateWordOrder(currentPlate3Sentence);
    renderPlateBpe(currentPlate6Bpe);
    try { window.localStorage.setItem(LANG_KEY, valid); } catch (_e) {}
  }

  function renderPlateScramble() {
    const core = window.Week12Core;
    const corpora = window.__W12_CORPORA__ || {};
    if (!core) return;
    const corpusEl = document.getElementById("lab-corpus-select");
    const orderEl = document.getElementById("lab-markov-order");
    const seedEl = document.getElementById("lab-seed-input");
    const seedReadout = document.getElementById("lab-seed-readout");
    const scrambleOut = document.getElementById("lab-scramble-out");
    const markovOut = document.getElementById("lab-markov-out");
    const topOut = document.getElementById("lab-top-words");
    if (!corpusEl || !orderEl || !seedEl || !scrambleOut || !markovOut) return;

    const text = corpora[corpusEl.value] || corpora.virgeon || "";
    const order = Number(orderEl.value) === 2 ? 2 : 1;
    const seed = Number(seedEl.value) || 42;
    const isZh = document.documentElement.dataset.langMode === "zh";
    if (seedReadout) {
      seedReadout.textContent = isZh ? `种子 ${seed}` : `seed ${seed}`;
    }
    const scrambled = core.scrambleWords(text, { length: 22, seed });
    const chain = core.buildMarkovChain(text, { order });
    const markov = core.generateMarkov(chain, { length: 22, seed });
    const freqs = core.sortedWordFrequencies(text).slice(0, 7);

    scrambleOut.textContent = scrambled.join(" ");
    markovOut.textContent = markov.join(" ");
    if (topOut) {
      const label = isZh ? "高频语料词统计：" : "Most frequent corpus tokens:";
      topOut.innerHTML = `<strong>${label}</strong> ` + freqs.map((e) => `<code>${e.word} (${e.count})</code>`).join(" ");
    }
  }

  function renderPlateWordOrder(sentence) {
    const core = window.Week12Core;
    if (!core) return;
    currentPlate3Sentence = sentence || currentPlate3Sentence || "a man bit the dog";
    const res = core.computeSyntaxAttention(currentPlate3Sentence);
    const tokKeys = ["tok-0", "tok-1", "tok-2", "tok-3", "tok-4"];
    res.tokens.forEach((tok, idx) => {
      document.querySelectorAll(`[data-p3="${tokKeys[idx]}"]`).forEach((el) => {
        el.textContent = tok;
      });
    });
    const subjPct = Math.round(res.subjectWeight * 100);
    const objPct = Math.round(res.objectWeight * 100);
    const subjName = res.subject ? res.subject.token : "man";
    const objName = res.object ? res.object.token : "dog";

    document.querySelectorAll('[data-p3="arc-subj-label"]').forEach((el) => {
      el.textContent = `subject (${subjName}): ${subjPct}%`;
    });
    document.querySelectorAll('[data-p3="arc-obj-label"]').forEach((el) => {
      el.textContent = `object (${objName}): ${objPct}%`;
    });
    document.querySelectorAll('[data-p3="arc-subj"]').forEach((el) => {
      el.setAttribute("stroke-width", String((1.8 + res.subjectWeight * 4.2).toFixed(1)));
    });
    document.querySelectorAll('[data-p3="arc-obj"]').forEach((el) => {
      el.setAttribute("stroke-width", String((1.4 + res.objectWeight * 4.2).toFixed(1)));
    });
    document.querySelectorAll('[data-p3="svg-attn-summary"]').forEach((el) => {
      el.textContent = `Subject = ${subjName} · Verb = ${res.verbToken || "bit"} · Object = ${objName}`;
    });
    const isZh = document.documentElement.dataset.langMode === "zh";
    const capNote = document.getElementById("lab-attn-note");
    if (capNote) {
      capNote.textContent = isZh
        ? `动词 "${res.verbToken || "bit"}" → 主语 "${subjName}"（${subjPct}%）对比宾语 "${objName}"（${objPct}%）。`
        : `Verb "${res.verbToken || "bit"}" -> Subject "${subjName}" (${subjPct}%) vs. Object "${objName}" (${objPct}%).`;
    }
  }

  function renderPlateSlope(pctValue) {
    const core = window.Week12Core;
    if (!core) return;
    const res = core.simulateCueScrub(Number(pctValue));
    const pctEl = document.getElementById("lab-cue-pct");

    const yPos = 215 - (res.bertScore - 50) * 5.7;
    const delta = (res.bertScore - 77).toFixed(1);
    if (pctEl) pctEl.textContent = `${res.scrubPercent}%`;

    document.querySelectorAll('[data-plate5="right-axis"]').forEach((axisEl) => {
      const isMobile = axisEl.closest("svg")?.classList.contains("plate-mobile");
      if (isMobile) {
        axisEl.textContent = res.scrubPercent === 0 ? "0% SCRUBBED" : `${res.scrubPercent}% SCRUBBED`;
      } else {
        axisEl.textContent = res.scrubPercent === 0 ? "WITH CUES (0% SCRUBBED)" : `${res.scrubPercent}% CUES SCRUBBED`;
      }
    });
    document.querySelectorAll('[data-plate5="bert-line"]').forEach((lineEl) => {
      lineEl.setAttribute("y2", String(yPos.toFixed(1)));
    });
    document.querySelectorAll('[data-plate5="bert-dot"]').forEach((dotEl) => {
      dotEl.setAttribute("cy", String(yPos.toFixed(1)));
    });
    document.querySelectorAll('[data-plate5="right-label"]').forEach((labelEl) => {
      const isMobile = labelEl.closest("svg")?.classList.contains("plate-mobile");
      labelEl.setAttribute("y", String((yPos + 4).toFixed(1)));
      labelEl.textContent = isMobile
        ? `${res.bertScore.toFixed(1)} (${delta})`
        : `${res.bertScore.toFixed(1)} · BERT (${delta})`;
    });
    document.querySelectorAll('[data-plate5="callout"]').forEach((calloutEl) => {
      const isMobile = calloutEl.closest("svg")?.classList.contains("plate-mobile");
      if (isMobile) {
        calloutEl.textContent = res.scrubPercent === 0
          ? "With 'not' intact — near human"
          : `Clever Hans Drop: ${delta} pts`;
      } else {
        calloutEl.textContent = res.scrubPercent === 0
          ? "Surface 'not' cue intact — BERT appears near human"
          : `Clever Hans Drop: ${delta} pts toward coin-flip baseline`;
      }
    });
  }

  function renderPlateBpe(raw) {
    const core = window.Week12Core;
    if (!core) return;
    const tokensEl = document.getElementById("lab-bpe-tokens");
    const sumEl = document.getElementById("lab-bpe-summary");
    if (!tokensEl || !sumEl) return;
    const norm = raw === undefined || raw === null ? currentPlate6Bpe : String(raw);
    currentPlate6Bpe = norm;
    document.querySelectorAll("[data-bpe-preset]").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.bpePreset === norm.trim()));
    });
    const res = core.bpeToyTokenize(norm);
    tokensEl.innerHTML = "";
    res.tokens.forEach((tok, idx) => {
      const unit = document.createElement("span");
      unit.className = "token-unit";
      unit.innerHTML = `<strong>${tok.replace(/</g, "&lt;")}</strong><span>id ${res.ids[idx]}</span>`;
      tokensEl.appendChild(unit);
    });
    const isZh = document.documentElement.dataset.langMode === "zh";
    sumEl.textContent = isZh
      ? `${res.charCount} 个字符 → ${res.tokenCount} 个子词 [${res.ids.join(", ")}]`
      : `${res.charCount} chars -> ${res.tokenCount} subwords [${res.ids.join(", ")}]`;
  }

  function initTapToMarkMarginalia() {
    let selectedP = null;
    let lastMarkedUnderstand = "";
    let lastMarkedQuestion = "";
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
      const val = kind === "understand" ? text : `Question on ${selectedP.dataset.sec || "reading"}: ${text}`;
      if (kind === "understand") lastMarkedUnderstand = val;
      else lastMarkedQuestion = val;
      if (target) {
        target.value = val;
        target.dispatchEvent(new Event("input", { bubbles: true }));
      }
      clearSelection();
    }

    uBtn?.addEventListener("click", () => applyMark("understand"));
    qBtn?.addEventListener("click", () => applyMark("question"));
    cBtn?.addEventListener("click", () => {
      if (selectedP) {
        const prevKind = selectedP.dataset.markKind;
        selectedP.removeAttribute("data-mark-kind");
        if (prevKind === "understand") {
          const uTarget = document.getElementById("hw-understand-input");
          if (uTarget && lastMarkedUnderstand && uTarget.value === lastMarkedUnderstand) {
            uTarget.value = "";
            lastMarkedUnderstand = "";
            uTarget.dispatchEvent(new Event("input", { bubbles: true }));
          }
        } else if (prevKind === "question") {
          const qTarget = document.getElementById("hw-question-input");
          if (qTarget && lastMarkedQuestion && qTarget.value === lastMarkedQuestion) {
            qTarget.value = "";
            lastMarkedQuestion = "";
            qTarget.dispatchEvent(new Event("input", { bubbles: true }));
          }
        }
      }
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

  function initInlineStarterSync() {
    const hw = window.Week12Homework;
    if (!hw) return;

    const INLINE_LANG_KEY = "week12-text-studio:inline-lang:v1";
    const fieldToHwId = {
      theory: "hw-theory-input",
      understandHighlight: "hw-understand-input",
      questionHighlight: "hw-question-input",
      meaningAnswer: "hw-meaning-input",
      ml5Takeaway: "hw-ml5-input",
      worksheetNotes: "hw-worksheet-input",
      fpQuestions: "hw-fp-questions",
      fpCodeSamples: "hw-fp-code",
      fpImages: "hw-fp-images",
      fpSounds: "hw-fp-sounds",
      fpColors: "hw-fp-colors",
      fpText: "hw-fp-text",
    };

    const enDraft = hw.DEFAULT_STARTER_DRAFT || {};
    const zhDraft = hw.DEFAULT_STARTER_DRAFT_ZH || enDraft;
    const prevHwValue = {};
    let isSyncing = false;

    function readInlineLangMap() {
      try {
        const raw = window.localStorage.getItem(INLINE_LANG_KEY);
        const parsed = raw ? JSON.parse(raw) : {};
        return parsed && typeof parsed === "object" ? parsed : {};
      } catch (_e) {
        return {};
      }
    }

    let inlineLangMap = readInlineLangMap();

    function writeInlineLang(field, lang) {
      inlineLangMap[field] = lang === "zh" ? "zh" : "en";
      try {
        window.localStorage.setItem(INLINE_LANG_KEY, JSON.stringify(inlineLangMap));
      } catch (_e) {}
    }

    function clearInlineLangMap() {
      inlineLangMap = {};
      try {
        window.localStorage.removeItem(INLINE_LANG_KEY);
      } catch (_e) {}
    }

    function hasCjk(val) {
      return /[\u4e00-\u9fff]/.test(String(val || ""));
    }

    function getInlineEls(field) {
      return {
        enEl: document.querySelector(`[data-sync-hw-field="${field}"][data-starter-lang="en"]`),
        zhEl: document.querySelector(`[data-sync-hw-field="${field}"][data-starter-lang="zh"]`),
      };
    }

    function resolveTargetLang(field, value, opts) {
      const options = opts || {};
      if (options.preferredLang === "en" || options.preferredLang === "zh") {
        return options.preferredLang;
      }
      if (value && value === zhDraft[field] && zhDraft[field] !== enDraft[field]) {
        return "zh";
      }
      if (value && value === enDraft[field] && zhDraft[field] !== enDraft[field]) {
        return "en";
      }
      const mode = document.documentElement.dataset.langMode || "both";
      if (mode === "zh") return "zh";
      if (mode === "en") return "en";
      if (hasCjk(value)) return "zh";
      const { enEl, zhEl } = getInlineEls(field);
      if (options.fromHwInput && prevHwValue[field]) {
        if (zhEl && zhEl.value === prevHwValue[field] && (!enEl || enEl.value !== prevHwValue[field])) {
          return "zh";
        }
        if (enEl && enEl.value === prevHwValue[field] && (!zhEl || zhEl.value !== prevHwValue[field])) {
          return "en";
        }
      }
      if (inlineLangMap[field] === "zh" || inlineLangMap[field] === "en") {
        return inlineLangMap[field];
      }
      return "en";
    }

    function renderInlineColorSwatches() {
      const host = document.getElementById("inline-color-swatches");
      if (!host) return;
      const box = host.closest(".starter-box");
      const activeLang = box && box.dataset && box.dataset.activeStarter === "zh" ? "zh" : "en";
      const { enEl, zhEl } = getInlineEls("fpColors");
      const hwEl = document.getElementById("hw-fp-colors");
      const raw = (hwEl && String(hwEl.value || "").trim())
        || (activeLang === "zh" ? (zhEl && zhEl.value) : (enEl && enEl.value))
        || "";
      const matches = String(raw).match(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g);
      const colors = matches ? matches.slice(0, 8) : [];
      host.innerHTML = "";
      colors.forEach((hex) => {
        const chip = document.createElement("span");
        chip.className = "hw-swatch-chip";
        chip.innerHTML = `<span class="hw-swatch-dot" style="background:${hex}"></span><span>${hex}</span>`;
        host.appendChild(chip);
      });
    }

    function syncFieldFromHw(field, opts) {
      const options = opts || {};
      const hwEl = document.getElementById(fieldToHwId[field]);
      const { enEl, zhEl } = getInlineEls(field);
      const raw = hwEl ? String(hwEl.value || "") : "";

      if (!raw.trim()) {
        if (enEl && enDraft[field] !== undefined) enEl.value = enDraft[field];
        if (zhEl && zhDraft[field] !== undefined) zhEl.value = zhDraft[field];
        prevHwValue[field] = "";
        autoGrowTextarea(enEl);
        autoGrowTextarea(zhEl);
        autoGrowTextarea(hwEl);
        if (field === "fpColors") renderInlineColorSwatches();
        return;
      }

      const targetLang = resolveTargetLang(field, raw, options);
      if (targetLang === "zh") {
        if (zhEl) zhEl.value = raw;
        if (enEl && (!String(enEl.value || "").trim() || options.preferredLang === "zh") && enDraft[field] !== undefined) {
          enEl.value = enDraft[field];
        }
      } else {
        if (enEl) enEl.value = raw;
        if (zhEl && (!String(zhEl.value || "").trim() || options.preferredLang === "en") && zhDraft[field] !== undefined) {
          zhEl.value = zhDraft[field];
        }
      }
      prevHwValue[field] = raw;
      autoGrowTextarea(enEl);
      autoGrowTextarea(zhEl);
      autoGrowTextarea(hwEl);
      if (field === "fpColors") renderInlineColorSwatches();
      if (options.persistLang !== false) {
        writeInlineLang(field, targetLang);
      }
    }

    function syncAllFromHw(opts) {
      Object.keys(fieldToHwId).forEach((field) => syncFieldFromHw(field, opts));
      renderInlineColorSwatches();
    }

    // Initial load hydration (after Week12Homework has populated #hw-* from localStorage)
    syncAllFromHw({ persistLang: false });

    // Forward sync: [data-sync-hw-field] -> #hw-*
    document.querySelectorAll("[data-sync-hw-field]").forEach((el) => {
      const field = el.dataset.syncHwField;
      const lang = el.dataset.starterLang === "zh" ? "zh" : "en";
      el.addEventListener("input", () => {
        autoGrowTextarea(el);
        if (field === "fpColors") renderInlineColorSwatches();
        if (isSyncing) return;
        const hwEl = document.getElementById(fieldToHwId[field]);
        if (!hwEl) return;
        isSyncing = true;
        try {
          hwEl.value = el.value;
          prevHwValue[field] = el.value;
          writeInlineLang(field, lang);
          hwEl.dispatchEvent(new Event("input", { bubbles: true }));
        } finally {
          isSyncing = false;
        }
      });
    });

    // Reverse sync: #hw-* -> matching [data-sync-hw-field]
    Object.entries(fieldToHwId).forEach(([field, hwId]) => {
      const hwEl = document.getElementById(hwId);
      if (!hwEl) return;
      hwEl.addEventListener("input", () => {
        autoGrowTextarea(hwEl);
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw(field, { fromHwInput: true });
        } finally {
          isSyncing = false;
        }
      });
    });

    // Programmatic #hw-* button updates inside #hw-drawer (after homework-app.js click handlers)
    document.getElementById("hw-autofill-btn")?.addEventListener("click", () => {
      if (isSyncing) return;
      isSyncing = true;
      try {
        syncAllFromHw({ preferredLang: "en" });
      } finally {
        isSyncing = false;
      }
    });

    document.getElementById("hw-autofill-zh-btn")?.addEventListener("click", () => {
      if (isSyncing) return;
      isSyncing = true;
      try {
        syncAllFromHw({ preferredLang: "zh" });
      } finally {
        isSyncing = false;
      }
    });

    document.getElementById("hw-reset-btn")?.addEventListener("click", () => {
      if (isSyncing) return;
      isSyncing = true;
      try {
        clearInlineLangMap();
        syncAllFromHw({ persistLang: false });
      } finally {
        isSyncing = false;
      }
    });

    document.querySelectorAll("[data-theory-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw("theory");
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-understanding-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw("meaningAnswer");
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-code-seed]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw("fpCodeSamples");
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-load-sec-pair]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw("understandHighlight");
          syncFieldFromHw("questionHighlight");
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-ml5-starter]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw("ml5Takeaway", { preferredLang: btn.dataset.ml5Starter === "zh" ? "zh" : "en" });
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-worksheet-starter]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          syncFieldFromHw("worksheetNotes", { preferredLang: btn.dataset.worksheetStarter === "zh" ? "zh" : "en" });
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-fp-starter]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (isSyncing) return;
        isSyncing = true;
        try {
          const lang = btn.dataset.fpStarter === "zh" ? "zh" : "en";
          ["fpQuestions", "fpCodeSamples", "fpImages", "fpSounds", "fpColors", "fpText"].forEach((f) => {
            syncFieldFromHw(f, { preferredLang: lang });
          });
        } finally {
          isSyncing = false;
        }
      });
    });

    document.querySelectorAll("[data-starter-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const box = btn.closest(".starter-box");
        if (!box) return;
        setStarterBoxLang(box, btn.dataset.starterTab === "zh" ? "zh" : "en");
        renderInlineColorSwatches();
      });
    });

    document.getElementById("jump-open-hw-drawer-btn")?.addEventListener("click", () => {
      const drawer = document.getElementById("hw-drawer");
      if (!drawer) return;
      drawer.open = true;
      autoGrowAll(drawer);
      if (typeof drawer.scrollIntoView === "function") {
        drawer.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });

    document.getElementById("hw-drawer")?.addEventListener("toggle", (evt) => {
      if (evt.currentTarget && evt.currentTarget.open) {
        autoGrowAll(evt.currentTarget);
      }
    });

    const applyGroupFields = {
      theory: ["theory"],
      reading: ["understandHighlight", "questionHighlight", "meaningAnswer"],
      ml5: ["ml5Takeaway"],
      worksheet: ["worksheetNotes"],
      project: ["fpQuestions", "fpCodeSamples", "fpImages", "fpSounds", "fpColors", "fpText"],
    };

    document.querySelectorAll("[data-apply-starter]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const group = btn.dataset.applyStarter;
        const lang = btn.dataset.starterLang === "zh" ? "zh" : "en";
        const fields = applyGroupFields[group] || [];
        isSyncing = true;
        try {
          fields.forEach((field) => {
            const inlineEl = document.querySelector(`[data-sync-hw-field="${field}"][data-starter-lang="${lang}"]`);
            const hwEl = document.getElementById(fieldToHwId[field]);
            if (inlineEl && hwEl) {
              hwEl.value = inlineEl.value;
              prevHwValue[field] = inlineEl.value;
              writeInlineLang(field, lang);
              hwEl.dispatchEvent(new Event("input", { bubbles: true }));
            }
          });
        } finally {
          isSyncing = false;
        }
        const statusEl = document.querySelector(`[data-starter-status="${group}-${lang}"]`);
        if (statusEl) {
          statusEl.textContent = lang === "zh" ? "已同步至底部作业手记 ✓" : "Synced to Homework Notebook ✓";
        }
      });
    });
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
        const row = btn.closest(".tufte-row");
        const secId = art ? art.id : "";
        const box = (row && row.querySelector("[data-margin-glossary]"))
          || (secId ? document.querySelector(`[data-margin-glossary="${secId}"]`) : null);
        if (!box) return;
        const term = btn.dataset.term;
        if (!box.hidden && box.dataset.activeTerm === term) {
          box.hidden = true;
          box.dataset.activeTerm = "";
          return;
        }
        if (art) {
          art.querySelectorAll("[data-margin-glossary]").forEach((other) => {
            if (other !== box) {
              other.hidden = true;
              other.dataset.activeTerm = "";
            }
          });
        }
        box.dataset.activeTerm = term;
        box.textContent = glossaryTextFor(term);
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
    initInlineStarterSync();
    autoGrowAll(document);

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
  <link rel="manifest" href="./manifest.webmanifest">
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
    <button type="button" id="bar-mark-understand" class="bar-btn is-understand"><span class="en-main-prose">✓ Understand</span><span class="zh-main-prose">✓ 我理解</span></button>
    <button type="button" id="bar-mark-question" class="bar-btn is-question"><span class="en-main-prose">? Question</span><span class="zh-main-prose">? 有疑问</span></button>
    <button type="button" id="bar-mark-clear" class="bar-btn"><span class="en-main-prose">Clear</span><span class="zh-main-prose">清除</span></button>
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
    (ROOT_DIR / "index.html").write_text(html_doc, encoding="utf-8")
    (ROOT_DIR / "portable.html").write_text(html_doc, encoding="utf-8")
    dist_dir = ROOT_DIR / "dist"
    if dist_dir.is_dir():
        (dist_dir / "week12-studio.html").write_text(html_doc, encoding="utf-8")
        (dist_dir / "index.html").write_text(html_doc, encoding="utf-8")
        (dist_dir / "portable.html").write_text(html_doc, encoding="utf-8")
    return out_path


def seal_master_manifest(ssot_path: Path) -> Path:
    deliverable_specs: list[tuple[str, str, str, str]] = [
        ("week12-studio-ssot", "Single-HTML Tufte + Distill.pub Front Page Manifest", "week12-studio.html", "html"),
        ("front-page-index", "Promoted Front Page (Identical SSOT Copy)", "index.html", "html"),
        ("zensical-portal-home", "Multi-Page Zensical Portal Entry (/portal/)", "portal/index.md", "md"),
        ("epub3-book", "Readest EPUB3 Bilingual Book", "downloads/week12-modern-llm-guide.epub", "epub"),
        ("typst-handout-pdf", "Typst Print & iPad Handout PDF", "downloads/week12-modern-llm-handout.pdf", "pdf"),
        ("anki-fsrs6-deck", "32-Card Anki FSRS-6 Spaced-Recall Deck", "downloads/week12-modern-llm-cards.apkg", "apkg"),
        ("homework-hub", "Standalone 8-Component Homework Hub", "homework.html", "html"),
        ("interactive-studio", "Interactive p5.js + ml5.js Studio + Tab 5 LLM Lab", "studio.html", "html"),
        ("classic-reader", "Classic Single-Page Reading Room", "reader.html", "html"),
        ("portable-reader", "Portable Offline Copy (Identical SSOT Copy)", "portable.html", "html"),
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
