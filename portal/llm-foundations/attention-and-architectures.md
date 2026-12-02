---
title: Self-Attention & Architectures
---

# Stage 3 · Self-Attention & Architectures (`Encoder` vs. `Decoder`)

=== "English"
    **In 10 Seconds:** **Self-Attention** is how a Transformer links *"it"* back to *"the trophy"* instead of *"the suitcase"*, regardless of distance. Each word generates a **Query (`Q`)**, **Key (`K`)**, and **Value (`V`)** vector so related words share context in parallel — turning static word embeddings into sentence-aware meaning.

=== "中文 Reading Helper"
    **10 秒看懂：** **自注意力（Self-Attention）** 是现代大模型的核心发动机——它让句子里的每个词都能在 **一步之内并行关注到任意距离的其他词**（就像先用图搜索配对主谓宾，再汇总含义）。通过三组小矩阵 **Query（我想找什么）、Key（我是谁）、Value（我携带什么信息）** 动态计算词语之间的关联强度。

![Encoder BERT vs Decoder LLMs](../assets/diagrams/encoder-vs-decoder.svg)

---

## 1. The Restaurant Analogy for `Q`, `K`, `V` (`通俗理解 Q/K/V`)

Suppose a sentence says: *"The tired **`student`** opened her book and **`she`** smiled."*

1. **Query (`Q` — Search Request):** The pronoun **`she`** asks: *"Who is a singular feminine person mentioned earlier?"*
2. **Key (`K` — Index Tag):** **`book`** advertises *"object, readable"*; **`student`** advertises *"person, singular"*.
3. **Score (`Q · Kᵀ / √d`):** **`she`** scores high similarity with **`student`** and low similarity with **`book`**.
4. **Value (`V` — Payload Mixed In):** **`she`** pulls in `student`'s meaning via Softmax weights!

With **Multi-Head Attention**, 32–128 attention heads run at once — one head tracks pronoun references, another links verbs to subjects, another aligns English and 中文 translations!

---

## 2. Two Major Transformer Families (`编码器 vs. 解码器`)

| Family | Masking Rule | Best At | Famous Models |
|---|---|---|---|
| **Encoder-Only** | **Bidirectional** (sees Left ↔ Right; hides `[MASK]` blanks) | Search ranking, embeddings, sentiment, GLUE reading tests | **BERT**, **RoBERTa**, **ALBERT** |
| **Decoder-Only** | **Causal** (only sees Left → Right; cannot peek ahead) | Writing essays, coding, tool use, step-by-step chat reasoning | **GPT-4**, **Claude**, **Gemini**, **Llama** |

---

!!! info "Interesting Fact · 趣味冷知识"
    **Context Windows Grew 2,000× in 6 Years:** Early **BERT (2018)** could only read **512 tokens** (~1 single page of a book) at once! Modern Transformer Decoders (using **KV Caching** and **FlashAttention**) can attend across **1,000,000+ tokens** — an entire multi-volume textbook or full software codebase in one single pass!

??? question "Check Your Understanding · 自测一题"
    **Why does ChatGPT / Claude / Gemini use a *Decoder* instead of an *Encoder* like BERT?**

    Decoders use a **causal mask** (blocking future tokens on the right), which matches real-time text generation word-by-word (`Left -> Right`) and reuses cached past `K/V` vectors cleanly at high speed!

!!! tip "Connection to Quanta §3 · 关联精读原文"
    When Anna Rogers or Jakob Uszkoreit describes BERT forming **"treelike patterns"** across sentences, that is literally **Self-Attention** connecting subjects, verbs, and objects directly without stepping word-by-word!
