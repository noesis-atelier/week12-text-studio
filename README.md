# Week 12 · Text, Language & Understanding

All-dark, mobile-friendly English Reading Room, visual concept maps, and interactive `p5.js` + `ml5.js` studio.

## Direct Live Links (Mac, iPad & iPhone)

- **[Open Week 12 Automated Homework Progress Hub + Built-In §1–§5 Reading Helper](https://noesis-atelier.github.io/week12-text-studio/homework.html)** — Concise 5-step illustrated progress tracker with the full `§1`–`§5` Reading Helper (diagrams, glossary chips, 1-click `✓`/`?` pickers, recall checks) + 1-click blog/Wiki exporter
- **[Open Week 12 Reading Room (Live HTTPS — Mobile & Desktop)](https://noesis-atelier.github.io/week12-text-studio/)** — 5-second visual overview, clean section-by-section companion (`§1`–`§5`) with tap-to-mark notes, interactive code walkthrough, and Obsidian/Markdown export
- **[Open Interactive p5.js + ml5.js Studio](https://noesis-atelier.github.io/week12-text-studio/studio.html)** — Live tokenizer word cloud, seeded Markov chain visualizer, self-attention heatmap, and `ml5.imageClassifier` sandbox
- **[Download / Open Single-File Offline Copy (`portable.html`)](https://noesis-atelier.github.io/week12-text-studio/portable.html)** — Self-contained dark HTML file with illustrations and corpora baked inside

![Week 12 at a Glance](diagrams/week12-big-idea.svg)

![Your 4-Step Reading Flow](diagrams/reading-manifest-map.svg)

## Install on iPhone / iPad (Full-Screen Offline App)

1. Open **`https://noesis-atelier.github.io/week12-text-studio/`** in **Safari** on your iPhone or iPad.
2. Tap **Share** → **Add to Home Screen** (enabled via [`manifest.webmanifest`](manifest.webmanifest) and [`sw.js`](sw.js)).
3. Launches full-screen in dark mode (`#111214`) with a thumb-friendly 4-tab bottom bar (`Overview | Read | Code | Notes`) and offline caching for commute/airplane study.

## Moving Notes Between Devices

- All highlights (`✓`), open questions (`?`), margin notes (`✎`), and checklist progress save automatically in your browser.
- Open **Notes** → tap **Share Notes** or **Export Progress JSON** to send notes via AirDrop/Messages, or **Download Obsidian Note (`.md`)** for your vault.

## Companion Guides & Verification

- Grounded Reading Source: [Machines Beat Humans on a Reading Test. But Do They Understand? (*Quanta Magazine*)](https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/)
- Grounded Homework Brief: [Homework-Mimi-04 (`ITPNYU/ICM-2026-Media`)](https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04)

```bash
npm test      # Run Node assertions on HTML, PWA, SVG contrast, and JS modules
npm run build # Build static dist/ and offline portable.html
just check    # Run tests, build, zizmor workflow audit, and gitleaks scan
```
