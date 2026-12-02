---
title: §3 · BERT's 3-Part Recipe
---

# §3 · A Powerful Recipe (*Pretraining + Attention + Mad-Libs*)

=== "English"
    **In 10 Seconds:** Think of **BERT** as a prebaked pie crust researchers could download and top with any task. Researcher Omer Levy breaks BERT's breakthrough into 3 combined ingredients: **(1) Deep Pretraining**, **(2) Non-sequential Transformer Self-Attention**, and **(3) Two-way Masked Language Modeling** (*Mad-Libs blanks*).

=== "中文 Reading Helper"
    **10 秒看懂：** 研究者 Omer Levy 把 BERT 的成功总结成 **“三件套配方”**（就像做派前先烤好的通用派皮）：**(1) 深度预训练** + **(2) Transformer 非顺序自注意力机制**（跨词直接连线主谓宾，像叠加语法树） + **(3) 双向完形填空 `[MASK]` 训练**（同时看左看右来猜词）。

![BERT Treelike Attention and Masked LM](../assets/diagrams/sec3-bert-treelike-mask.svg)

---

## Key Points · 核心拆解

1. **Non-Sequential "Treelike" Attention (`跳过废词的树状关联`)**
    - Earlier networks (RNNs) read strictly word-by-word from left to right and forgot long-distance links.
    - Jakob Uszkoreit's **Transformer** lets every word look directly at every other word in parallel — tying **`bites`** straight to its subject **`dog`** and object **`man`**, ignoring filler tokens.
2. **Bidirectional Mad-Libs (`[MASK]` 双向填空)**
    - Previous generators (GPT-1) only looked **left-to-right**, missing clues that appear *after* a word.
    - BERT hides random middle words — *"George Bush was **`[MASK]`** in Connecticut in 1946"* — forcing the model to fuse context from **both directions at once**.
3. **Why "Pie Crust" Architecture Spread Fast (`开源共享与迁移学习`)**
    - Google shared BERT's pretrained weights freely, so small labs no longer needed million-dollar compute to start — they just fine-tuned the pie crust!

---

!!! info "Interesting Fact · 趣味冷知识"
    **"Attention Is All You Need" (2017)** originally had **8 authors** at Google — and **every single one of them eventually left Google** to co-found or lead major AI companies (including Character.AI, Cohere, Adept, Essential AI, Near, and Inceptive)! That 15-page paper gave us the **`T`** in both **BERT** and Chat**GPT**!

??? question "Check Your Understanding · 自测一题"
    **Why does Masked Language Modeling (`[MASK]`) understand context better than predicting strictly left-to-right?**

    Because a word's meaning often depends on words **after** it (e.g., *"river **bank**"* vs. *"credit **bank**"* — you might only know which *"bank"* until reading later words!).

!!! tip "Homework-Mimi-04 · Possible 1✓ / 1? Angles for §3"
    - **✓ Understand:** BERT fuses deep pretraining, treelike Transformer attention linking distant words, and two-way Mad-Libs `[MASK]` prediction into one reusable foundation.
    - **? Question:** Inside Transformer attention layers, how do parallel attention heads naturally split roles (some tracking syntax links, others tracking long-range pronouns)?
