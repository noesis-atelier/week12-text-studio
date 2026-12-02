---
title: Tokenization & Embeddings
---

# Stage 1 & 2 · Tokenization (`BPE`) & Semantic Embeddings

=== "English"
    **Before any LLM can "think", it turns text into numbers.** First **BPE Tokenization** slices words into common subword chunks; next, an **Embedding table** converts each integer chunk ID into a geometric coordinate vector capturing meaning and nuance.

=== "中文 Reading Helper"
    **大模型“读懂”文字前，先把文字变成几何数字：** 第一步用 **BPE 子词分词**把句子切成整数 ID 序列；第二步查 **词向量矩阵（Embeddings）**，把每个 ID 变成高维空间里的坐标箭头，意义相近的词方向一致。

![BPE Tokenization and Semantic Vector Geometry](../assets/diagrams/llm-tokenization-geometry.svg)

---

## 1. Why Subwords (`BPE`), Not Whole Words or Letters?

| Granularity | Vocabulary Size | Sequence Length | Limitation vs. BPE Winner |
|---|---|---|---|
| **Characters** (`c`, `a`, `t`) | Tiny (~100) | **Huge** | Models waste attention just spelling out syllables |
| **Whole Words** (`cat`, `unbelievable`) | Giant (`1,000,000+`) | Short | Crashes on typos, emojis, code identifiers, and new slang |
| **Subwords (`BPE`)** (`100k` tokens) | Balanced (~50k–128k) | Compact | **Modern Standard:** handles English, 中文, code & unseen words! |

---

## 2. Embeddings: Meaning as Geometry (`含义即几何方向`)

- Each token ID looks up a row of learned floating-point numbers (often `4,096+` dimensions in modern models).
- **Vector Math Works:** Famous experiments showed directions encode concepts — `vector("king") - vector("man") + vector("woman") ≈ vector("queen")`.
- **Critical Limitation from §2:** A static embedding lookup *alone* still ignores sentence order (*"man bit dog"* vs. *"dog bit man"*). **Positional Encodings (`RoPE`)** + **Self-Attention** add exact order awareness!

---

!!! info "Interesting Fact · 趣味冷知识"
    **Why did early LLMs fail *"How many `r`'s in `strawberry`?"***
    Because **BPE tokenizers never show the model raw letters**! To many LLMs, `"strawberry"` enters as a couple of pre-chunked integer IDs like `["str", "aw", "berry"]` — asking the model to count letters inside an opaque integer ID is like asking you how many strokes a word has if someone only reads you its library catalog number!

??? question "Check Your Understanding · 自测一题"
    **What is the key job difference between `splitTokens()` in Mimi's p5.js sketch and BPE tokenization in LLMs?**

    `splitTokens()` splits naively on spaces (`"running"` and `"runner"` become completely unrelated tokens), whereas **BPE** splits common stems (`"run"` + `"ning"`, `"run"` + `"ner"`) and merges frequent byte pairs so the model shares meaning across word families and languages!

!!! tip "Compare in p5.js Studio · 代码对比"
    Remember Mimi's sketch `-mE9aOLiU` (`word_count`)? It maps each word string to a frequency count. An LLM's **Embedding Layer** maps each subword token ID to a rich dense vector instead of a single number!
