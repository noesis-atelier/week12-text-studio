"""Deterministically build week12-studio.html (Single-HTML SSOT) and seal MANIFEST.json."""

from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
LIVE_BASE = "https://noesis-atelier.github.io/week12-text-studio"

DIAGRAM_FILES = (
    ("week12-big-idea", "Week 12 Core Synthesis Map", "overview", "diagrams/week12-big-idea.svg"),
    ("week12-homework-flow", "5-Step Homework Roadmap", "overview", "diagrams/week12-homework-flow.svg"),
    ("reading-manifest-map", "4-Stage Reading Workflow", "overview", "diagrams/reading-manifest-map.svg"),
    ("sec1-glue-leap-chart", "§1 GLUE Benchmark Jump (69 -> 80.5 -> 87+)", "reading", "diagrams/sec1-glue-leap-chart.svg"),
    ("sec2-word-order-syntax", "§2 Tal Linzen's Word-Order Test", "reading", "diagrams/sec2-word-order-syntax.svg"),
    ("sec3-bert-treelike-mask", "§3 Treelike Attention + Both-Ways Masking", "reading", "diagrams/sec3-bert-treelike-mask.svg"),
    ("sec4-recipe-vs-science", "§4 Pie-Baking Recipe vs. Science Check", "reading", "diagrams/sec4-recipe-vs-science.svg"),
    ("clever-hans-vs-understanding", "§5 Clever Hans Effect (77 -> 53)", "reading", "diagrams/clever-hans-vs-understanding.svg"),
    ("llm-foundation-pipeline", "Modern LLM 5-Stage Pipeline", "llm", "diagrams/llm-foundation-pipeline.svg"),
    ("llm-tokenization-geometry", "BPE Subwords & Semantic Vector Geometry", "llm", "diagrams/llm-tokenization-geometry.svg"),
    ("encoder-vs-decoder", "Encoder (BERT) vs. Decoder (GPT / Claude / Gemini)", "llm", "diagrams/encoder-vs-decoder.svg"),
    ("scramble-to-attention", "Evolution: Word Scramble -> Markov -> Self-Attention", "llm", "diagrams/scramble-to-attention.svg"),
    ("llm-training-alignment", "Pretraining -> SFT -> RLHF & Hallucination Shield", "llm", "diagrams/llm-training-alignment.svg"),
    ("p5-async-and-ml5-pipeline", "p5.js 2.x + ml5.js 1.x Async Image Classifier Flow", "homework", "diagrams/p5-async-and-ml5-pipeline.svg"),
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
  --surface-3: #1f242c;
  --border: #262b33;
  --border-strong: #353c47;
  --ink: #eceae4;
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
  line-height: 1.65;
  -webkit-text-size-adjust: 100%;
  scroll-behavior: smooth;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  min-height: 100vh;
  padding-bottom: 84px;
}

a { color: var(--blue); text-decoration: underline; text-underline-offset: 3px; overflow-wrap: anywhere; }
a:hover { color: var(--accent); }
code {
  font-family: var(--font-mono);
  font-size: 0.88em;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 5px;
  padding: 1px 6px;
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
  background: var(--accent); color: #091210; padding: 8px 14px; border-radius: 8px; font-weight: 700;
}

/* Sticky Topbar */
.ssot-topbar {
  position: sticky; top: 0; z-index: 40;
  background: rgba(17, 18, 20, 0.94);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}

.ssot-topbar-inner {
  max-width: 1200px; margin: 0 auto; padding: 0 20px; height: 58px;
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
}

.topbar-brand {
  display: flex; align-items: center; gap: 10px; flex-shrink: 0;
  font-weight: 700; font-size: 0.94rem; letter-spacing: -0.01em; color: var(--ink);
}

.week-badge {
  font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700;
  padding: 3px 8px; border-radius: 999px;
  background: var(--accent-bg); color: var(--accent); border: 1px solid rgba(95, 184, 166, 0.4);
  letter-spacing: 0.05em;
}

.view-tabs {
  display: flex; align-items: center; gap: 4px; overflow-x: auto; scrollbar-width: none;
}
.view-tabs::-webkit-scrollbar { display: none; }

.view-tab {
  appearance: none; background: transparent; color: var(--ink-muted);
  border: 1px solid transparent; border-radius: 8px;
  padding: 7px 11px; font-size: 0.84rem; font-weight: 600; cursor: pointer;
  white-space: nowrap; transition: background 0.15s, color 0.15s, border-color 0.15s;
}
.view-tab:hover { color: var(--ink); background: var(--surface-2); }
.view-tab[aria-selected="true"] {
  background: var(--accent-bg); color: var(--accent); border-color: rgba(95, 184, 166, 0.45);
}

.topbar-right {
  display: flex; align-items: center; gap: 8px; flex-shrink: 0;
}

.lang-switch {
  display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 2px;
}
.lang-btn {
  appearance: none; background: transparent; border: none; color: var(--ink-muted);
  font-size: 0.76rem; font-weight: 600; padding: 4px 8px; border-radius: 6px; cursor: pointer;
}
.lang-btn[aria-pressed="true"] {
  background: var(--blue-bg); color: var(--blue);
}

.progress-pill {
  font-family: var(--font-mono); font-size: 0.74rem; font-weight: 700;
  padding: 4px 10px; border-radius: 999px;
  background: var(--surface-2); border: 1px solid var(--border); color: var(--ink-muted);
  white-space: nowrap;
}
.progress-pill.is-complete {
  background: var(--accent-bg); color: var(--accent); border-color: rgba(95, 184, 166, 0.5);
}

/* Main Shell */
.workspace-shell {
  max-width: 1120px; margin: 0 auto; padding: 28px 20px 48px;
}

.overview-hero {
  background: linear-gradient(180deg, var(--surface) 0%, #131519 100%);
  border: 1px solid var(--border); border-radius: 14px; padding: 28px; margin-bottom: 24px;
}
.eyebrow {
  display: inline-block; font-family: var(--font-mono); font-size: 0.75rem;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); margin-bottom: 8px;
}
h1 { margin: 0 0 10px; font-family: var(--font-serif); font-size: clamp(1.7rem, 3vw, 2.3rem); line-height: 1.18; font-weight: 600; }
h2 { margin: 0 0 10px; font-size: 1.25rem; letter-spacing: -0.01em; color: var(--ink); }
h3 { margin: 0 0 8px; font-size: 1.08rem; color: var(--ink); }
.lead { margin: 0 0 18px; color: var(--ink-muted); max-width: 74ch; font-size: 1rem; }
.muted { color: var(--ink-muted); font-size: 0.94rem; }

.btn-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
.btn {
  appearance: none; display: inline-flex; align-items: center; gap: 6px;
  background: var(--surface-2); color: var(--ink); border: 1px solid var(--border-strong);
  border-radius: 9px; padding: 9px 15px; font-size: 0.88rem; font-weight: 600;
  cursor: pointer; text-decoration: none; transition: border-color 0.15s, background 0.15s;
}
.btn:hover { background: var(--surface-3); border-color: var(--accent); color: var(--ink); }
.btn-primary {
  background: var(--accent); color: #091311; border-color: var(--accent);
}
.btn-primary:hover { background: #72cbb9; border-color: #72cbb9; color: #091311; }
.btn-sm { padding: 6px 11px; font-size: 0.82rem; }
.btn:disabled { opacity: 0.45; cursor: not-allowed; }

.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; margin-bottom: 22px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-bottom: 22px; }

.card, .hw-step-card, .lab-card {
  min-width: 0;
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  padding: 20px; margin-bottom: 20px;
}
.grid-2 > *, .grid-3 > * { min-width: 0; }
.hw-step-card.is-done { border-color: rgba(95, 184, 166, 0.5); }

.editorial-figure, .concept-figure {
  margin: 16px 0; background: #111214; border: 1px solid var(--border); border-radius: 10px; padding: 12px;
}
.editorial-figure img, .concept-figure img {
  display: block; width: 100%; height: auto; border-radius: 6px;
}
.editorial-figure figcaption, .concept-figure figcaption {
  margin-top: 10px; font-size: 0.84rem; color: var(--ink-muted); line-height: 1.5;
}

.bilingual-card {
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px; padding: 15px 16px;
}
.bilingual-card.is-zh { border-left: 3px solid var(--blue); }
.bilingual-card.is-en { border-left: 3px solid var(--accent); }
.card-tag {
  font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; text-transform: uppercase;
  letter-spacing: 0.06em; color: var(--ink-muted); margin-bottom: 6px; display: block;
}

.fun-fact {
  background: var(--amber-bg); border: 1px solid rgba(217, 164, 91, 0.35); border-radius: 10px;
  padding: 13px 16px; margin: 14px 0; font-size: 0.92rem;
}
.fun-fact strong { color: var(--amber); }

.recall-check {
  margin-top: 14px; background: var(--surface-2); border: 1px solid var(--border);
  border-radius: 10px; padding: 12px 15px;
}
.recall-check summary {
  cursor: pointer; font-weight: 600; color: var(--accent); font-size: 0.92rem;
}
.recall-check p { margin: 10px 0 0; color: var(--ink-muted); font-size: 0.91rem; }

/* Manifest & Tables */
.table-wrap { width: 100%; max-width: 100%; overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; background: var(--surface); }
.bilingual-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; margin: 14px 0;
}
table { width: 100%; border-collapse: collapse; font-size: 0.87rem; text-align: left; }
th, td { padding: 10px 14px; border-bottom: 1px solid var(--border); vertical-align: top; }
th { background: var(--surface-2); color: var(--ink); font-weight: 600; white-space: nowrap; }
tr:last-child td { border-bottom: none; }

/* Reading Helper Stepper & Glossary */
.hw-helper-head {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 12px;
}
.hw-helper-label {
  font-family: var(--font-mono); font-size: 0.76rem; color: var(--accent); font-weight: 700; letter-spacing: 0.07em;
}
.hw-helper-nav { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.hw-chip-row, .glossary-chips { display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0 14px; }
.hw-chip, .term-chip, .hw-pick-btn {
  appearance: none; background: var(--surface-2); color: var(--ink-muted);
  border: 1px solid var(--border-strong); border-radius: 999px;
  padding: 6px 12px; font-size: 0.82rem; font-weight: 600; cursor: pointer;
}
.hw-chip:hover, .term-chip:hover, .hw-pick-btn:hover { color: var(--ink); border-color: var(--accent); }
.hw-chip[aria-pressed="true"], .term-chip[aria-expanded="true"] {
  background: var(--accent-bg); color: var(--accent); border-color: var(--accent);
}
.term-definition-box {
  background: var(--blue-bg); border: 1px solid rgba(122, 167, 217, 0.4); border-radius: 9px;
  padding: 11px 14px; margin-bottom: 14px; font-size: 0.9rem; color: var(--ink);
}
.hw-passage-list { display: flex; flex-direction: column; gap: 10px; margin: 14px 0; }
.hw-passage-item {
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px; padding: 13px 15px;
  display: flex; flex-direction: column; gap: 8px;
}
.hw-passage-text { margin: 0; font-size: 0.95rem; line-height: 1.62; color: var(--ink); }
.hw-passage-picks { display: flex; flex-wrap: wrap; gap: 8px; }
.hw-helper-actions { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-top: 12px; }

/* Interactive Lab Controls */
.lab-controls { display: flex; flex-wrap: wrap; gap: 12px; align-items: end; margin: 12px 0; }
.lab-field { display: flex; flex-direction: column; gap: 5px; font-size: 0.82rem; color: var(--ink-muted); min-width: 140px; }
select, input[type="text"], input[type="url"], input[type="number"], textarea {
  width: 100%; background: var(--bg); color: var(--ink); border: 1px solid var(--border-strong);
  border-radius: 8px; padding: 9px 11px; font-family: inherit; font-size: 0.92rem;
}
textarea { font-family: var(--font-sans); line-height: 1.55; resize: vertical; }
select:focus, input:focus, textarea:focus { outline: 2px solid var(--accent); border-color: var(--accent); }
.mono-out {
  font-family: var(--font-mono); font-size: 0.86rem; background: var(--bg);
  border: 1px solid var(--border); border-radius: 9px; padding: 13px; line-height: 1.55; white-space: pre-wrap;
}
.token-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 12px 0; }
.token-chip {
  display: inline-flex; flex-direction: column; align-items: center; gap: 2px;
  background: var(--surface-2); border: 1px solid var(--accent); border-radius: 8px; padding: 6px 10px;
}
.token-chip strong { font-family: var(--font-mono); font-size: 0.92rem; color: var(--accent); }
.token-chip span { font-family: var(--font-mono); font-size: 0.72rem; color: var(--ink-muted); }

.bar-row { display: grid; grid-template-columns: 165px 1fr 56px; align-items: center; gap: 10px; margin: 8px 0; font-size: 0.86rem; }
.bar-track { height: 14px; background: var(--bg); border: 1px solid var(--border); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; transition: width 0.15s ease; }

/* Homework Form & Swatches */
.hw-progress-shell {
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 16px 20px; margin-bottom: 20px;
}
.hw-progress-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.hw-progress-track { height: 10px; background: var(--bg); border: 1px solid var(--border); border-radius: 999px; overflow: hidden; }
.hw-progress-fill { height: 100%; width: 0%; background: var(--accent); transition: width 0.2s ease; }
.hw-step-head { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 10px; }
.hw-step-badge {
  font-family: var(--font-mono); font-size: 0.75rem; font-weight: 700; padding: 4px 10px;
  border-radius: 999px; background: var(--surface-2); color: var(--ink-muted); border: 1px solid var(--border); white-space: nowrap;
}
.hw-step-badge.is-done { background: var(--accent-bg); color: var(--accent); border-color: rgba(95, 184, 166, 0.5); }
.notes-grid, .project-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 12px 0; }
.note-box label, .project-grid label { display: block; font-size: 0.85rem; font-weight: 600; color: var(--ink); }
.note-box textarea, .project-grid input { margin-top: 6px; }
.hw-check-row { display: flex; align-items: flex-start; gap: 10px; margin-top: 14px; font-size: 0.92rem; cursor: pointer; }
.hw-check-row input { width: auto; margin-top: 4px; }
.hw-swatches { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.hw-swatch-chip {
  display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px; border-radius: 999px;
  background: var(--surface-2); border: 1px solid var(--border); font-family: var(--font-mono); font-size: 0.78rem;
}
.hw-swatch-dot { width: 12px; height: 12px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.25); }
.hw-wiki-box {
  font-family: var(--font-mono); font-size: 0.84rem; background: var(--bg); border: 1px solid var(--border-strong);
  border-radius: 8px; padding: 10px 12px; margin: 8px 0 14px; overflow-x: auto; color: var(--accent);
}
.export-status { font-size: 0.86rem; color: var(--accent); font-weight: 600; }

/* Mobile Bottom Nav */
.mobile-bottom-nav {
  display: none;
}

@media (max-width: 860px) {
  .ssot-topbar-inner { padding: 8px 12px; gap: 8px; }
  .topbar-brand > span:not(.week-badge) { display: none; }
  #ssot-top-progress { display: none; }
  .workspace-shell { padding: 18px 12px 44px; }
  .overview-hero, .card, .hw-step-card, .lab-card { padding: 16px 14px; }
  .view-tabs { display: none; }
  .grid-2, .grid-3, .notes-grid, .project-grid { grid-template-columns: 1fr; }
  .bar-row { grid-template-columns: 108px 1fr 44px; }
  .mobile-bottom-nav {
    display: grid; grid-template-columns: repeat(5, 1fr);
    position: fixed; left: 0; right: 0; bottom: 0; z-index: 45;
    background: rgba(17, 18, 20, 0.96); backdrop-filter: blur(12px);
    border-top: 1px solid var(--border); padding: 6px 4px calc(6px + env(safe-area-inset-bottom));
  }
  .mobile-tab-btn {
    appearance: none; background: transparent; border: none; color: var(--ink-muted);
    font-size: 0.72rem; font-weight: 600; padding: 7px 2px; border-radius: 8px; cursor: pointer;
  }
  .mobile-tab-btn[aria-selected="true"] { background: var(--accent-bg); color: var(--accent); }
}
""".strip()


def build_diagram_uris() -> dict[str, str]:
    uris: dict[str, str] = {}
    for key, _caption, _view, rel_path in DIAGRAM_FILES:
        uris[key] = encode_svg_data_uri(ROOT_DIR / rel_path)
    return uris


def build_corpora_json() -> str:
    data: dict[str, str] = {}
    for name in CORPORA_NAMES:
        data[name] = (ROOT_DIR / "corpora" / f"{name}.txt").read_text(encoding="utf-8")
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build_view_1_overview(uris: dict[str, str]) -> str:
    return f"""
<section id="view-overview" data-studio-view="overview" role="tabpanel" aria-labelledby="tab-btn-overview">
  <div class="overview-hero">
    <span class="eyebrow">NYU ITP ICM · WEEK 12 · SINGLE-HTML SOURCE OF TRUTH</span>
    <h1>Week 12 Studio &amp; Clean Sealed Manifest</h1>
    <p class="lead lang-en">
      <strong>One calm, zero-dependency HTML file (<code>week12-studio.html</code>)</strong> combining everything you need for Week 12 (<code>Homework-Mimi-04</code>): the bilingual <strong>§1–§5 Quanta Reading Helper</strong>, <strong>Modern LLM Foundations</strong>, interactive offline labs (<strong>Scramble, Markov, BPE, Q·K Attention, Clever Hans</strong>), and your <strong>5-Step Homework &amp; Wiki Exporter</strong>. Works identically online, on iPad/iPhone, and over AirDrop.
    </p>
    <p class="lead lang-zh">
      <strong>单一零依赖 HTML 权威源（<code>week12-studio.html</code>）：</strong> 把本周作业所需的全部内容收口进这一份文件——<strong>§1–§5 中英双语精读导览</strong>、<strong>现代大模型（LLM）通俗原理</strong>、<strong>离线交互实验台（随机词/马尔可夫/BPE分词/自注意力/聪明汉斯滑块）</strong>以及<strong>五步作业一键导出工具</strong>。联网、离线或隔空投送打开体验完全一致。
    </p>
    <div class="btn-row">
      <button type="button" class="btn btn-primary" data-jump-view="reading">1. Start §1–§5 Reading Helper &rarr;</button>
      <button type="button" class="btn" data-jump-view="llm">2. Modern LLM Guide &rarr;</button>
      <button type="button" class="btn" data-jump-view="lab">3. Open Interactive Lab &rarr;</button>
      <button type="button" class="btn" data-jump-view="homework">4. Auto-Fill &amp; Export Homework &rarr;</button>
    </div>
  </div>

  <div class="grid-2">
    <figure class="editorial-figure">
      <img src="{uris['week12-big-idea']}" alt="Week 12 Core Question Map: Breaking Text Apart vs Understanding Meaning">
      <figcaption><strong>Big Idea:</strong> Random Shuffle (0 memory) &rarr; Markov Pairs &rarr; Transformer Attention (syntax links) vs. Clever Hans surface cues.</figcaption>
    </figure>
    <figure class="editorial-figure">
      <img src="{uris['week12-homework-flow']}" alt="5-Step Week 12 Homework Roadmap">
      <figcaption><strong>5-Step Homework Flow (~40 min):</strong> Theory &rarr; Read &amp; 1&#10003;/1? &rarr; ml5 Video &rarr; Worksheet &amp; Seeds &rarr; Wiki Link.</figcaption>
    </figure>
  </div>

  <figure class="editorial-figure">
    <img src="{uris['reading-manifest-map']}" alt="4-Stage Reading Workflow">
    <figcaption><strong>Calm Study Flow:</strong> Structure first &rarr; Focused Reading &rarr; Active Recall Lab &rarr; Clean Homework Export.</figcaption>
  </figure>

  <div class="card">
    <h2>Clean Finalized Manifest (<code>week12.master-manifest.v1</code>)</h2>
    <p class="muted lang-en">Every companion SOTA artifact is tracked cleanly alongside this single HTML source of truth inside <a href="./MANIFEST.json"><code>MANIFEST.json</code></a>.</p>
    <p class="muted lang-zh">所有官方开源工具生成的配套成果（电子书、打印讲义、Anki 记忆卡与多页知识库）均已统一校验登记于 <a href="./MANIFEST.json"><code>MANIFEST.json</code></a>。</p>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Artifact / Platform</th><th>Best Use Case</th><th>Live HTTPS Endpoint</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Single-HTML SSOT (This File)</strong><br><code>week12-studio.html</code></td>
            <td>Zero-dependency all-in-one studio (14 SVGs, 4 corpora, bilingual reading, 4 labs, homework exporter) — AirDrop &amp; HTTPS</td>
            <td><a href="{LIVE_BASE}/week12-studio.html">{LIVE_BASE}/week12-studio.html</a></td>
          </tr>
          <tr>
            <td><strong>Clean Sealed Manifest</strong><br><code>MANIFEST.json</code></td>
            <td>Machine-verified SHA-256 catalog linking all deliverables, SVGs, corpora &amp; SOTA tool versions</td>
            <td><a href="{LIVE_BASE}/MANIFEST.json">{LIVE_BASE}/MANIFEST.json</a></td>
          </tr>
          <tr>
            <td><strong>Zensical SOTA Portal</strong><br><code>index.html</code> (multi-page)</td>
            <td>Calm 1-page-per-chapter site with search bar, Mermaid Understand-Anything graph &amp; PWA install</td>
            <td><a href="{LIVE_BASE}/">{LIVE_BASE}/</a></td>
          </tr>
          <tr>
            <td><strong>Readest EPUB3 Book</strong><br><code>week12-modern-llm-guide.epub</code></td>
            <td>Open in <strong>Readest</strong> (Mac / iPad / iPhone) for TTS read-aloud, highlights &amp; all 14 embedded diagrams</td>
            <td><a href="{LIVE_BASE}/downloads/week12-modern-llm-guide.epub">Download EPUB3</a></td>
          </tr>
          <tr>
            <td><strong>Typst Print / iPad PDF</strong><br><code>week12-modern-llm-handout.pdf</code></td>
            <td>Printable A4/Letter &amp; Apple Pencil handout with CeTZ architecture visual &amp; bilingual key</td>
            <td><a href="{LIVE_BASE}/downloads/week12-modern-llm-handout.pdf">Download PDF</a></td>
          </tr>
          <tr>
            <td><strong>Anki FSRS-6 Deck</strong><br><code>week12-modern-llm-cards.apkg</code></td>
            <td>24 active-recall &amp; cloze flashcards covering <em>Quanta</em>, BPE <code>"strawberry"</code>, Q/K/V, RLHF &amp; ml5.js</td>
            <td><a href="{LIVE_BASE}/downloads/week12-modern-llm-cards.apkg">Download .apkg</a></td>
          </tr>
          <tr>
            <td><strong>p5.js + ml5.js Live Studio</strong><br><code>studio.html</code></td>
            <td>Full canvas webcam <code>ml5.imageClassifier</code> sandbox + Tab 5 Modern LLM Lab</td>
            <td><a href="{LIVE_BASE}/studio.html">{LIVE_BASE}/studio.html</a></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
""".strip()


def build_view_2_reading(uris: dict[str, str]) -> str:
    return f"""
<section id="view-reading" data-studio-view="reading" role="tabpanel" aria-labelledby="tab-btn-reading" hidden>
  <div class="card">
    <div class="hw-helper-head">
      <span class="hw-helper-label">§1–§5 BILINGUAL GUIDED READING HELPER (EN + 中文)</span>
      <div class="hw-helper-nav">
        <span id="hw-helper-progress" class="progress-pill">Section 1 of 5 · Introduction</span>
        <button type="button" id="hw-helper-prev" class="btn btn-sm" disabled>&larr; Prev</button>
        <button type="button" id="hw-helper-next" class="btn btn-sm">Next &rarr;</button>
      </div>
    </div>
    <p class="muted lang-en">Step calmly through the 5 sections of <em>Machines Beat Humans on a Reading Test. But Do They Understand?</em> Click <strong>&#10003; Understand</strong> or <strong>? Question</strong> on any key insight to send it directly into Step 2 of your Homework Exporter.</p>
    <p class="muted lang-zh">按 §1–§5 五章顺序阅读《机器超越人类阅读测试分数，但它们真的“懂”吗？》。点击任意要点下的 <strong>&#10003; Understand</strong> 或 <strong>? Question</strong>，即可一键同步至第五步作业表单。</p>

    <div class="hw-chip-row" role="group" aria-label="Reading sections (§1 to §5)">
      <button type="button" class="hw-chip" data-helper-sec-btn="sec-1" aria-pressed="true">§1 GLUE Leap</button>
      <button type="button" class="hw-chip" data-helper-sec-btn="sec-2" aria-pressed="false">§2 Word Order</button>
      <button type="button" class="hw-chip" data-helper-sec-btn="sec-3" aria-pressed="false">§3 BERT Recipe</button>
      <button type="button" class="hw-chip" data-helper-sec-btn="sec-4" aria-pressed="false">§4 Recipe vs. Science</button>
      <button type="button" class="hw-chip" data-helper-sec-btn="sec-5" aria-pressed="false">§5 Clever Hans</button>
    </div>

    <!-- §1 -->
    <div class="hw-helper-panel" data-helper-panel="sec-1">
      <h2>§1 · Introduction — The GLUE Benchmark Leap</h2>
      <div class="bilingual-grid">
        <div class="bilingual-card is-en lang-en"><span class="card-tag">English Summary</span>Sam Bowman (NYU) built <strong>GLUE</strong> (9 reading tasks) expecting AI to fail. Models first scored <strong>69 (D+)</strong>, then Google's <strong>BERT</strong> jumped to <strong>80.5</strong> and soon beat humans (~87+) — sparking the central debate: true reading or statistical shortcuts?</div>
        <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文精读要点</span>纽约大学学者 Sam Bowman 设计 <strong>GLUE</strong> 评测本想“考倒 AI”（最初仅 <strong>69 分</strong>），但半年后谷歌 <strong>BERT</strong> 飙到 <strong>80.5</strong> 并迅速反超人类平均线——这到底算“真理解”，还是应试刷分技巧？</div>
      </div>
      <div class="glossary-chips" data-section-glossary="sec-1">
        <button type="button" class="term-chip" data-term="glue" aria-expanded="false">GLUE</button>
        <button type="button" class="term-chip" data-term="bert" aria-expanded="false">BERT</button>
        <button type="button" class="term-chip" data-term="clever-hans" aria-expanded="false">Clever Hans</button>
      </div>
      <div class="term-definition-box" data-glossary-output="sec-1" hidden></div>
      <figure class="editorial-figure">
        <img src="{uris['sec1-glue-leap-chart']}" alt="§1 GLUE Benchmark Jump Chart from 69 to 80.5 to 87+">
        <figcaption>Figure §1: GLUE surged past human baselines within 6 months of BERT's release.</figcaption>
      </figure>
      <div class="hw-passage-list">
        <div class="hw-passage-item">
          <p class="hw-passage-text">Sam Bowman designed GLUE to expose shallow statistical shortcuts across 9 English inference tests, yet BERT jumped from 69 to 80.5 in six months and overtook human scores by 2019.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-1">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-1">? Question</button>
          </div>
        </div>
        <div class="hw-passage-item">
          <p class="hw-passage-text">Clever Hans was a Berlin horse that appeared to solve arithmetic while silently reading tiny trainer posture cues — a warning for benchmarks that reward accidental clues.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-1">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-1">? Question</button>
          </div>
        </div>
      </div>
      <div class="fun-fact"><strong>Interesting Fact · 冷知识:</strong> Early Berlin investigators tested Clever Hans with blinders so questioners couldn't hint — the horse's accuracy collapsed immediately, just like BERT when <code>"not"</code> cues are removed!</div>
      <div class="hw-helper-actions">
        <button type="button" class="btn btn-sm" data-load-sec-pair="sec-1">Load §1 Curated 1&#10003; &amp; 1? Pair &rarr; Homework</button>
        <a href="https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/" target="_blank" rel="noopener noreferrer">Official Quanta Article &#8599;</a>
      </div>
      <details class="recall-check"><summary>Self-Check (§1): Why did beating human scores on GLUE worry researchers?</summary><p>Because the leap happened too abruptly to be explained by genuine world reasoning alone, raising the fear that neural networks learned subtle benchmark patterns like Clever Hans.</p></details>
    </div>

    <!-- §2 -->
    <div class="hw-helper-panel" data-helper-panel="sec-2" hidden>
      <h2>§2 · Writing Their Own Rules — Word Order Matters</h2>
      <div class="bilingual-grid">
        <div class="bilingual-card is-en lang-en"><span class="card-tag">English Summary</span>John Searle's <strong>Chinese Room</strong> asks whether rule lookup counts as understanding. Pre-2018 <strong>word embeddings</strong> worked like bag-of-words dictionaries and failed Tal Linzen's test: confusing <em>"a man bit the dog"</em> with <em>"a dog bit the man"</em>. Pretraining forces models to induce syntax on their own.</div>
        <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文精读要点</span>“中文屋”思想实验追问：按规则查表算懂语言吗？2018 年前的<strong>词向量字典</strong>只看词义、不管语序，分不清“人咬狗”和“狗咬人”。<strong>大规模预训练</strong>让模型通过猜词自己总结出句法规则。</div>
      </div>
      <div class="glossary-chips" data-section-glossary="sec-2">
        <button type="button" class="term-chip" data-term="chinese-room" aria-expanded="false">Chinese Room</button>
        <button type="button" class="term-chip" data-term="embeddings" aria-expanded="false">Word Embeddings</button>
        <button type="button" class="term-chip" data-term="pretraining" aria-expanded="false">Pretraining &amp; Fine-Tuning</button>
      </div>
      <div class="term-definition-box" data-glossary-output="sec-2" hidden></div>
      <figure class="editorial-figure">
        <img src="{uris['sec2-word-order-syntax']}" alt="§2 Tal Linzen's Word Order Test comparing mixed bag vs syntax roles">
        <figcaption>Figure §2: Identical words carry opposite meanings once subject and object roles swap.</figcaption>
      </figure>
      <div class="hw-passage-list">
        <div class="hw-passage-item">
          <p class="hw-passage-text">Pre-2018 embeddings treated sentences like bags of similar words — blind to whether "a man bit the dog" or "a dog bit the man" happened.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-2">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-2">? Question</button>
          </div>
        </div>
        <div class="hw-passage-item">
          <p class="hw-passage-text">Pretraining predicts missing words across billions of real sentences so neural networks induce implicit grammar rules before teams fine-tune them onto specific tasks.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-2">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-2">? Question</button>
          </div>
        </div>
      </div>
      <div class="fun-fact"><strong>Interesting Fact · 冷知识:</strong> Nobody hand-programmed grammar rules into modern Transformers — syntax trees emerged purely from next-word/masked-word prediction across massive corpora!</div>
      <div class="hw-helper-actions">
        <button type="button" class="btn btn-sm" data-load-sec-pair="sec-2">Load §2 Curated 1&#10003; &amp; 1? Pair &rarr; Homework</button>
        <button type="button" class="btn btn-sm" data-jump-view="lab">Try Word-Order Switcher in Lab &rarr;</button>
      </div>
      <details class="recall-check"><summary>Self-Check (§2): Why does Mimi's Random Word Scramble relate directly to this section?</summary><p>Random Word Scramble is a 0-memory bag of words: switching to Markov pairs or Attention progressively restores the word-order signals embeddings lacked.</p></details>
    </div>

    <!-- §3 -->
    <div class="hw-helper-panel" data-helper-panel="sec-3" hidden>
      <h2>§3 · A Powerful Recipe — BERT &amp; Treelike Attention</h2>
      <div class="bilingual-grid">
        <div class="bilingual-card is-en lang-en"><span class="card-tag">English Summary</span>Omer Levy shows BERT united three breakthroughs: deep pretraining, Jakob Uszkoreit's <strong>Transformer self-attention</strong> (forming treelike links between distant verbs, subjects, and objects in parallel), and <strong>two-way Masked Language Modeling</strong> (guessing Mad-Libs blanks using both left and right context).</div>
        <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文精读要点</span>BERT 成功靠三大配方合体：① 深度预训练；② <strong>Transformer 自注意力</strong>打破逐词阅读限制，像语法树一样跨距连接主谓宾；③ <strong>双向完形填空（Masked LM）</strong>同时看左右语境猜空缺词。</div>
      </div>
      <div class="glossary-chips" data-section-glossary="sec-3">
        <button type="button" class="term-chip" data-term="transformer" aria-expanded="false">Transformer</button>
        <button type="button" class="term-chip" data-term="treelike" aria-expanded="false">Treelike Attention</button>
        <button type="button" class="term-chip" data-term="masked-lm" aria-expanded="false">Masked LM</button>
      </div>
      <div class="term-definition-box" data-glossary-output="sec-3" hidden></div>
      <figure class="editorial-figure">
        <img src="{uris['sec3-bert-treelike-mask']}" alt="§3 BERT Treelike Attention and Bidirectional Masking">
        <figcaption>Figure §3: Attention connects subject &rarr; verb &rarr; object directly across distance; masking reads left &harr; right at once.</figcaption>
      </figure>
      <div class="hw-passage-list">
        <div class="hw-passage-item">
          <p class="hw-passage-text">Jakob Uszkoreit's Transformer dropped strictly sequential reading: parallel attention heads create treelike links tying verbs directly to distant subjects and objects.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-3">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-3">? Question</button>
          </div>
        </div>
        <div class="hw-passage-item">
          <p class="hw-passage-text">BERT's Masked Language Modeling hides words in a Mad-Libs exercise so every token attends both left-to-right and right-to-left context at once.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-3">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-3">? Question</button>
          </div>
        </div>
      </div>
      <div class="hw-helper-actions">
        <button type="button" class="btn btn-sm" data-load-sec-pair="sec-3">Load §3 Curated 1&#10003; &amp; 1? Pair &rarr; Homework</button>
      </div>
      <details class="recall-check"><summary>Self-Check (§3): What are the 3 ingredients of BERT's recipe?</summary><p>1) Deep unsupervised pretraining, 2) Non-sequential Transformer self-attention, and 3) Bidirectional masked-language ("Mad-Libs") prediction.</p></details>
    </div>

    <!-- §4 -->
    <div class="hw-helper-panel" data-helper-panel="sec-4" hidden>
      <h2>§4 · Refining the Recipe vs. Scientific Understanding</h2>
      <div class="bilingual-grid">
        <div class="bilingual-card is-en lang-en"><span class="card-tag">English Summary</span>Successors like <strong>RoBERTa</strong> (Myle Ott) and <strong>ALBERT</strong> tuned data size, dropped next-sentence prediction, and scaled compute to trade GLUE #1 weekly. Tal Linzen compares this to perfecting a pie-baking recipe: winning benchmarks doesn't explain whether AI understands or gets right answers for the right reasons.</div>
        <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文精读要点</span>后续的 <strong>RoBERTa / ALBERT</strong> 通过加大数据与算力轮流刷榜第一。但 Tal Linzen 指出：这就像不断微调“烤派配方”，排行榜分数提高并不等于科学上解释了模型是否“因理解而答对”。</div>
      </div>
      <div class="glossary-chips" data-section-glossary="sec-4">
        <button type="button" class="term-chip" data-term="roberta" aria-expanded="false">RoBERTa / ALBERT</button>
        <button type="button" class="term-chip" data-term="linzen" aria-expanded="false">Tal Linzen's Critique</button>
      </div>
      <div class="term-definition-box" data-glossary-output="sec-4" hidden></div>
      <figure class="editorial-figure">
        <img src="{uris['sec4-recipe-vs-science']}" alt="§4 Pie-Baking Recipe vs Science Check Diagram">
        <figcaption>Figure §4: Scaling data/compute climbs leaderboards; diagnostic stress tests uncover real competence.</figcaption>
      </figure>
      <div class="hw-passage-list">
        <div class="hw-passage-item">
          <p class="hw-passage-text">Scaling BERT into RoBERTa and ALBERT is like perfecting a pie crust: leaderboard rank climbs with data and compute even without clarifying linguistic comprehension.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-4">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-4">? Question</button>
          </div>
        </div>
      </div>
      <div class="hw-helper-actions">
        <button type="button" class="btn btn-sm" data-load-sec-pair="sec-4">Load §4 Curated 1&#10003; &amp; 1? Pair &rarr; Homework</button>
      </div>
      <details class="recall-check"><summary>Self-Check (§4): How does Goodhart's Law relate to leaderboard engineering?</summary><p>"When a measure becomes a target, it ceases to be a good measure" — tuning directly for GLUE rank encourages memorizing test artifacts.</p></details>
    </div>

    <!-- §5 -->
    <div class="hw-helper-panel" data-helper-panel="sec-5" hidden>
      <h2>§5 · Clever but Not Smart — Scrubbing the "Not" Cue</h2>
      <div class="bilingual-grid">
        <div class="bilingual-card is-en lang-en"><span class="card-tag">English Summary</span>In argument reasoning tests, humans scored <strong>80</strong> and BERT scored <strong>77</strong> — until researchers noticed checking the spurious word <code>"not"</code> alone gave <strong>61%</strong>! Scrubbing <code>"not"</code> dropped BERT from <strong>77 &rarr; 53</strong> (coin-flip guessing). Linzen's <strong>HANS</strong>, Yejin Choi's <strong>adversarial filtering</strong>, and Bowman's <strong>SuperGLUE</strong> show narrow dataset tricks fail outside test distributions.</div>
        <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文精读要点</span>在论证推理测试中 BERT 拿下 <strong>77 分</strong>（人类 80），但研究者发现只要机械匹配否定词 <code>"not"</code> 就能拿 <strong>61%</strong>！把这种偶然线索洗掉后，BERT 直接暴跌至 <strong>53 分</strong>（接近扔硬币盲猜）。<strong>HANS / 对抗过滤 / SuperGLUE</strong> 证明高分常靠表面捷径。</div>
      </div>
      <div class="glossary-chips" data-section-glossary="sec-5">
        <button type="button" class="term-chip" data-term="spurious" aria-expanded="false">Spurious Cues</button>
        <button type="button" class="term-chip" data-term="hans" aria-expanded="false">HANS</button>
        <button type="button" class="term-chip" data-term="adv-filter" aria-expanded="false">Adversarial Filtering</button>
        <button type="button" class="term-chip" data-term="superglue" aria-expanded="false">SuperGLUE</button>
      </div>
      <div class="term-definition-box" data-glossary-output="sec-5" hidden></div>
      <figure class="editorial-figure">
        <img src="{uris['clever-hans-vs-understanding']}" alt="§5 Clever Hans Effect: BERT drops 77 to 53 when not cues are removed">
        <figcaption>Figure §5: Removing accidental <code>"not"</code> wording cues drops BERT 24 points straight to random guessing.</figcaption>
      </figure>
      <div class="hw-passage-list">
        <div class="hw-passage-item">
          <p class="hw-passage-text">Scrubbing accidental wording cues like "not" collapsed BERT from 77 down to 53 (coin-flip guessing), proving models lean on surface shortcuts unless adversarially filtered.</p>
          <div class="hw-passage-picks">
            <button type="button" class="hw-pick-btn" data-pick-kind="understand" data-pick-sec="sec-5">&#10003; Understand</button>
            <button type="button" class="hw-pick-btn" data-pick-kind="question" data-pick-sec="sec-5">? Question</button>
          </div>
        </div>
      </div>
      <div class="hw-helper-actions">
        <button type="button" class="btn btn-sm" data-load-sec-pair="sec-5">Load §5 Curated 1&#10003; &amp; 1? Pair &rarr; Homework</button>
        <button type="button" class="btn btn-sm" data-jump-view="lab">Scrub "not" Live in Lab &rarr;</button>
      </div>
      <details class="recall-check"><summary>Self-Check (§5): How does this answer "What does it mean to understand?" for homework?</summary><p>Genuine understanding survives when surface wording cues are removed or roles invert ('man bit dog' vs 'dog bit man') — unlike Clever Hans heuristics.</p></details>
    </div>
  </div>
</section>
""".strip()


def build_view_3_llm(uris: dict[str, str]) -> str:
    return f"""
<section id="view-llm" data-studio-view="llm" role="tabpanel" aria-labelledby="tab-btn-llm" hidden>
  <div class="card">
    <span class="eyebrow">FROM WEEK 12 ROOTS TO MODERN LLMS</span>
    <h2>Modern LLM Foundations: How ChatGPT, Claude &amp; Gemini Work</h2>
    <p class="lead lang-en">Everything in Week 12 — string tokenization, word frequency tables, Markov pairs, word embeddings, and Transformer attention — is the exact conceptual foundation of modern Large Language Models.</p>
    <p class="lead lang-zh">第 12 周学到的文本切词、词频统计、马尔可夫链与 BERT，正是今天 ChatGPT、Claude 和 Gemini 底层原理的直接起点。</p>
    <figure class="editorial-figure">
      <img src="{uris['llm-foundation-pipeline']}" alt="5-Stage Modern LLM Pipeline">
      <figcaption><strong>5-Stage LLM Engine:</strong> BPE Tokenization &rarr; Semantic Embeddings &rarr; Q/K/V Self-Attention &rarr; Pretraining &rarr; SFT + RLHF Alignment.</figcaption>
    </figure>
  </div>

  <div class="card">
    <h3>Pillar 1 · BPE Tokenization &amp; Vector Embeddings (Why <code>"strawberry"</code> Is Hard)</h3>
    <div class="bilingual-grid">
      <div class="bilingual-card is-en lang-en"><span class="card-tag">English</span>Models don't read letters; <strong>BPE Tokenization</strong> breaks rare words into frequent chunks (<code>"strawberry" &rarr; ["str", "aw", "berry"]</code>). Next, <strong>Embeddings</strong> place each token ID in high-dimensional meaning space (<code>king - man + woman &approx; queen</code>).</div>
      <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文</span>大模型看到的不是字母而是 <strong>BPE 子词编号</strong>（例如 <code>"strawberry" &rarr; ["str", "aw", "berry"]</code>），这就是为何它数字母常出错！查<strong>词向量矩阵</strong>后，语义相近的词在几何空间彼此靠近。</div>
    </div>
    <figure class="editorial-figure">
      <img src="{uris['llm-tokenization-geometry']}" alt="BPE Tokenization and Vector Embedding Geometry">
      <figcaption>Subword IDs balance vocabulary size, while embedding geometry captures conceptual relationships.</figcaption>
    </figure>
    <div class="fun-fact"><strong>Interesting Fact · 冷知识:</strong> Asking an LLM <em>"how many r's in strawberry"</em> is hard because the tokenizer hands the neural net integer catalog numbers like <code>[496, 675, 19772]</code> instead of the raw characters!</div>
  </div>

  <div class="card">
    <h3>Pillar 2 · Self-Attention (<code>Q · K / &radic;d &rarr; V</code>) &amp; Encoder vs. Decoder</h3>
    <div class="bilingual-grid">
      <div class="bilingual-card is-en lang-en"><span class="card-tag">English</span><strong>Self-Attention</strong> lets every token broadcast a <strong>Query (Q)</strong>, match everyone's <strong>Key (K)</strong>, and mix weighted <strong>Values (V)</strong>. <strong>Encoders (BERT)</strong> read left &harr; right cleanly; <strong>Decoders (GPT / Claude / Gemini)</strong> mask the future so they generate fluently left &rarr; right.</div>
      <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文</span><strong>自注意力机制（Q/K/V）</strong>让每个词向全句发起“检索匹配”，动态连出主谓宾和代词指代。<strong>Encoder（BERT）</strong>适合双向做理解测试，<strong>Decoder（GPT/Claude/Gemini）</strong>遮住右侧未来词，专门逐词生成对话与代码。</div>
    </div>
    <div class="grid-2">
      <figure class="editorial-figure">
        <img src="{uris['encoder-vs-decoder']}" alt="Encoder BERT vs Decoder GPT/Claude/Gemini">
        <figcaption>Bidirectional Encoder masking (BERT) vs. Causal Decoder masking (Modern LLMs).</figcaption>
      </figure>
      <figure class="editorial-figure">
        <img src="{uris['scramble-to-attention']}" alt="Evolution from Random Scramble to Self-Attention">
        <figcaption>Bridge from Week 12's Random Word Scramble &rarr; Markov &rarr; Transformer Attention.</figcaption>
      </figure>
    </div>
  </div>

  <div class="card">
    <h3>Pillar 3 · Pretraining &rarr; SFT &rarr; RLHF, Scaling Laws &amp; Hallucinations</h3>
    <div class="bilingual-grid">
      <div class="bilingual-card is-en lang-en"><span class="card-tag">English</span><strong>Phase 1 (Pretraining)</strong> absorbs raw web knowledge via next-token guessing. <strong>Phase 2 (SFT)</strong> teaches Q&amp;A formatting. <strong>Phase 3 (RLHF)</strong> aligns helpfulness &amp; safety. Because the base objective rewards fluent continuation rather than truth verification, ungrounded guesses produce <strong>hallucinations</strong> — a cousin of Clever Hans!</div>
      <div class="bilingual-card is-zh lang-zh"><span class="card-tag">中文</span><strong>三阶段炼成记：</strong>① 预训练啃完万亿语料变成续写大师；② 监督微调（SFT）学会问答格式；③ 人类偏好对齐（RLHF）学会诚实与守规。因为底层始终在预测“听起来合理”，不接搜索或验证工具就会产生<strong>幻觉</strong>。</div>
    </div>
    <figure class="editorial-figure">
      <img src="{uris['llm-training-alignment']}" alt="3-Phase LLM Training and Hallucination Grounding Shield">
      <figcaption>Tool grounding (verification tests &amp; external search) prevents fluent guesswork from bluffing.</figcaption>
    </figure>
    <details class="recall-check"><summary>Self-Check (Modern LLMs): Why wasn't Pretraining alone enough for ChatGPT?</summary><p>Pure pretraining only predicts likely next internet text — SFT + RLHF alignment was needed to make models answer questions directly instead of outputting another quiz question.</p></details>
  </div>
</section>
""".strip()


def build_view_4_lab() -> str:
    return f"""
<section id="view-lab" data-studio-view="lab" role="tabpanel" aria-labelledby="tab-btn-lab" hidden>
  <div class="card">
    <span class="eyebrow">100% OFFLINE INTERACTIVE LAB (POWERED BY INLINED TEXT-CORE.JS)</span>
    <h2>Test Week 12 &amp; Modern LLM Mechanics Live — No Internet Required</h2>
    <p class="muted lang-en">All four interactive labs below run locally inside this single HTML file using Mimi's class corpora and pure JavaScript helpers. Need webcam classification with <code>ml5.imageClassifier</code>? Open the full <a href="{LIVE_BASE}/studio.html">p5.js + ml5.js Studio</a>.</p>
    <p class="muted lang-zh">以下四组互动实验完全内嵌在当前单文件网页中，离线打开即用。如需调用摄像头实测 <code>ml5.imageClassifier</code>，可点击打开完整的 <a href="{LIVE_BASE}/studio.html">p5.js + ml5.js 实验台</a>。</p>
  </div>

  <!-- LAB A -->
  <div class="lab-card">
    <h3>Lab A · Random Word Scramble vs. Seeded Markov Chain</h3>
    <div class="lab-controls">
      <label class="lab-field">Corpus
        <select id="lab-corpus-select">
          <option value="virgeon">virgeon.txt (Class Sample)</option>
          <option value="turkey">turkey.txt (Short Recipe)</option>
          <option value="america">america.txt (Speech/Prose)</option>
          <option value="bang">bang.txt (Poetry/Verse)</option>
        </select>
      </label>
      <label class="lab-field">Markov Order
        <select id="lab-markov-order">
          <option value="1">Order 1 (1-Word Pair)</option>
          <option value="2">Order 2 (2-Word Window)</option>
        </select>
      </label>
      <label class="lab-field">Seed
        <input id="lab-seed-input" type="number" value="42" min="1" max="9999">
      </label>
      <button type="button" id="lab-run-markov-btn" class="btn btn-primary">Generate Comparison</button>
    </div>
    <div class="grid-2">
      <div>
        <strong>Random Word Scramble (0-Word Memory)</strong>
        <div id="lab-scramble-out" class="mono-out" style="margin-top:6px;"></div>
      </div>
      <div>
        <strong>Seeded Markov Chain Output</strong>
        <div id="lab-markov-out" class="mono-out" style="margin-top:6px;"></div>
      </div>
    </div>
    <div id="lab-top-words" class="muted" style="font-size:0.84rem; margin-top:8px;"></div>
  </div>

  <!-- LAB B -->
  <div class="lab-card">
    <h3>Lab B · BPE Subword Tokenizer (Why <code>"strawberry"</code> Breaks)</h3>
    <div class="hw-chip-row">
      <button type="button" class="hw-chip" data-bpe-preset="strawberry">strawberry</button>
      <button type="button" class="hw-chip" data-bpe-preset="understanding">understanding</button>
      <button type="button" class="hw-chip" data-bpe-preset="transformers">transformers</button>
      <button type="button" class="hw-chip" data-bpe-preset="hallucination">hallucination</button>
    </div>
    <div class="lab-controls">
      <label class="lab-field" style="flex:1;">Try Any English Phrase
        <input id="lab-bpe-input" type="text" value="strawberry">
      </label>
    </div>
    <div id="lab-bpe-tokens" class="token-row"></div>
    <div id="lab-bpe-summary" class="muted" style="font-size:0.86rem;"></div>
  </div>

  <!-- LAB C -->
  <div class="lab-card">
    <h3>Lab C · <code>Q · K</code> Word-Order Attention Switcher (Tal Linzen Test)</h3>
    <div class="hw-chip-row">
      <button type="button" class="hw-chip" data-attn-sentence="a man bit the dog" aria-pressed="true">"a man bit the dog"</button>
      <button type="button" class="hw-chip" data-attn-sentence="a dog bit the man" aria-pressed="false">"a dog bit the man"</button>
    </div>
    <div id="lab-attn-bars"></div>
    <div id="lab-attn-note" class="muted" style="font-size:0.86rem; margin-top:8px;"></div>
  </div>

  <!-- LAB D -->
  <div class="lab-card">
    <h3>Lab D · Clever Hans <code>"not"</code> Cue Scrubber (77 &rarr; 53)</h3>
    <label for="lab-cue-slider"><strong>Scrub Spurious Cues Removed: <span id="lab-cue-pct">0%</span></strong></label>
    <input id="lab-cue-slider" type="range" min="0" max="100" value="0" style="margin:10px 0 14px;">
    <div id="lab-cue-bars"></div>
  </div>
</section>
""".strip()


def build_view_5_homework(uris: dict[str, str]) -> str:
    return f"""
<section id="view-homework" data-studio-view="homework" role="tabpanel" aria-labelledby="tab-btn-homework" hidden>
  <div class="overview-hero">
    <span class="eyebrow">WEEK 12 · 5-STEP HOMEWORK AUTOMATION &amp; WIKI EXPORTER</span>
    <h2>Complete Homework-Mimi-04 in One Place</h2>
    <p class="lead lang-en">Click <strong>Auto-Fill Concise Starter Draft</strong> to populate a crisp, original draft across Steps 1–5 (or load any highlight picked in Reading View), personalize your own voice, and export directly to your Blog + GitHub Wiki.</p>
    <p class="lead lang-zh">点击 <strong>Auto-Fill Concise Starter Draft</strong> 一键预填 1–5 步高质量精简草稿（也会自动同步你在导读页勾选的 <code>1&#10003; / 1?</code>），修改成自己的口吻后即可一键复制博客全文或课程 Wiki 提交行。</p>
    <div class="btn-row">
      <button type="button" id="hw-autofill-btn" class="btn btn-primary">Auto-Fill Concise Starter Draft</button>
      <button type="button" id="hw-reset-btn" class="btn">Reset Draft</button>
    </div>
  </div>

  <div class="hw-progress-shell" aria-live="polite">
    <div class="hw-progress-top">
      <strong>Live Homework Completion</strong>
      <span id="hw-overall-pill" class="progress-pill">0 / 5 done · 0%</span>
    </div>
    <div class="hw-progress-track"><div id="hw-progress-fill" class="hw-progress-fill"></div></div>
  </div>

  <!-- STEP 1 -->
  <article id="step-1" class="hw-step-card">
    <div class="hw-step-head">
      <h2>Step 1 · Before Reading: Improve Random Word Scramble (~5 min)</h2>
      <span class="hw-step-badge" data-step-badge="1">To Do</span>
    </div>
    <div class="hw-chip-row">
      <button type="button" class="hw-chip" data-theory-id="markov-1">Use 1-Word Markov Pairs</button>
      <button type="button" class="hw-chip" data-theory-id="window-2">2-Word Context + Punctuation</button>
      <button type="button" class="hw-chip" data-theory-id="syntax-role">Track Subject/Verb Roles</button>
    </div>
    <label for="hw-theory-input"><strong>My Scramble Improvement Hypothesis:</strong></label>
    <textarea id="hw-theory-input" rows="3" style="margin-top:6px;" placeholder="Explain how to turn random bag-of-words picks into coherent sequences..."></textarea>
  </article>

  <!-- STEP 2 -->
  <article id="step-2" class="hw-step-card">
    <div class="hw-step-head">
      <h2>Step 2 · Quanta 1&#10003; Understand, 1? Question &amp; Meaning (~15 min)</h2>
      <span class="hw-step-badge" data-step-badge="2">To Do</span>
    </div>
    <p class="muted">Need ideas? <button type="button" class="btn btn-sm" data-jump-view="reading">Pick directly from §1–§5 Guided Reading &rarr;</button></p>
    <div class="notes-grid">
      <div class="note-box">
        <label for="hw-understand-input">&#10003; 1 Thing I Understand (highlight &amp; comment)</label>
        <textarea id="hw-understand-input" rows="3" placeholder="Pick from Guided Reading or write what clicked..."></textarea>
      </div>
      <div class="note-box">
        <label for="hw-question-input">? 1 Thing I Don't Understand / Question</label>
        <textarea id="hw-question-input" rows="3" placeholder="One genuine open question for class..."></textarea>
      </div>
    </div>
    <div class="hw-chip-row">
      <button type="button" class="hw-chip" data-understanding-id="causal-test">Angle: Resists Cue Scrubbing</button>
      <button type="button" class="hw-chip" data-understanding-id="generalize">Angle: Generalizes Beyond One Test</button>
      <button type="button" class="hw-chip" data-understanding-id="grounding">Angle: Connects Form to Meaning</button>
    </div>
    <label for="hw-meaning-input"><strong>What does it mean to understand something?</strong></label>
    <textarea id="hw-meaning-input" rows="3" style="margin-top:6px;" placeholder="Contrast genuine comprehension against Clever Hans cues..."></textarea>
    <label class="hw-check-row"><input type="checkbox" id="hw-gdoc-check"><span>Highlighted 1 &#10003; and 1 ? in the NYU shared Google Doc without repeating classmates.</span></label>
  </article>

  <!-- STEP 3 -->
  <article id="step-3" class="hw-step-card">
    <div class="hw-step-head">
      <h2>Step 3 · Teachable Machine &amp; ml5.js Image Classification (~10 min)</h2>
      <span class="hw-step-badge" data-step-badge="3">To Do</span>
    </div>
    <figure class="editorial-figure">
      <img src="{uris['p5-async-and-ml5-pipeline']}" alt="p5.js 2.x and ml5.js 1.x Async Image Classifier Workflow">
      <figcaption>Pattern: <code>async setup()</code> awaits <code>ml5.imageClassifier(modelURL + 'model.json')</code>, then streams video via <code>classifyStart(video, gotResult)</code>.</figcaption>
    </figure>
    <label for="hw-ml5-input"><strong>Quick Video / Code Takeaway:</strong></label>
    <textarea id="hw-ml5-input" rows="2" style="margin-top:6px;" placeholder="Summarize Teachable Machine + ml5.imageClassifier..."></textarea>
    <label class="hw-check-row"><input type="checkbox" id="hw-ml5-check"><span>Watched Coding Train <code>ml5.imageClassifier</code> video.</span></label>
  </article>

  <!-- STEP 4 -->
  <article id="step-4" class="hw-step-card">
    <div class="hw-step-head">
      <h2>Step 4 · NYU Worksheet &amp; Final Project Seeds (~10 min)</h2>
      <span class="hw-step-badge" data-step-badge="4">To Do</span>
    </div>
    <label for="hw-worksheet-input"><strong>Worksheet Notes &amp; String Method Takeaways:</strong></label>
    <textarea id="hw-worksheet-input" rows="2" style="margin-top:6px;" placeholder="Key string/regex observations (splitTokens, replace, word_chain)..."></textarea>
    <div class="hw-chip-row">
      <button type="button" class="hw-chip" data-code-seed="week9-pixel-studio (RGBA grids)">+ Week 9 Pixel Studio</button>
      <button type="button" class="hw-chip" data-code-seed="week10-sound-studio (p5.sound + FFT)">+ Week 10 Sound Studio</button>
      <button type="button" class="hw-chip" data-code-seed="week11-sound-lab (Markov composition)">+ Week 11 Sound Lab</button>
      <button type="button" class="hw-chip" data-code-seed="cgHx2OeKd + gqA1THrae + ml5.imageClassifier">+ Week 12 Text &amp; ml5</button>
    </div>
    <div class="project-grid">
      <label>Questions <input id="hw-fp-questions" type="text" placeholder="Core question"></label>
      <label>Code Samples <input id="hw-fp-code" type="text" placeholder="Sketches / libraries"></label>
      <label>Images <input id="hw-fp-images" type="text" placeholder="Visual references"></label>
      <label>Sounds <input id="hw-fp-sounds" type="text" placeholder="Audio textures"></label>
      <label>Colors <input id="hw-fp-colors" type="text" placeholder="#111214, #5fb8a6, #d9a45b"></label>
      <label>Text <input id="hw-fp-text" type="text" placeholder="Corpora / notes"></label>
    </div>
    <div id="hw-color-swatches" class="hw-swatches"></div>
    <label class="hw-check-row"><input type="checkbox" id="hw-worksheet-check"><span>Finished the NYU Worksheet copy &amp; gathered Final Project materials.</span></label>
  </article>

  <!-- STEP 5 -->
  <article id="step-5" class="hw-step-card">
    <div class="hw-step-head">
      <h2>Step 5 · Export Complete Blog Post &amp; Wiki Line (~3 min)</h2>
      <span class="hw-step-badge" data-step-badge="5">To Do</span>
    </div>
    <div class="project-grid">
      <label>Your Name <input id="hw-student-name" type="text" placeholder="Your Name"></label>
      <label>Blog Post Title <input id="hw-post-title" type="text" placeholder="Week 12: Text Deconstruction, Understanding & ml5.js"></label>
      <label style="grid-column:1 / -1;">Published Blog / Notion / Google Doc URL <input id="hw-blog-url" type="url" placeholder="https://docs.google.com/..."></label>
    </div>
    <strong style="font-size:0.86rem;">GitHub Wiki Line (Homework-Mimi-04):</strong>
    <div id="hw-wiki-preview" class="hw-wiki-box">Your Name -- [Week 12](https://link-to-your-blog-post)</div>
    <label for="hw-blog-preview"><strong>Auto-Assembled Markdown Blog Post:</strong></label>
    <textarea id="hw-blog-preview" rows="10" readonly style="margin-top:6px;"></textarea>
    <div class="btn-row" style="margin-top:14px;">
      <button type="button" id="hw-copy-blog-btn" class="btn btn-primary">Copy Complete Blog Post</button>
      <button type="button" id="hw-copy-wiki-btn" class="btn">Copy Wiki Line</button>
      <button type="button" id="hw-download-md-btn" class="btn">Download .md</button>
      <button type="button" id="hw-share-btn" class="btn">Share Notes</button>
      <span id="hw-action-status" class="export-status" aria-live="polite"></span>
    </div>
    <label class="hw-check-row"><input type="checkbox" id="hw-wiki-check"><span>Added my link to the <a href="https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04" target="_blank" rel="noopener noreferrer">Homework-Mimi-04 Wiki</a>.</span></label>
  </article>
</section>
""".strip()


def build_ssot_controller_js() -> str:
    return r"""
(function () {
  "use strict";

  const VIEW_IDS = ["overview", "reading", "llm", "lab", "homework"];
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

  function setActiveView(viewId) {
    const target = VIEW_IDS.includes(viewId) ? viewId : "overview";
    document.querySelectorAll("[data-studio-view]").forEach((panel) => {
      panel.hidden = panel.dataset.studioView !== target;
    });
    document.querySelectorAll("[data-view-btn]").forEach((btn) => {
      btn.setAttribute("aria-selected", String(btn.dataset.viewBtn === target));
    });
    try {
      window.scrollTo({ top: 0, behavior: "instant" });
    } catch (_err) {
      window.scrollTo(0, 0);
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
    const scrambled = core.scrambleWords(text, { length: 24, seed });
    const chain = core.buildMarkovChain(text, { order });
    const markov = core.generateMarkov(chain, { length: 24, seed });
    const freqs = core.sortedWordFrequencies(text).slice(0, 8);

    scrambleOut.textContent = scrambled.join(" ");
    markovOut.textContent = markov.join(" ");
    if (topOut) {
      topOut.innerHTML = "<strong>Top Corpus Tokens:</strong> " + freqs.map((entry) => `<code>${entry.word} (${entry.count})</code>`).join(" ");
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
    summaryEl.textContent = `Characters: ${res.charCount} | Subword tokens: ${res.tokenCount} | Ids: [${res.ids.join(", ")}]`;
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
      ["BERT Argument Score", res.bertScore, "#7aa7d9"],
      ["Word 'not' Cue Only", res.cueOnlyBaseline, "#d9a45b"],
      ["Random Coin Flip", res.randomBaseline, "#787d87"],
    ];
    barsEl.innerHTML = items.map(([label, score, color]) => `
      <div class="bar-row">
        <span>${label}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${score}%;background:${color};"></div></div>
        <span>${score}%</span>
      </div>
    `).join("");
  }

  window.addEventListener("DOMContentLoaded", () => {
    try {
      const savedLang = window.localStorage.getItem(LANG_STORAGE_KEY);
      if (savedLang) setLanguageMode(savedLang);
    } catch (_err) {
      // ignore
    }

    document.querySelectorAll("[data-view-btn]").forEach((btn) => {
      btn.addEventListener("click", () => setActiveView(btn.dataset.viewBtn));
    });
    document.querySelectorAll("[data-jump-view]").forEach((btn) => {
      btn.addEventListener("click", () => setActiveView(btn.dataset.jumpView));
    });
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

    const hwPill = document.getElementById("hw-overall-pill");
    const topPill = document.getElementById("ssot-top-progress");
    if (hwPill && topPill) {
      const syncTopPill = () => {
        topPill.textContent = hwPill.textContent;
        topPill.className = hwPill.className;
      };
      syncTopPill();
      new MutationObserver(syncTopPill).observe(hwPill, {
        childList: true,
        characterData: true,
        subtree: true,
        attributes: true,
        attributeFilter: ["class"],
      });
    }

    const rawHash = window.location.hash.replace(/^#/, "");
    if (VIEW_IDS.includes(rawHash)) {
      setActiveView(rawHash);
    } else if (rawHash.startsWith("step-")) {
      setActiveView("homework");
    }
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
<html lang="en" data-ssot="true" data-portable="true" data-lang-mode="both">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#111214">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="Week 12 SSOT">
  <link rel="icon" type="image/svg+xml" href="{icon_uri}">
  <title>Week 12 Studio — Single-HTML Source of Truth (Homework-Mimi-04)</title>
  <style>
{css}
  </style>
</head>
<body>
  <a class="skip-link" href="#ssot-main">Skip to Week 12 Studio</a>

  <header class="ssot-topbar">
    <div class="ssot-topbar-inner">
      <div class="topbar-brand">
        <span class="week-badge">WEEK 12 · SSOT</span>
        <span>Studio</span>
      </div>

      <nav class="view-tabs" role="tablist" aria-label="Studio Sections">
        <button type="button" id="tab-btn-overview" class="view-tab" role="tab" data-view-btn="overview" aria-selected="true">1. Overview</button>
        <button type="button" id="tab-btn-reading" class="view-tab" role="tab" data-view-btn="reading" aria-selected="false">2. Reading (§1–§5)</button>
        <button type="button" id="tab-btn-llm" class="view-tab" role="tab" data-view-btn="llm" aria-selected="false">3. Modern LLMs</button>
        <button type="button" id="tab-btn-lab" class="view-tab" role="tab" data-view-btn="lab" aria-selected="false">4. Interactive Lab</button>
        <button type="button" id="tab-btn-homework" class="view-tab" role="tab" data-view-btn="homework" aria-selected="false">5. Homework</button>
      </nav>

      <div class="topbar-right">
        <div class="lang-switch" role="group" aria-label="Language toggle">
          <button type="button" class="lang-btn" data-lang-btn="en" aria-pressed="false">EN</button>
          <button type="button" class="lang-btn" data-lang-btn="zh" aria-pressed="false">中文</button>
          <button type="button" class="lang-btn" data-lang-btn="both" aria-pressed="true">EN+中文</button>
        </div>
        <span id="ssot-top-progress" class="progress-pill">0 / 5 done · 0%</span>
      </div>
    </div>
  </header>

  <main id="ssot-main" class="workspace-shell">
    {build_view_1_overview(uris)}
    {build_view_2_reading(uris)}
    {build_view_3_llm(uris)}
    {build_view_4_lab()}
    {build_view_5_homework(uris)}
  </main>

  <nav class="mobile-bottom-nav" aria-label="Mobile Studio Sections">
    <button type="button" class="mobile-tab-btn" data-view-btn="overview" aria-selected="true">1. Overview</button>
    <button type="button" class="mobile-tab-btn" data-view-btn="reading" aria-selected="false">2. Read</button>
    <button type="button" class="mobile-tab-btn" data-view-btn="llm" aria-selected="false">3. LLMs</button>
    <button type="button" class="mobile-tab-btn" data-view-btn="lab" aria-selected="false">4. Lab</button>
    <button type="button" class="mobile-tab-btn" data-view-btn="homework" aria-selected="false">5. Export</button>
  </nav>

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
        ("week12-studio-ssot", "Single-HTML Source of Truth", "week12-studio.html", "html"),
        ("zensical-portal-home", "Multi-Page Zensical Portal Entry (root index / dist)", "portal/index.md", "md"),
        ("epub3-book", "Readest EPUB3 Bilingual Book", "downloads/week12-modern-llm-guide.epub", "epub"),
        ("typst-handout-pdf", "Typst Print & iPad Handout PDF", "downloads/week12-modern-llm-handout.pdf", "pdf"),
        ("anki-fsrs6-deck", "24-Card Anki FSRS-6 Spaced-Recall Deck", "downloads/week12-modern-llm-cards.apkg", "apkg"),
        ("homework-hub", "Standalone 5-Step Homework Hub", "homework.html", "html"),
        ("interactive-studio", "Interactive p5.js + ml5.js Studio + Tab 5 LLM Lab", "studio.html", "html"),
        ("classic-reader", "Classic Single-Page Reading Room", "index.html", "html"),
        ("portable-reader", "Portable Reader Copy", "portable.html", "html"),
    ]
    for key, label, _view, rel_path in DIAGRAM_FILES:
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
            "embedded_svgs": len(DIAGRAM_FILES),
            "embedded_corpora": len(CORPORA_NAMES),
            "offline_zero_external_deps": True,
            "views": [
                "1. Overview",
                "2. Reading (§1–§5)",
                "3. Modern LLMs",
                "4. Interactive Lab",
                "5. Homework",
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
