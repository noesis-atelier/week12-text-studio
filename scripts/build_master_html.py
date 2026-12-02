"""Deterministically compile week12-studio.html (SOTA Illustrated Reading Manifest) and seal MANIFEST.json."""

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
:root {
  color-scheme: dark;
  --bg: #111214;
  --surface: #15171a;
  --surface-2: #191c21;
  --hairline: #22262e;
  --border-strong: #343b46;
  --ink: #e8e6e0;
  --ink-muted: #a8abb2;
  --ink-faint: #8b919c;
  --accent: #5fb8a6;
  --accent-bg: #162420;
  --blue: #7aa7d9;
  --blue-bg: #171f29;
  --amber: #d9a45b;
  --amber-bg: #241d15;
  --font-sans: "Inter", "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-serif: "Newsreader", "Iowan Old Style", "Palatino Linotype", "Georgia", "Noto Serif SC", serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}

*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }

html {
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-sans);
  font-size: 16px;
  line-height: 1.78;
  -webkit-text-size-adjust: 100%;
  scroll-behavior: smooth;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  min-height: 100vh;
  font-feature-settings: "kern" 1, "liga" 1;
}

a {
  color: var(--blue);
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
  overflow-wrap: anywhere;
}
a:hover { color: var(--accent); }

code {
  font-family: var(--font-mono);
  font-size: 0.85em;
  background: var(--surface-2);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  padding: 1px 5px;
  color: #f0eee8;
  overflow-wrap: anywhere;
}

.metric, .sec-numeral {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums;
}

html[data-lang-mode="en"] .lang-zh { display: none !important; }
html[data-lang-mode="zh"] .lang-en { display: none !important; }

.skip-link {
  position: absolute; left: -9999px; top: auto; width: 1px; height: 1px; overflow: hidden;
}
.skip-link:focus {
  position: fixed; left: 16px; top: 12px; width: auto; height: auto; z-index: 999;
  background: var(--accent); color: #091210; padding: 6px 12px; border-radius: 6px; font-weight: 700;
}

/* Whisper-Quiet 44px Masthead + 1px Reading Progress Hairline */
.masthead {
  position: sticky;
  top: 0;
  z-index: 40;
  height: 44px;
  background: rgba(17, 18, 20, 0.92);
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
  gap: 12px;
}

.masthead-title {
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  color: var(--ink-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.read-progress-track {
  position: absolute;
  left: 0;
  right: 0;
  bottom: -1px;
  height: 1px;
  background: transparent;
  pointer-events: none;
}

.read-progress-bar {
  height: 1px;
  width: 0%;
  background: var(--accent);
  transition: width 0.08s linear;
}

.lang-switch {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--hairline);
  border-radius: 6px;
  padding: 2px;
  background: var(--surface);
  flex-shrink: 0;
}
.lang-btn {
  appearance: none;
  background: transparent;
  border: none;
  color: var(--ink-muted);
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 4px;
  cursor: pointer;
}
.lang-btn[aria-pressed="true"] {
  background: var(--blue-bg);
  color: var(--blue);
}

/* Museum-Grade Single Reading Column + Quiet TOC Rail */
.doc-shell {
  max-width: 1020px;
  margin: 0 auto;
  padding: 36px 24px 96px;
  display: grid;
  grid-template-columns: 196px minmax(0, 720px);
  gap: 52px;
  align-items: start;
}

.toc-rail {
  position: sticky;
  top: 66px;
  font-size: 0.79rem;
  line-height: 1.5;
  border-right: 1px solid var(--hairline);
  padding-right: 14px;
}

.toc-label {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ink-faint);
  margin: 0 0 10px;
}

.toc-list {
  list-style: none;
  margin: 0;
  padding: 0;
}
.toc-list li { margin: 2px 0; }
.toc-list a {
  display: block;
  padding: 4px 8px;
  border-left: 2px solid transparent;
  color: var(--ink-faint);
  text-decoration: none;
  border-radius: 0 4px 4px 0;
  transition: color 0.12s ease;
}
.toc-list a:hover { color: var(--ink); }
.toc-list a.is-active {
  color: var(--accent);
  border-left-color: var(--accent);
  font-weight: 600;
}
.toc-sub {
  list-style: none;
  margin: 2px 0 6px 10px;
  padding: 0;
  font-size: 0.75rem;
}

.mobile-outline {
  display: none;
  margin-bottom: 24px;
  border-top: 1px solid var(--hairline);
  border-bottom: 1px solid var(--hairline);
  padding: 10px 0;
}
.mobile-outline summary {
  cursor: pointer;
  font-family: var(--font-mono);
  font-size: 0.76rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
  font-weight: 600;
}
.mobile-outline ul {
  list-style: none;
  margin: 10px 0 4px;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 6px 12px;
  font-size: 0.84rem;
}
.mobile-outline a { text-decoration: none; color: var(--ink-muted); }

/* Editorial Typography */
.doc-main { min-width: 0; max-width: 720px; }

.doc-header {
  padding-bottom: 30px;
  border-bottom: 1px solid var(--hairline);
  margin-bottom: 42px;
}
.kicker {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 12px;
}
h1 {
  margin: 0 0 14px;
  font-family: var(--font-serif);
  font-size: clamp(1.95rem, 3.6vw, 2.6rem);
  line-height: 1.15;
  font-weight: 600;
  letter-spacing: -0.015em;
  color: #f2f0ea;
}
.subtitle {
  margin: 0 0 20px;
  font-size: 1.07rem;
  color: var(--ink-muted);
  max-width: 65ch;
  line-height: 1.72;
}
.subtitle.lang-en { font-family: var(--font-serif); }

/* Tufte-Style 4-Stage Top Homework Manifest (No Clunky Tables or Dashboards) */
.manifest-guide {
  list-style: none;
  margin: 22px 0 16px;
  padding: 0;
  border-top: 1px solid var(--hairline);
}
.manifest-stage {
  display: grid;
  grid-template-columns: 168px minmax(0, 1fr);
  gap: 16px;
  padding: 13px 0;
  border-bottom: 1px solid var(--hairline);
  align-items: baseline;
}
.manifest-stage-label {
  font-family: var(--font-mono);
  font-size: 0.76rem;
  letter-spacing: 0.04em;
  color: var(--accent);
  text-transform: uppercase;
  font-weight: 600;
}
.manifest-stage-label.is-main { color: var(--amber); }
.manifest-stage-body {
  font-size: 0.94rem;
  color: var(--ink);
  line-height: 1.65;
}
.manifest-stage-links {
  margin-top: 4px;
  font-size: 0.84rem;
  color: var(--ink-muted);
  line-height: 1.65;
}

.doc-part {
  padding-bottom: 44px;
  margin-bottom: 44px;
  border-bottom: 1px solid var(--hairline);
  scroll-margin-top: 62px;
}
.doc-part:last-of-type { border-bottom: none; margin-bottom: 0; }

.part-tag {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--blue);
  display: block;
  margin-bottom: 8px;
}
h2 {
  margin: 0 0 16px;
  font-family: var(--font-serif);
  font-size: 1.68rem;
  line-height: 1.24;
  font-weight: 600;
  letter-spacing: -0.01em;
  color: #f2f0ea;
}
h3 {
  margin: 30px 0 12px;
  font-family: var(--font-serif);
  font-size: 1.28rem;
  line-height: 1.32;
  font-weight: 600;
  color: #f0eee8;
}

/* Long-Form English Essay Prose in Serif; Bilingual Notes in Crisp Sans */
.doc-main p.lang-en,
.doc-main li.lang-en {
  font-family: var(--font-serif);
  font-size: 1.07rem;
  line-height: 1.78;
  max-width: 65ch;
  color: var(--ink);
}
p { margin: 0 0 15px; max-width: 65ch; }

.section-meta {
  font-family: var(--font-mono);
  font-size: 0.74rem;
  letter-spacing: 0.05em;
  color: var(--ink-faint);
  text-transform: uppercase;
  margin-bottom: 4px;
  display: block;
}

.zh-note {
  border-left: 2px solid var(--blue);
  padding: 4px 0 4px 16px;
  margin: 14px 0 22px;
  color: #cfd7e3;
  font-family: var(--font-sans);
  font-size: 0.95rem;
  line-height: 1.78;
  max-width: 65ch;
}
.zh-label {
  font-family: var(--font-mono);
  font-size: 0.71rem;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--blue);
  display: block;
  margin-bottom: 4px;
}

.editorial-note {
  border-left: 2px solid var(--amber);
  background: rgba(217, 164, 91, 0.045);
  padding: 10px 15px;
  margin: 18px 0;
  font-size: 0.93rem;
  line-height: 1.68;
  color: var(--ink-muted);
  max-width: 65ch;
}
.editorial-note strong { color: var(--amber); }

/* Clean Typographic Key-Terms Glossary (Zero Buttons) */
.key-terms {
  margin: 16px 0 20px;
  padding: 12px 16px;
  border-top: 1px solid var(--hairline);
  border-bottom: 1px solid var(--hairline);
  background: rgba(21, 23, 26, 0.55);
  max-width: 65ch;
}
.key-terms-title {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink-faint);
  margin: 0 0 8px;
}
.key-terms dl {
  margin: 0;
  display: grid;
  grid-template-columns: 1fr;
  gap: 6px;
}
.key-terms-row {
  font-size: 0.89rem;
  line-height: 1.58;
  color: var(--ink-muted);
}
.key-terms-row dt {
  display: inline;
  font-family: var(--font-mono);
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--accent);
}
.key-terms-row dt::after { content: " — "; color: var(--ink-faint); font-weight: 400; }
.key-terms-row dd { display: inline; margin: 0; }

.reading-section {
  padding-top: 32px;
  margin-top: 32px;
  border-top: 1px solid var(--hairline);
  scroll-margin-top: 62px;
}
.reading-section:first-of-type { border-top: none; padding-top: 6px; margin-top: 14px; }

.editorial-figure {
  margin: 22px 0 24px;
  padding: 4px 0 0;
}
.editorial-figure img {
  display: block;
  width: 100%;
  height: auto;
  border: 1px solid var(--hairline);
  border-radius: 6px;
  background: #111214;
}
.editorial-figure figcaption {
  margin-top: 9px;
  font-family: var(--font-mono);
  font-size: 0.78rem;
  color: var(--ink-faint);
  line-height: 1.55;
}

/* Minimal Typographic Tables */
.table-wrap { width: 100%; max-width: 100%; overflow-x: auto; margin: 16px 0 20px; }
table { width: 100%; border-collapse: collapse; font-size: 0.89rem; text-align: left; }
th, td { padding: 9px 12px 9px 0; border-bottom: 1px solid var(--hairline); vertical-align: top; }
th {
  font-family: var(--font-mono);
  color: var(--ink-muted);
  font-weight: 600;
  font-size: 0.74rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
}
tr:last-child td { border-bottom: none; }

/* Serene Bullet / Numbered Lists */
.editorial-list {
  margin: 12px 0 18px;
  padding-left: 20px;
  max-width: 65ch;
}
.editorial-list li {
  margin-bottom: 8px;
  line-height: 1.72;
}

/* Quiet Collapsible Reflection Prompts & Appendix Drawers */
.recall-check, .appendix-lab, .appendix-drawer {
  margin: 16px 0;
  border-top: 1px dashed var(--hairline);
  border-bottom: 1px dashed var(--hairline);
  padding: 10px 0;
  max-width: 65ch;
}
.appendix-drawer { max-width: 100%; margin-top: 22px; }
.recall-check summary, .appendix-lab summary, .appendix-drawer summary {
  cursor: pointer;
  font-family: var(--font-mono);
  font-size: 0.81rem;
  font-weight: 600;
  color: var(--accent);
  letter-spacing: 0.02em;
}
.recall-check p { margin: 9px 0 4px; font-size: 0.92rem; color: var(--ink-muted); }

.lab-body { padding-top: 14px; }
.lab-controls { display: flex; flex-wrap: wrap; gap: 10px; align-items: end; margin: 10px 0; }
.lab-field { display: flex; flex-direction: column; gap: 4px; font-size: 0.8rem; color: var(--ink-muted); min-width: 130px; }

.glossary-chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 10px 0 12px; }
.hw-chip {
  appearance: none;
  background: transparent;
  color: var(--ink-muted);
  border: 1px solid var(--hairline);
  border-radius: 5px;
  padding: 3px 9px;
  font-size: 0.79rem;
  font-weight: 500;
  cursor: pointer;
}
.hw-chip:hover { color: var(--ink); border-color: var(--accent); }
.hw-chip[aria-pressed="true"] {
  background: var(--accent-bg); color: var(--accent); border-color: var(--accent);
}

select, input[type="text"], input[type="url"], input[type="number"], textarea {
  width: 100%; background: var(--surface); color: var(--ink); border: 1px solid var(--border-strong);
  border-radius: 6px; padding: 8px 10px; font-family: inherit; font-size: 0.9rem;
}
textarea { line-height: 1.55; resize: vertical; }
select:focus, input:focus, textarea:focus { outline: 2px solid var(--accent); border-color: var(--accent); }

.mono-out {
  font-family: var(--font-mono); font-size: 0.83rem; background: var(--surface);
  border: 1px solid var(--hairline); border-radius: 6px; padding: 10px 12px; line-height: 1.55; white-space: pre-wrap;
}
.token-row { display: flex; flex-wrap: wrap; gap: 7px; margin: 10px 0; }
.token-chip {
  display: inline-flex; flex-direction: column; align-items: center;
  border: 1px solid var(--accent); border-radius: 6px; padding: 4px 8px; background: var(--surface);
}
.token-chip strong { font-family: var(--font-mono); font-size: 0.88rem; color: var(--accent); }
.token-chip span { font-family: var(--font-mono); font-size: 0.7rem; color: var(--ink-muted); }
.bar-row { display: grid; grid-template-columns: 150px 1fr 48px; align-items: center; gap: 8px; margin: 7px 0; font-size: 0.84rem; }
.bar-track { height: 10px; background: var(--surface); border: 1px solid var(--hairline); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; transition: width 0.15s ease; }

/* Appendix Controls & Part V Exporter */
.btn-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 12px 0; }
.btn {
  appearance: none; display: inline-flex; align-items: center; gap: 6px;
  background: var(--surface); color: var(--ink); border: 1px solid var(--border-strong);
  border-radius: 6px; padding: 6px 12px; font-size: 0.84rem; font-weight: 600;
  cursor: pointer; text-decoration: none;
}
.btn:hover { border-color: var(--accent); color: var(--ink); }
.btn-primary { background: var(--accent); color: #091311; border-color: var(--accent); }
.btn-primary:hover { background: #72cbb9; border-color: #72cbb9; color: #091311; }

.hw-progress-inline { margin: 12px 0 18px; }
.hw-progress-top { display: flex; justify-content: space-between; align-items: center; font-size: 0.86rem; margin-bottom: 6px; }
.progress-pill {
  font-family: var(--font-mono); font-size: 0.75rem; font-weight: 700; padding: 2px 8px;
  border-radius: 999px; border: 1px solid var(--hairline); color: var(--ink-muted);
}
.progress-pill.is-complete { background: var(--accent-bg); color: var(--accent); border-color: var(--accent); }
.hw-progress-track { height: 6px; background: var(--surface); border-radius: 999px; overflow: hidden; }
.hw-progress-fill { height: 100%; width: 0%; background: var(--accent); transition: width 0.2s ease; }

.hw-block { padding: 14px 0; border-top: 1px solid var(--hairline); }
.hw-block.is-done h3 { color: var(--accent); }
.hw-step-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }
.hw-step-badge {
  font-family: var(--font-mono); font-size: 0.72rem; color: var(--ink-faint);
  border: 1px solid var(--hairline); border-radius: 999px; padding: 2px 8px; white-space: nowrap;
}
.hw-step-badge.is-done { color: var(--accent); border-color: var(--accent); }
.notes-grid, .project-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin: 10px 0; }
.note-box label, .project-grid label { display: block; font-size: 0.82rem; font-weight: 600; color: var(--ink-muted); }
.note-box textarea, .project-grid input { margin-top: 5px; }
.hw-check-row { display: flex; align-items: flex-start; gap: 8px; margin-top: 10px; font-size: 0.88rem; color: var(--ink-muted); cursor: pointer; }
.hw-check-row input { width: auto; margin-top: 4px; }
.hw-swatches { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
.hw-swatch-chip {
  display: inline-flex; align-items: center; gap: 5px; padding: 2px 8px; border-radius: 999px;
  border: 1px solid var(--hairline); font-family: var(--font-mono); font-size: 0.74rem;
}
.hw-swatch-dot { width: 10px; height: 10px; border-radius: 50%; }
.hw-wiki-box {
  font-family: var(--font-mono); font-size: 0.82rem; background: var(--surface); border: 1px solid var(--hairline);
  border-radius: 6px; padding: 8px 10px; margin: 6px 0 12px; overflow-x: auto; color: var(--accent);
}
.export-status { font-size: 0.84rem; color: var(--accent); }

.colophon-note {
  margin-top: 24px;
  padding-top: 16px;
  border-top: 1px solid var(--hairline);
  font-family: var(--font-mono);
  font-size: 0.78rem;
  color: var(--ink-faint);
  line-height: 1.65;
}

@media (max-width: 1040px) {
  .doc-shell { grid-template-columns: 1fr; gap: 0; padding: 24px 18px 72px; }
  .toc-rail { display: none; }
  .mobile-outline { display: block; }
  .doc-main { max-width: 720px; margin: 0 auto; width: 100%; }
  .manifest-stage { grid-template-columns: 1fr; gap: 4px; }
  .notes-grid, .project-grid { grid-template-columns: 1fr; }
  .bar-row { grid-template-columns: 112px 1fr 44px; }
}

@media (max-width: 520px) {
  .masthead-inner { padding: 0 12px; gap: 8px; }
  .masthead-title { font-size: 0.62rem; letter-spacing: 0.03em; }
  .lang-btn { padding: 2px 6px; font-size: 0.68rem; }
  .table-wrap table, .editorial-table { font-size: 0.78rem; width: 100%; }
  .table-wrap th, .table-wrap td,
  .editorial-table th, .editorial-table td {
    padding: 0.45rem 0.4rem 0.45rem 0;
    overflow-wrap: break-word;
    word-break: normal;
    hyphens: none;
  }
  .table-wrap th:last-child, .table-wrap td:last-child,
  .editorial-table th:last-child, .editorial-table td:last-child {
    padding-right: 0;
  }
  .table-wrap th, .editorial-table th {
    font-size: 0.67rem;
    letter-spacing: 0.02em;
  }
}
""".strip()


def build_diagram_uris() -> dict[str, str]:
    return {key: encode_svg_data_uri(ROOT_DIR / rel_path) for key, _c, _s, rel_path in DIAGRAM_FILES}


def build_corpora_json() -> str:
    data = {name: (ROOT_DIR / "corpora" / f"{name}.txt").read_text(encoding="utf-8") for name in CORPORA_NAMES}
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build_toc_rail() -> str:
    return """
<aside class="toc-rail" aria-label="Document Outline">
  <p class="toc-label">Reading Manifest</p>
  <ul class="toc-list">
    <li><a href="#top" data-toc-link="top">Homework Manifest</a></li>
    <li><a href="#part-1-before-reading" data-toc-link="part-1-before-reading">I. Before Reading</a></li>
    <li>
      <a href="#part-2-main-reading" data-toc-link="part-2-main-reading">II. Main Reading (§1–§5)</a>
      <ul class="toc-sub">
        <li><a href="#sec-1" data-toc-link="sec-1">§1 GLUE Leap</a></li>
        <li><a href="#sec-2" data-toc-link="sec-2">§2 Word Order</a></li>
        <li><a href="#sec-3" data-toc-link="sec-3">§3 BERT Recipe</a></li>
        <li><a href="#sec-4" data-toc-link="sec-4">§4 Recipe vs. Science</a></li>
        <li><a href="#sec-5" data-toc-link="sec-5">§5 Clever Hans</a></li>
      </ul>
    </li>
    <li><a href="#part-3-modern-llms" data-toc-link="part-3-modern-llms">III. Modern LLM Guide</a></li>
    <li><a href="#part-4-code-and-ml5" data-toc-link="part-4-code-and-ml5">IV. Code &amp; ml5.js</a></li>
    <li><a href="#part-5-homework-notes" data-toc-link="part-5-homework-notes">V. Homework &amp; Wiki</a></li>
    <li><a href="#part-6-manifest" data-toc-link="part-6-manifest">VI. Colophon &amp; Files</a></li>
  </ul>
</aside>
""".strip()


def build_header() -> str:
    return """
<header id="top" class="doc-header">
  <details class="mobile-outline">
    <summary>Contents · Jump to Section</summary>
    <ul>
      <li><a href="#part-1-before-reading">I. Before Reading</a></li>
      <li><a href="#part-2-main-reading">II. Main Reading (§1–§5)</a></li>
      <li><a href="#sec-1">§1 GLUE Leap</a></li>
      <li><a href="#sec-2">§2 Word Order</a></li>
      <li><a href="#sec-3">§3 BERT Recipe</a></li>
      <li><a href="#sec-4">§4 Recipe vs. Science</a></li>
      <li><a href="#sec-5">§5 Clever Hans</a></li>
      <li><a href="#part-3-modern-llms">III. Modern LLMs</a></li>
      <li><a href="#part-4-code-and-ml5">IV. Code &amp; ml5.js</a></li>
      <li><a href="#part-5-homework-notes">V. Homework &amp; Wiki</a></li>
      <li><a href="#part-6-manifest">VI. Colophon &amp; Files</a></li>
    </ul>
  </details>

  <span class="kicker">NYU ITP ICM-2026-Media · Week 12 · Homework-Mimi-04 · Illustrated Reading Manifest</span>
  <h1>Text Deconstruction, Understanding &amp; Modern LLMs</h1>
  <p class="subtitle lang-en">
    An uninterrupted bilingual reading edition built around this week's <strong>Main Reading Task</strong> (<em>Machines Beat Humans on a Reading Test. But Do They Understand?</em>), tracing the arc from random word scramble to Transformer attention and grounded reasoning.
  </p>
  <p class="subtitle lang-zh">
    这是一份面向深度阅读的双语图解清单：以本周<strong>核心主线阅读</strong>（《机器超越人类阅读测试分数，但它们真的“懂”吗？》§1–§5 全文精读）为中心，从随机词袋打乱一路贯通到现代大语言模型、课堂代码与作业提交。
  </p>

  <ol class="manifest-guide" aria-label="Week 12 Homework Manifest">
    <li class="manifest-stage">
      <span class="manifest-stage-label">1. Before Reading</span>
      <div class="manifest-stage-body">
        <a href="#part-1-before-reading"><strong>Formulate your Word Scramble improvement theory</strong></a> — inspect <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble (<code>cgHx2OeKd</code>) &#8599;</a> and explain how context memory produces sensical sequences.
        <div class="manifest-stage-links">
          Class Text Resources: <a href="https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md" target="_blank" rel="noopener noreferrer"><code>05_text.md</code> &#8599;</a> ·
          <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String" target="_blank" rel="noopener noreferrer">MDN <code>String</code> &#8599;</a> ·
          <a href="https://regex101.com/substitution" target="_blank" rel="noopener noreferrer">regex101 &#8599;</a> ·
          <a href="https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z" target="_blank" rel="noopener noreferrer">Display Strings (<code>Bx95ZWp2z</code>) &#8599;</a> ·
          <a href="https://drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m?usp=sharing" target="_blank" rel="noopener noreferrer">Text Samples Drive &#8599;</a> ·
          <a href="https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU" target="_blank" rel="noopener noreferrer">Count Words (<code>-mE9aOLiU</code>) &#8599;</a> ·
          <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer">Word Chain Markov (<code>gqA1THrae</code>) &#8599;</a>
        </div>
      </div>
    </li>
    <li class="manifest-stage">
      <span class="manifest-stage-label is-main">2. MAIN TASK</span>
      <div class="manifest-stage-body">
        <a href="#part-2-main-reading"><strong>Read Quanta Essay (§1–§5) &amp; Mark 1&#10003; / 1?</strong></a> — read alongside <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta Magazine &#8599;</a> and highlight 1 thing you understand + 1 thing you don't understand in the <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google Doc &#8599;</a> without repeating classmates, answering <em>What does it mean to understand something?</em>
        <div class="manifest-stage-links">
          Optional Deep Dive: <a href="https://medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190" target="_blank" rel="noopener noreferrer"><em>What is a transformer?</em> (<code>b.terryjack</code>) &#8599;</a> · <a href="#part-3-modern-llms">Modern LLM Bridge (Part III)</a>
        </div>
      </div>
    </li>
    <li class="manifest-stage">
      <span class="manifest-stage-label">3. Watch &amp; Code</span>
      <div class="manifest-stage-body">
        <a href="#part-4-code-and-ml5"><strong>Teachable Machine: Image Classification &amp; <code>ml5.js</code></strong></a> — watch <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Coding Train Video (<code>kwcillcWOg0</code>) &#8599;</a> and review async <code>model.json</code> &rarr; <code>ml5.imageClassifier()</code>.
        <div class="manifest-stage-links">
          Extra Exploration: <a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">More <code>ml5</code> Examples &#8599;</a> ·
          <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer"><code>ml5-next-gen</code> Documentation &#8599;</a>
        </div>
      </div>
    </li>
    <li class="manifest-stage">
      <span class="manifest-stage-label">4. Do &amp; Submit</span>
      <div class="manifest-stage-body">
        <a href="#part-5-homework-notes"><strong>Worksheet, Final Project Seeds &amp; Wiki Line</strong></a> — complete the <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">NYU Worksheet &#8599;</a>, collect Final Project materials (questions, code, images, sounds, colors, text), and post <code>Your Name -- [Title](URL)</code> on the <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 Wiki &#8599;</a>.
      </div>
    </li>
  </ol>

  <div class="zh-note lang-zh">
    <span class="zh-label">本周四步作业清单</span>
    ① <strong>课前观察</strong>：查看 <code>Random Word Scramble</code> 与课堂文本处理草图，写下如何加入上下文记忆让文本变通顺；② <strong>主阅读任务（§1–§5）</strong>：精读 Quanta 原文导览并在课程共享 Google Doc 高亮 <strong>1 处看懂（✓）</strong> 与 <strong>1 处疑问（?）</strong>（不与同学重复），回答“理解究竟意味着什么”；③ <strong>观看与代码</strong>：观看 Teachable Machine 图像分类视频并熟悉 <code>ml5.js</code>；④ <strong>完成与提交</strong>：完成课堂工作表、收集期末项目素材（问题/代码/图像/声音/色彩/文本），发布博客并登记到课程 Wiki。
  </div>
</header>
""".strip()


def build_part_1_before_reading(uris: dict[str, str]) -> str:
    return f"""
<section id="part-1-before-reading" class="doc-part">
  <span class="part-tag">Part I · Before Reading (~5 min)</span>
  <h2>From Random Word Scramble to Sequence Memory</h2>

  <p class="lang-en">
    Before opening the reading, spend a few minutes with Mimi's <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble (<code>cgHx2OeKd</code>) &#8599;</a>. Splitting a passage with <code>splitTokens()</code> drops punctuation and pours every word into an unordered jar. Drawing uniformly from that jar generates grammatical nonsense for a simple reason: every pick has <strong>zero memory</strong> of the word before it.
  </p>
  <p class="lang-en">
    The most direct upgrade is a <strong>1-word Markov chain</strong> (seen in <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer">Word Chain <code>gqA1THrae</code> &#8599;</a>): instead of choosing from the whole vocabulary, build a lookup table of words that actually follow each token in the source text, then sample only among observed neighbors. Expanding to a <strong>2-word window</strong> and respecting periods as clause boundaries yields smoother sentences; later in Part II and III, <strong>Transformer self-attention</strong> extends that memory across entire paragraphs so verbs stay anchored to their subjects and objects.
  </p>

  <div class="zh-note lang-zh">
    <span class="zh-label">中文导读 · 课前假设</span>
    精读前先观察 Mimi 的 <code>Random Word Scramble</code>（<code>cgHx2OeKd</code>）：它用 <code>splitTokens()</code> 把文本拆成无序词袋并等概率抽取，每次选词对前文拥有<strong>零记忆</strong>，所以只能拼出词句碎片。最直接的算法改进是<strong>一阶马尔可夫链</strong>（统计每个词在原文里真正紧跟过哪些后续词，只从真实邻居中抽样），再扩展到<strong>双词窗口与标点边界</strong>。后面的精读会进一步说明：现代 Transformer 如何把这种局部记忆扩展为覆盖整句话的全局语法关联。
  </div>

  <figure class="editorial-figure">
    <img src="{uris['week12-big-idea']}" alt="Week 12 Core Synthesis Map: Word Jar vs Markov Web vs Clever Hans">
    <figcaption>Figure 1 · Breaking text into an unordered jar erases syntax; Markov pairs restore local flow, while Transformer attention links subjects, verbs, and objects.</figcaption>
  </figure>

  <details class="appendix-lab">
    <summary>Appendix A · Interactive Micro-Lab: Compare Random Scramble vs. Markov Chain on Class Text</summary>
    <div class="lab-body">
      <div class="lab-controls">
        <label class="lab-field">Corpus
          <select id="lab-corpus-select">
            <option value="virgeon">virgeon.txt</option>
            <option value="turkey">turkey.txt</option>
            <option value="america">america.txt</option>
            <option value="bang">bang.txt</option>
          </select>
        </label>
        <label class="lab-field">Order
          <select id="lab-markov-order">
            <option value="1">1-Word Markov</option>
            <option value="2">2-Word Window</option>
          </select>
        </label>
        <label class="lab-field">Seed
          <input id="lab-seed-input" type="number" value="42" min="1" max="9999">
        </label>
        <button type="button" id="lab-run-markov-btn" class="btn btn-primary">Regenerate</button>
      </div>
      <div class="notes-grid">
        <div>
          <strong style="font-size:0.84rem;">Random Word Scramble (0 memory)</strong>
          <div id="lab-scramble-out" class="mono-out" style="margin-top:4px;"></div>
        </div>
        <div>
          <strong style="font-size:0.84rem;">Seeded Markov Chain</strong>
          <div id="lab-markov-out" class="mono-out" style="margin-top:4px;"></div>
        </div>
      </div>
      <div id="lab-top-words" style="font-size:0.82rem; color:var(--ink-muted); margin-top:6px;"></div>
    </div>
  </details>
</section>
""".strip()


def build_part_2_main_reading(uris: dict[str, str]) -> str:
    return f"""
<section id="part-2-main-reading" class="doc-part">
  <span class="part-tag">Part II · MAIN HOMEWORK TASK (~20 min)</span>
  <h2>Machines Beat Humans on a Reading Test. But Do They Understand? (§1–§5)</h2>
  <p class="lang-en">
    Read sections <strong>§1–§5</strong> calmly from top to bottom alongside the <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta Magazine Essay &#8599;</a>, then highlight one passage you genuinely understand (<strong>&#10003;</strong>) and one open question (<strong>?</strong>) in the <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google Doc &#8599;</a> without duplicating classmates.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">本周核心主线任务</span>
    依次读完下方 <strong>§1 至 §5</strong> 原创双语精读导览（配合 Quanta 原文与课程共享 Google Doc），选出 <strong>1 处真正看懂的要点（✓）</strong> 与 <strong>1 处仍有疑问之处（?）</strong>，并在文末思考题中回答“什么才算真正的理解”。
  </div>

  <!-- §1 -->
  <article id="sec-1" class="reading-section">
    <span class="section-meta">Section §1 · ~4 min read</span>
    <h3>§1 · Introduction — The GLUE Benchmark Leap</h3>
    <p class="lang-en">
      In early 2018, NYU computational linguist <strong>Sam Bowman</strong> and collaborators introduced <strong>GLUE</strong> (<em>General Language Understanding Evaluation</em>), a nine-task English reading-comprehension benchmark built specifically to expose how shallow neural language systems still were. Early top models scored at most <span class="metric">69.0 / 100</span> — roughly a mediocre D+ grade — seeming to confirm that genuine reading comprehension remained years out of reach.
    </p>
    <p class="lang-en">
      Six months later, the floor shifted. Google released <strong>BERT</strong> in October 2018, driving GLUE accuracy straight up to <span class="metric">80.5</span> (a solid B-). When researchers measured human performance baselines on the suite in 2019 (around <span class="metric">87</span>), tuned BERT variants quickly surpassed everyday human readers on the public leaderboard.
    </p>
    <p class="lang-en">
      Rather than celebrating solved language understanding, linguists grew uneasy. Beating a flagship comprehension test inside twelve months recalled <strong>Clever Hans</strong>, the early-1900s Berlin horse that appeared to solve arithmetic until psychologist Oskar Pfungst put blinders on the horse and watched its talent vanish — proving Hans was reading tiny involuntary posture cues from human trainers. Had neural models grasped meaning, or merely detected subtle statistical leaks inside benchmark questions?
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§1 中文精读</span>
      2018 年初纽约大学语言学家 Sam Bowman 团队推出 9 项英语阅读推理基准 <strong>GLUE</strong>，本意是揭示神经网络离“读懂人类语言”还差得很远（早期最强模型仅得 <strong>69.0 / D+</strong>）。然而同年 10 月谷歌发布 <strong>BERT</strong> 后分数跃升至 <strong>80.5</strong>，并在 2019 年迅速反超约 <strong>87 分</strong>的人类基准。学界并未盲目欢呼，反而立刻想起 20 世纪初柏林那匹“<strong>聪明汉斯</strong>”马——心理学家 Oskar Pfungst 给它戴上眼罩后，它的“算术天赋”瞬间归零，证明它只是在偷看提问者的微表情。今天的 AI 同样面临这个灵魂追问：高分究竟源于理解，还是考题漏洞？
    </div>

    <figure class="editorial-figure">
      <img src="{uris['sec1-glue-leap-chart']}" alt="§1 GLUE Benchmark Jump Chart from 69.0 to 80.5 to 87+">
      <figcaption>Figure 2 (§1) · GLUE surged from 69.0 to past the ~87 human baseline within one year, sparking the Clever Hans debate.</figcaption>
    </figure>

    <div class="key-terms">
      <p class="key-terms-title">Key Terms · §1 核心概念</p>
      <dl>
        <div class="key-terms-row"><dt>GLUE</dt><dd>9-task English reading-comprehension suite created by Sam Bowman (2018) to stress-test implication, contradiction, and grammar consistency. / 九项英语阅读理解综合基准。</dd></div>
        <div class="key-terms-row"><dt>BERT</dt><dd>Google's 2018 bidirectional Transformer encoder that lifted GLUE from 69.0 to 80.5 in six months. / 谷歌 2018 年发布的双向预训练编码器。</dd></div>
        <div class="key-terms-row"><dt>Clever Hans</dt><dd>Scientific metaphor for a system passing a test via unintended external or dataset cues rather than true reasoning. / 依赖非预期表面线索而非真正推理通过测试的效应。</dd></div>
      </dl>
    </div>

    <div class="editorial-note"><strong>Bridge to Modern LLMs · 当代启示:</strong> Whenever a new frontier model passes medical licensing or bar exams today, researchers still face the exact same GLUE dilemma: <em>is the model reasoning through novel cases, or recognizing training-set patterns?</em></div>
    <details class="recall-check"><summary>Reflection Prompt (§1) · Self-Check &amp; 1&#10003; / 1? Ideas</summary>
      <p><strong>Self-Check:</strong> A leap from 69 to 87+ in under a year looked suspiciously fast — either human-level reading arrived overnight, or benchmarks leaked statistical patterns models could exploit like Clever Hans.</p>
      <p><strong>Possible 1&#10003; / 1? Anchors:</strong> &#10003; How quickly statistical models adapt once a benchmark exposes surface regularities; ? What diagnostic experiments distinguish real comprehension from formatting cues when scores beat humans.</p>
    </details>
  </article>

  <!-- §2 -->
  <article id="sec-2" class="reading-section">
    <span class="section-meta">Section §2 · ~4 min read</span>
    <h3>§2 · Writing Their Own Rules — Why Word Order Breaks Bag-of-Words</h3>
    <p class="lang-en">
      Philosopher John Searle's <strong>Chinese Room</strong> thought experiment asked whether following flawless syntactic lookup rules counts as understanding. In practice, computational linguists hit a simpler engineering wall first: human English is too idiomatic, ambiguous, and context-dependent for programmers to ever hand-write a complete rulebook.
    </p>
    <p class="lang-en">
      Before 2018, neural NLP leaned on static <strong>word embeddings</strong> — geometric lookup dictionaries that placed similar words near each other, yet remained completely blind to sentence order. As NYU linguist <strong>Tal Linzen</strong> demonstrated, <em>"a man bit the dog"</em> and <em>"a dog bit the man"</em> contain the exact same five words. Any representation that merely pools those five vectors collapses who acted on whom.
    </p>
    <p class="lang-en">
      Two-stage <strong>pretraining plus fine-tuning</strong> broke that bottleneck. First, train a large network on billions of unlabeled sentences with a pure self-supervised objective: predict the next or missing word. To predict fluently across vast text, the network had to induce syntactic roles, tense, and clause structure on its own (OpenAI's first <strong>GPT</strong> reached <span class="metric">72.8</span> on GLUE in June 2018). Only then do teams <em>fine-tune</em> that foundation briefly onto a specific downstream task.
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§2 中文精读</span>
      哲学家 Searle 用“中文屋”追问死记语法规则算不算理解，而工程师首先撞上现实难题：真实人类语言充满了俚语与歧义，根本写不完手工语法书。2018 年前的<strong>静态词向量</strong>就像只查单词不看顺序的词典：在 Tal Linzen 的经典例子里，“人咬狗（a man bit the dog）”与“狗咬人（a dog bit the man）”拥有完全相同的 5 个词，词袋模型会彻底弄混主谓宾。<strong>预训练（Pretraining）+ 微调（Fine-tuning）</strong>扭转了局面：先让模型阅读海量无标注语料做“预测下一个词”练习，迫使它自行悟出语法结构，再迁移到具体考题。
    </div>

    <figure class="editorial-figure">
      <img src="{uris['sec2-word-order-syntax']}" alt="§2 Tal Linzen's Word Order Test comparing mixed bag vs syntax roles">
      <figcaption>Figure 3 (§2) · Unordered word embeddings conflate opposite events; self-supervised pretraining induces subject, verb, and object roles.</figcaption>
    </figure>

    <div class="key-terms">
      <p class="key-terms-title">Key Terms · §2 核心概念</p>
      <dl>
        <div class="key-terms-row"><dt>Chinese Room</dt><dd>John Searle's thought experiment contrasting mechanical rule-following with grounded semantic comprehension. / 区分符号规则操作与真实语义理解的思想实验。</dd></div>
        <div class="key-terms-row"><dt>Word Embeddings</dt><dd>Dense vector dictionaries capturing word similarity while ignoring sentence-level word order. / 捕捉词汇相似度却缺失语序的静态向量表。</dd></div>
        <div class="key-terms-row"><dt>Pretraining &amp; Fine-Tuning</dt><dd>Unsupervised grammar induction over massive corpora followed by brief task-specific adaptation. / 先海量自监督预训练语法常识，再针对特定任务微调。</dd></div>
      </dl>
    </div>

    <div class="editorial-note"><strong>Connection to Your Sketch · 与课堂代码呼应:</strong> Mimi's <em>Random Word Scramble</em> (<code>cgHx2OeKd</code>) shares the exact flaw of pre-2018 embeddings — an unordered jar of tokens. Upgrading from Scramble (0 memory) &rarr; Markov (1–2 words) &rarr; Transformer (full sentence) replays NLP history in miniature.</div>
    <details class="recall-check"><summary>Reflection Prompt (§2) · Self-Check &amp; 1&#10003; / 1? Ideas</summary>
      <p><strong>Self-Check:</strong> Pretraining learns broad syntactic structure from unlabeled corpora ("read the library first"), whereas fine-tuning specializes that representation onto one test format.</p>
      <p><strong>Possible 1&#10003; / 1? Anchors:</strong> &#10003; Why <em>"a man bit the dog"</em> vs. <em>"a dog bit the man"</em> exposes static embeddings; ? How much formal syntax can emerge solely from next-word prediction without explicit grammar labels.</p>
    </details>
  </article>

  <!-- §3 -->
  <article id="sec-3" class="reading-section">
    <span class="section-meta">Section §3 · ~4 min read</span>
    <h3>§3 · A Powerful Recipe — BERT, Treelike Attention &amp; Bidirectional Masking</h3>
    <p class="lang-en">
      Researcher <strong>Omer Levy</strong> described <strong>BERT</strong> (<em>Bidirectional Encoder Representations from Transformers</em>) not as a single exotic trick, but as a <strong>reusable prebaked pie crust</strong> — download the pretrained foundation once, add almost any task filling, and fine-tune quickly. BERT achieved its leap by fusing three breakthroughs together.
    </p>
    <p class="lang-en">
      First came deep unsupervised pretraining. Second came the <strong>Transformer</strong> architecture (originated by <strong>Jakob Uszkoreit</strong> and Google colleagues in 2017), replacing slow word-by-word sequential memory with parallel <em>self-attention</em>. Across stacked layers, every word connects directly to syntactically linked words anywhere in the sentence — forming <strong>treelike patterns</strong> tying verbs (<em>bites</em>) straight to distant subjects (<em>dog</em>) and objects (<em>man</em>) while ignoring filler tokens.
    </p>
    <p class="lang-en">
      Third, instead of reading strictly left-to-right, BERT trained on <strong>bidirectional masked-language modeling</strong>: a massive Mad-Libs game hiding roughly <span class="metric">15%</span> of middle words — such as predicting <em>[born]</em> inside <em>"George Bush was [MASK] in Connecticut in 1946"</em> — forcing the model to fuse clues from <strong>both left and right context simultaneously</strong>. That bidirectional view resolves ambiguities like <em>"river <strong>bank</strong>"</em> versus <em>"credit <strong>bank</strong>"</em> that depend on words appearing later in the sentence.
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§3 中文精读</span>
      学者 Omer Levy 把 BERT 比作一块可复用的“预烤派皮配方”，它把三项突破熔于一炉：① 深度无监督预训练；② Jakob Uszkoreit 团队在 2017 年提出的 <strong>Transformer 并行自注意力</strong>——不再像循环网络那样从左到右逐字读容易遗忘，而是让句中每个词直接跨距离连线，形成类似语法树的<strong>树状关联（Treelike Attention）</strong>，把动词精准挂回主语和宾语；③ <strong>双向完形填空（Masked LM）</strong>，随机遮住 15% 的词，逼迫模型同时结合左右两侧语境猜词，轻松区分“river bank（河岸）”和“credit bank（银行）”。
    </div>

    <figure class="editorial-figure">
      <img src="{uris['sec3-bert-treelike-mask']}" alt="§3 BERT Treelike Attention and Bidirectional Masking">
      <figcaption>Figure 4 (§3) · Parallel self-attention constructs treelike subject-verb-object bridges while [MASK] prediction fuses left and right context.</figcaption>
    </figure>

    <div class="key-terms">
      <p class="key-terms-title">Key Terms · §3 核心概念</p>
      <dl>
        <div class="key-terms-row"><dt>Transformer</dt><dd>2017 attention-based architecture processing every token in parallel without recurrent bottlenecks. / 用并行注意力替代逐词记忆的 2017 核心架构。</dd></div>
        <div class="key-terms-row"><dt>Treelike Attention</dt><dd>Attention weights linking verbs directly to subjects and objects across arbitrary sentence gaps. / 跨越冗长修饰词直接连接主谓宾的树状注意力。</dd></div>
        <div class="key-terms-row"><dt>Masked LM</dt><dd>Predicting hidden [MASK] tokens from both preceding and following words at once. / 同时利用左右上下文预测遮蔽词的双向训练。</dd></div>
      </dl>
    </div>

    <div class="editorial-note"><strong>Historical Footnote · 历史彩蛋:</strong> All eight co-authors of the 2017 paper <em>"Attention Is All You Need"</em> eventually left Google to found or lead major AI labs — and that single paper gave us the <strong>T</strong> in both <strong>BERT</strong> and Chat<strong>GPT</strong>.</div>
    <details class="recall-check"><summary>Reflection Prompt (§3) · Self-Check &amp; 1&#10003; / 1? Ideas</summary>
      <p><strong>Self-Check:</strong> Unlike left-to-right sequential models, self-attention connects every token to every other token in parallel, and bidirectional masking uses clues from after the blank.</p>
      <p><strong>Possible 1&#10003; / 1? Anchors:</strong> &#10003; How BERT unites pretraining, treelike attention, and two-way masking into one reusable crust; ? How parallel attention heads divide labor between grammar links and broad topic meaning.</p>
    </details>
  </article>

  <!-- §4 -->
  <article id="sec-4" class="reading-section">
    <span class="section-meta">Section §4 · ~4 min read</span>
    <h3>§4 · Refining the Recipe vs. The Deeper Scientific Puzzle</h3>
    <p class="lang-en">
      Once BERT established the recipe, labs raced through 2019 to optimize every ingredient. Meta researchers including <strong>Myle Ott</strong> showed the original BERT had been undertrained and released <strong>RoBERTa</strong> — feeding far cleaner web text, training longer with larger batches, and dropping next-sentence prediction. Others introduced parameter-sharing variants like <strong>ALBERT</strong>, trading GLUE's top rank almost every week.
    </p>
    <p class="lang-en">
      Yet Tal Linzen drew a sharp line between engineering progress and scientific explanation. Tuning training schedules to nudge accuracy up half a point is like refining a pie crust: it confirms that more compute and cleaner data produce higher test scores, <strong>not whether the model understands English or gets answers right for superficial reasons</strong>.
    </p>
    <p class="lang-en">
      This is the classic benchmark trap described by <strong>Goodhart's Law</strong>: <em>"When a measure becomes a target, it ceases to be a good measure."</em> Even in 2024–2025 evaluations such as <strong>GSM-Symbolic</strong>, modern frontier LLMs scored noticeably worse when familiar math problems were lightly reworded — proving that high leaderboard rank still requires testing whether models get answers <em>right for the right reasons</em>.
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§4 中文精读</span>
      2019 年各实验室陷入疯狂“精修配方”竞赛：Meta 团队（Myle Ott 等）发现初代 BERT 根本没训透，于是加大语料、延长训练推出 <strong>RoBERTa</strong>，随后 <strong>ALBERT</strong> 等模型每周轮流霸榜。但 Tal Linzen 尖锐提醒：这更像改进“烤派火候”，只证明算力与数据规模有效，却并未证明模型真懂语言逻辑。这正是<strong>古德哈特定律</strong>——“当指标变成目标，它就不再是好指标”。哪怕到近年 <code>GSM-Symbolic</code> 测试中，稍微改写熟悉的数学题干，许多大模型照样大幅掉分。
    </div>

    <figure class="editorial-figure">
      <img src="{uris['sec4-recipe-vs-science']}" alt="§4 Pie-Baking Recipe Optimization vs Scientific Understanding Check">
      <figcaption>Figure 5 (§4) · Scaling data and batches optimizes leaderboard score; targeted rewording checks test whether reasoning holds.</figcaption>
    </figure>

    <div class="key-terms">
      <p class="key-terms-title">Key Terms · §4 核心概念</p>
      <dl>
        <div class="key-terms-row"><dt>RoBERTa &amp; ALBERT</dt><dd>2019 recipe refinements (more data, longer schedules, shared weights) competing on GLUE. / 通过扩大训练与参数共享不断刷新榜首的 BERT 变体。</dd></div>
        <div class="key-terms-row"><dt>Linzen's Critique</dt><dd>Distinguishes leaderboard optimization from scientific proofs of linguistic generalization. / 区分“工程刷榜”与“科学验证语言理解”的方法论批评。</dd></div>
        <div class="key-terms-row"><dt>Goodhart's Law</dt><dd>Optimizing directly for a public benchmark erodes its validity as an intelligence signal. / 过度追逐公开分数会令测试失去真实区分度。</dd></div>
      </dl>
    </div>

    <div class="editorial-note"><strong>Diagnostic Principle · 检验准则:</strong> Don't ask <em>"Who is #1 on the public table?"</em> — ask <em>"Does accuracy survive when accidental phrasing patterns and surface cues are systematically altered?"</em></div>
    <details class="recall-check"><summary>Reflection Prompt (§4) · Self-Check &amp; 1&#10003; / 1? Ideas</summary>
      <p><strong>Self-Check:</strong> Getting an answer right checks only the final score; getting it <em>right for the right reasons</em> checks invariance under rewording and cue removal.</p>
      <p><strong>Possible 1&#10003; / 1? Anchors:</strong> &#10003; Why refining BERT into RoBERTa/ALBERT is recipe tuning rather than scientific proof; ? How evaluation suites can reward causal reasoning instead of benchmark memorization.</p>
    </details>
  </article>

  <!-- §5 -->
  <article id="sec-5" class="reading-section">
    <span class="section-meta">Section §5 · ~4 min read</span>
    <h3>§5 · Clever but Not Smart — Scrubbing the <code>"not"</code> Cue Collapses BERT</h3>
    <p class="lang-en">
      Diagnostic detectives soon caught BERT playing Clever Hans red-handed. On an argument-reasoning comprehension benchmark, untrained human readers averaged <span class="metric">80</span> and fine-tuned BERT nearly matched them at <span class="metric">77</span>. Yet inspecting the dataset exposed an accidental crowdworker quirk: simply picking candidate warrants containing the stray word <code>"not"</code> scored <span class="metric">61%</span> accuracy with zero reading!
    </p>
    <p class="lang-en">
      When researchers scrubbed those spurious wording cues cleanly from the test set, human accuracy stayed firm while <strong>BERT plunged from <span class="metric">77</span> straight down to <span class="metric">53</span></strong> — barely above flipping a coin (<span class="metric">50%</span>).
    </p>
    <p class="lang-en">
      Follow-up stress tests generalized the finding. Tal Linzen's <strong>HANS</strong> suite punished word-overlap heuristics (<em>"The doctor was paid by the actor"</em> does not mean the actor paid the doctor). University of Washington researcher <strong>Yejin Choi</strong> pioneered <strong>adversarial filtering</strong>, systematically stripping predictable surface leaks from datasets — causing neural scores to tumble wherever machines relied on shortcuts. As <strong>Anna Rogers</strong> and Sam Bowman noted when introducing the tougher <strong>SuperGLUE</strong> suite, benchmark mastery still reflects adaptation to a narrow task distribution, bringing us straight to Week 12's core philosophical prompt: <em>what does it truly mean to understand something?</em>
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§5 中文精读</span>
      科学侦探们抓到了 BERT 的“聪明汉斯”现行！在一项论证推理测试中，人类得 <strong>80 分</strong>，BERT 拿下 <strong>77 分</strong>；但检查数据后发现，只要机械选择包含 <code>"not"</code> 的选项就能蒙对 <strong>61%</strong>。当研究者把这些偶然词线索从数据集彻底清洗后，人类表现稳定，而 <strong>BERT 直接从 77 暴跌至 53 分</strong>（几乎等同于抛硬币盲猜）。Tal Linzen 的 <strong>HANS</strong> 测试集、Yejin Choi 的<strong>对抗过滤（Adversarial Filtering）</strong>以及更严苛的 <strong>SuperGLUE</strong> 都指向同一结论：适应窄题库分布 ≠ 真正理解世界。
    </div>

    <figure class="editorial-figure">
      <img src="{uris['clever-hans-vs-understanding']}" alt="§5 Clever Hans Effect: Scrubbing the word not drops BERT from 77 to 53">
      <figcaption>Figure 6 (§5) · Scrubbing spurious cues collapsed BERT 24 points to coin-flip chance while human comprehension held steady at 80.</figcaption>
    </figure>

    <div class="key-terms">
      <p class="key-terms-title">Key Terms · §5 核心概念</p>
      <dl>
        <div class="key-terms-row"><dt>Spurious Cues</dt><dd>Unintended statistical giveaways in human-written datasets (like "not" predicting 61%) exploited as shortcuts. / 测试集中意外泄露答案规律的表面词线索。</dd></div>
        <div class="key-terms-row"><dt>HANS</dt><dd>Tal Linzen's diagnostic NLI suite breaking word-overlap heuristics. / 专治“词汇重叠投机”的句法诊断测试集。</dd></div>
        <div class="key-terms-row"><dt>Adversarial Filtering</dt><dd>Yejin Choi's technique for scrubbing predictable surface patterns so only genuine reasoning survives. / 主动剔除可预测表面漏洞的数据清洗方法。</dd></div>
        <div class="key-terms-row"><dt>SuperGLUE</dt><dd>Harder follow-up reading suite built by Bowman's group after BERT saturated GLUE. / GLUE 被攻破后推出的更高难度语言理解基准。</dd></div>
      </dl>
    </div>

    <div class="editorial-note"><strong>Modern Cousin · 逆转诅咒 (The Reversal Curse):</strong> Even giant modern LLMs trained on <em>"Tom Cruise's mother is Mary Lee Pfeiffer"</em> often answer <em>"Who is Tom Cruise's mother?"</em> yet fail when asked in reverse: <em>"Who is Mary Lee Pfeiffer's son?"</em> — showing directional pattern storage differs from a human mental model.</div>
    <details class="recall-check"><summary>Reflection Prompt (§5) · Self-Check &amp; 1&#10003; / 1? Ideas</summary>
      <p><strong>Self-Check:</strong> Genuine understanding survives cue removal, role reversal, and unfamiliar phrasing; Clever Hans pattern-matching collapses the instant surface hints vanish.</p>
      <p><strong>Possible 1&#10003; / 1? Anchors:</strong> &#10003; How scrubbing the single cue word <code>"not"</code> exposed the 77 &rarr; 53 collapse; ? Whether any static human-authored benchmark can ever be completely free of subtle collection leaks.</p>
    </details>
  </article>
</section>
""".strip()


def build_part_3_modern_llms(uris: dict[str, str]) -> str:
    return f"""
<section id="part-3-modern-llms" class="doc-part">
  <span class="part-tag">Part III · Beyond Week 12</span>
  <h2>Modern LLM Foundations: How BERT Evolved Into ChatGPT, Claude &amp; Gemini</h2>

  <p class="lang-en">
    Every idea from Week 12 — splitting strings, counting tokens, Markov context, Transformer self-attention, and Clever Hans skepticism — forms the direct blueprint of today's Large Language Models. Scaling that architecture across trillions of tokens turns text prediction into five interlocking stages:
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">从第 12 周直通现代大模型</span>
    <em>Quanta</em> 原文里的分词、词向量、Transformer 自注意力与预训练配方，经过参数和数据规模放大千倍，就演变成今天的 ChatGPT、Claude 与 Gemini，核心由以下五个阶段串联而成：
  </div>

  <figure class="editorial-figure">
    <img src="{uris['llm-foundation-pipeline']}" alt="Modern LLM 5-Stage Foundation Pipeline">
    <figcaption>Figure 7 · Five-stage modern LLM pipeline: BPE Tokenization &rarr; Vector Embeddings &rarr; Self-Attention &rarr; Pretraining &rarr; SFT + RLHF.</figcaption>
  </figure>

  <h3>1. Tokenization (<code>BPE</code>) &amp; Vector Geometry</h3>
  <p class="lang-en">
    Unlike Mimi's <code>splitTokens()</code> (which breaks strictly on spaces so <code>"running"</code> and <code>"runner"</code> share nothing), LLMs use <strong>Byte-Pair Encoding (BPE)</strong> to slice text into frequent subword integer IDs (<code>"strawberry" &rarr; ["str", "aw", "berry"]</code>). Each token ID then fetches a dense coordinate vector (<span class="metric">4,096+</span> dimensions) where directions encode concepts (<code>king - man + woman &approx; queen</code>) — augmented by positional encodings (<code>RoPE</code>) so word order is never lost.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">子词分词与向量几何</span>
    大模型看不见单个字母，而是先用 <strong>BPE 子词切分</strong>把文本拆成高频片段编号（例如 <code>"strawberry"</code> 切成 <code>["str", "aw", "berry"]</code>）。这也解释了为何早期大模型经常数不清 <code>strawberry</code> 里有几个字母 <code>r</code>——它输入眼里只有 3 个整块编号！随后每个编号查表变成高维语义向量，并用位置编码（<code>RoPE</code>）保留语序。
  </div>

  <div class="table-wrap">
    <table class="editorial-table">
      <thead><tr><th>Granularity</th><th>Vocab Size</th><th>Sequence Length</th><th>Trade-off vs. BPE</th></tr></thead>
      <tbody>
        <tr><td><strong>Characters</strong> (<code>c</code>, <code>a</code>, <code>t</code>)</td><td>Tiny (~100)</td><td>Very long</td><td>Models waste attention spelling syllables</td></tr>
        <tr><td><strong>Whole Words</strong></td><td>Huge (1,000,000+)</td><td>Short</td><td>Fails on typos, code symbols, emojis, new slang</td></tr>
        <tr><td><strong>Subwords (<code>BPE</code>)</strong></td><td>Balanced (~50k–128k)</td><td>Compact</td><td><strong>Standard:</strong> handles English, 中文, code &amp; rare words</td></tr>
      </tbody>
    </table>
  </div>

  <figure class="editorial-figure">
    <img src="{uris['llm-tokenization-geometry']}" alt="BPE Subword Slicing and Embedding Geometry">
    <figcaption>Figure 8 · Subword BPE chunks balance vocabulary compactness while embeddings place related ideas along geometric directions.</figcaption>
  </figure>

  <details class="appendix-lab">
    <summary>Appendix B · Interactive Micro-Lab: Test BPE Subword Tokenization (<code>"strawberry"</code>)</summary>
    <div class="lab-body">
      <div class="glossary-chips">
        <button type="button" class="hw-chip" data-bpe-preset="strawberry">strawberry</button>
        <button type="button" class="hw-chip" data-bpe-preset="understanding">understanding</button>
        <button type="button" class="hw-chip" data-bpe-preset="transformers">transformers</button>
        <button type="button" class="hw-chip" data-bpe-preset="hallucination">hallucination</button>
      </div>
      <label class="lab-field">Try Any English Word or Phrase
        <input id="lab-bpe-input" type="text" value="strawberry">
      </label>
      <div id="lab-bpe-tokens" class="token-row"></div>
      <div id="lab-bpe-summary" style="font-size:0.84rem; color:var(--ink-muted);"></div>
    </div>
  </details>

  <h3>2. Self-Attention (<code>Q &middot; K / &radic;d &rarr; V</code>) &amp; Encoder vs. Decoder</h3>
  <p class="lang-en">
    Think of Self-Attention like a <strong>restaurant matching table</strong> on the sentence <em>"The tired <strong>student</strong> opened her book and <strong>she</strong> smiled"</em>: the pronoun <strong>she</strong> broadcasts a <strong>Query (Q)</strong> (<em>"who is a singular feminine person earlier?"</em>), every earlier token advertises a <strong>Key (K)</strong> index tag (<code>student</code> = person/singular; <code>book</code> = object), high <code>Q&middot;K<sup>T</sup>/&radic;d</code> scores pull in <code>student</code>'s <strong>Value (V)</strong> payload via Softmax, and dozens of parallel attention heads track syntax, pronouns, and translation at once.
  </p>
  <p class="lang-en">
    While <strong>Encoders (BERT)</strong> attend left &harr; right around <code>[MASK]</code> blanks (originally capped at <span class="metric">512</span> tokens — one page), modern <strong>Decoders (GPT / Claude / Gemini)</strong> mask future tokens on the right for causal left &rarr; right generation and scale with KV caching + FlashAttention past <span class="metric">1,000,000+</span> tokens.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">Q/K/V 自注意力与编码器 vs. 解码器</span>
    可以把自注意力想象成句子内部的“检索配对”：在“The tired student opened her book and she smiled”里，代词 <code>she</code> 发出<strong>查询请求 Query（Q）</strong>寻找前文的女性人物；<code>student</code> 和 <code>book</code> 各自亮出<strong>索引标签 Key（K）</strong>；匹配打分后，<code>she</code> 通过 Softmax 权重混入 <code>student</code> 携带的<strong>内容信息 Value（V）</strong>。同时，早期 BERT <strong>编码器</strong>一次只能看 <code>512</code> 个 token 并双向填空，而现代对话大模型使用<strong>因果解码器</strong>（配合 KV 缓存与 FlashAttention），上下文窗口已扩展 2,000 倍至 <code>1,000,000+</code> token。
  </div>

  <div class="table-wrap">
    <table class="editorial-table">
      <thead><tr><th>Family</th><th>Masking Rule</th><th>Best Suited For</th><th>Models</th></tr></thead>
      <tbody>
        <tr><td><strong>Encoder-Only</strong></td><td>Bidirectional (Left &harr; Right around <code>[MASK]</code>)</td><td>GLUE tests, search ranking, embeddings, sentiment</td><td>BERT, RoBERTa, ALBERT</td></tr>
        <tr><td><strong>Decoder-Only</strong></td><td>Causal (Left &rarr; Right, future masked)</td><td>Essays, coding, step-by-step chat, tool use</td><td>GPT-4, Claude, Gemini, Llama</td></tr>
      </tbody>
    </table>
  </div>

  <figure class="editorial-figure">
    <img src="{uris['encoder-vs-decoder']}" alt="Encoder BERT vs Decoder GPT/Claude/Gemini">
    <figcaption>Figure 9 · Bidirectional Encoders (reading &amp; classification) vs. Causal Left-to-Right Decoders (generation &amp; reasoning).</figcaption>
  </figure>
  <figure class="editorial-figure">
    <img src="{uris['scramble-to-attention']}" alt="Evolution from Random Scramble to Markov to Self-Attention">
    <figcaption>Figure 10 · Sequence memory progression: 0-memory Word Scramble &rarr; 1–2 word Markov chains &rarr; Whole-sentence Self-Attention.</figcaption>
  </figure>

  <details class="appendix-lab">
    <summary>Appendix C · Interactive Micro-Lab: Flip Word Order (<code>"a man bit the dog"</code> vs. <code>"a dog bit the man"</code>)</summary>
    <div class="lab-body">
      <div class="glossary-chips">
        <button type="button" class="hw-chip" data-attn-sentence="a man bit the dog" aria-pressed="true">"a man bit the dog"</button>
        <button type="button" class="hw-chip" data-attn-sentence="a dog bit the man" aria-pressed="false">"a dog bit the man"</button>
      </div>
      <div id="lab-attn-bars"></div>
      <div id="lab-attn-note" style="font-size:0.84rem; color:var(--ink-muted); margin-top:6px;"></div>
    </div>
  </details>

  <h3>3. Pretraining &rarr; SFT &rarr; RLHF, Scaling &amp; Modern Clever Hans Echoes</h3>
  <p class="lang-en">
    A purely pretrained base model only predicts plausible internet continuations — ask it a question and it might reply with another quiz question! Turning raw autocomplete into a reliable assistant takes three phases, yet even frontier models inherit Clever Hans flaws (confidently fabricating citations, <strong>sycophancy bias</strong> when RLHF raters reward flattering agreement, or failing directional reversals) unless grounded by external search, file reads, or test execution.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">训练三部曲与现代“聪明汉斯”幻觉</span>
    只做完预训练的基座模型只是个“网页续写机”——你问它一个问题，它可能继续帮你出下一道题。需要再经历<strong>监督微调（SFT）</strong>与<strong>人类偏好对齐（RLHF / DPO）</strong>，它才学会认真回答。但底层目标依然是“听起来像真的”：如果人类标注员偏爱顺着用户说话，RLHF 甚至会催生<strong>奉承偏见（Sycophancy）</strong>——唯有接入外部搜索、真实文件或代码运行验证，才能打破现代版“聪明汉斯”幻觉。
  </div>

  <div class="table-wrap">
    <table class="editorial-table">
      <thead><tr><th>Training Phase</th><th>Data Scale</th><th>Core Objective</th><th>Behavioral Shift</th></tr></thead>
      <tbody>
        <tr><td><strong>1. Pretraining</strong></td><td>Web, books, code (<code>10&sup1;&sup3;</code> tokens)</td><td>Predict next token (Chinchilla scaling)</td><td>Broad world knowledge, raw completion</td></tr>
        <tr><td><strong>2. SFT</strong></td><td>Curated expert Q&amp;A (<code>10&#8309;</code> pairs)</td><td>Imitate helpful instruction format</td><td>Follows prompts and structured outputs</td></tr>
        <tr><td><strong>3. RLHF / Reasoning</strong></td><td>Preference pairs + verifiable tasks</td><td>Align honesty, clarity &amp; scratchpad steps</td><td>Reasons step-by-step; still needs tool grounding</td></tr>
      </tbody>
    </table>
  </div>

  <figure class="editorial-figure">
    <img src="{uris['llm-training-alignment']}" alt="3-Phase LLM Training and Grounding Shield">
    <figcaption>Figure 11 · Chinchilla scaling cuts next-token loss smoothly, yet external tool grounding separates fluency from verified truth.</figcaption>
  </figure>

  <details class="appendix-lab">
    <summary>Appendix D · Interactive Micro-Lab: Scrub the Clever Hans <code>"not"</code> Cue Live (<code>77% &rarr; 53%</code>)</summary>
    <div class="lab-body">
      <label for="lab-cue-slider" style="font-size:0.86rem;"><strong>Spurious Cues Scrubbed: <span id="lab-cue-pct">0%</span></strong></label>
      <input id="lab-cue-slider" type="range" min="0" max="100" value="0" style="margin:8px 0 10px;">
      <div id="lab-cue-bars"></div>
    </div>
  </details>
</section>
""".strip()


def build_part_4_code_and_ml5(uris: dict[str, str]) -> str:
    return f"""
<section id="part-4-code-and-ml5" class="doc-part">
  <span class="part-tag">Part IV · Class Code &amp; Watch (~10 min)</span>
  <h2>p5.js Text Deconstruction &amp; Teachable Machine (<code>ml5.js</code>)</h2>
  <p class="lang-en">
    On the creative coding side, Week 12 pairs JavaScript string manipulation (<code>splitTokens()</code>, <code>indexOf()</code>, regular expressions) with modern asynchronous loading in <code>p5.js 2.x</code> and <code>ml5.js 1.x</code>: use <code>async function setup()</code> with <code>await loadStrings(...)</code> or <code>await ml5.imageClassifier(modelURL + "model.json")</code> instead of legacy <code>preload()</code>, then stream predictions via <code>classifyStart(video, gotResult)</code>.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">课堂代码与视觉分类异步架构</span>
    在编程实践部分，第 12 周把字符串拆解（<code>splitTokens()</code>、<code>indexOf()</code>、正则清洗与词频/马尔可夫链）和 Teachable Machine 图像分类串联在一起。在 <code>p5.js 2.x</code> 与 <code>ml5.js 1.x</code> 中，不再使用旧版 <code>preload()</code>，而是直接在 <code>async function setup()</code> 中用 <code>await loadStrings(...)</code> 或 <code>await ml5.imageClassifier(modelURL + "model.json")</code> 异步加载模型并启动 <code>classifyStart()</code>。
  </div>

  <div class="table-wrap">
    <table class="editorial-table">
      <thead><tr><th>Class Resource</th><th>Core Concept / Role</th><th>Direct Link</th></tr></thead>
      <tbody>
        <tr><td><strong>Week 05 Text Notes</strong></td><td>Official ICM text deconstruction syllabus</td><td><a href="https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md" target="_blank" rel="noopener noreferrer"><code>05_text.md</code> &#8599;</a></td></tr>
        <tr><td><strong>MDN String &amp; RegEx</strong></td><td>String methods + interactive substitution testing</td><td><a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String" target="_blank" rel="noopener noreferrer">MDN <code>String</code> &#8599;</a> · <a href="https://regex101.com/substitution" target="_blank" rel="noopener noreferrer">regex101 &#8599;</a></td></tr>
        <tr><td><strong>Display Strings</strong></td><td>Substrings, <code>indexOf()</code>, character loops</td><td><a href="https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z" target="_blank" rel="noopener noreferrer"><code>Bx95ZWp2z</code> &#8599;</a></td></tr>
        <tr><td><strong>Random Word Scramble</strong></td><td>Tokenize + uniform bag picks (Step 1 target)</td><td><a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer"><code>cgHx2OeKd</code> &#8599;</a> · <a href="https://drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m?usp=sharing" target="_blank" rel="noopener noreferrer">Text Samples &#8599;</a></td></tr>
        <tr><td><strong>Count Words &amp; Word Chain</strong></td><td><code>splitTokens()</code> frequency map &amp; Markov transitions</td><td><a href="https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU" target="_blank" rel="noopener noreferrer"><code>-mE9aOLiU</code> &#8599;</a> · <a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer"><code>gqA1THrae</code> &#8599;</a></td></tr>
        <tr><td><strong>Teachable Machine + ml5</strong></td><td>Train classes &rarr; <code>model.json</code> &rarr; <code>classifyStart()</code></td><td><a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">YouTube &#8599;</a> · <a href="https://editor.p5js.org/ml5/collections/pUzWMkdmE" target="_blank" rel="noopener noreferrer">Examples &#8599;</a> · <a href="https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md" target="_blank" rel="noopener noreferrer">Docs &#8599;</a> · <a href="{LIVE_BASE}/studio.html">Live Studio</a></td></tr>
      </tbody>
    </table>
  </div>

  <figure class="editorial-figure">
    <img src="{uris['p5-async-and-ml5-pipeline']}" alt="p5.js 2.x and ml5.js 1.x Async Classifier Workflow">
    <figcaption>Figure 12 · Track A (p5.js text deconstruction) and Track B (Teachable Machine model.json &rarr; await ml5.imageClassifier) inside async setup().</figcaption>
  </figure>
</section>
""".strip()


def build_part_5_homework(uris: dict[str, str]) -> str:
    return f"""
<section id="part-5-homework-notes" class="doc-part">
  <span class="part-tag">Part V · Homework Summary &amp; Reflection</span>
  <h2>Delivering Homework-Mimi-04 Cleanly</h2>
  <p class="lang-en">
    Keep your final blog post concise and grounded in the five assignment steps below. When you are ready to draft or export Markdown, expand the quiet <strong>Appendix E</strong> worksheet drawer beneath the roadmap figure.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">作业梳理与提交清单</span>
    以下是本周作业的五个核心交付步骤；页面默认保持纯净阅读流，如需草拟笔记或一键导出博客与 Wiki 提交行，可展开图下方的<strong>附录 E（作业草稿工具）</strong>。
  </div>

  <ol class="editorial-list">
    <li class="lang-en"><strong>Scramble Improvement Theory:</strong> Contrast 0-memory bag picks (<code>cgHx2OeKd</code>) against 1–2 word Markov chains (<code>gqA1THrae</code>), sentence boundary punctuation, or role tracking.</li>
    <li class="lang-en"><strong>Quanta Reading &amp; Core Question:</strong> In the <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Doc &#8599;</a>, add 1 unique <strong>&#10003; Understand</strong> + 1 unique <strong>? Question</strong>, and write your answer to <em>"What does it mean to understand something?"</em></li>
    <li class="lang-en"><strong>Teachable Machine + ml5.js Watch:</strong> Summarize how <code>model.json</code> loads asynchronously via <code>await ml5.imageClassifier()</code> and streams labels in <code>classifyStart()</code>.</li>
    <li class="lang-en"><strong>Worksheet &amp; Final Project Seeds:</strong> Complete your copy of the <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">NYU Worksheet &#8599;</a> and gather six starter bins for your Final Project: <em>Questions · Code Samples · Images · Sounds · Colors · Text</em>.</li>
    <li class="lang-en"><strong>Blog Post &amp; Wiki Entry:</strong> Publish your reflection and append <code>Your Name -- [Title of Blog Post](Link to Blog Post)</code> to <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 Wiki &#8599;</a>.</li>
  </ol>

  <figure class="editorial-figure">
    <img src="{uris['week12-homework-flow']}" alt="5-Step Week 12 Homework Roadmap">
    <figcaption>Figure 13 · Five assignment milestones from pre-reading theory through shared doc highlights, ml5 video, worksheet seeds, and Wiki link.</figcaption>
  </figure>

  <details class="appendix-drawer">
    <summary>Appendix E · Interactive Homework Draft Builder, Progress Tracker &amp; Markdown/Wiki Exporter</summary>
    <div class="lab-body">
      <div class="btn-row">
        <button type="button" id="hw-autofill-btn" class="btn btn-primary">Auto-Fill Concise Draft</button>
        <button type="button" id="hw-reset-btn" class="btn">Reset Draft</button>
      </div>

      <div class="hw-progress-inline" aria-live="polite">
        <div class="hw-progress-top">
          <strong>Completion Progress</strong>
          <span id="hw-overall-pill" class="progress-pill">0 / 5 done · 0%</span>
        </div>
        <div class="hw-progress-track"><div id="hw-progress-fill" class="hw-progress-fill"></div></div>
      </div>

      <div id="step-1" class="hw-block">
        <div class="hw-step-head">
          <h3>Step 1 · Random Word Scramble Theory</h3>
          <span class="hw-step-badge" data-step-badge="1">To Do</span>
        </div>
        <div class="glossary-chips">
          <button type="button" class="hw-chip" data-theory-id="markov-1">1-Word Markov Pairs</button>
          <button type="button" class="hw-chip" data-theory-id="window-2">2-Word + Punctuation</button>
          <button type="button" class="hw-chip" data-theory-id="syntax-role">Grammar Roles</button>
        </div>
        <textarea id="hw-theory-input" rows="3" placeholder="Explain how to move beyond random bag-of-words picks..."></textarea>
      </div>

      <div id="step-2" class="hw-block">
        <div class="hw-step-head">
          <h3>Step 2 · Reading Notes (1 &#10003;, 1 ?, and Meaning)</h3>
          <span class="hw-step-badge" data-step-badge="2">To Do</span>
        </div>
        <div class="notes-grid">
          <div class="note-box">
            <label for="hw-understand-input">&#10003; 1 Thing I Understand</label>
            <textarea id="hw-understand-input" rows="3" placeholder="Picked from §1–§5 above or your own wording..."></textarea>
          </div>
          <div class="note-box">
            <label for="hw-question-input">? 1 Thing I Don't Understand</label>
            <textarea id="hw-question-input" rows="3" placeholder="One genuine open question..."></textarea>
          </div>
        </div>
        <div class="glossary-chips">
          <button type="button" class="hw-chip" data-understanding-id="causal-test">Angle: Resists Cue Scrubbing</button>
          <button type="button" class="hw-chip" data-understanding-id="generalize">Angle: Generalizes Beyond Test</button>
          <button type="button" class="hw-chip" data-understanding-id="grounding">Angle: Form &rarr; Meaning</button>
        </div>
        <label for="hw-meaning-input" style="font-size:0.84rem; font-weight:600;">What does it mean to understand something?</label>
        <textarea id="hw-meaning-input" rows="3" style="margin-top:5px;" placeholder="Contrast genuine comprehension against Clever Hans cues..."></textarea>
        <label class="hw-check-row"><input type="checkbox" id="hw-gdoc-check"><span>Highlighted 1 &#10003; and 1 ? in the NYU shared Google Doc without repeating classmates.</span></label>
      </div>

      <div id="step-3" class="hw-block">
        <div class="hw-step-head">
          <h3>Step 3 · Teachable Machine &amp; ml5.js Video</h3>
          <span class="hw-step-badge" data-step-badge="3">To Do</span>
        </div>
        <textarea id="hw-ml5-input" rows="2" placeholder="Takeaway on Teachable Machine model.json + ml5.imageClassifier..."></textarea>
        <label class="hw-check-row"><input type="checkbox" id="hw-ml5-check"><span>Watched Coding Train <code>ml5.imageClassifier</code> video.</span></label>
      </div>

      <div id="step-4" class="hw-block">
        <div class="hw-step-head">
          <h3>Step 4 · Worksheet &amp; Final Project Seeds</h3>
          <span class="hw-step-badge" data-step-badge="4">To Do</span>
        </div>
        <textarea id="hw-worksheet-input" rows="2" placeholder="Worksheet notes (splitTokens, regex, word_count, word_chain)..."></textarea>
        <div class="glossary-chips" style="margin-top:10px;">
          <button type="button" class="hw-chip" data-code-seed="week9-pixel-studio (RGBA grids)">+ Week 9 Pixel</button>
          <button type="button" class="hw-chip" data-code-seed="week10-sound-studio (p5.sound + FFT)">+ Week 10 Sound</button>
          <button type="button" class="hw-chip" data-code-seed="week11-sound-lab (Markov composition)">+ Week 11 Sound Lab</button>
          <button type="button" class="hw-chip" data-code-seed="cgHx2OeKd + gqA1THrae + ml5.imageClassifier">+ Week 12 Text &amp; ml5</button>
        </div>
        <div class="project-grid">
          <label>Questions <input id="hw-fp-questions" type="text" placeholder="Core question"></label>
          <label>Code Samples <input id="hw-fp-code" type="text" placeholder="Sketches / libraries"></label>
          <label>Images <input id="hw-fp-images" type="text" placeholder="Visual references"></label>
          <label>Sounds <input id="hw-fp-sounds" type="text" placeholder="Audio textures"></label>
          <label>Colors <input id="hw-fp-colors" type="text" placeholder="#111214, #5fb8a6, #d9a45b"></label>
          <label>Text <input id="hw-fp-text" type="text" placeholder="Corpora / transcripts"></label>
        </div>
        <div id="hw-color-swatches" class="hw-swatches"></div>
        <label class="hw-check-row"><input type="checkbox" id="hw-worksheet-check"><span>Finished the NYU Worksheet copy &amp; started gathering Final Project sources.</span></label>
      </div>

      <div id="step-5" class="hw-block">
        <div class="hw-step-head">
          <h3>Step 5 · Export Post &amp; GitHub Wiki Line</h3>
          <span class="hw-step-badge" data-step-badge="5">To Do</span>
        </div>
        <div class="project-grid">
          <label>Your Name <input id="hw-student-name" type="text" placeholder="Your Name"></label>
          <label>Post Title <input id="hw-post-title" type="text" placeholder="Week 12: Text Deconstruction, Understanding & ml5.js"></label>
          <label style="grid-column:1 / -1;">Published Blog URL <input id="hw-blog-url" type="url" placeholder="https://docs.google.com/..."></label>
        </div>
        <strong style="font-size:0.84rem;">Wiki Line for <code>Homework-Mimi-04</code>:</strong>
        <div id="hw-wiki-preview" class="hw-wiki-box">Your Name -- [Week 12](https://link-to-your-blog-post)</div>
        <textarea id="hw-blog-preview" rows="9" readonly aria-label="Assembled Markdown Blog Post"></textarea>
        <div class="btn-row">
          <button type="button" id="hw-copy-blog-btn" class="btn btn-primary">Copy Complete Post</button>
          <button type="button" id="hw-copy-wiki-btn" class="btn">Copy Wiki Line</button>
          <button type="button" id="hw-download-md-btn" class="btn">Download .md</button>
          <button type="button" id="hw-share-btn" class="btn">Share</button>
          <span id="hw-action-status" class="export-status" aria-live="polite"></span>
        </div>
        <label class="hw-check-row"><input type="checkbox" id="hw-wiki-check"><span>Added my link to <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 Wiki &#8599;</a>.</span></label>
      </div>
    </div>
  </details>
</section>
""".strip()


def build_part_6_manifest(uris: dict[str, str]) -> str:
    return f"""
<section id="part-6-manifest" class="doc-part">
  <span class="part-tag">Part VI · Colophon &amp; Sealed File Manifest</span>
  <h2>Companion Editions &amp; Verified Deliverables</h2>
  <p class="lang-en">
    This single HTML file (<code>week12-studio.html</code>) embeds all 14 illustrations, 4 corpora, and interactive micro-labs with zero external script or stylesheet dependencies — working identically over HTTPS or AirDropped offline as a local file. Machine-sealed SHA-256 digests live in <a href="{LIVE_BASE}/MANIFEST.json"><code>MANIFEST.json</code></a> (<code>week12.master-manifest.v1</code>).
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">单文件真相源与多端阅读版本</span>
    本页面（<code>week12-studio.html</code>）已将全部 14 幅矢量插图、4 份课堂语料与离线交互实验室完整内嵌，不依赖任何外部脚本或样式表，无论在 GitHub Pages 在线访问还是隔空投送至 iPad / iPhone 本地打开均可正常阅读；所有交付物的 SHA-256 校验记录均封存於 <a href="{LIVE_BASE}/MANIFEST.json"><code>MANIFEST.json</code></a>。
  </div>

  <figure class="editorial-figure">
    <img src="{uris['reading-manifest-map']}" alt="Week 12 4-Stage Reading Workflow">
    <figcaption>Figure 14 · Four-stage reading loop: Map &rarr; Read &amp; Mark &rarr; Interactive Code &rarr; Obsidian / PDF / Anki FSRS-6 Retention.</figcaption>
  </figure>

  <div class="table-wrap">
    <table class="editorial-table">
      <thead><tr><th>Companion Edition</th><th>Format / Open-Source Stack</th><th>Endpoint</th></tr></thead>
      <tbody>
        <tr><td><strong>Single-HTML Reading Manifest</strong></td><td>Self-contained HTML (14 SVGs, 4 corpora)</td><td><a href="{LIVE_BASE}/week12-studio.html"><code>week12-studio.html</code></a></td></tr>
        <tr><td><strong>Sealed JSON Manifest</strong></td><td>Deterministic SHA-256 inventory</td><td><a href="{LIVE_BASE}/MANIFEST.json"><code>MANIFEST.json</code></a></td></tr>
        <tr><td><strong>Zensical Portal</strong></td><td><code>Zensical 0.1.4</code> (MIT) multi-page + search</td><td><a href="{LIVE_BASE}/">{LIVE_BASE}/</a></td></tr>
        <tr><td><strong>Readest EPUB3 Book</strong></td><td><code>Pandoc 3.14</code> &rarr; Readest TTS &amp; highlights</td><td><a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub"><code>week12-modern-llm-guide.epub</code></a></td></tr>
        <tr><td><strong>Typst Print/iPad PDF</strong></td><td><code>Typst 0.15.1</code> + CeTZ vector figure</td><td><a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf"><code>week12-modern-llm-handout.pdf</code></a></td></tr>
        <tr><td><strong>Anki FSRS-6 Deck</strong></td><td><code>genanki</code> + <code>py-fsrs</code> (24 cards)</td><td><a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg"><code>week12-modern-llm-cards.apkg</code></a></td></tr>
        <tr><td><strong>Webcam + Canvas Studio</strong></td><td><code>p5.js 2.3.4</code> + <code>ml5.js 1.4.0</code></td><td><a href="{LIVE_BASE}/studio.html"><code>studio.html</code></a></td></tr>
      </tbody>
    </table>
  </div>

  <p class="colophon-note">
    Colophon · Obsidian Editorial Dark (<code>#111214</code>) · Original bilingual commentary (zero copyrighted full-text prose) · MIT License · <a href="{LIVE_BASE}/MANIFEST.json">MANIFEST.json</a>
  </p>
</section>
""".strip()


def build_ssot_controller_js() -> str:
    return r"""
(function () {
  "use strict";

  const LANG_STORAGE_KEY = "week12-text-studio:lang-mode:v1";

  function setLanguageMode(mode) {
    const valid = mode === "en" || mode === "zh" || mode === "both" ? mode : "both";
    document.documentElement.dataset.langMode = valid;
    document.querySelectorAll("[data-lang-btn]").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.dataset.langBtn === valid));
    });
    try {
      window.localStorage.setItem(LANG_STORAGE_KEY, valid);
    } catch (_err) {
      // ignore storage failures
    }
  }

  function renderMarkovLab() {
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
    const freqs = core.sortedWordFrequencies(text).slice(0, 8);

    scrambleOut.textContent = scrambled.join(" ");
    markovOut.textContent = markov.join(" ");
    if (topOut) {
      topOut.innerHTML = "<strong>Top words:</strong> " + freqs.map((entry) => `<code>${entry.word} (${entry.count})</code>`).join(" ");
    }
  }

  function renderBpeLab(raw) {
    const core = window.Week12Core;
    if (!core) return;
    const tokensEl = document.getElementById("lab-bpe-tokens");
    const summaryEl = document.getElementById("lab-bpe-summary");
    if (!tokensEl || !summaryEl) return;
    const res = core.bpeToyTokenize(String(raw || ""));
    tokensEl.innerHTML = "";
    res.tokens.forEach((tok, idx) => {
      const chip = document.createElement("span");
      chip.className = "token-chip";
      chip.innerHTML = `<strong>${tok.replace(/</g, "&lt;")}</strong><span>id:${res.ids[idx]}</span>`;
      tokensEl.appendChild(chip);
    });
    summaryEl.textContent = `Characters: ${res.charCount} | Subwords: ${res.tokenCount} | Ids: [${res.ids.join(", ")}]`;
  }

  function renderAttentionLab(sentence) {
    const core = window.Week12Core;
    if (!core) return;
    const barsEl = document.getElementById("lab-attn-bars");
    const noteEl = document.getElementById("lab-attn-note");
    if (!barsEl || !noteEl) return;
    const res = core.computeSyntaxAttention(sentence);
    barsEl.innerHTML = "";
    res.focusWeights.forEach((item) => {
      const pct = Math.round(item.weight * 100);
      const color = item.role === "subject" ? "#5fb8a6" : item.role === "object" ? "#7aa7d9" : "#d9a45b";
      const row = document.createElement("div");
      row.className = "bar-row";
      row.innerHTML = `<span><code>${item.token}</code> (${item.role})</span><div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${color};"></div></div><span>${pct}%</span>`;
      barsEl.appendChild(row);
    });
    noteEl.textContent = `Verb "${res.verbToken || "bit"}" -> Subject "${res.subject ? res.subject.token : "-"}" (${Math.round(res.subjectWeight * 100)}%) vs. Object "${res.object ? res.object.token : "-"}" (${Math.round(res.objectWeight * 100)}%).`;
  }

  function renderCueLab(pctValue) {
    const core = window.Week12Core;
    if (!core) return;
    const res = core.simulateCueScrub(Number(pctValue) || 0);
    const pctEl = document.getElementById("lab-cue-pct");
    const barsEl = document.getElementById("lab-cue-bars");
    if (pctEl) pctEl.textContent = `${res.scrubPercent}%`;
    if (!barsEl) return;
    const items = [
      ["Human Baseline", res.humanScore, "#5fb8a6"],
      ["BERT Score", res.bertScore, "#7aa7d9"],
      ["Word 'not' Only", res.cueOnlyBaseline, "#d9a45b"],
      ["Coin Flip", res.randomBaseline, "#8b919c"],
    ];
    barsEl.innerHTML = items.map(([label, score, color]) => `
      <div class="bar-row">
        <span>${label}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${score}%;background:${color};"></div></div>
        <span>${score}%</span>
      </div>
    `).join("");
  }

  function initScrollSpy() {
    const links = Array.from(document.querySelectorAll("[data-toc-link]"));
    if (!links.length || typeof IntersectionObserver === "undefined") return;
    const map = new Map();
    links.forEach((a) => {
      const target = document.getElementById(a.dataset.tocLink);
      if (target) map.set(target, a);
    });
    const observer = new IntersectionObserver((entries) => {
      const visible = entries.filter((e) => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
      if (!visible.length) return;
      const activeLink = map.get(visible[0].target);
      if (!activeLink) return;
      links.forEach((l) => l.classList.remove("is-active"));
      activeLink.classList.add("is-active");
    }, { rootMargin: "-60px 0px -65% 0px", threshold: 0.01 });
    map.forEach((_a, el) => observer.observe(el));
  }

  function initReadProgress() {
    const bar = document.getElementById("read-progress-bar");
    if (!bar) return;
    let raf = 0;
    const update = () => {
      raf = 0;
      const doc = document.documentElement;
      const scrollable = Math.max(1, doc.scrollHeight - window.innerHeight);
      const pct = Math.max(0, Math.min(100, (window.scrollY / scrollable) * 100));
      bar.style.width = `${pct.toFixed(1)}%`;
    };
    window.addEventListener("scroll", () => {
      if (!raf) raf = window.requestAnimationFrame(update);
    }, { passive: true });
    update();
  }

  window.addEventListener("DOMContentLoaded", () => {
    try {
      const savedLang = window.localStorage.getItem(LANG_STORAGE_KEY);
      if (savedLang) setLanguageMode(savedLang);
    } catch (_err) {
      // ignore
    }

    document.querySelectorAll("[data-lang-btn]").forEach((btn) => {
      btn.addEventListener("click", () => setLanguageMode(btn.dataset.langBtn));
    });

    document.getElementById("lab-run-markov-btn")?.addEventListener("click", renderMarkovLab);
    document.getElementById("lab-corpus-select")?.addEventListener("change", renderMarkovLab);
    document.getElementById("lab-markov-order")?.addEventListener("change", renderMarkovLab);

    const bpeInput = document.getElementById("lab-bpe-input");
    bpeInput?.addEventListener("input", () => renderBpeLab(bpeInput.value));
    document.querySelectorAll("[data-bpe-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (bpeInput) bpeInput.value = btn.dataset.bpePreset;
        renderBpeLab(btn.dataset.bpePreset);
      });
    });

    document.querySelectorAll("[data-attn-sentence]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-attn-sentence]").forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        renderAttentionLab(btn.dataset.attnSentence);
      });
    });

    const cueSlider = document.getElementById("lab-cue-slider");
    cueSlider?.addEventListener("input", () => renderCueLab(cueSlider.value));

    renderMarkovLab();
    renderBpeLab(bpeInput ? bpeInput.value : "strawberry");
    renderAttentionLab("a man bit the dog");
    renderCueLab(cueSlider ? cueSlider.value : 0);
    initScrollSpy();
    initReadProgress();
  });
})();
""".strip()


def build_master_html() -> Path:
    uris = build_diagram_uris()
    icon_uri = encode_svg_data_uri(ROOT_DIR / "icons" / "icon.svg")
    css = build_css()
    corpora_json = build_corpora_json()
    core_js = safe_inline_js((ROOT_DIR / "text-core.js").read_text(encoding="utf-8"))
    hw_js = safe_inline_js((ROOT_DIR / "homework-app.js").read_text(encoding="utf-8"))
    controller_js = safe_inline_js(build_ssot_controller_js())

    html_doc = f"""<!DOCTYPE html>
<html lang="en" data-ssot="true" data-portable="true" data-manifest-doc="true" data-lang-mode="both">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#111214">
  <link rel="icon" type="image/svg+xml" href="{icon_uri}">
  <title>Week 12 · Illustrated Reading Manifest (Homework-Mimi-04)</title>
  <style>
{css}
  </style>
</head>
<body>
  <a class="skip-link" href="#part-2-main-reading">Skip to Main Homework Reading</a>

  <header class="masthead">
    <div class="masthead-inner">
      <span class="masthead-title">WEEK 12 · ILLUSTRATED READING MANIFEST</span>
      <div class="lang-switch" role="group" aria-label="Language toggle">
        <button type="button" class="lang-btn" data-lang-btn="en" aria-pressed="false">EN</button>
        <button type="button" class="lang-btn" data-lang-btn="zh" aria-pressed="false">中文</button>
        <button type="button" class="lang-btn" data-lang-btn="both" aria-pressed="true">EN+中文</button>
      </div>
    </div>
    <div class="read-progress-track" aria-hidden="true"><div id="read-progress-bar" class="read-progress-bar"></div></div>
  </header>

  <div class="doc-shell">
    {build_toc_rail()}
    <main class="doc-main">
      {build_header()}
      {build_part_1_before_reading(uris)}
      {build_part_2_main_reading(uris)}
      {build_part_3_modern_llms(uris)}
      {build_part_4_code_and_ml5(uris)}
      {build_part_5_homework(uris)}
      {build_part_6_manifest(uris)}
    </main>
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
    return out_path


def seal_master_manifest(ssot_path: Path) -> Path:
    deliverable_specs: list[tuple[str, str, str, str]] = [
        ("week12-studio-ssot", "Single-HTML Editorial Manifest Source of Truth", "week12-studio.html", "html"),
        ("zensical-portal-home", "Multi-Page Zensical Portal Entry", "portal/index.md", "md"),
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
        "theme": "obsidian-editorial-dark",
        "languages": ["en", "zh-Hans"],
        "single_html_ssot": {
            "path": "week12-studio.html",
            "live_url": f"{LIVE_BASE}/week12-studio.html",
            "sha256": sha256_file(ssot_path),
            "size_bytes": ssot_path.stat().st_size,
            "layout": "linear-editorial-manifest",
            "embedded_svgs": len(DIAGRAM_FILES),
            "embedded_corpora": len(CORPORA_NAMES),
            "offline_zero_external_deps": True,
            "sections": [
                "I. Before Reading",
                "II. Main Reading (§1–§5)",
                "III. Modern LLM Foundations",
                "IV. Class Code & ml5.js",
                "V. Homework Summary & Reflection",
                "VI. Colophon & Sealed File Manifest",
            ],
        },
        "companion_endpoints": {
            "portal_url": f"{LIVE_BASE}/",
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
