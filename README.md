# Week 12 · Modern LLM & Reading Studio

Bilingual (**English + 中文**) SOTA **Zensical** multi-page learning studio, **Readest EPUB3** book, Modern LLM Foundations, and interactive `p5.js` + `ml5.js` sandbox for **NYU ITP ICM Week 12 (`Homework-Mimi-04`)**.

## Direct Live Links (Mac, iPad & iPhone)

- **[Open Live Zensical SOTA Portal (Organized Sidebar + Search + EN/中文 Tabs)](https://noesis-atelier.github.io/week12-text-studio/)** — One calm page per chapter (`§1`–`§5` *Quanta* guide, **Modern LLM Foundations**, Understand-Anything Mermaid knowledge graph, SOTA Open-Source Stack, and 5-step homework roadmap)
- **[1-Tap Download: Readest EPUB3 Book (`week12-modern-llm-guide.epub`)](https://noesis-atelier.github.io/week12-text-studio/downloads/week12-modern-llm-guide.epub)** — Open directly in **Readest** (Mac / iPhone / iPad) or Apple Books for TTS audio, highlights, TOC, 14 embedded dark SVGs, and adaptive themes
- **[1-Tap Download: Typst Print/iPad PDF Handout (`week12-modern-llm-handout.pdf`)](https://noesis-atelier.github.io/week12-text-studio/downloads/week12-modern-llm-handout.pdf)** — Clean printable & Apple Pencil study sheet with Modern LLM Foundations and EN + 中文 key
- **[1-Tap Download: Anki FSRS-6 Deck (`week12-modern-llm-cards.apkg`)](https://noesis-atelier.github.io/week12-text-studio/downloads/week12-modern-llm-cards.apkg)** — 24 active-recall & cloze flashcards spanning *Quanta* reading, BPE `"strawberry"`, `Q/K/V`, `RLHF`, and `ml5.js`
- **[Open Interactive p5.js + ml5.js Studio + Tab 5 Modern LLM Lab](https://noesis-atelier.github.io/week12-text-studio/studio.html)** — Live tokenizer word cloud, seeded Markov chain visualizer, `ml5.imageClassifier` sandbox, plus **Tab 5 Modern LLM Lab** (BPE `"strawberry"` subword slicer, Q·K word-order attention switcher, and Clever Hans `"not"` cue scrubber)
- **[Open 5-Step Homework Draft & GitHub Wiki Exporter](https://noesis-atelier.github.io/week12-text-studio/homework.html)** — Interactive starter drafts, inline `§1`–`§5` Reading Helper, Final Project seed board, and 1-click Markdown + Wiki line copy
- **[Classic Single-Page Reader](https://noesis-atelier.github.io/week12-text-studio/reader.html)** · **[Single-File Portable HTML](https://noesis-atelier.github.io/week12-text-studio/portable.html)**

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
npm run build # Build Zensical SOTA portal + overlay HTML/SVG/EPUB studio assets
npm test      # Run Node assertions on Zensical dist, EPUB3, SVGs, PWA, and JS helpers
just check    # Full build + test + zizmor + gitleaks
```
