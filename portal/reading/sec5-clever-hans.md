---
title: §5 · Clever Hans & Spurious Cues (77 → 53)
---

# §5 · Clever but Not Smart (*The `77 → 53` Collapse*)

=== "English"
    **In 10 Seconds:** On an argument-reasoning test where humans got `80` and BERT got `77`, scientists discovered BERT had secretly exploited an accidental statistical loophole: warrants containing the word **`"not"`** were right `61%` of the time. Once researchers scrubbed `"not"` out cleanly, **BERT crashed from `77` down to `53` — pure coin-flip guessing!**

=== "中文 Reading Helper"
    **10 秒看懂：** 在论证推理测试中，人类得 `80` 分、BERT 得 `77` 分，看似不相上下。但研究者一检查才发现：数据集里只要包含 **`"not"`（不）** 这个词的选项，有 **61%** 概率是正确答案！把这类无意间泄露的线索词清洗掉后，**BERT 分数直接从 `77` 暴跌到 `53`（和抛硬币瞎猜几乎一样）**——它就是那匹“聪明汉斯”马！

![Clever Hans Shortcuts vs Understanding](../assets/diagrams/clever-hans-vs-understanding.svg)

---

## Key Points · 核心拆解

1. **Caught Red-Handed (`77 → 53` 暴露“投机取巧”)**
    - BERT wasn't weighing moral arguments — it noticed crowdworkers subtly included words like `"not"` when writing true warrants!
    - When diagnostic tests removed surface word cues, human scores stayed high (`~80`) while BERT collapsed (`53`).
2. **Diagnostic Suites: HANS & Adversarial Filtering (`对抗性体检工具`)**
    - **HANS** (*Heuristic Analysis for NLI Systems*, Tal Linzen): tricks models using exact word overlap (*"The doctor was paid by the actor → Did the actor pay the doctor?"*).
    - **Adversarial Filtering** (Yejin Choi): algorithms intentionally scrub statistical giveaways from datasets, proving fine-tuned models excel at **narrow task distributions**, not open-world reading (**SuperGLUE** was created as a harder follow-up).
3. **Final Homework Bridge (`回答作业核心哲学题`)**
    - **What does it mean to understand something?** True understanding holds up under adversarial edits, tracks *who did what to whom*, and connects symbols to real-world consequences — unlike a Clever Hans shortcut!

---

!!! info "Interesting Fact · 趣味冷知识"
    **A Classic Modern Clever Hans Failure (*"The Reversal Curse"*):**
    Researchers found that even large modern LLMs trained on thousands of facts like *"Tom Cruise's mother is Mary Lee Pfeiffer"* could accurately answer *"Who is Tom Cruise's mother?"* — yet **failed completely** when asked the reverse question: *"Who is Mary Lee Pfeiffer's son?"* Memorizing text directionally is NOT the same as a human mental model!

??? question "Check Your Understanding · 自测一题"
    **What did BERT's drop from `77` to `53` prove scientifically?**

    Even high-performing deep networks will latch onto the **easiest statistical correlation** (`"not"`) that solves a training dataset — unless researchers actively design adversarial diagnostics to block shortcuts.

!!! tip "Homework-Mimi-04 · Possible 1✓ / 1? Angles for §5"
    - **✓ Understand:** Scrubbing accidental cue words like `"not"` dropped BERT from `77` to `53` (coin-flip chance), proving neural nets exploit surface shortcuts whenever datasets leak cues.
    - **? Question:** Since human writers always leave subtle patterns when creating datasets, can any static test ever completely prevent Clever Hans shortcuts?
