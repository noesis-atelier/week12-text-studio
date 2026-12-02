---
title: Start Here · Week 12 Studio
---

# Week 12 · Text, Understanding & Modern LLMs

**Welcome to the calm, organized SOTA Reading Studio for NYU ITP ICM Week 12 (`Homework-Mimi-04`).** One clear concept per page — in **plain English + 中文**, with visual maps, interesting facts, a Readest EPUB3 book, and zero clutter.

![Week 12 at a Glance](./assets/diagrams/week12-big-idea.svg)

[Open Tufte + Distill Front Page (/) →](https://noesis-atelier.github.io/week12-text-studio/){ .md-button .md-button--primary }
[Open Single-HTML Copy (`week12-studio.html`)](./week12-studio.html){ .md-button }
[View Clean Manifest (`MANIFEST.json`)](./MANIFEST.json){ .md-button }
[Begin §1 Guided Reading →](reading/sec1-glue-leap.md){ .md-button }
[Open Tab 5 · Modern LLM Lab →](studio.html){ .md-button }
[Download Readest EPUB3 Book](./downloads/week12-modern-llm-guide.epub){ .md-button }
[Download Typst Print/iPad PDF](./downloads/week12-modern-llm-handout.pdf){ .md-button }
[Download Anki FSRS-6 Deck](./downloads/week12-modern-llm-cards.apkg){ .md-button }
[Open 5-Step Draft Exporter](./homework.html){ .md-button }

---

=== "English"
    - **Core Class Question:** Can computers take words apart, put them back together, and actually *understand* what sentences mean — or are they playing clever statistical tricks?
    - **4-Part Study Flow (~35 min):**

        1. **Guided Reading (`§1–§5`):** Read the *Quanta Magazine* story alongside clear visuals & bilingual notes.
        2. **Modern LLM Foundations:** Connect BERT (2018) directly to GPT, Claude, and Gemini today (BPE tokens, Embeddings, Self-Attention, RLHF, Hallucinations).
        3. **5-Step Homework:** Formulate your Scramble theory, post `1✓ / 1?` in the NYU Google Doc, watch the `ml5.js` video, and collect Final Project seeds.
        4. **Interactive Sandbox (Tab 5 LLM Lab) & Offline SOTA Pack:** Test live BPE slicing, Q·K attention, and Clever Hans scrubbing in `studio.html`, or study offline with **Readest EPUB3**, **Typst PDF**, and **Anki FSRS-6**.

=== "中文 Reading Helper"
    - **本周核心问题：** 计算机把语言拆分再重组，算真正“理解”语义吗？还是在利用统计规律投机取巧（像会做算术的“聪明汉斯”马）？
    - **四步学习路径（约 35 分钟）：**

        1. **精读导览（`§1–§5`）：** 每一页只讲清一个核心章节，中英对照 + 图解 + 趣味冷知识 + 自测题。
        2. **现代大模型（LLM）基础：** 把 2018 年的 BERT 衔接到今天的 GPT / Claude / Gemini（分词 BPE、词向量、自注意力、RLHF 对齐、幻觉本质）。
        3. **五步作业提交：** 写随机词改进假设 → 共享文档标注 `1✓ / 1?` → 看 `ml5.js` 视频 → 收集期末素材 → 一键生成 Wiki 提交行。
        4. **互动实验台（Tab 5 LLM Lab）与离线大礼包：** 在 `studio.html` 实测 BPE 切片、Q·K 注意力与“聪明汉斯”线索擦除，或下载 **Readest EPUB3 电子书**、**Typst 打印 PDF 讲义** 与 **Anki FSRS-6 记忆卡** 离线复习。

---

## Clean Learning Map

| Section | What You Learn | Best For |
|---|---|---|
| **[1. Guided Reading (§1–§5)](reading/index.md)** | Why BERT beat humans on GLUE (`69 → 87+`) and collapsed (`77 → 53`) when cue words were scrubbed | *Quanta* reading + `1✓ / 1?` Google Doc comments |
| **[2. Modern LLM Foundations](llm-foundations/index.md)** | How modern LLMs work end-to-end: Tokenization → Embeddings → Attention → Pretraining → RLHF | Deeper intuition on GPT, Claude & Gemini |
| **[3. Tab 5 · Modern LLM Lab](studio.html)** | Interactive BPE subword slicer (`"strawberry"`), Q·K word-order switcher, Clever Hans slider + `p5.js` / `ml5.js` | Hands-on intuition in the browser |
| **[4. 5-Step Homework Guide](homework/index.md)** | Step-by-step instructions + one-click Draft Exporter (`./homework.html`) | Finishing `Homework-Mimi-04` quickly |
| **[5. SOTA Downloads & Tools](tools/index.md)** | Readest EPUB3 book, Typst Print/iPad PDF handout, 24-card Anki FSRS-6 deck & [Open-Source Stack](tools/sota-stack.md) | Offline iPad/iPhone study & spaced recall |

!!! info "Interesting Fact · 趣味冷知识"
    The original *Quanta Magazine* article was published on **October 17, 2019** — almost a year after Google open-sourced **BERT**. Within 3 years of BERT proving that *pretraining + self-attention* works, scaling that exact Transformer idea produced ChatGPT, Claude, and Gemini!
    **冷知识：** 这篇 *Quanta* 文章写于 2019 年，当时 BERT 刚震动学术界不到一年。三年后，把同样的 Transformer 预训练架构放大数千倍，就诞生了今天的 ChatGPT、Claude 和 Gemini。

??? question "Check Your Understanding · 快速自测"
    **Why start reading *Random Word Scramble* before *Quanta Magazine*?**
    Because seeing how random 0-memory picks fail makes it immediately obvious why BERT's *word-order* and *attention* breakthroughs mattered.
