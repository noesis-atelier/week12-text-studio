"""Deterministically compile week12-studio.html (Linear SOTA Editorial Manifest) and seal MANIFEST.json."""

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
  --ink-faint: #787d87;
  --accent: #5fb8a6;
  --accent-bg: #162420;
  --blue: #7aa7d9;
  --blue-bg: #171f29;
  --amber: #d9a45b;
  --amber-bg: #241d15;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-serif: "Newsreader", "Iowan Old Style", "Georgia", "Noto Serif SC", serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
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
  font-size: 0.86em;
  background: var(--surface-2);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  padding: 1px 5px;
  color: #f0eee8;
  overflow-wrap: anywhere;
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

/* Minimal 46px Masthead (ZERO Dashboard Tabs/Widgets) */
.masthead {
  position: sticky;
  top: 0;
  z-index: 40;
  height: 46px;
  background: rgba(17, 18, 20, 0.94);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--hairline);
}

.masthead-inner {
  max-width: 1040px;
  margin: 0 auto;
  height: 100%;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.masthead-title {
  font-family: var(--font-mono);
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.09em;
  color: var(--accent);
  white-space: nowrap;
}

.lang-switch {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--hairline);
  border-radius: 6px;
  padding: 2px;
  background: var(--surface);
}
.lang-btn {
  appearance: none;
  background: transparent;
  border: none;
  color: var(--ink-muted);
  font-size: 0.74rem;
  font-weight: 600;
  padding: 3px 8px;
  border-radius: 4px;
  cursor: pointer;
}
.lang-btn[aria-pressed="true"] {
  background: var(--blue-bg);
  color: var(--blue);
}

/* Two-Zone Calm Editorial Layout (210px Rail + 720px Centered Column) */
.doc-shell {
  max-width: 1040px;
  margin: 0 auto;
  padding: 32px 20px 88px;
  display: grid;
  grid-template-columns: 210px minmax(0, 720px);
  gap: 44px;
  align-items: start;
}

.toc-rail {
  position: sticky;
  top: 68px;
  font-size: 0.82rem;
  line-height: 1.5;
  border-right: 1px solid var(--hairline);
  padding-right: 14px;
}

.toc-label {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  letter-spacing: 0.08em;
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
  color: var(--ink-muted);
  text-decoration: none;
  border-radius: 0 4px 4px 0;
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
  font-size: 0.78rem;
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
  font-size: 0.78rem;
  letter-spacing: 0.06em;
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

/* Linear Prose Typography */
.doc-main { min-width: 0; max-width: 720px; }

.doc-header {
  padding-bottom: 24px;
  border-bottom: 1px solid var(--hairline);
  margin-bottom: 36px;
}
.kicker {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 10px;
}
h1 {
  margin: 0 0 12px;
  font-family: var(--font-serif);
  font-size: clamp(1.9rem, 3.4vw, 2.55rem);
  line-height: 1.15;
  font-weight: 600;
  letter-spacing: -0.015em;
}
.subtitle {
  margin: 0 0 18px;
  font-size: 1.04rem;
  color: var(--ink-muted);
  max-width: 66ch;
}

.companion-strip {
  margin-top: 16px;
  font-size: 0.85rem;
  color: var(--ink-faint);
  line-height: 1.65;
}
.companion-strip strong { color: var(--ink-muted); }

.doc-part {
  padding-bottom: 38px;
  margin-bottom: 38px;
  border-bottom: 1px solid var(--hairline);
  scroll-margin-top: 64px;
}
.doc-part:last-of-type { border-bottom: none; margin-bottom: 0; }

.part-tag {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--blue);
  display: block;
  margin-bottom: 6px;
}
h2 {
  margin: 0 0 14px;
  font-family: var(--font-serif);
  font-size: 1.65rem;
  line-height: 1.24;
  font-weight: 600;
  letter-spacing: -0.01em;
}
h3 {
  margin: 26px 0 10px;
  font-family: var(--font-serif);
  font-size: 1.28rem;
  line-height: 1.3;
  font-weight: 600;
  color: var(--ink);
}
p { margin: 0 0 14px; max-width: 68ch; }

/* Restrained Editorial Callouts (2px Left Border, No Heavy Cards) */
.zh-note {
  border-left: 2px solid var(--blue);
  padding: 2px 0 2px 14px;
  margin: 12px 0 18px;
  color: #cdd6e4;
  font-size: 0.96rem;
}
.zh-label {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--blue);
  display: block;
  margin-bottom: 3px;
}

.fun-fact {
  border-left: 2px solid var(--amber);
  background: rgba(217, 164, 91, 0.05);
  padding: 9px 14px;
  margin: 16px 0;
  font-size: 0.93rem;
  color: var(--ink-muted);
}
.fun-fact strong { color: var(--amber); }

.reading-section {
  padding-top: 26px;
  margin-top: 26px;
  border-top: 1px solid var(--hairline);
  scroll-margin-top: 64px;
}
.reading-section:first-of-type { border-top: none; padding-top: 4px; margin-top: 12px; }

.editorial-figure {
  margin: 18px 0 20px;
  padding: 10px 0 0;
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
  margin-top: 8px;
  font-size: 0.84rem;
  color: var(--ink-faint);
  line-height: 1.5;
}

/* Minimal Typographic Tables */
.table-wrap { width: 100%; max-width: 100%; overflow-x: auto; margin: 14px 0 18px; }
table { width: 100%; border-collapse: collapse; font-size: 0.89rem; text-align: left; }
th, td { padding: 9px 10px 9px 0; border-bottom: 1px solid var(--hairline); vertical-align: top; }
th { color: var(--ink-muted); font-weight: 600; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; }
tr:last-child td { border-bottom: none; }

/* Inline Glossary & Subtle Homework Picks */
.glossary-chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 10px 0 12px; }
.term-chip, .hw-pick-btn, .hw-chip {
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
.term-chip:hover, .hw-pick-btn:hover, .hw-chip:hover { color: var(--ink); border-color: var(--accent); }
.term-chip[aria-expanded="true"], .hw-chip[aria-pressed="true"] {
  background: var(--accent-bg); color: var(--accent); border-color: var(--accent);
}
.term-definition-box {
  border-left: 2px solid var(--blue);
  padding: 6px 12px;
  margin-bottom: 12px;
  font-size: 0.88rem;
  color: var(--ink);
  background: rgba(122, 167, 217, 0.06);
}

.pick-strip {
  margin: 14px 0;
  border-left: 2px solid var(--accent);
  padding: 6px 0 6px 14px;
}
.hw-passage-item { margin: 8px 0 12px; }
.hw-passage-text { margin: 0 0 6px; font-size: 0.94rem; color: var(--ink); }
.hw-passage-picks { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }

/* Collapsible Recall & Offline Micro-Labs */
.recall-check, .inline-lab {
  margin: 14px 0;
  border-top: 1px dashed var(--hairline);
  border-bottom: 1px dashed var(--hairline);
  padding: 10px 0;
}
.recall-check summary, .inline-lab summary {
  cursor: pointer;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--accent);
}
.recall-check p { margin: 8px 0 2px; font-size: 0.92rem; color: var(--ink-muted); }

.lab-body { padding-top: 12px; }
.lab-controls { display: flex; flex-wrap: wrap; gap: 10px; align-items: end; margin: 10px 0; }
.lab-field { display: flex; flex-direction: column; gap: 4px; font-size: 0.8rem; color: var(--ink-muted); min-width: 130px; }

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

/* Restraint Buttons & Part V Notebook */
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

@media (max-width: 1040px) {
  .doc-shell { grid-template-columns: 1fr; gap: 0; padding: 22px 16px 64px; }
  .toc-rail { display: none; }
  .mobile-outline { display: block; }
  .doc-main { max-width: 100%; }
  .notes-grid, .project-grid { grid-template-columns: 1fr; }
  .bar-row { grid-template-columns: 112px 1fr 44px; }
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
  <p class="toc-label">Week 12 Manifest</p>
  <ul class="toc-list">
    <li><a href="#top" data-toc-link="top">Homework Checklist</a></li>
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
    <li><a href="#part-6-manifest" data-toc-link="part-6-manifest">VI. File Manifest</a></li>
  </ul>
</aside>
""".strip()


def build_header() -> str:
    return f"""
<header id="top" class="doc-header">
  <details class="mobile-outline">
    <summary>Table of Contents · Jump to Section</summary>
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
      <li><a href="#part-6-manifest">VI. File Manifest</a></li>
    </ul>
  </details>

  <span class="kicker">NYU ITP ICM · Week 12 · Homework-Mimi-04 · Single-HTML Source of Truth</span>
  <h1>Text Deconstruction, Understanding &amp; Modern LLMs</h1>
  <p class="subtitle lang-en">
    A calm, single-column study manifest organized around this week's <strong>Main Reading Task</strong> (<em>Machines Beat Humans on a Reading Test. But Do They Understand?</em>), followed by Modern LLM intuition, class code notes, and clean Wiki submission export.
  </p>
  <p class="subtitle lang-zh">
    这是一份简洁、无仪表盘干扰的线性阅读清单：以本周<strong>主阅读作业</strong>（《机器超越人类阅读测试分数，但它们真的“懂”吗？》§1–§5 全文精读导览）为核心，顺次衔接现代大模型原理、课堂代码与作业导出。
  </p>

  <div class="table-wrap">
    <table>
      <thead>
        <tr><th>Order</th><th>Week 12 Task</th><th>Direct Resource &amp; Goal</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>1. Before Reading</strong></td>
          <td><a href="#part-1-before-reading">Word Scramble Theory</a></td>
          <td>Inspect <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer"><code>cgHx2OeKd</code> &#8599;</a> — explain how remembering context fixes random bag-of-words picks.</td>
        </tr>
        <tr>
          <td><strong>2. MAIN TASK</strong></td>
          <td><a href="#part-2-main-reading"><strong>Full Homework Reading (§1–§5)</strong></a></td>
          <td>Read <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google Doc &#8599;</a> (<a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Quanta Original &#8599;</a>): mark <strong>1 ✓ understand</strong> + <strong>1 ? question</strong> + answer <em>What does it mean to understand?</em></td>
        </tr>
        <tr>
          <td><strong>3. Watch</strong></td>
          <td><a href="#part-4-code-and-ml5">Teachable Machine + ml5.js</a></td>
          <td>Watch <a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">Coding Train Image Classification &#8599;</a> (<code>model.json</code> &rarr; <code>ml5.imageClassifier</code>).</td>
        </tr>
        <tr>
          <td><strong>4. Do</strong></td>
          <td><a href="#part-5-homework-notes">Worksheet &amp; Project Seeds</a></td>
          <td>Complete <a href="https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&amp;ouid=109387785994057335338&amp;rtpof=true&amp;sd=true" target="_blank" rel="noopener noreferrer">NYU Worksheet &#8599;</a> and gather Final Project questions, code, images, sounds, colors &amp; text.</td>
        </tr>
        <tr>
          <td><strong>5. Submit</strong></td>
          <td><a href="#part-5-homework-notes">Blog Post &amp; Wiki Link</a></td>
          <td>Publish blog post and add <code>Name -- [Title](URL)</code> to <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 Wiki &#8599;</a>.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <p class="companion-strip">
    <strong>Companion Editions:</strong>
    <a href="{LIVE_BASE}/">Zensical Portal</a> ·
    <a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub">Readest EPUB3</a> ·
    <a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf">Typst PDF</a> ·
    <a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg">Anki FSRS-6 (24 cards)</a> ·
    <a href="{LIVE_BASE}/studio.html">p5/ml5 Canvas Studio</a> ·
    <a href="{LIVE_BASE}/MANIFEST.json">MANIFEST.json</a>
  </p>
</header>
""".strip()


def build_part_1_before_reading(uris: dict[str, str]) -> str:
    return f"""
<section id="part-1-before-reading" class="doc-part">
  <span class="part-tag">Part I · Before Reading (~5 min)</span>
  <h2>From Random Word Scramble to Sequence Memory</h2>

  <p class="lang-en">
    Look closely at Mimi's <a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer">Random Word Scramble (<code>cgHx2OeKd</code>) &#8599;</a> before opening the essay. Splitting a paragraph into lowercase tokens strips punctuation and drops every word into an unordered bag. Picking from that bag uniformly gives grammatical nonsense because each word choice has <strong>zero memory</strong> of what came before it.
  </p>
  <p class="lang-en">
    The simplest algorithmic upgrade is a <strong>1-word Markov chain</strong>: record a list of words that actually follow each token in the original text, then pick only among real neighbors. Extending to a <strong>2-word window + punctuation respect</strong> produces cleaner phrases; full <strong>Transformer self-attention</strong> goes further by tracking who-did-what across the entire sentence.
  </p>

  <div class="zh-note lang-zh">
    <span class="zh-label">中文导读 · 课前假设</span>
    课前先看 Mimi 的 <code>Random Word Scramble</code>：它把文本拆成词袋后彻底打乱、等概率随机抽取，没有一点“记忆”。要让生成结果通顺，最直接的算法是改用<strong>马尔可夫链</strong>（只从原文紧跟在当前词之后的真实词汇里抽样），再进阶就是扩大双词窗口，最终演进到 Transformer 自注意力机制。
  </div>

  <figure class="editorial-figure">
    <img src="{uris['week12-big-idea']}" alt="Week 12 Core Synthesis Map: Word Jar vs Markov Web vs Clever Hans">
    <figcaption>Figure 1: Breaking text into unordered tokens loses syntax; Markov pairs restore local flow, while Transformer attention links subjects, verbs, and objects.</figcaption>
  </figure>

  <details class="inline-lab">
    <summary>Optional Offline Micro-Lab · Compare Random Scramble vs. Markov Chain on Class Text</summary>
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
  <h2>Machines Beat Humans on a Reading Test. But Do They Understand? (§1–§5 Full Reading Guide)</h2>
  <p class="lang-en">
    Read sections <strong>§1–§5</strong> calmly from top to bottom alongside the <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Official Quanta Magazine Essay &#8599;</a> and post one unique <strong>&#10003; Understand</strong> + one <strong>? Question</strong> in the <a href="https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing" target="_blank" rel="noopener noreferrer">NYU Shared Google Doc &#8599;</a> without repeating classmates.
  </p>
  <div class="zh-note lang-zh">
    <span class="zh-label">本周核心主线任务</span>
    依次读完下面 <strong>§1 至 §5</strong> 完整精读导览（建议配合课程共享文档一起高亮），在文档中选出<strong>1 处真正看懂的要点（✓）</strong>与<strong>1 处仍有疑问之处（?）</strong>，并在文末思考题写下“什么才算真正的理解”。
  </div>

  <!-- §1 -->
  <article id="sec-1" class="reading-section">
    <h3>§1 · Introduction — The GLUE Benchmark Leap</h3>
    <p class="lang-en">
      In 2018, NYU computational linguist <strong>Sam Bowman</strong> and collaborators released <strong>GLUE</strong> (<em>General Language Understanding Evaluation</em>) — a nine-task English reading-comprehension test suite designed specifically to expose how little machines actually understood language. Early top neural models scored at most <strong>69.0 / 100</strong> (a mediocre D+ grade), seemingly confirming that neural pattern matching remained far behind human reading ability.
    </p>
    <p class="lang-en">
      Then came a shock few researchers anticipated: six months later Google unveiled <strong>BERT</strong>, shooting GLUE scores up to <strong>80.5</strong> (a solid B-). By the time researchers measured human performance baselines on GLUE in 2019 (around <strong>87</strong>), improved BERT variants quickly pushed past humans on the public leaderboard.
    </p>
    <p class="lang-en">
      Instead of celebrating solved AI, linguists grew suspicious. Reaching human-level scores within months echoed <strong>Clever Hans</strong> — the early-1900s Berlin horse that appeared to solve arithmetic problems until investigators noticed it was secretly reading subtle involuntary facial and posture cues from human trainers. Were these language models genuinely grasping meaning, or merely exploiting hidden statistical hints in benchmark questions?
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§1 中文完整精读</span>
      2018 年纽约大学学者 Sam Bowman 推出 9 项英语阅读理解测试集 <strong>GLUE</strong>，本想验证机器离人类理解还差很远（最初模型仅考 <strong>69.0 分 / D+</strong>）。结果短短半年后谷歌发布 <strong>BERT</strong>，分数跃升至 <strong>80.5</strong>，并在 2019 年反超约 <strong>87 分</strong>的人类基准。学界非但没有盲目乐观，反而立刻联想到“<strong>聪明汉斯</strong>”效应——那匹看似会算术的马其实只是靠偷看提问者的微表情作弊。机器的高分究竟是“读懂了语义”，还是“抓住了题库统计漏洞”？
    </div>

    <div class="glossary-chips" data-section-glossary="sec-1">
      <button type="button" class="term-chip" data-term="glue" aria-expanded="false">GLUE</button>
      <button type="button" class="term-chip" data-term="bert" aria-expanded="false">BERT</button>
      <button type="button" class="term-chip" data-term="clever-hans" aria-expanded="false">Clever Hans</button>
    </div>
    <div class="term-definition-box" data-glossary-output="sec-1" hidden></div>

    <figure class="editorial-figure">
      <img src="{uris['sec1-glue-leap-chart']}" alt="§1 GLUE Benchmark Jump Chart from 69.0 to 80.5 to 87+">
      <figcaption>Figure §1: GLUE surged past human baselines within one year of launch, raising the Clever Hans question.</figcaption>
    </figure>

    <div class="pick-strip">
      <div class="hw-passage-item">
        <p class="hw-passage-text">Sam Bowman designed GLUE expecting neural networks to fail, yet BERT jumped from 69 to 80.5 in six months and overtook humans by 2019 — raising the Clever Hans concern.</p>
        <div class="hw-passage-picks">
          <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-1">Mark &#10003; Understand</button>
          <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-1">Mark ? Question</button>
          <button type="button" class="hw-pick-btn" data-load-sec-pair="sec-1">Load Curated §1 Pair</button>
        </div>
      </div>
    </div>
    <div class="fun-fact"><strong>Interesting Fact · 趣味冷知识:</strong> When psychologist Oskar Pfungst put blinders on Clever Hans so the horse couldn't see questioners, its apparent math ability vanished instantly — inspiring AI benchmark stress tests!</div>
    <details class="recall-check"><summary>Self-Check (§1): Why did BERT overtaking humans on GLUE make linguists skeptical instead of confident?</summary><p>A leap from 69 to 87+ inside one year suggested statistical pattern exploitation (like Clever Hans reading trainer hints) rather than sudden human-level world comprehension.</p></details>
  </article>

  <!-- §2 -->
  <article id="sec-2" class="reading-section">
    <h3>§2 · Writing Their Own Rules — Why Word Order Breaks Bag-of-Words</h3>
    <p class="lang-en">
      Philosopher John Searle's famous <strong>Chinese Room</strong> thought experiment asked whether a clerk mechanically following flawless rulebooks genuinely understands a language. Modern computational linguists hit a practical obstacle first: natural human languages like English are far too ambiguous, idiomatic, and exception-ridden for programmers to ever hand-write a complete grammar rulebook in advance.
    </p>
    <p class="lang-en">
      Before 2018, neural NLP relied on static <strong>word embeddings</strong> — essentially numeric dictionaries storing which words tend to appear in similar contexts. Embeddings captured rough vocabulary similarity, yet remained completely blind to sentence structure. As NYU linguist <strong>Tal Linzen</strong> emphasized, without word order a system cannot tell <em>"a man bit the dog"</em> apart from <em>"a dog bit the man"</em>: both sentences contain the exact same bag of five words, yet reverse who acted on whom.
    </p>
    <p class="lang-en">
      The breakthrough was two-step <strong>language-model pretraining plus fine-tuning</strong>. First, train a large neural network on billions of real sentences with no task labels at all — simply asking it to predict the next or missing word. To predict accurately over vast corpora, the network had to teach itself syntactic roles, punctuation cues, and tense structure from scratch. Once OpenAI's first <strong>GPT</strong> applied that pretrained representation (scoring <strong>72.8</strong> on GLUE in June 2018) and teams <em>fine-tuned</em> it onto specific tasks, accuracy jumped sharply.
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§2 中文完整精读</span>
      哲学家 Searle 曾提出“中文屋”追问纯靠语法规则算不算理解，而工程上人类语言也复杂到根本无法手工写完所有规则。2018 年前的<strong>静态词向量</strong>就像没有语序概念的电子字典：在 Tal Linzen 的经典例子里，“人咬狗”和“狗咬人”含完全相同的 5 个词，词袋模型根本分不清主语和宾语。<strong>预训练（Pretraining）+ 微调（Fine-tuning）</strong>解决了这个盲区：先让网络读海量原文自己学会预测缺失词，迫使它无师自通学出语法结构，再迁移到下游考题。
    </div>

    <div class="glossary-chips" data-section-glossary="sec-2">
      <button type="button" class="term-chip" data-term="chinese-room" aria-expanded="false">Chinese Room</button>
      <button type="button" class="term-chip" data-term="embeddings" aria-expanded="false">Word Embeddings</button>
      <button type="button" class="term-chip" data-term="pretraining" aria-expanded="false">Pretraining &amp; Fine-Tuning</button>
    </div>
    <div class="term-definition-box" data-glossary-output="sec-2" hidden></div>

    <figure class="editorial-figure">
      <img src="{uris['sec2-word-order-syntax']}" alt="§2 Tal Linzen's Word Order Test comparing mixed bag vs syntax roles">
      <figcaption>Figure §2: Bag-of-words embeddings conflate opposite events; syntactic pretraining separates subject from object.</figcaption>
    </figure>

    <div class="pick-strip">
      <div class="hw-passage-item">
        <p class="hw-passage-text">Tal Linzen's contrast ("a man bit the dog" vs. "a dog bit the man") shows why static word dictionaries fail at sentence meaning until language-model pretraining induces grammar structure from real text.</p>
        <div class="hw-passage-picks">
          <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-2">Mark &#10003; Understand</button>
          <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-2">Mark ? Question</button>
          <button type="button" class="hw-pick-btn" data-load-sec-pair="sec-2">Load Curated §2 Pair</button>
        </div>
      </div>
    </div>
    <div class="fun-fact"><strong>Interesting Fact · 趣味冷知识:</strong> Pretraining ties directly back to your Step 1 scramble question: predicting upcoming/missing words forces any sequence model to upgrade beyond an unordered bag of words!</div>
    <details class="recall-check"><summary>Self-Check (§2): Why couldn't pre-2018 embeddings separate "man bit dog" from "dog bit man"?</summary><p>Static embeddings act like single-word lookups without positional or syntactic relationships between subject and object inside the sentence.</p></details>
  </article>

  <!-- §3 -->
  <article id="sec-3" class="reading-section">
    <h3>§3 · A Powerful Recipe — BERT, Treelike Attention &amp; Bidirectional Masking</h3>
    <p class="lang-en">
      Researchers describe <strong>BERT</strong> (<em>Bidirectional Encoder Representations from Transformers</em>) not as a single narrow solver, but as a <strong>reusable pretraining recipe</strong> — like a prebaked pie crust you download once and adapt to almost any filling with brief fine-tuning. As NLP researcher <strong>Omer Levy</strong> explained, BERT didn't invent brand-new components so much as fuse three recent breakthroughs at scale.
    </p>
    <p class="lang-en">
      First came <strong>deep unsupervised pretraining</strong>. Second came the <strong>Transformer</strong> architecture (originated by <strong>Jakob Uszkoreit</strong> and Google colleagues in 2017), which abandoned slow one-word-at-a-time left-to-right memory. Instead, stacked <em>self-attention</em> layers let every word connect directly to syntactically related words anywhere in the sentence at once — forming rich <strong>treelike patterns</strong> tying verbs (<em>bites</em>) directly to distant subjects (<em>dog</em>) and objects (<em>man</em>) while down-weighting filler tokens.
    </p>
    <p class="lang-en">
      Third, instead of only guessing the next word from left context, BERT trained on <strong>bidirectional masked-language modeling</strong>: a massive game of Mad-Libs hiding roughly 15% of middle words (for example, predicting <em>[born]</em> inside <em>"George Bush was [MASK] in Connecticut in 1946"</em>) using <strong>both left and right context simultaneously</strong>.
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§3 中文完整精读</span>
      学者 Omer Levy 总结 BERT 并非全新零件，而是三大强力技术的“通用派皮配方”：① 大规模无监督预训练；② Jakob Uszkoreit 提出的 <strong>Transformer 自注意力</strong>，不再逐字从左读到右容易遗忘，而是像叠合的语法树一样把动词直接连到句首主语和句尾宾语；③ <strong>双向完形填空（Masked LM）</strong>，把句子中间挖空（类似 Mad-Libs 填空游戏），迫使模型同时结合左右两侧语境来猜词。
    </div>

    <div class="glossary-chips" data-section-glossary="sec-3">
      <button type="button" class="term-chip" data-term="transformer" aria-expanded="false">Transformer</button>
      <button type="button" class="term-chip" data-term="treelike" aria-expanded="false">Treelike Attention</button>
      <button type="button" class="term-chip" data-term="masked-lm" aria-expanded="false">Masked LM</button>
    </div>
    <div class="term-definition-box" data-glossary-output="sec-3" hidden></div>

    <figure class="editorial-figure">
      <img src="{uris['sec3-bert-treelike-mask']}" alt="§3 BERT Treelike Attention and Bidirectional Masking">
      <figcaption>Figure §3: Stacked self-attention forms parallel syntactic bridges across a sentence, while bidirectional masking reads both sides of a blank.</figcaption>
    </figure>

    <div class="pick-strip">
      <div class="hw-passage-item">
        <p class="hw-passage-text">BERT united deep pretraining, non-sequential Transformer attention linking distant subjects and verbs like syntax trees, and two-way Mad-Libs masked prediction into one reusable recipe.</p>
        <div class="hw-passage-picks">
          <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-3">Mark &#10003; Understand</button>
          <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-3">Mark ? Question</button>
          <button type="button" class="hw-pick-btn" data-load-sec-pair="sec-3">Load Curated §3 Pair</button>
        </div>
      </div>
    </div>
    <div class="fun-fact"><strong>Interesting Fact · 趣味冷知识:</strong> All eight authors of the 2017 Transformer paper (<em>"Attention Is All You Need"</em>) later left Google to start or lead major AI labs across the industry!</div>
    <details class="recall-check"><summary>Self-Check (§3): How does Transformer attention beat strictly left-to-right sequential models?</summary><p>Every token directly attends to every other token in parallel — forming multi-layered subject-verb-object links regardless of how many words sit in between.</p></details>
  </article>

  <!-- §4 -->
  <article id="sec-4" class="reading-section">
    <h3>§4 · Refining the Recipe vs. The Deeper Scientific Puzzle</h3>
    <p class="lang-en">
      Once BERT proved the recipe worked, AI labs raced through 2019 to squeeze higher scores out of it. Meta researchers (including <strong>Myle Ott</strong>) released <strong>RoBERTa</strong> — training BERT cleanly for longer on far more text with harder masking and dropping next-sentence prediction. Others built <strong>ALBERT</strong> and larger ensembles, trading GLUE's #1 spot almost weekly.
    </p>
    <p class="lang-en">
      Yet Tal Linzen cautioned against confusing engineering tweaks with scientific understanding. Polishing hyperparameters to nudge leaderboard accuracy up by a point is like refining a pie-baking crust: it tells you more compute and bigger data improve benchmark numbers, <strong>not whether the model actually grasps language or merely gets answers right for superficial reasons</strong> (a classic trap related to Goodhart's Law).
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§4 中文完整精读</span>
      2019 年各实验室疯狂迭代“烤派配方”：比如 Meta 的 <strong>RoBERTa</strong> 加十倍语料与算力，<strong>ALBERT</strong> 压缩共享参数，排行榜第一名每周易主。但 Tal Linzen 尖锐发问：把分数从 86 卷到 88 更像是优化烘焙火候，却并未从科学上证明模型到底是在“按逻辑理解解题”，还是只是算力更猛地记住了测试套路。
    </div>

    <div class="glossary-chips" data-section-glossary="sec-4">
      <button type="button" class="term-chip" data-term="roberta" aria-expanded="false">RoBERTa / ALBERT</button>
      <button type="button" class="term-chip" data-term="linzen" aria-expanded="false">Tal Linzen's Critique</button>
    </div>
    <div class="term-definition-box" data-glossary-output="sec-4" hidden></div>

    <figure class="editorial-figure">
      <img src="{uris['sec4-recipe-vs-science']}" alt="§4 Pie-Baking Recipe Optimization vs Scientific Understanding Check">
      <figcaption>Figure §4: Scaling data and compute climbs leaderboard ranks; targeted diagnostic tests reveal whether reasoning actually holds.</figcaption>
    </figure>

    <div class="pick-strip">
      <div class="hw-passage-item">
        <p class="hw-passage-text">Tweaking BERT into RoBERTa or ALBERT refines a benchmark recipe — higher leaderboard rank proves data/compute scaling works, but only shortcut tests prove real understanding.</p>
        <div class="hw-passage-picks">
          <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-4">Mark &#10003; Understand</button>
          <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-4">Mark ? Question</button>
          <button type="button" class="hw-pick-btn" data-load-sec-pair="sec-4">Load Curated §4 Pair</button>
        </div>
      </div>
    </div>
    <div class="fun-fact"><strong>Interesting Fact · 趣味冷知识:</strong> Economist Charles Goodhart warned: <em>"When a measure becomes a target, it ceases to be a good measure"</em> — once labs target GLUE rank, models over-adapt to GLUE quirks!</div>
    <details class="recall-check"><summary>Self-Check (§4): What question separates engineering benchmarks from linguistics science?</summary><p>Not "who is #1 on GLUE?", but "does the model still succeed when accidental test phrasing clues are systematically removed?"</p></details>
  </article>

  <!-- §5 -->
  <article id="sec-5" class="reading-section">
    <h3>§5 · Clever but Not Smart — Scrubbing the <code>"not"</code> Cue Collapses BERT</h3>
    <p class="lang-en">
      Linguistic sleuths soon caught BERT red-handed playing Clever Hans. On an argument-reasoning comprehension test, untrained humans scored <strong>80</strong> and fine-tuned BERT nearly matched them at <strong>77</strong>. When researchers inspected what BERT had actually learned, they discovered a bizarre dataset quirk: simply picking candidate warrants containing the stray cue word <code>"not"</code> yielded <strong>61% accuracy alone</strong>!
    </p>
    <p class="lang-en">
      Once scientists scrubbed those spurious wording cues out of the dataset cleanly, human accuracy held steady while <strong>BERT plunged from 77 straight down to 53</strong> — virtually indistinguishable from flipping a coin (<strong>50%</strong>).
    </p>
    <p class="lang-en">
      Follow-up diagnostic tools confirmed this pattern. Tal Linzen's <strong>HANS</strong> suite created adversarial entailment examples designed to punish word-overlap heuristics. University of Washington researcher <strong>Yejin Choi</strong> pioneered <strong>adversarial filtering</strong>, systematically stripping predictable surface hints from datasets — causing neural scores to tumble wherever machines relied on shortcuts. As <strong>Anna Rogers</strong> and Sam Bowman noted when designing the tougher <strong>SuperGLUE</strong> benchmark, impressive scores reflect adaptation to a narrow fine-tuning distribution, leaving open the question at the heart of Week 12: <em>what does it truly mean to understand something?</em>
    </p>
    <div class="zh-note lang-zh">
      <span class="zh-label">§5 中文完整精读</span>
      科学侦探们果然抓到了 BERT 的“聪明汉斯”把柄！在一项论证推理测验中，人类得 <strong>80 分</strong>，BERT 拿下 <strong>77 分</strong>；但细查发现只要机械挑选包含 <code>"not"</code> 一词的选项就能蒙对 <strong>61%</strong>。把这类偶然词线索从数据集洗掉后，人类理解不受影响，而 <strong>BERT 分数直接从 77 暴跌至 53 分</strong>（相当于扔硬币盲猜）。随后的 <strong>HANS</strong> 诊断集、Yejin Choi 的<strong>对抗过滤</strong>与 Bowman 的升级版 <strong>SuperGLUE</strong> 都印证了同一件事：在窄题库刷高分 ≠ 真正理解世界。
    </div>

    <div class="glossary-chips" data-section-glossary="sec-5">
      <button type="button" class="term-chip" data-term="spurious" aria-expanded="false">Spurious Cues</button>
      <button type="button" class="term-chip" data-term="hans" aria-expanded="false">HANS</button>
      <button type="button" class="term-chip" data-term="adv-filter" aria-expanded="false">Adversarial Filtering</button>
      <button type="button" class="term-chip" data-term="superglue" aria-expanded="false">SuperGLUE</button>
    </div>
    <div class="term-definition-box" data-glossary-output="sec-5" hidden></div>

    <figure class="editorial-figure">
      <img src="{uris['clever-hans-vs-understanding']}" alt="§5 Clever Hans Effect: Scrubbing the word not drops BERT from 77 to 53">
      <figcaption>Figure §5: Scrubbing spurious wording cues dropped BERT 24 points straight down to coin-flip guessing while human comprehension held at 80.</figcaption>
    </figure>

    <div class="pick-strip">
      <div class="hw-passage-item">
        <p class="hw-passage-text">Scrubbing accidental cue words like "not" collapsed BERT from 77 down to 53 (coin-flip guessing), proving neural models exploit dataset shortcuts unless adversarially filtered.</p>
        <div class="hw-passage-picks">
          <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-5">Mark &#10003; Understand</button>
          <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-5">Mark ? Question</button>
          <button type="button" class="hw-pick-btn" data-load-sec-pair="sec-5">Load Curated §5 Pair</button>
        </div>
      </div>
    </div>
    <div class="fun-fact"><strong>Interesting Fact · 趣味冷知识:</strong> Even today's frontier LLMs still hit modern Clever Hans traps — memorizing popular coding benchmarks or guessing what pleases raters unless verified by external tools!</div>
    <details class="recall-check"><summary>Self-Check (§5): How does the 77 &rarr; 53 experiment help answer your Week 12 reflection prompt?</summary><p>Genuine understanding survives cue removal, role reversal, and unfamiliar phrasing; Clever Hans shortcut-matching collapses as soon as the surface trick disappears.</p></details>
  </article>
</section>
""".strip()


def build_part_3_modern_llms(uris: dict[str, str]) -> str:
    return f"""
<section id="part-3-modern-llms" class="doc-part">
  <span class="part-tag">Part III · Beyond Week 12</span>
  <h2>Modern LLM Foundations: How BERT Evolved Into ChatGPT, Claude &amp; Gemini</h2>

  <p class="lang-en">
    Every mechanism you just read in <em>Quanta Magazine</em> (§1–§5) is the direct ancestor of today's Large Language Models. Scaling Transformer attention and next-token prediction from millions to trillions of parameters turns text completion into general reasoning assistants across five stages:
  </p>
  <p class="zh-note lang-zh">
    <span class="zh-label">从第 12 周直通现代大模型</span>
    <em>Quanta</em> 原文里的分词、词向量、Transformer 自注意力与预训练配方，经过参数和数据规模放大千倍，就演变成今天的 ChatGPT、Claude 和 Gemini：
  </p>

  <figure class="editorial-figure">
    <img src="{uris['llm-foundation-pipeline']}" alt="Modern LLM 5-Stage Foundation Pipeline">
    <figcaption>Figure 7: Five stages from raw text to helpful assistants — BPE Tokenization &rarr; Embeddings &rarr; Self-Attention &rarr; Pretraining &rarr; SFT + RLHF.</figcaption>
  </figure>

  <h3>1. Tokenization (BPE) &amp; Vector Embeddings</h3>
  <p class="lang-en">
    LLMs never read raw characters; <strong>Byte-Pair Encoding (BPE)</strong> slices text into frequent subword integer IDs (<code>"strawberry" &rarr; ["str", "aw", "berry"]</code>) to handle English,中文, code, and typos compactly. Each token ID then fetches a dense coordinate vector capturing conceptual geometry (<code>king - man + woman &approx; queen</code>).
  </p>
  <p class="zh-note lang-zh">
    大模型看不见单个字母，而是先把文本切成 <strong>BPE 高频子词编号</strong>（比如 <code>"strawberry"</code> 切成 <code>["str", "aw", "berry"]</code>），这就是为何它有时数不清单词里几个 r；随后每个编号变成高维语义向量坐标。
  </p>
  <figure class="editorial-figure">
    <img src="{uris['llm-tokenization-geometry']}" alt="BPE Subword Slicing and Embedding Geometry">
    <figcaption>Figure 8: Subword BPE chunks balance vocabulary compactness while embeddings place related ideas along geometric directions.</figcaption>
  </figure>

  <details class="inline-lab">
    <summary>Offline Micro-Lab · Test BPE Subword Tokenization (<code>"strawberry"</code>)</summary>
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

  <h3>2. Self-Attention (<code>Q · K / &radic;d &rarr; V</code>) &amp; Encoder vs. Decoder</h3>
  <p class="lang-en">
    Each word broadcasts a <strong>Query (Q)</strong> asking who modifies it, advertises a <strong>Key (K)</strong> index tag, and blends matching <strong>Values (V)</strong>. While <strong>Encoders (BERT)</strong> read left &harr; right around <code>[MASK]</code> blanks for reading benchmarks, <strong>Decoders (GPT / Claude / Gemini)</strong> mask future tokens on the right so they generate essays, code, and reasoning step-by-step left &rarr; right.
  </p>
  <figure class="editorial-figure">
    <img src="{uris['encoder-vs-decoder']}" alt="Encoder BERT vs Decoder GPT/Claude/Gemini">
    <figcaption>Figure 9: Bidirectional Encoders vs. Causal Left-to-Right Decoders.</figcaption>
  </figure>
  <figure class="editorial-figure">
    <img src="{uris['scramble-to-attention']}" alt="Evolution from Random Scramble to Markov to Self-Attention">
    <figcaption>Figure 10: From 0-memory Word Scramble &rarr; Markov transitions &rarr; Transformer Self-Attention.</figcaption>
  </figure>

  <details class="inline-lab">
    <summary>Offline Micro-Lab · Flip Word Order (<code>"a man bit the dog"</code> vs. <code>"a dog bit the man"</code>)</summary>
    <div class="lab-body">
      <div class="glossary-chips">
        <button type="button" class="hw-chip" data-attn-sentence="a man bit the dog" aria-pressed="true">"a man bit the dog"</button>
        <button type="button" class="hw-chip" data-attn-sentence="a dog bit the man" aria-pressed="false">"a dog bit the man"</button>
      </div>
      <div id="lab-attn-bars"></div>
      <div id="lab-attn-note" style="font-size:0.84rem; color:var(--ink-muted); margin-top:6px;"></div>
    </div>
  </details>

  <h3>3. Pretraining &rarr; SFT &rarr; RLHF &amp; Why Hallucinations Happen</h3>
  <p class="lang-en">
    <strong>Phase 1 (Pretraining)</strong> absorbs raw internet knowledge via next-token guessing. <strong>Phase 2 (Supervised Fine-Tuning / SFT)</strong> teaches Q&amp;A formatting. <strong>Phase 3 (RLHF / DPO)</strong> aligns helpfulness and honesty. Because the core engine still optimizes <em>plausible fluency</em> over verified truth, LLMs hallucinate unless grounded by external search or code execution — the direct modern echo of Clever Hans!
  </p>
  <p class="zh-note lang-zh">
    现代对话大模型经历<strong>预训练 &rarr; 监督微调（SFT）&rarr; 人类偏好对齐（RLHF）</strong>三步，但底层依然在“猜下一个最像真的词”，不接搜索或代码验证就可能产生自信的幻觉，这也正是“聪明汉斯”效应在现代 AI 中的延续。
  </p>
  <figure class="editorial-figure">
    <img src="{uris['llm-training-alignment']}" alt="3-Phase LLM Training and Grounding Shield">
    <figcaption>Figure 11: Tool grounding checks fluent generation against real files, calculators, or search.</figcaption>
  </figure>

  <details class="inline-lab">
    <summary>Offline Micro-Lab · Scrub the Clever Hans <code>"not"</code> Cue Live (<code>77% &rarr; 53%</code>)</summary>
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
  <h2>p5.js Text Sketches &amp; Teachable Machine (<code>ml5.js</code>)</h2>
  <p class="lang-en">
    Notice how clean <code>p5.js 2.x</code> handles asynchronous setup: use <code>async function setup()</code> with <code>await loadStrings(...)</code> or <code>await ml5.imageClassifier(modelURL + "model.json")</code> instead of legacy <code>preload()</code>.
  </p>
  <div class="table-wrap">
    <table>
      <thead><tr><th>Sketch / Video</th><th>Core Technique</th><th>Direct Class Link</th></tr></thead>
      <tbody>
        <tr><td><strong>Display Strings</strong></td><td>Substrings, <code>indexOf()</code>, character loops</td><td><a href="https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z" target="_blank" rel="noopener noreferrer"><code>Bx95ZWp2z</code> &#8599;</a></td></tr>
        <tr><td><strong>Random Word Scramble</strong></td><td>Tokenize + random bag picks (Step 1 target)</td><td><a href="https://editor.p5js.org/icm4.0/sketches/cgHx2OeKd" target="_blank" rel="noopener noreferrer"><code>cgHx2OeKd</code> &#8599;</a></td></tr>
        <tr><td><strong>Count Words</strong></td><td><code>splitTokens()</code> + regex punctuation strip</td><td><a href="https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU" target="_blank" rel="noopener noreferrer"><code>-mE9aOLiU</code> &#8599;</a></td></tr>
        <tr><td><strong>Word Chain (Markov)</strong></td><td>Track real adjacent followers per token</td><td><a href="https://editor.p5js.org/icm4.0/sketches/gqA1THrae" target="_blank" rel="noopener noreferrer"><code>gqA1THrae</code> &#8599;</a></td></tr>
        <tr><td><strong>Teachable Machine + ml5</strong></td><td>Train image classes &rarr; <code>classifyStart(video)</code></td><td><a href="https://www.youtube.com/watch?v=kwcillcWOg0" target="_blank" rel="noopener noreferrer">YouTube Lesson &#8599;</a> · <a href="{LIVE_BASE}/studio.html">Interactive Studio</a></td></tr>
      </tbody>
    </table>
  </div>

  <figure class="editorial-figure">
    <img src="{uris['p5-async-and-ml5-pipeline']}" alt="p5.js 2.x and ml5.js 1.x Async Classifier Workflow">
    <figcaption>Figure 12: Teachable Machine exports <code>model.json</code> &rarr; loaded once in <code>async setup()</code> via <code>await ml5.imageClassifier()</code>.</figcaption>
  </figure>
</section>
""".strip()


def build_part_5_homework(uris: dict[str, str]) -> str:
    return f"""
<section id="part-5-homework-notes" class="doc-part">
  <span class="part-tag">Part V · Homework Organizer &amp; Wiki Exporter</span>
  <h2>Assemble &amp; Export Your Week 12 Post</h2>
  <p class="lang-en">
    Any <strong>Mark &#10003;</strong> or <strong>Mark ?</strong> you clicked in the Main Reading above already syncs here automatically. Click <strong>Auto-Fill Concise Draft</strong> if you want a clean starting template to personalize before copying into Google Docs, Notion, or the course Wiki.
  </p>

  <figure class="editorial-figure">
    <img src="{uris['week12-homework-flow']}" alt="5-Step Week 12 Homework Roadmap">
    <figcaption>Figure 13: All 5 homework steps assembled into a single clean blog post and Wiki entry.</figcaption>
  </figure>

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
</section>
""".strip()


def build_part_6_manifest(uris: dict[str, str]) -> str:
    return f"""
<section id="part-6-manifest" class="doc-part">
  <span class="part-tag">Part VI · Sealed SOTA File Manifest</span>
  <h2>Verified Deliverables &amp; Open-Source Stack</h2>
  <p class="lang-en">
    Machine-sealed SHA-256 metadata for this file and every companion format lives in <a href="{LIVE_BASE}/MANIFEST.json"><code>MANIFEST.json</code></a> (`week12.master-manifest.v1`).
  </p>

  <figure class="editorial-figure">
    <img src="{uris['reading-manifest-map']}" alt="Week 12 4-Stage Reading Workflow">
    <figcaption>Figure 14: Structure &rarr; Focused Reading &rarr; Interactive Code &rarr; Obsidian / Anki FSRS-6 Retention.</figcaption>
  </figure>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Artifact</th><th>Format / Tooling</th><th>Live Endpoint</th></tr></thead>
      <tbody>
        <tr><td><strong>Single-HTML Source of Truth</strong></td><td>Self-contained HTML (14 SVGs, 4 corpora)</td><td><a href="{LIVE_BASE}/week12-studio.html"><code>week12-studio.html</code></a></td></tr>
        <tr><td><strong>Sealed JSON Manifest</strong></td><td>Deterministic SHA-256 inventory</td><td><a href="{LIVE_BASE}/MANIFEST.json"><code>MANIFEST.json</code></a></td></tr>
        <tr><td><strong>Zensical Portal</strong></td><td><code>Zensical 0.1.4</code> (MIT) multi-page + search</td><td><a href="{LIVE_BASE}/">{LIVE_BASE}/</a></td></tr>
        <tr><td><strong>Readest EPUB3 Book</strong></td><td><code>Pandoc 3.14</code> &rarr; Readest TTS &amp; highlights</td><td><a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub"><code>week12-modern-llm-guide.epub</code></a></td></tr>
        <tr><td><strong>Typst Print/iPad PDF</strong></td><td><code>Typst 0.15.1</code> + CeTZ vector figure</td><td><a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf"><code>week12-modern-llm-handout.pdf</code></a></td></tr>
        <tr><td><strong>Anki FSRS-6 Deck</strong></td><td><code>genanki</code> + <code>py-fsrs</code> (24 cards)</td><td><a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg"><code>week12-modern-llm-cards.apkg</code></a></td></tr>
        <tr><td><strong>Webcam + Canvas Studio</strong></td><td><code>p5.js 2.3.4</code> + <code>ml5.js 1.4.0</code></td><td><a href="{LIVE_BASE}/studio.html"><code>studio.html</code></a></td></tr>
      </tbody>
    </table>
  </div>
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
      ["Coin Flip", res.randomBaseline, "#787d87"],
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
  <title>Week 12 Manifest — Homework Reading &amp; Modern LLMs (Homework-Mimi-04)</title>
  <style>
{css}
  </style>
</head>
<body>
  <a class="skip-link" href="#part-2-main-reading">Skip to Main Homework Reading</a>

  <header class="masthead">
    <div class="masthead-inner">
      <span class="masthead-title">WEEK 12 · MANIFEST</span>
      <div class="lang-switch" role="group" aria-label="Language toggle">
        <button type="button" class="lang-btn" data-lang-btn="en" aria-pressed="false">EN</button>
        <button type="button" class="lang-btn" data-lang-btn="zh" aria-pressed="false">中文</button>
        <button type="button" class="lang-btn" data-lang-btn="both" aria-pressed="true">EN+中文</button>
      </div>
    </div>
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
    html_doc = html_doc.replace("(`week12.master-manifest.v1`)", "(<code>week12.master-manifest.v1</code>)")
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
                "V. Homework Notes & Export",
                "VI. Sealed File Manifest",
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
