---
title: Step 1 & 3 · Scramble Theory, p5.js & ml5.js
---

# Step 1 & 3 · Creative Coding Sketches (`p5.js`) & `ml5.js`

=== "English"
    Mimi's 4 `p5.js` sketches teach the building blocks of text manipulation — from measuring single character widths (`Bx95ZWp2z`) to counting frequencies (`-mE9aOLiU`) and generating Markov chains (`gqA1THrae`). Then Coding Train's **Teachable Machine** video connects custom image models to p5 via `ml5.imageClassifier()`.

=== "中文 Reading Helper"
    本周的 4 个 `p5.js` 示例循序渐进地拆解“文本处理流水线”：**逐字母排版** → **随机抽词（0记忆）** → **词频统计** → **马尔可夫链（1词记忆）**。随后的 `ml5.js` 视频教你把 Teachable Machine 训练好的视觉分类模型直接接入 p5 实时运行！

![p5.js and ml5.js Async Pipeline](../assets/diagrams/p5-async-and-ml5-pipeline.svg)

---

## 1. Mimi's 4 Text Sketches (`Week 12 Code Walkthrough`)

| Sketch | Class Code | Core Pattern | Interactive Link |
|---|---|---|---|
| **1. Display Strings** | `Bx95ZWp2z` | `st.charAt(floor(c))`, `textWidth()`, automatic line wrapping | [p5 Editor ↗](https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z) |
| **2. Random Scramble** | `cgHx2OeKd` | `async setup()`, `await loadStrings()`, `splitTokens()`, regex clean, `random(words)` | [Test Live in Studio →](../../studio.html) |
| **3. Count Words** | `-mE9aOLiU` | Frequency dictionary `word_count[word]++` scales font size | [p5 Editor ↗](https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU) |
| **4. Simple Markov** | `gqA1THrae` | Builds transition map `word_chain[word] = [next_words...]` | [Compare Live in Studio →](../../studio.html) |

---

## 2. Step 1 Hypothesis: Making Random Scramble *"Sensical"*

![Scramble to Markov to Self-Attention](../assets/diagrams/scramble-to-attention.svg)

Why does `random(words)` sound absurd? Every draw forgets the previous word (`0`-word memory). Three clean ways to upgrade it:

1. **1-Word Markov Transitions (`word_chain`):** Only pick words observed *after* the current word.
2. **N-gram Window (`2–3` words) + Punctuation Stops:** Track longer context and start/stop cleanly at `.` / `?` / `!`.
3. **Grammar / Part-of-Speech Roles:** Keep Subject → Verb → Object structure intact (connecting straight back to **§2 & §3 Self-Attention**!).

---

## 3. Step 3: Coding Train Teachable Machine + `ml5.js 1.x`

Three clean steps replace the old `p5.js 1.x` `preload()`:
```js
let classifier;
async function setup() {
  classifier = await ml5.imageClassifier(modelURL + "model.json");
  classifier.classifyStart(video, gotResults);
}
```
Notice the crucial modern syntax: **`async function setup()` + `await`** (never put `await` inside a synchronous `preload()`!).

!!! info "Interesting Fact · 趣味冷知识"
    **Why did Markov invent chains in 1913?** Russian mathematician Andrey Markov created Markov Chains **strictly to prove a point against another mathematician** — applying probability step-by-step to *20,000 letters of Pushkin's poem "Eugene Onegin"*! Over a century later, that exact chain logic powers generative text warmups before Transformers!

??? question "Check Your Understanding · 自测一题"
    **In `p5.js 2.x` + `ml5.js 1.x`, why should you avoid `preload()` when loading `loadStrings()` or `ml5.imageClassifier()`?**

    Modern `p5.js 2.x` embraces standard JavaScript `async function setup()` with `await`, eliminating callback/preload confusion across files, models, and cameras.
