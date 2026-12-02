"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const test = require("node:test");

const ROOT_DIR = __dirname;
const textCore = require(path.join(ROOT_DIR, "text-core.js"));
const readerApp = require(path.join(ROOT_DIR, "reader-app.js"));
const homeworkApp = require(path.join(ROOT_DIR, "homework-app.js"));
const { buildAll } = require(path.join(ROOT_DIR, "scripts", "build.cjs"));

test("build.cjs emits dist/ companion routes and standalone offline portable.html without clobbering Zensical portal", () => {
  const res = buildAll();
  assert.ok(res.portableBytes > 100000, "portable.html must inline assets cleanly");
  for (const rel of [
    "portable.html",
    "dist/index.html",
    "dist/reader.html",
    "dist/homework.html",
    "dist/homework-app.js",
    "dist/studio.html",
    "dist/portable.html",
    "dist/downloads/week12-modern-llm-guide.epub",
    "dist/downloads/week12-modern-llm-handout.pdf",
    "dist/downloads/week12-modern-llm-cards.apkg",
    "dist/manifest.webmanifest",
    "dist/sw.js",
    "dist/.nojekyll",
  ]) {
    assert.equal(fs.existsSync(path.join(ROOT_DIR, rel)), true, `Missing build artifact: ${rel}`);
  }
});

test("Zensical SOTA portal builds cleanly into dist/ with bilingual tabs, LLM Foundations & EPUB3", () => {
  assert.equal(fs.existsSync(path.join(ROOT_DIR, "zensical.toml")), true, "Missing zensical.toml");
  const zensicalHome = fs.readFileSync(path.join(ROOT_DIR, "dist", "index.html"), "utf8");
  assert.ok(zensicalHome.includes("md-sidebar"), "dist/index.html must be Zensical SOTA multi-page portal");
  assert.ok(zensicalHome.includes("Modern LLM"), "dist/index.html must include Modern LLM navigation");
  assert.ok(zensicalHome.includes("中文 Reading Helper"), "dist/index.html must include bilingual 中文 tab");

  const llmIndex = path.join(ROOT_DIR, "dist", "llm-foundations", "index.html");
  const sec1Index = path.join(ROOT_DIR, "dist", "reading", "sec1-glue-leap", "index.html");
  const sotaStackIndex = path.join(ROOT_DIR, "dist", "tools", "sota-stack", "index.html");
  assert.equal(fs.existsSync(llmIndex), true, "Missing dist/llm-foundations/index.html");
  assert.equal(fs.existsSync(sec1Index), true, "Missing dist/reading/sec1-glue-leap/index.html");
  assert.equal(fs.existsSync(sotaStackIndex), true, "Missing dist/tools/sota-stack/index.html");

  const epubPath = path.join(ROOT_DIR, "downloads", "week12-modern-llm-guide.epub");
  assert.equal(fs.existsSync(epubPath), true, "Missing Readest EPUB3 book");
  execFileSync("python3", ["-c", "from scripts.build_epub import validate_epub; from pathlib import Path; validate_epub(Path('downloads/week12-modern-llm-guide.epub'))"], {
    cwd: ROOT_DIR,
    stdio: "pipe",
  });
});

test("index.html and portable.html are dark editorial, self-contained, and free of external scripts", () => {
  const html = fs.readFileSync(path.join(ROOT_DIR, "index.html"), "utf8");
  const portable = fs.readFileSync(path.join(ROOT_DIR, "portable.html"), "utf8");

  assert.ok(html.includes('<meta name="color-scheme" content="dark">'));
  assert.ok(html.includes('href="./manifest.webmanifest"'));
  assert.ok(html.includes('class="mobile-bottom-nav"'));
  assert.ok(html.includes('class="manifest-grid"'));

  for (const figId of [
    "fig-glue-leap",
    "fig-word-order",
    "fig-treelike-bert",
    "fig-recipe-vs-science",
    "fig-clever-hans-drop",
  ]) {
    assert.ok(html.includes(`id="${figId}"`), `Missing inline figure ${figId}`);
    assert.ok(portable.includes(`id="${figId}"`), `Missing inline figure ${figId} in portable.html`);
  }

  assert.ok(portable.includes('data-portable="true"'));
  assert.ok(portable.includes("window.__PORTABLE_CORPORA__"));
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(portable),
    false,
    "portable.html must not load external HTTP/HTTPS scripts or stylesheets"
  );
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(html),
    false,
    "index.html must not load external HTTP/HTTPS scripts or stylesheets"
  );
});

test("Web App Manifest, dark SVGs, and CSS design tokens are valid", () => {
  const manifest = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "manifest.webmanifest"), "utf8"));
  assert.equal(manifest.display, "standalone");
  assert.equal(manifest.theme_color, "#111214");
  assert.equal(manifest.background_color, "#111214");
  for (const icon of manifest.icons) {
    assert.equal(fs.existsSync(path.join(ROOT_DIR, icon.src)), true, `Missing manifest icon ${icon.src}`);
  }

  const svgFiles = fs
    .readdirSync(path.join(ROOT_DIR, "diagrams"))
    .filter((f) => f.endsWith(".svg"))
    .sort();
  assert.equal(svgFiles.length, 14, `Expected 14 SVGs in diagrams/, found ${svgFiles.length}`);
  for (const svgName of svgFiles) {
    const svg = fs.readFileSync(path.join(ROOT_DIR, "diagrams", svgName), "utf8");
    for (const lightHex of ["#f5f1e8", "#f2f0fa", "#e8f3ea", "#fbf2e9"]) {
      assert.equal(svg.includes(lightHex), false, `${svgName} contains light pastel ${lightHex}`);
    }
  }

  for (const cssFile of ["reader.css", "studio.css"]) {
    const css = fs.readFileSync(path.join(ROOT_DIR, cssFile), "utf8");
    assert.ok(css.includes("color-scheme: dark;"));
    assert.ok(css.includes("#111214"));
    assert.equal(css.includes("#faf8f4"), false);
    assert.equal(css.includes("#0e1418"), false);
  }
});

test("text-core.js and reader-app.js helpers behave deterministically", () => {
  assert.deepEqual(textCore.tokenize("Ted fed Fred. FRED!"), ["ted", "fed", "fred", "fred"]);
  const corpus = fs.readFileSync(path.join(ROOT_DIR, "corpora", "virgeon.txt"), "utf8");
  const chain = textCore.buildMarkovChain(corpus, { order: 1 });
  const a = textCore.generateMarkov(chain, { seed: 20, length: 12 });
  const b = textCore.generateMarkov(chain, { seed: 20, length: 12 });
  assert.deepEqual(a, b);
  assert.equal(a.length, 12);

  let notes = {};
  notes = readerApp.setParagraphNote(notes, "p-11", "Attention links subject and verb.");
  notes = readerApp.setParagraphNote(notes, "p-17", "Scrubbing cues drops 77 -> 53.");
  const grouped = readerApp.groupNotesBySection(notes);
  assert.equal(grouped.length, 2);
  assert.equal(grouped[0].sectionId, "sec-3");
  assert.equal(grouped[1].sectionId, "sec-5");
});

test("homework.html and homework-app.js embed §1-§5 Reading Helper, sync, and network-first sw.js", () => {
  const hwHtml = fs.readFileSync(path.join(ROOT_DIR, "homework.html"), "utf8");
  const swText = fs.readFileSync(path.join(ROOT_DIR, "sw.js"), "utf8");

  assert.ok(swText.includes("week12-text-studio-v5"), "sw.js must bump cache to v5");
  assert.ok(
    swText.indexOf("fetch(event.request)") < swText.indexOf("caches.match(event.request)"),
    "sw.js must use network-first fetch before falling back to cache"
  );

  assert.ok(hwHtml.includes("week12-homework-flow.svg"));
  assert.ok(hwHtml.includes('id="hw-reading-helper"'));
  assert.ok(hwHtml.includes('id="fig-hw-scramble"') && hwHtml.includes('id="fig-hw-ml5"') && hwHtml.includes('id="fig-hw-project-seeds"'));
  for (const figId of [
    "hw-fig-glue-leap",
    "hw-fig-word-order",
    "hw-fig-treelike-bert",
    "hw-fig-recipe-vs-science",
    "hw-fig-clever-hans-drop",
  ]) {
    assert.ok(hwHtml.includes(`id="${figId}"`), `Missing inline helper SVG ${figId} in homework.html`);
  }
  assert.equal((hwHtml.match(/data-helper-panel=/g) || []).length, 5, "Expected 5 inline Reading Helper panels");
  assert.equal((hwHtml.match(/class="recall-check"/g) || []).length, 5, "Expected 5 inline recall checks in homework.html");
  assert.ok(hwHtml.includes('data-term="glue"') && hwHtml.includes('data-term="superglue"'));
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(hwHtml),
    false,
    "homework.html must not load external HTTP/HTTPS scripts or stylesheets"
  );

  assert.equal(homeworkApp.HELPER_SECTIONS.length, 5);
  assert.ok(homeworkApp.GLOSSARY_TERMS.glue && homeworkApp.GLOSSARY_TERMS.superglue);

  const synced = homeworkApp.mergeReaderToHomework(
    {},
    {
      theory: "Use 2-word transitions.",
      understandNote: "Word order matters.",
      unclearNote: "How do benchmarks avoid Clever Hans?",
      understandingAnswer: "Model generalizes without cue shortcuts.",
      fpColors: "#111214, #5fb8a6",
      activeSectionId: "sec-3",
    }
  );
  assert.equal(synced.theory, "Use 2-word transitions.");
  assert.equal(synced.understandHighlight, "Word order matters.");
  assert.equal(synced.questionHighlight, "How do benchmarks avoid Clever Hans?");
  assert.equal(synced.fpColors, "#111214, #5fb8a6");
  assert.equal(synced.activeHighlightSection, "sec-3");

  const empty = homeworkApp.computeHomeworkProgress({});
  assert.equal(empty.doneCount, 0);
  assert.equal(empty.percent, 0);

  const filled = homeworkApp.computeHomeworkProgress(homeworkApp.DEFAULT_STARTER_DRAFT);
  assert.equal(filled.doneCount, 5);
  assert.equal(filled.percent, 100);

  const blog = homeworkApp.formatWeek12BlogPost(homeworkApp.DEFAULT_STARTER_DRAFT);
  assert.ok(blog.includes("## 1. Before Reading: Improving Random Word Scramble"));
  assert.ok(blog.includes("## 5. Wiki Submission Line"));

  const wiki = homeworkApp.formatWikiLink({
    studentName: "Alex",
    postTitle: "Week 12 Reflection",
    blogUrl: "https://example.org/w12",
  });
  assert.equal(wiki, "Alex -- [Week 12 Reflection](https://example.org/w12)");
});

test("Tab 5 Modern LLM Lab helpers and studio.html structure are deterministic and dark-editorial", () => {
  const straw = textCore.bpeToyTokenize("strawberry");
  assert.deepEqual(straw.tokens, ["str", "aw", "berry"]);
  assert.equal(straw.charCount, 10);
  assert.equal(straw.tokenCount, 3);
  assert.equal(straw.ids.length, 3);
  assert.deepEqual(textCore.bpeToyTokenize("strawberry").ids, straw.ids);

  assert.deepEqual(textCore.bpeToyTokenize("understanding").tokens, ["under", "stand", "ing"]);
  assert.deepEqual(textCore.bpeToyTokenize("transformer").tokens, ["trans", "form", "er"]);
  assert.deepEqual(textCore.bpeToyTokenize("transformers").tokens, ["trans", "form", "ers"]);

  const multi = textCore.bpeToyTokenize("transformers understanding");
  assert.deepEqual(multi.tokens, ["trans", "form", "ers", "under", "stand", "ing"]);
  assert.equal(multi.tokenCount, 6);
  assert.equal(multi.charCount, "transformers understanding".length);
  assert.deepEqual(textCore.bpeToyTokenize(""), { tokens: [], ids: [], charCount: 0, tokenCount: 0 });

  const manBitDog = textCore.computeSyntaxAttention("a man bit the dog");
  const dogBitMan = textCore.computeSyntaxAttention("a dog bit the man");
  assert.equal(manBitDog.verbToken, "bit");
  assert.equal(manBitDog.subject.token, "man");
  assert.equal(manBitDog.object.token, "dog");
  assert.ok(manBitDog.subjectWeight > manBitDog.objectWeight);
  assert.equal(dogBitMan.subject.token, "dog");
  assert.equal(dogBitMan.object.token, "man");
  assert.ok(dogBitMan.subjectWeight > dogBitMan.objectWeight);
  const weightSum = manBitDog.verbWeights.reduce((acc, w) => acc + w, 0);
  assert.ok(Math.abs(weightSum - 1) < 1e-6, "verb attention weights must be normalized");

  const intact = textCore.simulateCueScrub(0);
  const mid = textCore.simulateCueScrub(50);
  const scrubbed = textCore.simulateCueScrub(100);
  assert.equal(intact.bertScore, 77);
  assert.equal(intact.humanScore, 80);
  assert.equal(mid.bertScore, 65);
  assert.equal(mid.humanScore, 80);
  assert.equal(scrubbed.bertScore, 53);
  assert.equal(scrubbed.humanScore, 80);
  assert.equal(textCore.simulateCueScrub(-10).bertScore, 77);
  assert.equal(textCore.simulateCueScrub(150).bertScore, 53);

  const studioHtml = fs.readFileSync(path.join(ROOT_DIR, "studio.html"), "utf8");
  assert.ok(studioHtml.includes('id="tab-btn-llm"'), "studio.html must include Tab 5 button");
  assert.ok(studioHtml.includes('id="panel-llm"'), "studio.html must include Tab 5 panel");
  assert.ok(studioHtml.includes("5. Modern LLM Lab"));
  assert.ok(studioHtml.includes('id="bpe-input"'));
  assert.ok(studioHtml.includes('id="cue-scrub-slider"'));
  assert.ok(studioHtml.includes('href="./"'));
  assert.ok(studioHtml.includes('href="./homework.html"'));
  assert.ok(studioHtml.includes('href="./downloads/week12-modern-llm-guide.epub"'));
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(studioHtml),
    false,
    "studio.html must not load external HTTP/HTTPS scripts or stylesheets"
  );
});
