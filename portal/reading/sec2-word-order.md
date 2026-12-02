---
title: §2 · Word Order & Writing Their Own Rules
---

# §2 · Writing Their Own Rules (*"Man Bit Dog"* vs. *"Dog Bit Man"*)

=== "English"
    **In 10 Seconds:** Pre-2018 **word embeddings** treated sentences like a bag of numbers: useful for word similarity (*king – man + woman ≈ queen*), yet completely blind to **word order**. **Pretraining** fixed this by making neural nets predict missing words across billions of real sentences until they discovered grammar rules themselves.

=== "中文 Reading Helper"
    **10 秒看懂：** 2018 年以前的 **词向量（Word Embeddings）** 就像只查单字词典，根本不管语序——在它眼里 **“人咬狗”** 和 **“狗咬人”** 用的词完全一样。后来通过 **海量文本预训练（Pretraining）**，让神经网络在几十亿句话里自己做“预测下一个词”的练习，它才自己摸索出了语法规则。

![Word Order vs Bag of Words](../assets/diagrams/sec2-word-order-syntax.svg)

---

## Key Points · 核心拆解

1. **The Hand-Coded Rulebook Failed (`人工写规则为什么行不通`)**
    - Linguists tried for decades to hand-write English grammar rules, like John Searle's **Chinese Room** (*中文屋思想实验* — following symbol-lookup rules without knowing meaning).
    - Real human writing has endless slang, idioms, and ambiguity — no hand-coded rulebook survives contact with the internet.
2. **Tal Linzen's Bag-of-Words Test (`词序决定现实`)**
    - NYU linguist Tal Linzen pointed out that **"a man bit the dog"** and **"a dog bit the man"** share the exact same 5 words.
    - Early embeddings blended word meanings without structure, collapsing *who* acted on *whom*.
3. **Self-Supervised Pretraining (`预训练 + 微调的两段式突破`)**
    - **Pretraining (`预训练`):** Read huge unlabeled text corpora and predict next/missing words (no human labelers needed!). OpenAI's first GPT hit `72.8` on GLUE this way in June 2018.
    - **Fine-Tuning (`微调`):** Take that grammar-savvy foundation and adapt it briefly to one exam (like GLUE).

---

!!! info "Interesting Fact · 趣味冷知识"
    **Your Week 12 *Random Word Scramble* sketch (`cgHx2OeKd`) has the EXACT same bug as pre-2018 NLP!** Both treat language as an unordered jar of words. Upgrading from Random Scramble (`0` memory) → Markov Chain (`1` word memory) → Transformer (`full-sentence` memory) is literally the mini-history of how NLP evolved!

??? question "Check Your Understanding · 自测一题"
    **What is the key difference between *Pretraining* and *Fine-Tuning*?**

    **Pretraining** learns general language structure from trillions of unlabeled words (*"read everything first"*), while **Fine-Tuning** specializes that pretrained brain onto one specific task (*"practice for tomorrow's specific test"*).

!!! tip "Homework-Mimi-04 · Possible 1✓ / 1? Angles for §2"
    - **✓ Understand:** Tal Linzen's *"man bit dog"* vs. *"dog bit man"* test shows clearly why bag-of-words representations miss sentence meaning even when every single word matches.
    - **? Question:** How much syntactic grammar emerges purely from predicting the next word across billions of sentences without anyone writing explicit grammar rules?
