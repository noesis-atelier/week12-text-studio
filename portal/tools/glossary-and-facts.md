---
title: Bilingual Glossary & Fun Facts
---

# Bilingual Glossary & Interesting Facts (`中英双语核心词典`)

Quick lookup for every term from *Quanta Magazine* + **Modern LLM Foundations** + creative coding.

---

## Core Glossary (`核心词汇表`)

| Term | English Plain Definition | 中文通俗解释 |
|---|---|---|
| **GLUE / SuperGLUE** | 9-task English comprehension test (Sam Bowman, NYU) + harder 2019 follow-up | 英文自然语言理解权威基准测试（及升级版 SuperGLUE） |
| **Token (`BPE`)** | Frequent subword chunk ID fed into LLMs instead of whole words or raw letters | 子词切片单元（平衡词表大小与生词表达） |
| **Word Embeddings** | Numeric coordinate vectors representing word similarity (blind to order without attention) | 词向量坐标：把词汇意义映射为高维几何方向 |
| **Transformer** | Architecture connecting every word to every other word in parallel (`Attention Is All You Need`) | 现代大模型基石架构：摒弃逐词遗忘，支持并行注意力连接 |
| **Self-Attention (`Q/K/V`)** | Mechanism computing how much each token attends to other tokens in context | 自注意力机制：动态配对主谓宾与长距离指代 |
| **Encoder (`BERT`)** | Reads Left ↔ Right simultaneously via `[MASK]` blanks — strong at classification & reading tests | 编码器模型：双向理解上下文，擅长分类、检索与完形填空 |
| **Decoder (`GPT/Claude/Gemini`)** | Predicts the next token Left → Right + tuned via `SFT` & `RLHF` — strong at generation & reasoning | 解码器模型：自回归逐词生成，当今通用对话与编码助手的核心 |
| **Pretraining & Fine-Tuning** | Learning broad grammar from billions of sentences, then adapting to specific tasks | 先广读预训练打底，再针对特定任务做微调 |
| **SFT & RLHF** | Supervised Q&A examples + Human-preference reward alignment tuning | 监督微调与人类反馈强化学习（让大模型学会礼貌遵循指令） |
| **Clever Hans (`聪明汉斯`)** | Statistical shortcuts exploiting dataset quirks (`"not"` cue) instead of genuine logic | 表面捷径效应：利用数据集规律得分而非真正懂题（`77 → 53`） |
| **HANS / Adversarial Filtering** | Stress-test suites stripping cue giveaways to reveal shortcut reliance | 对抗性测试与清洗（把投机取巧的分数打回原形） |
| **Chinese Room (`中文屋`)** | John Searle's thought experiment contrasting syntax rule-following vs. true understanding | 哲学思想实验：只会查规则表照搬语法，算得上“真正理解”吗？ |
| **Regex Substitution (`正则替换`)** | Pattern cleanup such as `.replace(/[-_:;.,!?()]/g, "")` before token counting | 使用正则表达式批量清洗标点符号，便于词频与词链统计 |
| **Positional Encoding (`RoPE`)** | Signal added to token embeddings so attention distinguishes word order (`man bit dog` vs. `dog bit man`) | 位置编码：为并行的自注意力注入词序信息，区分施事与受事 |
| **Residual + `LayerNorm`** | Skip connections (`x + Sublayer(x)`) and normalization stabilizing deep Transformer gradients | 残差连接与层归一化：保障数十层 Transformer 稳定训练 |
| **Chinchilla Scaling** | Compute-optimal ratio (~20 training tokens per model parameter, Hoffmann et al. 2022) | Chinchilla 缩放律：算力最优时训练 token 数应约为参数量的 20 倍 |
| **Goodhart's Law (`古德哈特定律`)** | *"When a measure becomes a target, it ceases to be a good measure"* (explains benchmark gaming) | 当评测指标成为直接追求的目标时，它就不再是好指标 |
| **`p5.js 2.x async setup()`** | Modern `await loadStrings()` / `await ml5.imageClassifier()` replacing legacy `preload()` | 新版 `p5.js 2.x` 用异步 `async setup()` + `await` 取代旧版 `preload()` |

---

## Top 5 Fun Facts (`五大硬核趣味冷知识`)

1. **The Horse That Faked Math (`会做算术的马`):** Early 1900s Berlin horse **Clever Hans** tapped answers correctly only when questioners knew the answer and stood visible — reading tiny facial/posture micro-cues rather than counting.
2. **All 8 Transformer Authors Left (`Transformer 论文八位作者`):** Every one of the 8 Google researchers behind *"Attention Is All You Need" (2017)* left to found or lead frontier AI companies (Character.AI, Cohere, Adept, Essential AI, and more).
3. **Why LLMs Stumble on `"strawberry"`:** Subword **BPE tokenizers** hand the model integer token chunks rather than individual letters — making single-character spelling puzzles weirdly awkward compared to writing essays!
4. **`"not"` Alone Scored 61% (`一个单词骗过大模型`):** Scrubbing accidental cue words dropped BERT from near-human `77` straight to `53` coin-flip guessing.
5. **Markov Chains Started With Poetry (`马尔可夫链源于诗歌`):** In 1913, Andrey Markov counted letter transitions across 20,000 letters of Pushkin's poem *Eugene Onegin* — the direct ancestor of today's autocomplete intuition!
