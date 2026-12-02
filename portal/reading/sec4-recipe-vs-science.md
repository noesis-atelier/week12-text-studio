---
title: §4 · Recipe vs. Science
---

# §4 · Refining the Recipe (*Pie Baking vs. Real Science*)

=== "English"
    **In 10 Seconds:** Throughout 2019, labs raced to beat each other on the GLUE leaderboard with tuned BERT clones like **RoBERTa** and **ALBERT**. Linguist Tal Linzen sounded the alarm: tweaking training recipes (*more data, bigger batches*) proves better engineering — **not** that machines actually understand English.

=== "中文 Reading Helper"
    **10 秒看懂：** 2019 年各大实验室每周都在刷榜——Meta 推出 **RoBERTa**（更大数据集、去掉下一句预测、训练更久），Google 推出 **ALBERT**，分数轮流拿第一。但语言学家 Tal Linzen 指出：**微调超参数就像烤派精进配方，分数更高并不等于解开了“机器到底理不理解语言”的科学难题。**

![Pie-Baking Recipe vs Scientific Check and Goodhart's Law](../assets/diagrams/sec4-recipe-vs-science.svg)

---

## Key Points · 核心拆解

1. **Leaderboard Engineering (`刷榜竞赛：RoBERTa 与 ALBERT`)**
    - Researchers discovered BERT had actually been **undertrained**. Simply feeding cleaner web text, training longer, and adjusting masking (**RoBERTa**) pushed scores higher immediately.
    - Every week brought a new name climbing 0.5 points past the last champion.
2. **Pie-Baking Recipe vs. Scientific Hypothesis (`食谱调优 vs. 科学检验`)**
    - Knowing *"baking at 375°F with colder butter tastes flakier"* makes a better pie, not a chemistry proof.
    - Similarly, higher GLUE accuracy didn't answer: *Did the model learn genuine logic, or memorize subtle benchmark tells?*
3. **Modern LLM Bridge — Goodhart's Law (`好测指标会失效：古德哈特定律`)**
    - Once an exam becomes a public target (MMLU, HumanEval, GSM8K), models optimize for passing **that exact test** rather than general intelligence. Modern labs now constantly build **private, uncontaminated** benchmarks.

---

!!! info "Interesting Fact · 趣味冷知识"
    **Goodhart's Law (`古德哈特定律`):** *"When a measure becomes a target, it ceases to be a good measure."*
    In 2024–2025, researchers discovered popular LLMs scored **much lower** when slightly rewording familiar math benchmark problems (`GSM-Symbolic`) — proving that even giant modern models still lean on benchmark phrasing patterns when nobody checks closely!

??? question "Check Your Understanding · 自测一题"
    **What is the difference between getting an answer *right* and getting it *right for the right reasons*?**

    Getting it right only checks the final score; *right for the right reasons* checks whether the model still succeeds when formatting quirks, cue words, or surface phrasing are changed.

!!! tip "Homework-Mimi-04 · Possible 1✓ / 1? Angles for §4"
    - **✓ Understand:** Scaling BERT into RoBERTa/ALBERT is like perfecting a pie crust: compute and training tweaks raise leaderboard rank without explaining linguistic understanding.
    - **? Question:** How can researchers test whether a model solved a reasoning puzzle using genuine logic rather than training-set memorization?
