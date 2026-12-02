---
title: Modern LLM Foundations · Big Picture
---

# Modern LLM Foundations: From Random Word Scramble to Chatbots

Everything you learn in Week 12 — breaking strings apart, counting words, Markov chains, and BERT — forms the **exact foundation of modern Large Language Models** (`ChatGPT`, `Claude`, `Gemini`).

![Modern LLM Foundation Pipeline](../assets/diagrams/llm-foundation-pipeline.svg)

=== "English"
    **The 5-Stage Evolution in Plain Words:**
    1. **Tokenization (`BPE`):** Split text into frequent word pieces (`"strawberry" -> ["str","aw","berry"]`).
    2. **Embeddings:** Turn every token ID into a meaningful point on a multi-dimensional map.
    3. **Self-Attention:** Let every token ask all other tokens *"who depends on whom?"* (`Q · K / √d -> V`).
    4. **Pretraining:** Read trillions of words predicting the next token until grammar and world knowledge emerge.
    5. **Post-Training (`SFT + RLHF`):** Teach the autocomplete engine to follow instructions helpfully and honestly.

=== "中文 Reading Helper"
    **五步看清现代大语言模型（LLM）全貌：**
    1. **分词（Tokenization / BPE）：** 把文本切成高频子词碎片，既控制词表大小又能拼出任何生僻词或代码。
    2. **词向量空间（Embeddings）：** 把每个子词编号映射到几千维的语义坐标里，语义相近的词距离也近。
    3. **自注意力机制（Self-Attention）：** 句子里每个词同时向所有词“提问-匹配-汇总”，动态分清主谓宾和代词指代。
    4. **海量预训练（Pretraining）：** 在万亿级文本上反复练习“预测下一个词”，自发涌现出语法、编程与常识。
    5. **后训练对齐（SFT + RLHF）：** 通过优质问答示范和人类偏好奖励，把“文本续写机”变成靠谱的对话助手。

---

## Explore Each Foundation Pillar

| Pillar | What You Will Discover | Deep-Dive Page |
|---|---|---|
| **1. Tokens & Vectors** | Why LLMs see subword IDs instead of letters (*and why counting `'r'` in strawberry is weirdly hard!*) | [Tokenization & Embeddings →](tokenization-and-embeddings.md) |
| **2. Self-Attention & Models** | `Q/K/V` Queries-Keys-Values + Encoder (BERT) vs. Decoder (GPT / Claude / Gemini) | [Self-Attention & Architectures →](attention-and-architectures.md) |
| **3. Training & Limits** | Pretraining → SFT → RLHF, Chinchilla Scaling Laws, and why Hallucinations still happen | [Training, Scaling & Hallucinations →](training-scaling-and-hallucinations.md) |

!!! info "Interesting Fact · 趣味冷知识"
    **Zero Grammar Teachers Required:** Nobody hand-programmed Python syntax, Mandarin tones, medical terminology, or Shakespeare's meter into GPT or Claude. All of those abilities compressed organically inside neural weights solely by playing **"guess the next token"** trillions of times cleanly!

??? question "Check Your Understanding · 自测一题"
    **Why wasn't Pretraining alone enough to create ChatGPT?**
    - A purely pretrained model is just an internet **text completer**: if you ask *"What is photosynthesis?"*, it might simply output another quiz question (*"What is cellular respiration?"*) instead of answering you! **SFT + RLHF** teaches it to act like a helpful conversational assistant.
