---
title: Step 2, 4 & 5 · Doc, Project Seeds & Wiki Submit
---

# Step 2, 4 & 5 · Google Doc, Worksheet, Project Seeds & Wiki Submit

[Launch One-Click Draft & Wiki Exporter →](../../homework.html){ .md-button .md-button--primary }

=== "English"
    Once you have read the guided sections and watched the `ml5.js` video, three quick actions finish **100%** of `Homework-Mimi-04`:

    - **Step 2:** Paste your unique **`1✓`** + **`1?`** highlights in the shared Google Doc + write your reflection on *what understanding means*.
    - **Step 4:** Complete your worksheet copy and jot down early **Final Project source materials**.
    - **Step 5:** Publish your post link under `"Homework Links"` on the class Wiki.

=== "中文 Reading Helper"
    学完精读内容和视频后，只需完成最后三件收尾小事即可 100% 交差：

    - **第 2 步：** 在共享 Google 文档划出 **1 处懂了（✓）** 和 **1 处疑问（?）**（别与同学撞车），再写一段“什么是真正理解”。
    - **第 4 步：** 做完 String 工作表，列好你的期末项目灵感清单（问题、代码、图像、声音、颜色、文本）。
    - **第 5 步：** 用 **[Exporter](../../homework.html)** 生成博客正文与 `名字 -- [标题](链接)`，粘贴提交到课程 Wiki！

---

## Step 4A · NYU Worksheet (`16xsTwD2`) Completion Checklist & Edge Cases

1. Sign in with your NYU Google account and open [Complete this Worksheet ↗](https://docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa/edit?usp=sharing&ouid=109387785994057335338&rtpof=true&sd=true) (`File → Make a copy`).
2. Apply the `05_text.md` workflow: MDN `String` (`length`, `charAt`, `indexOf`, `substring`, `replace`), `splitTokens()`, regex punctuation removal (`/[-_:;.,!?()]/g`), `word_count` dictionaries, and `word_chain` Markov transitions.
3. Capture one takeaway below for your blog post.

=== "English Edge Cases"
    - **`indexOf() === -1` & `substring()`:** `"hello".indexOf("z")` returns `-1` (not `false`!). Passing `-1` straight into `substring()` silently treats it as `0`—always guard `if (idx !== -1)`, and remember `substring()` returns a new string without mutating the original.
    - **Regex `/g` Flag & Apostrophes:** `"cat, dog!".replace(/[,!]/, "")` without `/g` strips only the comma and leaves `"dog!"` dirty; use `/[-_:;.,!?()]/g` and watch contractions like `"i'll"` before stripping `'`.
    - **`splitTokens()` Empty Strings & `word_count` Sort:** Double spaces or punctuation-only tokens become `""` after cleaning—filter `if (w.length > 0)` before counting, then rank via `Object.entries(word_count).sort((a, b) => b[1] - a[1])`.
    - **`word_chain` Wraparound:** In `gqA1THrae`, the final token `tokens[tokens.length - 1]` has no next word unless wrapped back to `tokens[0]` (`tokens[(i + 1) % tokens.length]`); otherwise `random(word_chain[cur])` hits `undefined`.

=== "中文常见边界坑"
    - **`indexOf() === -1` 与 `substring()`：** 找不到子串时返回 `-1`（不是 `false`）；直接传入 `substring(-1, ...)` 会被当成 `0`！务必先判断 `if (idx !== -1)`，且 `substring()` 不改变原字符串。
    - **正则 `/g` 全局标志与撇号：** 漏掉 `/g` 只会删第一个匹配符号；用 `/[-_:;.,!?()]/g` 可清全部标点，注意保留 `"i'll"` 里的撇号 `'`。
    - **空字符串过滤与词频排序：** 连续空格或纯标点清洗后变成 `""`，计数前过滤 `if (w.length > 0)`，排序使用 `Object.entries(word_count).sort((a, b) => b[1] - a[1])`。
    - **`word_chain` 末词回绕：** 语料最后一个词必须通过 `tokens[(i + 1) % tokens.length]` 回绕连接到首词，否则抽样会报 `undefined`。

### `[Editable Starter · EN / 中文]` Worksheet Takeaway

=== "EN Editable Starter"
    ```markdown
    Completed a personal copy of the NYU Week 12 Worksheet: traced String slicing (charAt, indexOf, substring, replace), stripped punctuation via /[-_:;.,!?()]/g, counted frequencies into word_count, and built Markov transitions via word_chain.
    ```

=== "中文 Editable Starter"
    ```markdown
    已完成个人 NYU 第 12 周 Worksheet 副本：梳理了 MDN String 字符串方法（charAt、indexOf、substring、replace）、用 /[-_:;.,!?()]/g 清洗标点、用 word_count 统计词频并构建 word_chain 马尔可夫链。
    ```

---

## Step 4B · Final Project 6-Bucket Material Gathering (`期末项目 6 类素材清单`)

| Bucket (`素材类别`) | What to Collect Right Now | Example Ideas |
|---|---|---|
| **1. Questions (`核心问题`)** | 1 driving question your piece asks or explores | *"How can Markov text transitions reshape live visual & sonic feedback?"* |
| **2. Code Samples (`代码样本`)** | Existing sketches or APIs you can remix | `Bx95ZWp2z`, `cgHx2OeKd`, `-mE9aOLiU`, `gqA1THrae`, `ml5.imageClassifier` |
| **3. Images (`图像`)** | Reference stills, sprites, or webcam training classes | Dark editorial typography frames or Teachable Machine gesture snapshots |
| **4. Sounds (`声音`)** | Voice samples, field recordings, or synth loops | Generative ambient pads synced to sentence punctuation |
| **5. Colors (`配色`)** | Calibrated 3–5 hex palette | `#111214, #5fb8a6, #d9a45b, #7aa7d9` |
| **6. Text (`文本语料`)** | Clean `.txt` corpora, poetry, or transcripts | `virgeon.txt`, `bang.txt`, personal reflections |

### `[Editable Starter · EN / 中文]` 6-Bucket Final Project Inventory

=== "EN Editable Starter"
    ```markdown
    - Questions: How can text sentiment or word transitions drive live visual and sonic feedback?
    - Code Samples: Bx95ZWp2z (Display Strings), cgHx2OeKd (Scramble), -mE9aOLiU (Count Words), gqA1THrae (Markov), ml5.imageClassifier
    - Images: Clean dark editorial typography frames & camera classifier states
    - Sounds: Warm generative synth pads synced to phrase boundaries
    - Colors: #111214, #5fb8a6, #d9a45b, #7aa7d9
    - Text: virgeon.txt, bang.txt, Quanta reflection notes
    ```

=== "中文 Editable Starter"
    ```markdown
    - Questions（问题）：文本情感或马尔可夫词链转移如何实时驱动视觉排版与声音合成反馈？
    - Code Samples（代码样本）：Bx95ZWp2z（逐字排版）、cgHx2OeKd（随机词袋）、-mE9aOLiU（词频统计）、gqA1THrae（马尔可夫词链）+ ml5.imageClassifier
    - Images（图像）：高对比暗室排版静帧与 Teachable Machine 摄像头分类状态图
    - Sounds（声音）：随句末标点与词链节奏触发的温暖合成器铺底音色
    - Colors（配色）：#111214, #5fb8a6, #d9a45b, #7aa7d9
    - Text（文本语料）：virgeon.txt、bang.txt 与 Quanta 阅读反思文本
    ```

---

## Step 5 · Blog Post Template, Wiki Pitfalls & Submission Format

Paste under **Homework Links** on [ITPNYU/ICM-2026-Media · Homework-Mimi-04 ↗](https://github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04):

```markdown
Your Name -- [Week 12: Text Deconstruction, Understanding & ml5.js](https://link-to-your-blog-post)
```

!!! warning "Common Wiki Pitfalls (Check Siyin & Yuyuan Examples) · 常见提交避坑"
    - **Avoid Siyin's `] (` space typo:** Writing `[blog post] (https://...)` with a space between `]` and `(` breaks the Markdown hyperlink—always keep `](` tightly joined.
    - **Check `--` & Share Permissions Like Yuyuan:** Follow clean `Name -- [Title](URL)` formatting and verify your Google Doc (*"Anyone with the link can view"*) or Notion page is publicly readable before pasting.

### `[Editable Starter · EN / 中文]` Blog Post Template

=== "EN Editable Starter"
    ```markdown
    # Week 12: Text Deconstruction, Understanding & ml5.js
    ## 1. Before Reading: Improving Random Word Scramble
    - Why uniform random(words) loses grammar & how 1-word Markov word_chain[w] + punctuation stops help.
    ## 2. Quanta Reading: What Does It Mean to Understand?
    - Contrast Clever Hans (77 -> 53) & Searle's Chinese Room; include your 1✓ and 1? without repeating peers.
    ## 3. Teachable Machine & ml5.js 1.x
    - model.json -> async setup() -> createCapture(VIDEO, { flipped: true }) -> classifyStart(video, gotResult).
    ## 4. Worksheet & 6-Bucket Final Project Seeds
    - String / Regex / word_count / word_chain + Questions, Code Samples, Images, Sounds, Colors, Text.
    ```

=== "中文 Editable Starter"
    ```markdown
    # 第 12 周作业：文本解构、语言理解与 ml5.js
    ## 1. 读前思考：如何改进 Random Word Scramble
    - 说明无记忆抽词为何破碎，以及一阶马尔可夫 word_chain[w] 与句末标点边界如何改善连贯性。
    ## 2. Quanta 阅读：什么是“理解”？
    - 结合聪明汉斯（77 -> 53）与中文屋谈理解；附上未与同学重复的 1✓ 与 1?。
    ## 3. Teachable Machine 与 ml5.js 1.x 要点
    - model.json -> async setup() -> createCapture(VIDEO, { flipped: true }) -> classifyStart(video, gotResult)。
    ## 4. Worksheet 与期末项目 6 类素材
    - String / 正则 / word_count / word_chain 体会 + 六类素材清单。
    ```

!!! info "Quick Checklist Before Clicking Submit · 提交前自检"
    - [x] Scramble theory written (in `Step 1` + blog post)
    - [x] Shared Google Doc `1✓` + `1?` added (unique passage!)
    - [x] *"What does it mean to understand?"* reflection included
    - [x] Teachable Machine / `ml5.js` + Worksheet notes summarized
    - [x] Early Final Project ingredients listed (`Questions, Code, Images, Sounds, Colors, Text`)
