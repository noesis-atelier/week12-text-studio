"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");

const ROOT_DIR = __dirname;
const textCore = require(path.join(ROOT_DIR, "text-core.js"));
const readerApp = require(path.join(ROOT_DIR, "reader-app.js"));
const homeworkApp = require(path.join(ROOT_DIR, "homework-app.js"));
const { buildAll } = require(path.join(ROOT_DIR, "scripts", "build.cjs"));

test("build.cjs emits dist/ and standalone offline portable.html", () => {
  const res = buildAll();
  assert.ok(res.portableBytes > 100000, "portable.html must inline assets cleanly");
  for (const rel of [
    "portable.html",
    "dist/index.html",
    "dist/homework.html",
    "dist/homework-app.js",
    "dist/studio.html",
    "dist/portable.html",
    "dist/manifest.webmanifest",
    "dist/sw.js",
    "dist/.nojekyll",
  ]) {
    assert.equal(fs.existsSync(path.join(ROOT_DIR, rel)), true, `Missing build artifact: ${rel}`);
  }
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

  for (const svgName of [
    "week12-big-idea.svg",
    "week12-homework-flow.svg",
    "reading-manifest-map.svg",
    "scramble-to-attention.svg",
    "clever-hans-vs-understanding.svg",
    "p5-async-and-ml5-pipeline.svg",
  ]) {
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

  assert.ok(swText.includes("week12-text-studio-v3"), "sw.js must bump cache to v3");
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
