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

## 1. All 8 Class Resources (`Week 12 Code Walkthrough`)

| # | Resource | Core API / Pattern | Link |
|---|---|---|---|
| **1** | **`05_text.md`** | Studio question (*"To what extent can we deconstruct language..."*); modern `let` + `async setup()` | [Syllabus Notes ↗](https://github.com/ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md) |
| **2** | **MDN `String`** | `.length`, `.charAt()`, `.indexOf()`, `.substring()`, `.replace()`, `.toLowerCase()`, `.trim()` | [MDN String ↗](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String) |
| **3** | **Regex101 Substitution** | Strip punctuation globally: `.replace(/[-_:;.,!?()]/g, "")` | [Regex101 ↗](https://regex101.com/substitution) |
| **4** | **Display Strings (`Bx95ZWp2z`)** | `st.charAt(floor(c))`, `textWidth(character) + 5`, `textAscent() + textDescent()`, `c %= st.length` | [p5 Editor ↗](https://editor.p5js.org/icm4.0/sketches/Bx95ZWp2z) |
| **5** | **Random Scramble (`cgHx2OeKd`)** | `async setup()`, `await loadStrings('turkey.txt', process)`, `splitTokens()`, `random(words)` | [Test Live in Studio →](../../studio.html) |
| **6** | **Text Samples (`corpora/*.txt`)** | Bundled offline corpora: `turkey.txt`, `america.txt`, `virgeon.txt`, `bang.txt` | [Class Drive ↗](https://drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m?usp=sharing) |
| **7** | **Count Words (`-mE9aOLiU`)** | `word_count[word] = (word_count[word] || 0) + 1` on `america.txt`, `textSize(word_count[word] * 10)` | [p5 Editor ↗](https://editor.p5js.org/icm4.0/sketches/-mE9aOLiU) |
| **8** | **Simple Markov (`gqA1THrae`)** | `randomSeed(20)` on `virgeon.txt`, `word_chain[word].push(next_word)` + `last_word` wrap | [Compare Live in Studio →](../../studio.html) |

---

## 2. Step 1 Hypothesis: Making Random Scramble *"Sensical"*

![Scramble to Markov to Self-Attention](../assets/diagrams/scramble-to-attention.svg)

Why does `random(words)` sound absurd? Every draw forgets the previous word (`0`-word memory). Three clean ways to upgrade it:

1. **1-Word Markov Transitions (`word_chain`):** Only pick words observed *after* the current word.
2. **N-gram Window (`2–3` words) + Punctuation Stops:** Track longer context and start/stop cleanly at `.` / `?` / `!`.
3. **Grammar / Part-of-Speech Roles:** Keep Subject → Verb → Object structure intact (connecting straight back to **§2 & §3 Self-Attention**!).

### `[Editable Starter · EN / 中文]` Pre-Reading Hypothesis

=== "EN Editable Starter"
    ```markdown
    Instead of picking words completely at random out of a bag (0-word memory in cgHx2OeKd), track which words actually followed each word in the corpus (a 1-word Markov chain like gqA1THrae), then extend to a 2-word window with sentence-ending punctuation stops so clauses finish cleanly.
    ```

=== "中文 Editable Starter"
    ```markdown
    与其从词袋里毫无记忆地随机抽词（cgHx2OeKd），不如记录每个词在原文中的真实后继词（如 gqA1THrae 的一阶马尔可夫链 word_chain），再进一步扩展到双词上下文窗口并保留句号/问号边界，让短语自然收束成句。
    ```

---

## 3. Step 3: Teachable Machine (`kwcillcWOg0`) + `ml5.js 1.x` 5-Step Walkthrough

!!! info "Conceptual Bridge · Teachable Machine ↔ BERT & Clever Hans"
    Why does Week 12 pair an image classifier video (`kwcillcWOg0`) with a reading-comprehension essay? Both Teachable Machine and BERT are **statistical pattern learners** that minimize training error using whichever cues separate classes fastest. Just as BERT exploited `"not"` as a Clever Hans shortcut (`77 → 53`), a webcam model trained with Class A against a sunny window and Class B against a dark wall memorizes **background brightness or shirt color** instead of your hand gesture—test it by switching rooms or checking `{ flipped: true }`!

    **中文桥梁：** Teachable Machine 与 BERT 本质上都靠统计相关性区分类别：若训练照片 A 背后是亮窗、B 背后是暗墙，模型记住的往往是**背景亮度**而非真实手势——换个房间或检查 `{ flipped: true }` 就能立刻拆穿“聪明汉斯”式投机！

**Version Bridge (`0.x` video vs. `1.x` live runtime):** Coding Train's video (`kwcillcWOg0`) uses legacy `ml5 0.x` (`preload()`, `classifier.classify()`, and error-first `gotResults(error, results)`). Modern NYU `p5.js 2.x` + `ml5.js 1.x` ([`pUzWMkdmE` ↗](https://editor.p5js.org/ml5/collections/pUzWMkdmE) · [Live `docs.ml5js.org` Reference ↗](https://docs.ml5js.org/reference/image-classifier-tm) · [Syllabus `documentation.md` ↗](https://github.com/ml5js/ml5-next-gen/blob/main/documentation.md)) follows five steps:

1. **Train & Export:** Train classes in Teachable Machine and copy your `model.json` URL.
2. **Async Setup (`p5 2.x`):** Load inside `async function setup()` with `await ml5.imageClassifier(modelURL + "model.json", { flipped: true })`.
3. **Mirror-Flip Gotcha (`{ flipped: true }`):** Teachable Machine mirrors webcam training images by default—pass `{ flipped: true }` to `createCapture(VIDEO, { flipped: true })` so inference matches training orientation!
4. **Continuous Stream:** Start predictions with `classifier.classifyStart(video, gotResult)`.
5. **Results-First Callback:** Read `results[0].label` and `results[0].confidence` in `function gotResult(results)` (no `error`-first parameter).

```js
let classifier, video, label = "loading...";
async function setup() {
  createCanvas(640, 480);
  classifier = await ml5.imageClassifier(modelURL + "model.json", { flipped: true });
  video = createCapture(VIDEO, { flipped: true });
  video.hide();
  classifier.classifyStart(video, gotResult);
}
function gotResult(results) {
  if (results && results[0]) label = results[0].label;
}
```

### `[Editable Starter · EN / 中文]` Teachable Machine & `ml5.js` Takeaway

=== "EN Editable Starter"
    ```markdown
    Trained image classes in Teachable Machine, exported model.json, awaited ml5.imageClassifier() inside async setup(), passed { flipped: true } to createCapture(VIDEO) to match mirrored training frames, and read results[0].label via classifyStart(video, gotResult).
    ```

=== "中文 Editable Starter"
    ```markdown
    在 Teachable Machine 训练分类并导出 model.json 后，在 p5 2.x 的 async setup() 中用 await ml5.imageClassifier() 加载模型；同时给 createCapture(VIDEO, { flipped: true }) 开启镜像以对齐训练画面，再用 classifyStart(video, gotResult) 读取 results[0].label。
    ```

!!! info "Interesting Fact · 趣味冷知识"
    **Why did Markov invent chains in 1913?** Russian mathematician Andrey Markov created Markov Chains **strictly to prove a point against another mathematician** — applying probability step-by-step to *20,000 letters of Pushkin's poem "Eugene Onegin"*! Over a century later, that exact chain logic powers generative text warmups before Transformers!

??? question "Check Your Understanding · 自测一题"
    **In `p5.js 2.x` + `ml5.js 1.x`, why should you avoid `preload()` when loading `loadStrings()` or `ml5.imageClassifier()`?**

    Modern `p5.js 2.x` embraces standard JavaScript `async function setup()` with `await`, eliminating callback/preload confusion across files, models, and cameras.
