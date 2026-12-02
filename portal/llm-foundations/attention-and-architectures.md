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

## 3. Offline Concept Bridge · Optional Transformer Reading (`b.terryjack`)

> **Why this bridge exists:** The optional syllabus reading (*What is a transformer?*, `medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190`) is frequently Cloudflare-blocked. Below is the complete self-contained EN + 中文 architecture guide covering every concept in that essay and beyond.

=== "English"
    1. **The RNN / Seq2Seq Bottleneck:** Older recurrent networks process tokens one-by-one from left to right, compressing long clauses into a single fixed hidden state where early subjects fade away.
    2. **Scaled Dot-Product Attention (`Attention(Q, K, V) = softmax(Q · Kᵀ / √d_k) · V`):** Dividing by `√d_k` keeps logits from growing so large that Softmax gradients vanish.
    3. **Positional Encoding (`Sinusoidal` / `RoPE`):** Pure self-attention treats a sentence like an unordered set, so Transformers add positional signals to every token embedding—keeping `"a man bit the dog"` distinct from `"a dog bit the man"`.
    4. **Residual Connections (`x + Sublayer(x)`) & `LayerNorm`:** Every attention and feed-forward block wraps a skip pathway plus layer normalization so gradients flow cleanly through dozens of layers without exploding or vanishing.

=== "中文 Reading Helper"
    1. **RNN / Seq2Seq 长句瓶颈：** 传统循环网络必须逐词顺序读取，把整句话硬塞进单个隐藏向量，长距离主谓宾关系极易衰减遗忘。
    2. **缩放点积注意力（`softmax(Q · Kᵀ / √d_k) · V`）：** 除以 `√d_k` 可避免向量维度变大后点积值极端化，从而防止 Softmax 梯度饱和。
    3. **位置编码（`Sinusoidal` / `RoPE`）：** 纯自注意力本身无视顺序，必须为每个词注入位置信号，才能区分“人咬狗”和“狗咬人”。
    4. **残差连接（`x + Sublayer(x)`）与 `LayerNorm`：** 跳跃通路与层归一化让深层 Transformer 在几十层堆叠下依然能够稳定反向传播训练。

---

## 4. Worked 4-Step `Q · K / √d_k` Intuition vs. Mimi's `word_chain`

Trace a single sentence — *"The animal didn't cross the street because **it** was too tired"* — to see how `BPE → Vector → Causal Attention → Logits` directly generalizes Mimi's `word_chain`:

=== "English"
    1. **BPE → Vector + Position:** `didn't` splits into subword tokens `["didn", "'t"]`; each token maps to a vector plus positional coordinate (upgrading Mimi's flat word strings so order is preserved).
    2. **Query–Key Scoring (`Q · K / √d_k`):** The pronoun `"it"` (or `"she"`) emits a Query asking *"which earlier noun can be tired?"* — dot-product against `"animal"`'s Key beats `"street"`, and dividing by `√d_k` keeps Softmax weights sharp instead of flat.
    3. **Causal Attention Weighted Blend (`· V`):** Whereas `word_chain[w]` only remembers 1–2 trailing words, causal attention blends `"animal"` and `"tired"` directly into `"it"`'s representation while masking future words.
    4. **FFN → Next-Token Logits:** An MLP + Softmax converts that context-rich vector into probabilities over the vocabulary — upgrading uniform `random(word_chain[w])` to context-aware prediction.

=== "中文 Reading Helper"
    1. **BPE 子词 → 语义向量 + 位置：** `didn't` 先切为 `["didn", "'t"]`，每个子词映射为向量并叠加位置编码（比课堂纯字符串数组多了“位置坐标”）。
    2. **查询-键打分（`Q · K / √d_k`）：** 代词 `"it"`（或 `"she"`）发出查询向量 `Q` 寻找“会感到疲惫的主语”；与 `"animal"` 的键 `K` 点积远高于 `"street"`，除以 `√d_k` 保证 Softmax 分布清晰锐利。
    3. **因果注意力加权汇总（`· V`）：** 不同于只看前 1–2 个词的 `word_chain[w]`，因果自注意力把 `"animal"` 与 `"tired"` 的值向量 `V` 跨距离融合进 `"it"`，同时遮挡后续未读词。
    4. **前馈网络 → 下一词概率 Logits：** 经过 MLP 与 Softmax 输出全词表概率——相当于把 `random(word_chain[w])` 升级为结合全文语境的概率预测。

---

!!! info "Interesting Fact · 趣味冷知识"
    **Context Windows Grew 2,000× in 6 Years:** Early **BERT (2018)** could only read **512 tokens** (~1 single page of a book) at once! Modern Transformer Decoders (using **KV Caching** and **FlashAttention**) can attend across **1,000,000+ tokens** — an entire multi-volume textbook or full software codebase in one single pass!

??? question "Check Your Understanding · 自测一题"
    **Why does ChatGPT / Claude / Gemini use a *Decoder* instead of an *Encoder* like BERT?**

    Decoders use a **causal mask** (blocking future tokens on the right), which matches real-time text generation word-by-word (`Left -> Right`) and reuses cached past `K/V` vectors cleanly at high speed!

!!! tip "Connection to Quanta §3 · 关联精读原文"
    When Anna Rogers or Jakob Uszkoreit describes BERT forming **"treelike patterns"** across sentences, that is literally **Self-Attention** connecting subjects, verbs, and objects directly without stepping word-by-word!
