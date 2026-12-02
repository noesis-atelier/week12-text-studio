---
title: SOTA Open-Source Stack, Skills & Upstreams
---

# SOTA Open-Source Stack, Skills & Upstreams (`开源工具链与设计规范`)

Every part of **Week 12 · Modern LLM & Reading Studio** is built strictly on verified, OSI-licensed open-source tools and craft systems — zero proprietary lock-in, zero bloated custom frameworks.

---

=== "English"
    **How the SOTA Toolchain Works Together:**

    1. **Publishing & Reading (`Zensical 0.1.4` + `Pandoc 3.14` → `Readest`):** Multi-page static portal with instant search and bilingual tabs, compiled directly into a validated **EPUB3** book (`week12-modern-llm-guide.epub`) for **Readest** TTS audio and highlights.
    2. **Print Typesetting & Spaced Recall (`Typst 0.15.1 + CeTZ` + `genanki` + `FSRS-6` → `Anki`):** Crisp Mac/iPad printable PDF handouts (`week12-modern-llm-handout.pdf`) paired with a 32-card **FSRS-6** active-recall `.apkg` deck (`week12-modern-llm-cards.apkg`).
    3. **Diagrams & Knowledge Vault (`D2 0.10.0` + `Obsidian` + `kepano/obsidian-skills`):** Declarative vector diagrams, Mermaid knowledge graphs, and Mac-native `.md` / `.canvas` notes.
    4. **Interactive Creative Coding (`p5.js 2.3.4` + `ml5.js 1.4.0`):** Offline-bundled browser runtimes powering the live Scramble, Markov, BPE/Attention Lab, and Teachable Machine sandboxes.

=== "中文 Reading Helper"
    **为什么这套开源栈做到“极简、耐用、可离线”：**

    1. **双语门户与电子书（`Zensical 0.1.4` + `Pandoc 3.14` → `Readest`）：** 静态多页知识库支持中英标签切换与本地搜索，同一份 Markdown 源文件直接编译为 **EPUB3** 电子书，放进 **Readest** 听书与划线。
    2. **打印讲义与间隔记忆（`Typst 0.15.1 + CeTZ` + `genanki` + `FSRS-6` → `Anki`）：** 生成护眼高对比 A4/iPad 打印 PDF 讲义，并配合 FSRS-6 算法生成 32 张主动回忆记忆卡包。
    3. **图表与个人知识库（`D2 0.10.0` + `Obsidian` + `kepano/obsidian-skills`）：** 用代码画矢量图和概念白板，零厂商锁定。
    4. **创意编程运行环境（`p5.js 2.3.4` + `ml5.js 1.4.0`）：** 本地离线打包，无需外网 CDN 即可在浏览器跑通所有互动实验。

---

## 1. Core Publishing, Typesetting & Study Toolchain

| Tool / Runtime | Version | License (SPDX) | Role in Week 12 Studio |
|---|---|---|---|
| **[Zensical](https://github.com/zensical/zensical)** | `0.1.4` | `MIT` | Strict static learning portal builder (`zensical build --clean --strict`) |
| **[Pandoc](https://github.com/jgm/pandoc)** → **[Readest](https://github.com/readest/readest)** | `3.14` → `0.12.26` | `GPL-2.0-or-later` / `AGPL-3.0` | CLI-only EPUB3 book compiler paired with **Readest** for TTS, highlights & dark themes |
| **[Typst](https://github.com/typst/typst)** + **[CeTZ](https://github.com/cetz-package/cetz)** | `0.15.1` | `Apache-2.0` | Print-ready & iPad-annotated PDF study handouts (`week12-modern-llm-handout.pdf`) |
| **[genanki](https://github.com/kerrickstaley/genanki)** + **[FSRS-6 (`py-fsrs`)](https://github.com/open-spaced-repetition/py-fsrs)** → **Anki** | `0.13.1` + `6.3.4` | `MIT` → `AGPL-3.0-or-later` | Deterministic 32-card active-recall `.apkg` deck (`week12-modern-llm-cards.apkg`) |
| **[D2](https://github.com/terrastruct/d2)** | `0.10.0` | `MPL-2.0` | Declarative architecture & reading-flow SVG diagram compiler |
| **Obsidian** + **[kepano/obsidian-skills](https://github.com/kepano/obsidian-skills)** | `1.15.1` | Proprietary / `MIT` | Local-first Markdown notes, YAML properties & JSON `.canvas` concept maps |
| **[p5.js](https://github.com/processing/p5.js)** | `2.3.4` | `LGPL-2.1` | Creative coding runtime for text deconstruction & Markov sketches (`vendor/`) |
| **[ml5.js](https://github.com/ml5js/ml5-next-gen)** | `1.4.0` | `MIT` | Browser `imageClassifier` runtime for Teachable Machine experiments (`vendor/`) |

---

## 2. Design Craft, Visual Systems & Learning Intelligence Upstreams

| Upstream Skill / Repo | License (SPDX) | Focus Area | How It Shapes This Studio |
|---|---|---|---|
| **[pbakaus/impeccable](https://github.com/pbakaus/impeccable)** | `Apache-2.0` | Design critique & craft tokens | Keeps reading typography (`70ch`, `1.76` line-height) calm and scannable |
| **[Nutlope/hallmark](https://github.com/Nutlope/hallmark)** | `MIT` | Anti-generic visual systems | Enforces the **Obsidian Editorial Dark** palette (`#111214`, `#15171a`, `#5fb8a6`, `#7aa7d9`, `#d9a45b`) |
| **[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)** | `MIT` | Visual explainer discipline | Structures multi-panel SVGs with clear hierarchy and zero text clipping |
| **[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)** | `MIT` | Art direction & visual taste | Guides layout balance, dark contrast discipline, and interactive lab aesthetics |
| **[Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything)** | `MIT` | Teaching knowledge graphs | Inspires the Mermaid concept knowledge graph linking Week 12 roots to Modern LLMs |
| **[HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor)** | `Apache-2.0` | Personalized tutoring workflows | Guides progressive `10-second summary -> visual -> recall check` chapter pacing |
| **[THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC)** | `MIT` | Interactive classroom learning | Shapes multi-perspective walkthroughs (Reading Room, Interactive Studio, Homework Hub) |

---

!!! info "Full Machine-Readable Provenance · 完整开源清单"
    Every upstream dependency and license pin is tracked in the repository root's **`UPSTREAM.md`** and **`upstream-map.toml`**, and verified offline via `zizmor` and `gitleaks` on every build.
