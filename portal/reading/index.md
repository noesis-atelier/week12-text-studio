---
title: Guided Reading Overview (§1–§5)
---

# Guided Reading: *Machines Beat Humans on a Reading Test. But Do They Understand?*

Each section below has its **own calm page** with diagrams, bilingual EN + 中文 breakdowns, real fun facts, and ready-to-adapt `1✓ / 1?` highlights.

![Your 4-Step Reading Flow](../assets/diagrams/reading-manifest-map.svg)

=== "English"
    - **Source Article:** John Pavlus in *Quanta Magazine* (Oct 17, 2019) — [Read Original Essay ↗](https://www.quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/)
    - **NYU Shared Annotation Doc:** [Class Google Doc ↗](https://docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI/edit?usp=sharing) *(Pick **1✓** thing you understand + **1?** thing you don't — don't repeat classmates!)*

=== "中文 Reading Helper"
    - **阅读原文：** John Pavlus 发表于《Quanta Magazine》（2019-10-17）。这里为你按五个章节拆成了无压力的图解导读，避免大段英文劝退。
    - **课堂作业要求：** 在课程共享 Google Doc 中，选出 **1 个你理解了的点（✓）** 和 **1 个你不懂的问题（?）** 做高亮和批注，不要与同学重复。

---

## Chapters (§1–§5)

| Chapter | Core Idea | Key Concept |
|---|---|---|
| **[§1 · GLUE Leap](sec1-glue-leap.md)** | Computers jumped from `69` (D+) to `87+` past humans in 6 months | GLUE vs. Clever Hans test-taking |
| **[§2 · Word Order](sec2-word-order.md)** | *"a man bit the dog"* ≠ *"a dog bit the man"* | Pretraining induces grammar without hand rules |
| **[§3 · BERT's 3-Part Recipe](sec3-bert-recipe.md)** | Pretraining + Treelike Attention + Mad-Libs `[MASK]` | Transformer reads left & right at once |
| **[§4 · Recipe vs. Science](sec4-recipe-vs-science.md)** | RoBERTa / ALBERT leaderboard racing vs. real understanding | Pie-baking tweaks don't prove comprehension |
| **[§5 · Clever Hans](sec5-clever-hans.md)** | Removing accidental `"not"` clues dropped BERT `77 → 53` | HANS, Adversarial Filtering & SuperGLUE |

!!! tip "Tip for Avoiding Duplicate Highlights · 防撞车技巧"
    Most classmates annotate Paragraph 1–3 (`§1`). Jump straight to **[§3](sec3-bert-recipe.md)**, **[§4](sec4-recipe-vs-science.md)**, or **[§5](sec5-clever-hans.md)** to find unique passages nobody claimed yet!

---

## Essential Notes: What Does It Mean to Understand? (`核心笔记：什么才是“理解”？`)

=== "English"
    Synthesizing `§1–§5` gives four concrete diagnostics separating **statistical pattern-matching** from **genuine understanding**:

    1. **John Searle's Chinese Room (Syntax ≠ Semantics):** Manipulating symbols by lookup rules can imitate fluency without grounding words in real-world meaning or intent.
    2. **Clever Hans Effect (`77 → 53`):** In the Argument Reasoning Comprehension Task, matching accidental cue words like `"not"` gave 61% accuracy; scrubbing those cues dropped BERT from `77` down to `53` (coin-flip guessing) while humans stayed at `80`.
    3. **Tal Linzen's Role-Binding (`HANS`):** Pre-2018 word embeddings could not tell `"a man bit the dog"` from `"a dog bit the man"`; true understanding preserves subject–verb–object roles under reversed phrasing.
    4. **Goodhart's Law:** Once GLUE `80.5+` becomes the target, leaderboard tuning overfits dataset quirks—motivating Yejin Choi's adversarial filtering and `SuperGLUE`.

    **NYU Google Doc (`1WF1r`) Non-Duplication Checklist:**
    - [ ] Scan classmate highlights in the shared NYU Google Doc first (prefer `§3–§5` to avoid `§1` collisions).
    - [ ] Mark **1✓ Understand** on an unclaimed passage and explain *why* it clicked.
    - [ ] Mark **1? Question** with a specific conceptual question.
    - [ ] Draft your own reflection on *"What does it mean to understand something?"*

=== "中文 Reading Helper"
    综合 `§1–§5`，可以用四个标尺区分**表面统计拟合**与**真正理解**：

    1. **John Searle“中文屋”（句法 ≠ 语义）：** 按规则搬运符号即使输出流畅，也不等于理解词句在现实世界中的所指与意图。
    2. **聪明汉斯效应（`77 → 53`）：** 在论证推理任务中，仅凭 `"not"` 等偶然词线索就能拿到 61%；一旦清洗这些线索，BERT 从 `77` 跌至 `53`（接近抛硬币），人类仍稳在 `80`。
    3. **Tal Linzen 句法角色（`HANS`）：** 早期词向量把“人咬狗”和“狗咬人”混为一谈；真理解能在词序反转后依然分清施事与受事。
    4. **古德哈特定律：** 当排行榜高分成为优化目标时，模型往往利用数据集捷径刷分，必须靠对抗过滤与 `SuperGLUE` 检验。

    **共享文档（`1WF1r`）防撞车清单：**
    - [ ] 先浏览同学已划线的段落（优先去 `§3–§5` 找冷门段落）。
    - [ ] 划出 **1✓ 我理解的点** 并附简短理由。
    - [ ] 划出 **1? 我的疑问** 并提出具体问题。
    - [ ] 写下你对“什么是理解”的个人回答。

---

## `[Editable Starter · EN / 中文]` Sample `1✓`, `1?` & Meaning Drafts

> Personalize these drafts in your own voice (and pick an unclaimed passage in the shared NYU Doc before pasting).

=== "EN Editable Starter"
    ```markdown
    - 1✓ Understand (§5): Scrubbing accidental cue words like "not" collapsed BERT from 77 to 53, proving neural networks readily exploit Clever Hans dataset shortcuts unless adversarially filtered.
    - 1? Question (§5): If every crowd-sourced dataset leaks subtle annotator habits, can static benchmarks like SuperGLUE ever fully rule out Clever Hans shortcuts?
    - What does it mean to understand?: True understanding holds up when surface hints are removed—you can invert roles ("man bit dog" vs "dog bit man"), generalize to novel cases, and connect symbols to real-world meaning.
    ```

=== "中文 Editable Starter"
    ```markdown
    - 1✓ 我理解的点（§5）：清除 "not" 等偶然线索词后，BERT 分数从 77 跌到 53，直观说明高分并不等于真理解，模型极易走数据集捷径。
    - 1? 我的疑问（§5）：既然人工标注的数据集总会残留统计习惯，静态基准测试（包括 SuperGLUE）如何才能彻底避免“聪明汉斯”效应？
    - 什么是理解：真正的理解能在去掉表面提示后依然成立，既能区分“人咬狗”和“狗咬人”的因果角色，也能把语言符号联系到真实语境与经验。
    ```
