# Week 12 · Do Machines Understand Language?

**Live Front Page (`/`):** A serene **Tufte + Distill.pub Explorable Publication** (`week12-studio.html`) in **Obsidian Darkroom** + **Warm Editorial Paper** modes, featuring right-margin `中文` sidenotes & researcher citations, 8 inline explorable SVG plates (interactive Scramble/Markov, live word-order syntax arcs, live `"not"` cue-scrub slopegraph, inline BPE tokenizer), tap-to-mark marginalia, and zero external dependencies.

## Direct Live Links (Mac, iPad & iPhone)

- **[Open Live Front Page · Tufte + Distill Reading Manifest (`/` & `week12-studio.html`)](https://noesis-atelier.github.io/week12-text-studio/)** *(identical single-file copy at [`week12-studio.html`](https://noesis-atelier.github.io/week12-text-studio/week12-studio.html))*
- **[Clean Sealed Manifest (`MANIFEST.json`)](https://noesis-atelier.github.io/week12-text-studio/MANIFEST.json)** — Machine-verified SHA-256 catalog (`week12.master-manifest.v1`) pinning `week12-studio.html`, every companion format, SVG, corpus, and SOTA tool version.

## Companion Multi-Page Portal & Offline Study Editions

- **[Multi-Page Zensical SOTA Portal (`/portal/`)](https://noesis-atelier.github.io/week12-text-studio/portal/)** — Searchable chapter edition (`§1`–`§5`, Modern LLM Foundations, Understand-Anything Mermaid graph, SOTA Open-Source Stack)
- **[1-Tap Download: Readest EPUB3 Book (`week12-modern-llm-guide.epub`)](https://noesis-atelier.github.io/week12-text-studio/downloads/week12-modern-llm-guide.epub)** — Open directly in **Readest** (Mac / iPhone / iPad) for TTS audio, highlights, TOC, 14 embedded dark SVGs, and adaptive themes
- **[1-Tap Download: Typst Print/iPad PDF Handout (`week12-modern-llm-handout.pdf`)](https://noesis-atelier.github.io/week12-text-studio/downloads/week12-modern-llm-handout.pdf)** — Clean printable & Apple Pencil study sheet with Modern LLM Foundations and EN + 中文 key
- **[1-Tap Download: Anki FSRS-6 Deck (`week12-modern-llm-cards.apkg`)](https://noesis-atelier.github.io/week12-text-studio/downloads/week12-modern-llm-cards.apkg)** — 24 active-recall & cloze flashcards spanning *Quanta* reading, BPE `"strawberry"`, `Q/K/V`, `RLHF`, and `ml5.js`
- **[Open Interactive p5.js + ml5.js Webcam Studio](https://noesis-atelier.github.io/week12-text-studio/studio.html)** · **[5-Step Homework Hub](https://noesis-atelier.github.io/week12-text-studio/homework.html)** · **[Classic Reader](https://noesis-atelier.github.io/week12-text-studio/reader.html)** · **[Portable Copy](https://noesis-atelier.github.io/week12-text-studio/portable.html)**

![GLUE Benchmark Jump](diagrams/sec1-glue-leap-chart.svg)

![BERT Treelike Attention and Masked LM](diagrams/sec3-bert-treelike-mask.svg)

![BPE Tokenization and Semantic Vector Geometry](diagrams/llm-tokenization-geometry.svg)

![LLM 3-Phase Training and Hallucination Grounding Shield](diagrams/llm-training-alignment.svg)

## Install on iPhone / iPad (Full-Screen Offline App + Readest)

1. Open **`https://noesis-atelier.github.io/week12-text-studio/`** in **Safari** on iPhone or iPad and tap **Share → Add to Home Screen** (`manifest.webmanifest` + network-first `sw.js`).
2. Or tap **`week12-modern-llm-guide.epub`** → **Share → Open in Readest** for book-grade reading, voice TTS, and offline highlights.

## Grounded Sources & Verification

- Reading Essay: [Machines Beat Humans on a Reading Test. But Do They Understand? (*Quanta Magazine*)](https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/)
- Class Brief: [Homework-Mimi-04 (`ITPNYU/ICM-2026-Media`)](https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04)

```bash
npm run epub  # Build & validate Readest EPUB3 book (Pandoc 3.14)
npm run ssot  # Build week12-studio.html (Single-HTML SSOT) & seal MANIFEST.json
npm run build # Build Zensical SOTA portal + overlay HTML/SVG/EPUB studio assets
npm test      # Run Node assertions on Zensical dist, SSOT HTML, MANIFEST.json, EPUB3 & JS
just check    # Full build + test + zizmor + gitleaks
```
