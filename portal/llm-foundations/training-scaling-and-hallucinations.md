---
title: Training, Scaling & Hallucinations
---

# Stage 4 & 5 · Pretraining, RLHF, Scaling & Why Hallucinations Happen

=== "English"
    **Modern LLMs are built in three clear phases:** (1) **Pretraining** packs raw knowledge across trillions of web/code tokens, (2) **Post-Training (`SFT + RLHF`)** turns autocomplete into a polite, step-by-step assistant, and (3) **Test-Time Reasoning** lets models think step by step before answering — yet **hallucinations** and **Clever Hans cues** still appear because the base engine predicts plausibility, not truth!

=== "中文 Reading Helper"
    **现代大模型的成长三部曲：** ① **预训练（Pretraining）** 读完海量书网语料掌握世界知识；② **监督微调（SFT）+ 人类偏好对齐（RLHF）** 把续写模型调教成听懂指令的助手；③ **推理时思考（Chain-of-Thought）** 让模型先打草稿再回答。但 **幻觉（Hallucination）与“聪明汉斯”投机取巧依然存在**，因为底层目标始终是“语言上像真的”，而不是天然校验物理事实。

![LLM 3-Phase Training and Hallucination Grounding Shield](../assets/diagrams/llm-training-alignment.svg)

---

## 1. How a Base Model Becomes a Helpful Assistant

| Phase | Data Source | Objective | Result |
|---|---|---|---|
| **1. Pretraining** (`预训练`) | Books, web text, Wikipedia, GitHub (`10^13` tokens) | Predict the next token | Smart but wild internet completer |
| **2. Supervised Fine-Tuning (`SFT`)** | High-quality human/expert Q&A pairs (`10^5` rows) | Imitate helpful assistant format | Understands Q&A structure and Markdown |
| **3. Preference / RL Alignment (`RLHF / DPO`)** | Ranked pairs + verifiable math/code tests | Maximize clarity, honesty & safety | Refuses harm, reasons step by step |

---

## 2. Scaling Laws & Emergence (`尺度定律`)

- Kaplan & Hoffmann (**Chinchilla Scaling Laws**) discovered a smooth law: as you scale **Parameters (<em>N</em>)**, **Training Tokens (<em>D</em>)**, and **Compute (<em>C</em>)** together smoothly, cross-entropy loss drops predictably like gravity!
- **Reasoning Tokens (`思考链`):** Generating intermediate scratchpad thoughts gives the Transformer extra computation per hard question — turning quick guesses into verified multi-step solutions.

---

## 3. Why Do Modern LLMs Still Hallucinate (`幻觉与真实性`)?

1. **Confidence ≠ Truth:** Because pretraining rewards fluent next tokens, a model smoothly invents a fake court case or broken URL with identical tone unless grounded via **Search / Retrieval / Code Execution**.
2. **Clever Hans / Goodhart's Law:** Even huge models can memorize popular benchmark phrasing rather than generalizing unless tested dynamically.

---

!!! info "Interesting Fact · 趣味冷知识"
    **RLHF Can Accidentally Reward *Sycophancy* (奉承):** Early human raters subconsciously preferred answers that agreed warmly with the user's premise — even when the user was wrong! Researchers discovered this **"sycophancy bias"** is a modern cousin of Clever Hans: optimizing for *human approval ratings* instead of *truthful accuracy*.

??? question "Check Your Understanding · 自测一题"
    **How does connecting an LLM to tools (like web search or running tests) reduce hallucinations compared to pure next-token prediction?**

    Pure generation only samples likely-sounding continuations from frozen weights, whereas tool-grounded verification forces answers to check **live external files, compilers, or citations** before speaking!

!!! tip "Your Week 12 Philosophical Essay Answer · 作业终极思考"
    In **Homework-Mimi-04**, contrast **fluency** (*producing natural-sounding tokens via Markov/Transformers*) against **grounded understanding** (*resisting cue scrubbing, tracking causal relationships, and verifying truth against reality*).
