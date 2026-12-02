---
title: Readest EPUB3 & Interactive Apps
---

# SOTA Viewing Platforms · Readest EPUB3, Typst PDF, Anki FSRS-6 & Interactive Labs

Choose whichever screen fits your moment — **everything stays clean, dark, illustrated, and synced.**

[Open Single-HTML Studio (SSOT) →](../../week12-studio.html){ .md-button .md-button--primary }
[View Clean Manifest (`MANIFEST.json`)](../../MANIFEST.json){ .md-button }
[Download Readest EPUB3 Book →](../../downloads/week12-modern-llm-guide.epub){ .md-button }
[Download Typst Print/iPad PDF →](../../downloads/week12-modern-llm-handout.pdf){ .md-button }
[Download Anki FSRS-6 Deck (.apkg) →](../../downloads/week12-modern-llm-cards.apkg){ .md-button }
[Open Tab 5 · Modern LLM Lab](../../studio.html){ .md-button }
[Open Homework Draft Exporter (8 Components / 5 Sections)](../../homework.html){ .md-button }

---

## 3 SOTA Offline Study Downloads (`离线学习三件套`)

| Download | Tooling | Format & Best Use | File |
|---|---|---|---|
| **Readest EPUB3 Book** | Pandoc `3.14` → Readest | Full bilingual (`EN + 中文`) book with 14 dark SVGs, `<details>` recall checks & TTS voice audio | [`week12-modern-llm-guide.epub`](../../downloads/week12-modern-llm-guide.epub) |
| **Typst Print / iPad PDF** | Typst `0.15.1` + CeTZ | Crisp printable & Apple Pencil handout covering `§1–§5`, Modern LLM Foundations & EN/中文 key | [`week12-modern-llm-handout.pdf`](../../downloads/week12-modern-llm-handout.pdf) |
| **Anki FSRS-6 Card Deck** | `genanki` + `py-fsrs` (`FSRS-6`) | 32 active-recall & cloze flashcards spanning *Quanta* reading, BPE `"strawberry"`, `Q/K/V`, `RLHF` & `ml5.js` | [`week12-modern-llm-cards.apkg`](../../downloads/week12-modern-llm-cards.apkg) |

---

=== "English"
    1. **Readest EPUB3 (`week12-modern-llm-guide.epub`):**
        - Open directly in **`Readest.app`** on Mac, or tap **Share → Open in Readest / Apple Books** on iPhone/iPad.
        - Includes all bilingual chapters (`EN + 中文`), embedded dark SVG diagrams, `<details>` self-checks, and TOC navigation.
    2. **Typst Print/iPad PDF (`week12-modern-llm-handout.pdf`) & Anki FSRS-6 Deck (`week12-modern-llm-cards.apkg`):**
        - Print or annotate the **Typst** handout on iPad alongside the reading.
        - Double-click the `.apkg` file (or AirDrop to AnkiMobile) to import all **32 FSRS-6 flashcards** into Anki, then open **Deck Options → FSRS → Enable FSRS** (set Desired Retention to `0.90`) so Anki's native FSRS-6 scheduler manages your review intervals.
    3. **Interactive Playgrounds (`Tab 5 Modern LLM Lab` + `p5.js` + `ml5.js`):**
        - **[p5.js + ml5.js Studio · Tab 5 Modern LLM Lab](../../studio.html):** Test BPE subword slicing (`"strawberry"`), Q·K word-order attention (`"a man bit the dog"` vs. `"a dog bit the man"`), Clever Hans `"not"` cue scrubbing (`77 → 53`), Random Scramble vs. Markov Chains, and `ml5.imageClassifier`.
        - **[Homework Draft Exporter (5 Sections Covering All 8 Components)](../../homework.html):** Auto-fill & export your formatted Markdown blog post and GitHub Wiki line.
        - **[Tap-to-Mark Reading Room](../../reader.html):** Tap sentences to mark `✓` / `?` or download an AirDrop-ready **[Single-File Portable HTML](../../portable.html)**.
    4. **Open-Source Architecture & Skills:**
        - See **[SOTA Open-Source Stack & Upstreams](sota-stack.md)** for full SPDX provenance and tooling details.

=== "中文 Reading Helper"
    1. **Readest 专业电子书阅读器（推荐长文精读 / 语音朗读 / iPad 高亮同步）：**
        - 点击上方 **Download Readest EPUB3 Book** 下载完整的 `.epub` 电子书。
        - 在 Mac 上直接用 **`Readest.app`** 打开，在 iPhone/iPad 上通过 **共享 → 在 Readest / 图书中打开**，即可享受目录跳转、TTS 语音朗读、双语高亮与夜间主题。
    2. **Typst 打印/iPad 讲义 PDF & Anki FSRS-6 记忆卡包：**
        - 下载 [`week12-modern-llm-handout.pdf`](../../downloads/week12-modern-llm-handout.pdf) 用于打印或 iPad 手写批注。
        - 下载 [`week12-modern-llm-cards.apkg`](../../downloads/week12-modern-llm-cards.apkg) 导入 **Anki**，内置 **32 张 FSRS-6 间隔记忆卡片**（含 `"strawberry"` BPE、Q/K/V、Encoder vs Decoder、RLHF 与 `ml5.js`）。导入后请在牌组选项开启 **Deck Options → FSRS → Enable FSRS**（目标记忆保持率 `0.90`），即可启用原生 FSRS-6 调度。
    3. **配套交互工具（新增 Tab 5 现代大模型实验室）：**
        - **[p5.js + ml5.js Studio（含 Tab 5 Modern LLM Lab）](../../studio.html)：** 互动体验 BPE 子词切分、词序注意力对比与“聪明汉斯”线索擦除实验，同时保留随机抽词、马尔可夫链与 `ml5` 图像分类器。
        - **[作业草稿一键生成台（5 栏覆盖全部 8 项任务）](../../homework.html)：** 一键汇总笔记，生成完整博客文章与课程 Wiki 链接。
        - **[便携单文件离线版](../../portable.html)：** 可直接 AirDrop 发送的零依赖单个 `.html` 文件。
    4. **开源工具链说明：**
        - 前往 **[SOTA 开源工具链与设计规范](sota-stack.md)** 查看 Zensical、Typst、FSRS-6、D2 与所有设计技能来源。

!!! info "Tip · Readest 支持夜间模式 + 语音朗读"
    The generated `week12-modern-llm-guide.epub` is valid **EPUB 3** (built via **Pandoc 3.14**) with adaptive CSS so **Dark, Light, and Sepia themes inside Readest** all render legibly with framed dark SVG diagrams!
