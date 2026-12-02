(function (root, factory) {
  "use strict";
  const api = factory();
  if (typeof module === "object" && module && module.exports) {
    module.exports = api;
  } else if (root) {
    root.Week12Homework = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const STORAGE_KEY = "week12-text-studio:homework:v1";
  const READER_STORAGE_KEYS = [
    "week12-text-studio:reader:v1",
    "study-harness:week12-reader:v3",
  ];

  const HELPER_SECTIONS = [
    { id: "sec-1", number: 1, title: "Introduction", label: "§1 GLUE Leap" },
    { id: "sec-2", number: 2, title: "Writing Their Own Rules", label: "§2 Word Order" },
    { id: "sec-3", number: 3, title: "A Powerful Recipe", label: "§3 BERT Recipe" },
    { id: "sec-4", number: 4, title: "Refining the Recipe", label: "§4 Recipe vs. Science" },
    { id: "sec-5", number: 5, title: "Clever but Not Smart", label: "§5 Clever Hans" },
  ];

  const GLOSSARY_TERMS = {
    glue: "GLUE (General Language Understanding Evaluation): 9-task English reading-comprehension test created by Sam Bowman (NYU) in 2018.",
    bert: "BERT (Bidirectional Encoder Representations from Transformers): Google's 2018 pretraining recipe that pushed GLUE from 69 to 80.5.",
    "clever-hans": "Clever Hans: Early 20th-century horse that seemed able to do arithmetic by reading subtle involuntary cues from trainers.",
    "chinese-room": "Chinese Room: John Searle's thought experiment contrasting syntactic symbol rule-following with genuine semantic understanding.",
    embeddings: "Word Embeddings: Numeric word dictionaries that encode word similarity but stay blind to sentence-level word order.",
    pretraining: "Pretraining & Fine-Tuning: Inducing general syntax rules via next-word or masked-word prediction before adapting to one specific task.",
    transformer: "Transformer: Jakob Uszkoreit's 2017 architecture processing all words in a sentence simultaneously via attention weights.",
    treelike: "Treelike Attention: Linking verb (bites) directly to subject (dog) and object (man) across a sentence regardless of distance.",
    "masked-lm": "Masked Language Modeling: Mad-Libs style training where hidden middle words are predicted using both left and right context.",
    roberta: "RoBERTa & ALBERT: Refined BERT recipes (more data, dropped next-sentence prediction, shared parameters) competing on GLUE.",
    linzen: "Tal Linzen's Critique: Distinguishes leaderboard tuning from scientific testing of whether neural nets know language or dataset tricks.",
    spurious: "Spurious Cues: Accidental surface clues in datasets (e.g., matching warrants containing 'not' for 61% accuracy) exploited as shortcuts.",
    hans: "HANS (Heuristic Analysis for NLI Systems): Diagnostic benchmark designed by Linzen's group to expose surface-heuristic shortcuts.",
    "adv-filter": "Adversarial Filtering (Yejin Choi): Scrubbing predictable surface patterns from training sets so human accuracy stays high while BERT drops.",
    superglue: "SuperGLUE: Harder follow-up comprehension suite built by Bowman's team after BERT surpassed human baselines on GLUE.",
  };

  const STARTER_THEORIES = [
    {
      id: "markov-1",
      label: "1-Word Markov Chain (Follow Real Pairs)",
      labelZh: "一阶马尔可夫链（跟随真实词对）",
      text: "Instead of picking words completely at random out of a bag, track which words actually follow each word in the text (a 1-word Markov chain) so every adjacent pair keeps natural grammar and rhythm.",
      textZh: "与其从词袋里完全随机抽词，不如统计每个词后面实际常接哪些词（一阶马尔可夫链），让相邻词对保留自然的语法搭配与节奏。",
    },
    {
      id: "window-2",
      label: "2-Word Context + Sentence Punctuation",
      labelZh: "双词上下文 + 句末标点边界",
      text: "Look at the previous 2 words instead of just 1, and respect periods and commas as sentence boundaries so phrases finish cleanly instead of drifting mid-clause.",
      textZh: "参考前两个词而不是只看前一个词，并把句号、逗号作为句子边界约束，让短语能够完整收尾，而不会在半截飘走。",
    },
    {
      id: "syntax-role",
      label: "Grammar Roles + Word Memory",
      labelZh: "句法角色 + 长程词序记忆",
      text: "Group words by grammatical role (subject, verb, object) and track longer phrase memory so the generator distinguishes 'a man bit the dog' from 'a dog bit the man' instead of scrambling identical tokens.",
      textZh: "按主语、谓语、宾语等句法角色组织词汇并保留更长上下文记忆，让生成器区分“人咬狗”和“狗咬人”，而不是把相同词袋混在一起。",
    },
  ];

  const SECTION_HIGHLIGHT_OPTIONS = [
    {
      id: "sec-1",
      label: "§1 GLUE Leap",
      understand:
        "Sam Bowman designed GLUE to expose weak machine reading comprehension, yet BERT jumped from 69 to 80.5 in six months — showing how fast statistical models adapt to benchmark format.",
      understandZh:
        "Sam Bowman 创建 GLUE 本意是暴露机器阅读理解的短板，但 BERT 在半年内就从 69 跃升至 80.5——说明统计模型极快就能适应基准测试的题型结构。",
      question:
        "When a system beats human GLUE baselines so quickly, what diagnostic checks prove genuine comprehension rather than Clever Hans test cues?",
      questionZh:
        "当模型这么快就超越人类 GLUE 基线时，我们用什么诊断实验才能证明它是真理解，而不是靠“聪明汉斯”式的表面线索？",
    },
    {
      id: "sec-2",
      label: "§2 Word Order",
      understand:
        "Tal Linzen's example ('a man bit the dog' vs. 'a dog bit the man') makes clear why pre-2018 word embeddings fail at sentence meaning even when vocabulary matches are accurate.",
      understandZh:
        "Tal Linzen 用“人咬狗”对比“狗咬人”，直观解释了 2018 年前的词向量即使能找准相似词，也会因为忽略词序而丢失整句意义。",
      question:
        "How much sentence structure emerges purely from predicting the next word across billions of sentences without explicit grammar rules?",
      questionZh:
        "在不提供显式语法规则的前提下，仅靠海量句子上的“预测下一词”预训练究竟能自发涌现出多少句法结构？",
    },
    {
      id: "sec-3",
      label: "§3 BERT Recipe",
      understand:
        "BERT combines pretrained language modeling, non-sequential Transformer attention linking distant words like syntax trees, and two-way Mad-Libs masking in one reusable recipe.",
      understandZh:
        "BERT 把深度预训练语言模型、像句法树一样跨距离连词的 Transformer 自注意力，以及双向完形填空掩码整合成可复用的配方。",
      question:
        "In treelike attention layers, how do multiple parallel attention heads specialize on syntax links versus broader topic context?",
      questionZh:
        "在树状注意力层中，多个并行的注意力头究竟是如何自动分工：有的追踪主谓宾，有的抓取全局主题语境？",
    },
    {
      id: "sec-4",
      label: "§4 Recipe vs. Science",
      understand:
        "Refining BERT into RoBERTa/ALBERT is like perfecting a pie crust: scaling data and compute improves leaderboard rank, even without explaining core linguistic understanding.",
      understandZh:
        "把 BERT 打磨成 RoBERTa/ALBERT 就像不断微调派皮配方：堆算力和数据能刷高榜单名次，却未必回答语言理解的科学本质。",
      question:
        "How can benchmarks reward models that solve underlying reasoning puzzles rather than rewarding sheer pretraining scale?",
      questionZh:
        "评测基准该如何设计，才能奖励真正解开推理机制的模型，而不只是奖励更大的预训练规模？",
    },
    {
      id: "sec-5",
      label: "§5 Clever Hans",
      understand:
        "Scrubbing accidental cue words like 'not' dropped BERT from 77 to 53 (coin-flip guessing), proving neural models readily exploit surface dataset shortcuts unless adversarially filtered.",
      understandZh:
        "一旦清洗掉数据集中“not”等偶然线索词，BERT 的准确率就从 77 跌至 53（接近抛硬币），证明模型很容易走数据集捷径。",
      question:
        "If every dataset contains subtle human collection patterns, can static benchmarks like SuperGLUE ever fully rule out Clever Hans shortcuts?",
      questionZh:
        "既然任何人工标注数据集都难免残留细微统计习惯，静态基准（哪怕是 SuperGLUE）是否永远无法彻底杜绝“聪明汉斯”捷径？",
    },
  ];

  const UNDERSTANDING_STARTERS = [
    {
      id: "causal-test",
      label: "Resists Cue Scrubbing",
      labelZh: "抗线索清洗验证",
      text: "True understanding holds up when surface hints or phrasing shortcuts are removed: you can invert roles ('man bit dog' vs 'dog bit man'), answer novel edge cases, and explain why — unlike Clever Hans guessing.",
      textZh: "真正的理解在剥离表面提示与套路词后依然成立：你能调换角色（“人咬狗”对“狗咬人”）、应对新边界样本并解释因果，而不是像“聪明汉斯”那样靠猜线索过关。",
    },
    {
      id: "generalize",
      label: "Generalizes Beyond One Test",
      labelZh: "跨数据集泛化能力",
      text: "To understand means building a transferable mental model that works outside the specific worksheet or dataset you trained on, not memorizing accidental word cues.",
      textZh: "理解意味着建立可迁移的心智模型：离开当前练习题或单一测试集后仍然有效，而不是死记数据集里的偶然词频规律。",
    },
    {
      id: "grounding",
      label: "Connects Form to Meaning",
      labelZh: "把符号形式连接到真实语义",
      text: "The Chinese Room follows syntax rules without knowing what words refer to in the world; real understanding connects word relationships to intent, consequences, and lived context.",
      textZh: "“中文屋”只按符号规则搬运字符却不知所指；真正的理解能把词句关系连接到现实世界中的意图、后果与具体语境。",
    },
  ];

  const CODE_SEED_OPTIONS = [
    { label: "Week 9 Pixel Studio", snippet: "week9-pixel-studio (RGBA grids)" },
    { label: "Week 10 Sound Studio", snippet: "week10-sound-studio (p5.sound + FFT)" },
    { label: "Week 11 Sound Lab", snippet: "week11-sound-lab (Markov composition)" },
    { label: "Week 12 Text & ml5", snippet: "cgHx2OeKd + gqA1THrae + ml5.imageClassifier" },
  ];

  const ML5_STARTERS = {
    en: "Record labeled classes in Teachable Machine, export the model.json URL, await ml5.imageClassifier(modelURL + 'model.json', { flipped: true }) inside async setup(), pass { flipped: true } to createCapture(VIDEO) to match mirrored training images, and stream predictions via classifyStart(video, gotResult).",
    zh: "在 Teachable Machine 录制分类样本并复制 model.json 链接；在 p5 2.x 的 async setup() 中用 await ml5.imageClassifier(modelURL + 'model.json', { flipped: true }) 加载模型，同时给 createCapture(VIDEO, { flipped: true }) 匹配镜像训练画面，再用 classifyStart(video, gotResult) 连续输出 results[0].label。",
  };

  const WORKSHEET_STARTERS = {
    en: "Completed a personal copy of the NYU Week 12 Worksheet: traced MDN String methods (length, charAt, indexOf, substring, replace), stripped punctuation via /[-_:;.,!?()]/g, counted frequencies into word_count, and built Markov transitions via word_chain.",
    zh: "已建立个人 NYU 第 12 周 Worksheet 副本：依次梳理 MDN String 方法（length、charAt、indexOf、substring、replace）、用 /[-_:;.,!?()]/g 清洗标点、用 word_count 统计词频并构建 word_chain 马尔可夫转移表。",
  };

  const FINAL_PROJECT_STARTERS = {
    en: {
      fpQuestions: "How can text sentiment or word transitions drive live visual and sonic feedback?",
      fpCodeSamples: "week11-sound-lab (Markov composition), cgHx2OeKd + gqA1THrae + ml5.imageClassifier",
      fpImages: "Clean dark editorial typography frames & camera classifier states",
      fpSounds: "Warm generative synth pads synced to phrase boundaries",
      fpColors: "#111214, #5fb8a6, #d9a45b, #7aa7d9",
      fpText: "virgeon.txt, bang.txt, Quanta reflection notes",
    },
    zh: {
      fpQuestions: "文本情感或马尔可夫词链转移如何实时驱动视觉排版与声音合成反馈？",
      fpCodeSamples: "week11-sound-lab（马尔可夫作曲）、cgHx2OeKd + gqA1THrae + ml5.imageClassifier",
      fpImages: "高对比暗室排版静帧与 Teachable Machine 摄像头分类状态图",
      fpSounds: "随句末标点与词链节奏触发的温暖合成器铺底音色",
      fpColors: "#111214, #5fb8a6, #d9a45b, #7aa7d9",
      fpText: "virgeon.txt、bang.txt 与 Quanta 阅读反思文本",
    },
  };

  const BLOG_POST_STARTERS = {
    en: [
      "# Week 12: Text Deconstruction, Understanding & ml5.js",
      "",
      "## 1. Before Reading: Improving Random Word Scramble",
      STARTER_THEORIES[0].text,
      "",
      "## 2. Quanta Reading: What Does It Mean to Understand Something?",
      UNDERSTANDING_STARTERS[0].text,
      `- 1✓ Understood: ${SECTION_HIGHLIGHT_OPTIONS[4].understand}`,
      `- 1? Question: ${SECTION_HIGHLIGHT_OPTIONS[4].question}`,
      "",
      "## 3. Teachable Machine & ml5.js 1.x Notes",
      ML5_STARTERS.en,
      "",
      "## 4. Worksheet & 6-Bucket Final Project Seeds",
      `- Worksheet: ${WORKSHEET_STARTERS.en}`,
      `- Questions / Code / Images / Sounds / Colors / Text ready.`,
      "",
      "## 5. Wiki Submission Line",
      "Your Name -- [Week 12: Text Deconstruction, Understanding & ml5.js](https://link-to-your-blog-post)",
    ].join("\n"),
    zh: [
      "# 第 12 周作业：文本解构、语言理解与 ml5.js",
      "",
      "## 1. 读前思考：如何改进 Random Word Scramble",
      STARTER_THEORIES[0].textZh,
      "",
      "## 2. Quanta 阅读笔记：什么才是“理解”？",
      UNDERSTANDING_STARTERS[0].textZh,
      `- 1✓ 已理解：${SECTION_HIGHLIGHT_OPTIONS[4].understandZh}`,
      `- 1? 疑问：${SECTION_HIGHLIGHT_OPTIONS[4].questionZh}`,
      "",
      "## 3. Teachable Machine 与 ml5.js 1.x 要点",
      ML5_STARTERS.zh,
      "",
      "## 4. Worksheet 与期末项目 6 类素材库",
      `- Worksheet 总结：${WORKSHEET_STARTERS.zh}`,
      "- 已整理 Questions、Code Samples、Images、Sounds、Colors、Text 六类素材。",
      "",
      "## 5. Wiki 提交格式",
      "Your Name -- [第 12 周：文本解构、理解与 ml5.js](https://link-to-your-blog-post)",
    ].join("\n"),
  };

  const DEFAULT_STARTER_DRAFT = {
    studentName: "Your Name",
    postTitle: "Week 12: Text Deconstruction, Understanding & ml5.js",
    blogUrl: "",
    theory: STARTER_THEORIES[0].text,
    activeHighlightSection: "sec-5",
    understandHighlight: SECTION_HIGHLIGHT_OPTIONS[4].understand,
    questionHighlight: SECTION_HIGHLIGHT_OPTIONS[4].question,
    meaningAnswer: UNDERSTANDING_STARTERS[0].text,
    gdocHighlighted: false,
    watchedMl5: false,
    ml5Takeaway: ML5_STARTERS.en,
    worksheetDone: false,
    worksheetNotes: WORKSHEET_STARTERS.en,
    fpQuestions: FINAL_PROJECT_STARTERS.en.fpQuestions,
    fpCodeSamples: FINAL_PROJECT_STARTERS.en.fpCodeSamples,
    fpImages: FINAL_PROJECT_STARTERS.en.fpImages,
    fpSounds: FINAL_PROJECT_STARTERS.en.fpSounds,
    fpColors: FINAL_PROJECT_STARTERS.en.fpColors,
    fpText: FINAL_PROJECT_STARTERS.en.fpText,
    wikiPosted: false,
  };

  const DEFAULT_STARTER_DRAFT_ZH = {
    studentName: "Your Name",
    postTitle: "Week 12：文本解构、语言理解与 ml5.js",
    blogUrl: "",
    theory: STARTER_THEORIES[0].textZh,
    activeHighlightSection: "sec-5",
    understandHighlight: SECTION_HIGHLIGHT_OPTIONS[4].understandZh,
    questionHighlight: SECTION_HIGHLIGHT_OPTIONS[4].questionZh,
    meaningAnswer: UNDERSTANDING_STARTERS[0].textZh,
    gdocHighlighted: false,
    watchedMl5: false,
    ml5Takeaway: ML5_STARTERS.zh,
    worksheetDone: false,
    worksheetNotes: WORKSHEET_STARTERS.zh,
    fpQuestions: FINAL_PROJECT_STARTERS.zh.fpQuestions,
    fpCodeSamples: FINAL_PROJECT_STARTERS.zh.fpCodeSamples,
    fpImages: FINAL_PROJECT_STARTERS.zh.fpImages,
    fpSounds: FINAL_PROJECT_STARTERS.zh.fpSounds,
    fpColors: FINAL_PROJECT_STARTERS.zh.fpColors,
    fpText: FINAL_PROJECT_STARTERS.zh.fpText,
    wikiPosted: false,
    blogLang: "zh",
  };

  function emptyState() {
    return {
      studentName: "",
      postTitle: "Week 12: Text Deconstruction, Understanding & ml5.js",
      blogUrl: "",
      theory: "",
      activeHighlightSection: "sec-1",
      understandHighlight: "",
      questionHighlight: "",
      meaningAnswer: "",
      gdocHighlighted: false,
      watchedMl5: false,
      ml5Takeaway: "",
      worksheetDone: false,
      worksheetNotes: "",
      fpQuestions: "",
      fpCodeSamples: "",
      fpImages: "",
      fpSounds: "",
      fpColors: "",
      fpText: "",
      wikiPosted: false,
      blogLang: "en",
    };
  }

  function mergeReaderToHomework(hwState, readerState) {
    const base = Object.assign(emptyState(), hwState || {});
    if (!readerState || typeof readerState !== "object") return base;

    const highlights = readerState.highlights && typeof readerState.highlights === "object"
      ? Object.values(readerState.highlights)
      : [];
    const firstUnderstand = highlights.find((h) => h && h.kind === "understand" && h.text);
    const firstQuestion = highlights.find((h) => h && h.kind === "unclear" && h.text);

    const fillIfBlank = (field, candidate) => {
      if (!String(base[field] || "").trim() && String(candidate || "").trim()) {
        base[field] = String(candidate).trim();
      }
    };

    fillIfBlank("theory", readerState.theory);
    fillIfBlank("understandHighlight", readerState.understandNote || firstUnderstand?.text);
    fillIfBlank("questionHighlight", readerState.unclearNote || firstQuestion?.text);
    fillIfBlank("meaningAnswer", readerState.understandingAnswer);
    fillIfBlank("fpQuestions", readerState.fpQuestions);
    fillIfBlank("fpImages", readerState.fpImages);
    fillIfBlank("fpSounds", readerState.fpSounds);
    fillIfBlank("fpColors", readerState.fpColors);
    fillIfBlank("fpText", readerState.fpText);

    if ((!hwState || !hwState.activeHighlightSection) && HELPER_SECTIONS.some((s) => s.id === readerState.activeSectionId)) {
      base.activeHighlightSection = readerState.activeSectionId;
    }
    return base;
  }

  function hasText(val) {
    return String(val || "").trim().length >= 8;
  }

  function computeHomeworkProgress(state) {
    const s = Object.assign({}, emptyState(), state || {});
    const step1Done = hasText(s.theory);
    const step2Done =
      hasText(s.understandHighlight) &&
      hasText(s.questionHighlight) &&
      hasText(s.meaningAnswer);
    const step3Done = Boolean(s.watchedMl5) || hasText(s.ml5Takeaway);
    const seedCount = [
      s.fpQuestions,
      s.fpCodeSamples,
      s.fpImages,
      s.fpSounds,
      s.fpColors,
      s.fpText,
    ].filter((v) => String(v || "").trim().length > 0).length;
    const step4Done = (Boolean(s.worksheetDone) || hasText(s.worksheetNotes)) && seedCount >= 3;
    const step5Done = Boolean(s.wikiPosted) || (step1Done && step2Done && step3Done && step4Done);

    const steps = [
      { id: "step-1", number: 1, title: "Scramble Theory", done: step1Done },
      { id: "step-2", number: 2, title: "Quanta Read + 1✓ / 1?", done: step2Done },
      { id: "step-3", number: 3, title: "Teachable Machine + ml5.js", done: step3Done },
      { id: "step-4", number: 4, title: "Worksheet + Project Seeds", done: step4Done },
      { id: "step-5", number: 5, title: "Blog Post & Wiki Link", done: step5Done },
    ];
    const doneCount = steps.filter((step) => step.done).length;
    return {
      doneCount,
      total: steps.length,
      percent: Math.round((doneCount / steps.length) * 100),
      steps,
    };
  }

  function formatWikiLink(state) {
    const name = String(state?.studentName || "Your Name").trim() || "Your Name";
    const title = String(state?.postTitle || "Week 12").trim() || "Week 12";
    const url = String(state?.blogUrl || "https://link-to-your-blog-post").trim() || "https://link-to-your-blog-post";
    return `${name} -- [${title}](${url})`;
  }

  function formatWeek12BlogPost(state, options) {
    const s = Object.assign({}, emptyState(), state || {});
    const lang = options && options.lang ? options.lang : (s.blogLang === "zh" ? "zh" : "en");
    const name = String(s.studentName || "Your Name").trim() || "Your Name";
    const defaultTitle = lang === "zh"
      ? "Week 12：文本解构、语言理解与 ml5.js"
      : "Week 12: Text Deconstruction, Understanding & ml5.js";
    const title = String(s.postTitle || defaultTitle).trim();

    if (lang === "zh") {
      const lines = [
        `# ${title}`,
        "",
        `*作者：${name} · NYU ITP ICM · 第 12 周 (Homework-Mimi-04)*`,
        "",
        "## 1. 读前思考：改进 Random Word Scramble",
        "",
        String(s.theory || "_请填写你对 Random Word Scramble（cgHx2OeKd）的 2–3 句改进假设。_").trim(),
        "",
        "## 2. Quanta 阅读笔记：理解究竟意味着什么？",
        "",
        String(s.meaningAnswer || "_对比真正理解与“聪明汉斯”式表面统计捷径。_").trim(),
        "",
        `- **1✓ 我理解的要点：** ${String(s.understandHighlight || "_待选择_").trim()}`,
        `- **1? 我仍困惑的问题：** ${String(s.questionHighlight || "_待选择_").trim()}`,
        `- **班级共享 Google Doc 状态：** ${s.gdocHighlighted ? "已在不重复同学的前提下完成 1✓ / 1? 批注" : "待在共享 Google Doc 标记"}`,
        "",
        "## 3. Coding Train 与 ml5.js 1.x 图像分类笔记",
        "",
        String(s.ml5Takeaway || "_总结 Teachable Machine model.json -> async setup() -> { flipped: true } -> classifyStart(video, gotResult)。_").trim(),
        "",
        "## 4. Worksheet 与期末项目 6 类素材整理",
        "",
        `- **Worksheet 要点：** ${String(s.worksheetNotes || "_补充 String / Regex / word_count / word_chain 练习体会。_").trim()}`,
        `- **Questions（问题）：** ${String(s.fpQuestions || "_待补充_").trim()}`,
        `- **Code Samples（代码样本）：** ${String(s.fpCodeSamples || "_待补充_").trim()}`,
        `- **Images（图像）：** ${String(s.fpImages || "_待补充_").trim()}`,
        `- **Sounds（声音）：** ${String(s.fpSounds || "_待补充_").trim()}`,
        `- **Colors（配色）：** ${String(s.fpColors || "_待补充_").trim()}`,
        `- **Text（文本语料）：** ${String(s.fpText || "_待补充_").trim()}`,
        "",
        "## 5. Wiki 提交行",
        "",
        "```markdown",
        formatWikiLink(s),
        "```",
      ];
      return lines.join("\n");
    }

    const lines = [
      `# ${title}`,
      "",
      `*By ${name} · NYU ITP ICM · Week 12 (Homework-Mimi-04)*`,
      "",
      "## 1. Before Reading: Improving Random Word Scramble",
      "",
      String(s.theory || "_Add your 2–3 sentence improvement theory._").trim(),
      "",
      "## 2. Quanta Reading: What Does It Mean to Understand Something?",
      "",
      String(s.meaningAnswer || "_Reflect on comprehension vs. Clever Hans statistical shortcuts._").trim(),
      "",
      `- **1 Thing I Understand (✓):** ${String(s.understandHighlight || "_Pending selection._").trim()}`,
      `- **1 Thing I Don't Understand / Question (?):** ${String(s.questionHighlight || "_Pending selection._").trim()}`,
      `- **Shared Class Google Doc Status:** ${s.gdocHighlighted ? "Highlighted & commented without duplicating classmates" : "Pending Google Doc highlight"}`,
      "",
      "## 3. Coding Train & ml5.js Image Classification Notes",
      "",
      String(s.ml5Takeaway || "_Summarize Teachable Machine model.json -> await ml5.imageClassifier() -> classifyStart()._").trim(),
      "",
      "## 4. Worksheet & Early Final Project Materials",
      "",
      `- **Worksheet Takeaways:** ${String(s.worksheetNotes || "_Add worksheet observations._").trim()}`,
      `- **Questions:** ${String(s.fpQuestions || "_Pending_").trim()}`,
      `- **Code Samples:** ${String(s.fpCodeSamples || "_Pending_").trim()}`,
      `- **Images:** ${String(s.fpImages || "_Pending_").trim()}`,
      `- **Sounds:** ${String(s.fpSounds || "_Pending_").trim()}`,
      `- **Colors:** ${String(s.fpColors || "_Pending_").trim()}`,
      `- **Text Corpora:** ${String(s.fpText || "_Pending_").trim()}`,
      "",
      "## 5. Wiki Submission Line",
      "",
      "```markdown",
      formatWikiLink(s),
      "```",
    ];
    return lines.join("\n");
  }

  function parseHexColors(raw) {
    const matches = String(raw || "").match(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g);
    return matches ? matches.slice(0, 8) : [];
  }

  if (typeof window !== "undefined" && typeof document !== "undefined") {
    let state = emptyState();

    function loadState() {
      try {
        const raw = window.localStorage.getItem(STORAGE_KEY);
        const initial = raw ? Object.assign(emptyState(), JSON.parse(raw)) : null;
        state = initial || emptyState();
        for (const rKey of READER_STORAGE_KEYS) {
          const rRaw = window.localStorage.getItem(rKey);
          if (rRaw) {
            const parsedReader = JSON.parse(rRaw);
            state = mergeReaderToHomework(initial, parsedReader);
            break;
          }
        }
        if (!HELPER_SECTIONS.some((s) => s.id === state.activeHighlightSection)) {
          state.activeHighlightSection = "sec-1";
        }
      } catch (_err) {
        state = emptyState();
      }
    }

    function saveState() {
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        let targetReaderKey = READER_STORAGE_KEYS[0];
        for (const rKey of READER_STORAGE_KEYS) {
          if (window.localStorage.getItem(rKey)) {
            targetReaderKey = rKey;
            break;
          }
        }
        const existingRaw = window.localStorage.getItem(targetReaderKey);
        const existing = existingRaw ? JSON.parse(existingRaw) : {};
        const nextReader = Object.assign({}, existing && typeof existing === "object" ? existing : {});
        if (String(state.theory || "").trim()) nextReader.theory = state.theory;
        if (String(state.understandHighlight || "").trim()) nextReader.understandNote = state.understandHighlight;
        if (String(state.questionHighlight || "").trim()) nextReader.unclearNote = state.questionHighlight;
        if (String(state.meaningAnswer || "").trim()) nextReader.understandingAnswer = state.meaningAnswer;
        if (String(state.fpQuestions || "").trim()) nextReader.fpQuestions = state.fpQuestions;
        if (String(state.fpImages || "").trim()) nextReader.fpImages = state.fpImages;
        if (String(state.fpSounds || "").trim()) nextReader.fpSounds = state.fpSounds;
        if (String(state.fpColors || "").trim()) nextReader.fpColors = state.fpColors;
        if (String(state.fpText || "").trim()) nextReader.fpText = state.fpText;
        if (HELPER_SECTIONS.some((s) => s.id === state.activeHighlightSection)) {
          nextReader.activeSectionId = state.activeHighlightSection;
        }
        window.localStorage.setItem(targetReaderKey, JSON.stringify(nextReader));
      } catch (_err) {
        // Safe no-op in private mode.
      }
    }

    const FIELD_BINDINGS = [
      ["hw-student-name", "studentName", "value"],
      ["hw-post-title", "postTitle", "value"],
      ["hw-blog-url", "blogUrl", "value"],
      ["hw-theory-input", "theory", "value"],
      ["hw-understand-input", "understandHighlight", "value"],
      ["hw-question-input", "questionHighlight", "value"],
      ["hw-meaning-input", "meaningAnswer", "value"],
      ["hw-gdoc-check", "gdocHighlighted", "checked"],
      ["hw-ml5-check", "watchedMl5", "checked"],
      ["hw-ml5-input", "ml5Takeaway", "value"],
      ["hw-worksheet-check", "worksheetDone", "checked"],
      ["hw-worksheet-input", "worksheetNotes", "value"],
      ["hw-fp-questions", "fpQuestions", "value"],
      ["hw-fp-code", "fpCodeSamples", "value"],
      ["hw-fp-images", "fpImages", "value"],
      ["hw-fp-sounds", "fpSounds", "value"],
      ["hw-fp-colors", "fpColors", "value"],
      ["hw-fp-text", "fpText", "value"],
      ["hw-wiki-check", "wikiPosted", "checked"],
    ];

    function renderHelperSection() {
      const activeId = HELPER_SECTIONS.some((s) => s.id === state.activeHighlightSection)
        ? state.activeHighlightSection
        : "sec-1";
      const idx = HELPER_SECTIONS.findIndex((s) => s.id === activeId);
      const sec = HELPER_SECTIONS[idx >= 0 ? idx : 0];

      document.querySelectorAll("[data-helper-sec-btn]").forEach((btn) => {
        btn.setAttribute("aria-pressed", String(btn.dataset.helperSecBtn === sec.id));
      });
      document.querySelectorAll("[data-helper-panel]").forEach((panel) => {
        panel.hidden = panel.dataset.helperPanel !== sec.id;
      });

      const prog = document.getElementById("hw-helper-progress");
      if (prog) {
        prog.textContent = `Section ${sec.number} of ${HELPER_SECTIONS.length} · ${sec.title}`;
      }

      const prevBtn = document.getElementById("hw-helper-prev");
      const nextBtn = document.getElementById("hw-helper-next");
      if (prevBtn) prevBtn.disabled = idx <= 0;
      if (nextBtn) nextBtn.disabled = idx >= HELPER_SECTIONS.length - 1;
    }

    function autoGrowTextarea(el) {
      if (!el || el.tagName !== "TEXTAREA" || el.id === "hw-blog-preview") return;
      if (typeof el.scrollHeight !== "number" || !el.style) return;
      el.style.height = "auto";
      if (el.scrollHeight > 0) {
        el.style.height = `${Math.max(el.scrollHeight + 2, 72)}px`;
      }
    }

    function syncInputsFromState() {
      for (const [elId, field, prop] of FIELD_BINDINGS) {
        const el = document.getElementById(elId);
        if (!el) continue;
        if (prop === "checked") {
          el.checked = Boolean(state[field]);
        } else {
          el.value = state[field] || "";
          autoGrowTextarea(el);
        }
      }
      renderHelperSection();
    }

    function renderColorSwatches() {
      const host = document.getElementById("hw-color-swatches");
      if (!host) return;
      const colors = parseHexColors(state.fpColors);
      host.innerHTML = "";
      colors.forEach((hex) => {
        const chip = document.createElement("span");
        chip.className = "hw-swatch-chip";
        chip.innerHTML = `<span class="hw-swatch-dot" style="background:${hex}"></span><span>${hex}</span>`;
        host.appendChild(chip);
      });
    }

    function renderDashboard() {
      const progress = computeHomeworkProgress(state);
      const pill = document.getElementById("hw-overall-pill");
      if (pill) {
        pill.textContent = `${progress.doneCount} / ${progress.total} done · ${progress.percent}%`;
        pill.classList.toggle("is-complete", progress.doneCount === progress.total);
      }
      const bar = document.getElementById("hw-progress-fill");
      if (bar) {
        bar.style.width = `${progress.percent}%`;
      }

      progress.steps.forEach((step) => {
        const card = document.getElementById(step.id);
        const badge = document.querySelector(`[data-step-badge="${step.number}"]`);
        if (card) card.classList.toggle("is-done", step.done);
        if (badge) {
          badge.textContent = step.done ? "✓ Ready" : "To Do";
          badge.className = `hw-step-badge${step.done ? " is-done" : ""}`;
        }
      });

      const preview = document.getElementById("hw-blog-preview");
      if (preview) {
        preview.value = formatWeek12BlogPost(state, { lang: state.blogLang === "zh" ? "zh" : "en" });
      }
      document.querySelectorAll("[data-blog-lang]").forEach((btn) => {
        btn.setAttribute("aria-pressed", String(btn.dataset.blogLang === (state.blogLang === "zh" ? "zh" : "en")));
      });
      const wikiEl = document.getElementById("hw-wiki-preview");
      if (wikiEl) {
        wikiEl.textContent = formatWikiLink(state);
      }
      renderColorSwatches();
    }

    function flashStatus(msg) {
      const el = document.getElementById("hw-action-status");
      if (el) el.textContent = msg;
    }

    function wireUi() {
      for (const [elId, field, prop] of FIELD_BINDINGS) {
        const el = document.getElementById(elId);
        if (!el) continue;
        const evtName = prop === "checked" ? "change" : "input";
        el.addEventListener(evtName, () => {
          state[field] = prop === "checked" ? el.checked : el.value;
          autoGrowTextarea(el);
          saveState();
          renderDashboard();
        });
      }

      document.getElementById("hw-autofill-btn")?.addEventListener("click", () => {
        state = Object.assign(emptyState(), DEFAULT_STARTER_DRAFT, {
          studentName: state.studentName || DEFAULT_STARTER_DRAFT.studentName,
          blogUrl: state.blogUrl || "",
          blogLang: "en",
        });
        saveState();
        syncInputsFromState();
        renderDashboard();
        flashStatus("EN starter draft populated across Steps 1–5 — personalize and copy when ready.");
      });

      document.getElementById("hw-autofill-zh-btn")?.addEventListener("click", () => {
        state = Object.assign(emptyState(), DEFAULT_STARTER_DRAFT_ZH, {
          studentName: state.studentName || DEFAULT_STARTER_DRAFT_ZH.studentName,
          blogUrl: state.blogUrl || "",
          blogLang: "zh",
        });
        saveState();
        syncInputsFromState();
        renderDashboard();
        flashStatus("已填入第 1–5 步中文可编辑草稿 — 请根据自己的思考修改后复制提交。");
      });

      document.getElementById("hw-reset-btn")?.addEventListener("click", () => {
        state = emptyState();
        saveState();
        syncInputsFromState();
        renderDashboard();
        flashStatus("Cleared saved draft.");
      });

      document.querySelectorAll("[data-theory-id]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = STARTER_THEORIES.find((item) => item.id === btn.dataset.theoryId);
          if (!picked) return;
          const useZh =
            btn.dataset.starterLang === "zh" ||
            (!btn.dataset.starterLang && (state.blogLang === "zh" || document.documentElement?.dataset?.langMode === "zh"));
          const lang = useZh ? "zh" : "en";
          state.theory = lang === "zh" && picked.textZh ? picked.textZh : picked.text;
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(`Loaded theory starter: ${lang === "zh" && picked.labelZh ? picked.labelZh : picked.label}.`);
        });
      });

      document.querySelectorAll("[data-ml5-starter]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const lang = btn.dataset.ml5Starter === "zh" ? "zh" : "en";
          state.ml5Takeaway = ML5_STARTERS[lang];
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(lang === "zh" ? "已填入 ml5.js 1.x 中文笔记草稿。" : "Loaded EN ml5.js 1.x starter note.");
        });
      });

      document.querySelectorAll("[data-worksheet-starter]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const lang = btn.dataset.worksheetStarter === "zh" ? "zh" : "en";
          state.worksheetNotes = WORKSHEET_STARTERS[lang];
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(lang === "zh" ? "已填入 Worksheet 中文笔记草稿。" : "Loaded EN Worksheet starter note.");
        });
      });

      document.querySelectorAll("[data-fp-starter]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const lang = btn.dataset.fpStarter === "zh" ? "zh" : "en";
          Object.assign(state, FINAL_PROJECT_STARTERS[lang]);
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(lang === "zh" ? "已填入期末项目 6 类中文素材草稿。" : "Loaded EN 6-bucket Final Project starter.");
        });
      });

      document.querySelectorAll("[data-blog-lang]").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.blogLang = btn.dataset.blogLang === "zh" ? "zh" : "en";
          saveState();
          renderDashboard();
          flashStatus(state.blogLang === "zh" ? "已切换为中文博文模板预览。" : "Switched blog preview to English.");
        });
      });

      document.querySelectorAll("[data-helper-sec-btn]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const secId = btn.dataset.helperSecBtn;
          if (!HELPER_SECTIONS.some((s) => s.id === secId)) return;
          state.activeHighlightSection = secId;
          saveState();
          renderHelperSection();
        });
      });

      document.getElementById("hw-helper-prev")?.addEventListener("click", () => {
        const idx = HELPER_SECTIONS.findIndex((s) => s.id === state.activeHighlightSection);
        if (idx > 0) {
          state.activeHighlightSection = HELPER_SECTIONS[idx - 1].id;
          saveState();
          renderHelperSection();
        }
      });

      document.getElementById("hw-helper-next")?.addEventListener("click", () => {
        const idx = HELPER_SECTIONS.findIndex((s) => s.id === state.activeHighlightSection);
        if (idx >= 0 && idx < HELPER_SECTIONS.length - 1) {
          state.activeHighlightSection = HELPER_SECTIONS[idx + 1].id;
          saveState();
          renderHelperSection();
        }
      });

      document.querySelectorAll("[data-load-sec-pair]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = SECTION_HIGHLIGHT_OPTIONS.find((item) => item.id === btn.dataset.loadSecPair);
          if (!picked) return;
          const useZh =
            btn.dataset.starterLang === "zh" ||
            (!btn.dataset.starterLang && (state.blogLang === "zh" || document.documentElement?.dataset?.langMode === "zh"));
          state.activeHighlightSection = picked.id;
          state.understandHighlight = useZh && picked.understandZh ? picked.understandZh : picked.understand;
          state.questionHighlight = useZh && picked.questionZh ? picked.questionZh : picked.question;
          saveState();
          syncInputsFromState();
          renderDashboard();
          flashStatus(
            useZh
              ? `已载入 ${picked.label} 中英精选 1✓ / 1? 组合 — 粘贴前先确认共享文档未被同学占用。`
              : `Loaded ${picked.label} pair — check the shared doc before pasting so you don't repeat a classmate.`
          );
        });
      });

      document.querySelectorAll("[data-pick-kind]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const item = btn.closest(".hw-passage-item");
          const rawText = item?.querySelector(".hw-passage-text")?.textContent?.trim() || "";
          if (!rawText) return;
          const secId = btn.dataset.pickSec || state.activeHighlightSection;
          const sec = HELPER_SECTIONS.find((s) => s.id === secId) || HELPER_SECTIONS[0];
          if (btn.dataset.pickKind === "understand") {
            state.understandHighlight = rawText;
            flashStatus(`Picked ✓ Understand from §${sec.number}.`);
          } else {
            state.questionHighlight = `Question on §${sec.number}: ${rawText}`;
            flashStatus(`Picked ? Question anchor from §${sec.number} — refine your specific question below.`);
          }
          saveState();
          syncInputsFromState();
          renderDashboard();
        });
      });

      document.querySelectorAll(".glossary-chips").forEach((group) => {
        const secId = group.dataset.sectionGlossary;
        const box = document.querySelector(`[data-glossary-output="${secId}"]`);
        if (!box) return;
        group.querySelectorAll(".term-chip").forEach((chip) => {
          chip.addEventListener("click", () => {
            const term = chip.dataset.term;
            const wasExpanded = chip.getAttribute("aria-expanded") === "true";
            group.querySelectorAll(".term-chip").forEach((c) => c.setAttribute("aria-expanded", "false"));
            if (wasExpanded) {
              box.hidden = true;
              box.textContent = "";
              return;
            }
            chip.setAttribute("aria-expanded", "true");
            box.textContent = GLOSSARY_TERMS[term] || "";
            box.hidden = false;
          });
        });
      });

      document.querySelectorAll("[data-understanding-id]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = UNDERSTANDING_STARTERS.find((item) => item.id === btn.dataset.understandingId);
          if (!picked) return;
          const useZh =
            btn.dataset.starterLang === "zh" ||
            (!btn.dataset.starterLang && (state.blogLang === "zh" || document.documentElement?.dataset?.langMode === "zh"));
          state.meaningAnswer = useZh && picked.textZh ? picked.textZh : picked.text;
          saveState();
          syncInputsFromState();
          renderDashboard();
        });
      });

      document.querySelectorAll("[data-code-seed]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const snippet = btn.dataset.codeSeed || "";
          const existing = String(state.fpCodeSamples || "")
            .split(",")
            .map((s) => s.trim())
            .filter(Boolean);
          if (!existing.includes(snippet)) {
            existing.push(snippet);
          }
          state.fpCodeSamples = existing.join(", ");
          saveState();
          syncInputsFromState();
          renderDashboard();
        });
      });

      document.getElementById("hw-copy-blog-btn")?.addEventListener("click", async () => {
        const md = formatWeek12BlogPost(state);
        try {
          await navigator.clipboard.writeText(md);
          flashStatus("Copied full formatted Week 12 blog post!");
        } catch (_err) {
          flashStatus("Select and copy the Markdown box above.");
        }
      });

      document.getElementById("hw-copy-wiki-btn")?.addEventListener("click", async () => {
        const line = formatWikiLink(state);
        try {
          await navigator.clipboard.writeText(line);
          flashStatus("Copied Markdown Homework Wiki line!");
        } catch (_err) {
          flashStatus("Copy the Homework Wiki line shown above.");
        }
      });

      document.getElementById("hw-download-md-btn")?.addEventListener("click", () => {
        const md = formatWeek12BlogPost(state);
        const blob = new Blob([md], { type: "text/markdown;charset=utf-8" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "week12-homework-post.md";
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
        flashStatus("Downloaded week12-homework-post.md.");
      });

      document.getElementById("hw-share-btn")?.addEventListener("click", async () => {
        const md = formatWeek12BlogPost(state);
        if (navigator.share) {
          try {
            await navigator.share({ title: state.postTitle || "Week 12 Post", text: md });
            flashStatus("Shared Week 12 post.");
            return;
          } catch (_err) {
            // Fall through cleanly.
          }
        }
        try {
          await navigator.clipboard.writeText(md);
          flashStatus("Copied Week 12 post for sharing.");
        } catch (_err) {
          flashStatus("Ready in preview box above.");
        }
      });
    }

    window.addEventListener("DOMContentLoaded", () => {
      loadState();
      syncInputsFromState();
      wireUi();
      renderDashboard();
      if (
        !document.documentElement.dataset.portable &&
        !window.__W12_SW_BOOTSTRAPPED__ &&
        "serviceWorker" in navigator &&
        (window.location.protocol === "https:" ||
          window.location.hostname === "127.0.0.1" ||
          window.location.hostname === "localhost")
      ) {
        window.__W12_SW_BOOTSTRAPPED__ = true;
        const hadController = Boolean(navigator.serviceWorker.controller);
        let reloading = false;
        navigator.serviceWorker.addEventListener("controllerchange", () => {
          if (!hadController || reloading) return;
          reloading = true;
          window.location.reload();
        });
        const swUrl = window.location.pathname.includes("/studies/week12/")
          ? "../../sw.js"
          : window.location.pathname.includes("/portal/")
            ? "../sw.js"
            : "./sw.js";
        navigator.serviceWorker
          .register(swUrl, { updateViaCache: "none" })
          .then((reg) => {
            if (!reg) return;
            if (reg.update) reg.update().catch(() => undefined);
            document.addEventListener("visibilitychange", () => {
              if (document.visibilityState === "visible" && reg.update) {
                reg.update().catch(() => undefined);
              }
            });
          })
          .catch(() => undefined);
      }
    });
  }

  return {
    HELPER_SECTIONS,
    GLOSSARY_TERMS,
    STARTER_THEORIES,
    SECTION_HIGHLIGHT_OPTIONS,
    UNDERSTANDING_STARTERS,
    CODE_SEED_OPTIONS,
    ML5_STARTERS,
    WORKSHEET_STARTERS,
    FINAL_PROJECT_STARTERS,
    BLOG_POST_STARTERS,
    DEFAULT_STARTER_DRAFT,
    DEFAULT_STARTER_DRAFT_ZH,
    computeHomeworkProgress,
    mergeReaderToHomework,
    formatWikiLink,
    formatWeek12BlogPost,
  };
});
