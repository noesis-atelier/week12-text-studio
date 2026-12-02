---
title: §1 · The GLUE Benchmark Leap
---

# §1 · Introduction: The Shocking GLUE Benchmark Jump

=== "English"
    **In 10 Seconds:** In early 2018, NYU linguist Sam Bowman built the **GLUE** reading test assuming computers would struggle for years. Models first got a **D+ (`69`)**, then **BERT** jumped past human readers (`87+`) in under a year — sparking a mystery: comprehension or test shortcuts?

=== "中文 Reading Helper"
    **10 秒看懂：** 2018 年初，NYU 教授 Sam Bowman 设计了 **GLUE** 英文阅读理解基准测试，原以为 AI 至少要卡很多年。结果 AI 分数从不及格边缘的 `69` 分，不到半年被 **BERT** 拉到 `80.5`，并在 2019 年超越人类平均水平（`87+`）。研究者反而开始怀疑：**它真读懂了吗，还是在找考试规律？**

![GLUE Benchmark Jump](../assets/diagrams/sec1-glue-leap-chart.svg)

---

## Key Points · 核心拆解

1. **Why GLUE was invented (`为什么要建 GLUE`)**
    - **GLUE** (*General Language Understanding Evaluation*) combined 9 tricky English reasoning tasks — checking implication, contradiction, and grammar consistency.
    - Top models in April 2018 only scored **`69 / 100`** (roughly a D+ student).
2. **BERT changed everything overnight (`BERT 的半年飞跃`)**
    - In October 2018, Google released **BERT**, jumping GLUE to **`80.5`** (B-).
    - Once human baselines (~`87`) were measured in 2019, fine-tuned BERT systems quickly outscored everyday human readers on the leaderboard.
3. **Modern LLM Bridge (`衔接今天的大模型`)**
    - Every time an AI lab today announces a new model beating human doctors on USMLE or beating bar exams, researchers still face the **exact same GLUE dilemma**: *is it reasoning, or recognizing benchmark patterns?*

---

!!! info "Interesting Fact · 趣味冷知识"
    **Clever Hans the Horse (聪明汉斯):** In early 1900s Berlin, a horse named Hans amazed crowds by tapping his hoof to solve math like `3 + 4 = 7`. A psychologist discovered Hans couldn't do math at all — when questioners didn't know the answer or wore blinders, Hans failed completely! He was simply reading tiny involuntary body posture cues from the humans watching him.
    Today in AI research, **"Clever Hans effect"** is the official scientific term when a neural network cheats using invisible dataset hints!

??? question "Check Your Understanding · 自测一题"
    **Why did beating human scores on GLUE worry AI scientists instead of just making them celebrate?**

    If a test meant to measure deep reading comprehension gets beaten in months, either machines achieved human-level understanding overnight **or** the benchmark contained subtle statistical shortcuts that models exploited like Clever Hans.

!!! tip "Homework-Mimi-04 · Possible 1✓ / 1? Angles for §1"
    - **✓ Understand:** Sam Bowman built GLUE to expose weak machine reading comprehension, yet BERT jumped from `69` to `80.5` in six months — showing how quickly statistical models adapt to benchmark patterns.
    - **? Question:** When an AI outperforms humans on a reading exam so quickly, what experiments prove it actually understands rather than exploiting formatting cues?
