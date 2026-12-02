"use strict";

const assert = require("node:assert/strict");
const crypto = require("node:crypto");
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
    "week12-studio.html",
    "MANIFEST.json",
    "portable.html",
    "dist/index.html",
    "dist/week12-studio.html",
    "dist/MANIFEST.json",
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
    assert.equal(svg.includes("#1E1E2E"), false, `${svgName} must not contain legacy #1E1E2E background`);
    assert.equal(svg.includes("data-d2-version"), false, `${svgName} must not contain legacy data-d2-version`);
    assert.equal(svg.includes("@font-face"), false, `${svgName} must not embed @font-face WOFF blobs`);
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

  assert.ok(swText.includes("week12-text-studio-v8"), "sw.js must bump cache to v8");
  assert.ok(swText.includes("./week12-studio.html") && swText.includes("./MANIFEST.json"), "sw.js must precache week12-studio.html & MANIFEST.json");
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

function sha256File(filePath) {
  return crypto.createHash("sha256").update(fs.readFileSync(filePath)).digest("hex");
}

function stableJsonStringify(value) {
  if (Array.isArray(value)) {
    return "[" + value.map(stableJsonStringify).join(",") + "]";
  }
  if (value && typeof value === "object") {
    const keys = Object.keys(value).sort();
    return "{" + keys.map((k) => JSON.stringify(k) + ":" + stableJsonStringify(value[k])).join(",") + "}";
  }
  return JSON.stringify(value);
}

test("Single-HTML SSOT (week12-studio.html) and sealed MANIFEST.json match SHA-256 and embed all assets", () => {
  const manifestPath = path.join(ROOT_DIR, "MANIFEST.json");
  const ssotPath = path.join(ROOT_DIR, "week12-studio.html");
  assert.equal(fs.existsSync(manifestPath), true, "Missing MANIFEST.json");
  assert.equal(fs.existsSync(ssotPath), true, "Missing week12-studio.html");

  const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
  assert.equal(manifest.schema_version, "week12.master-manifest.v1");
  assert.equal(manifest.single_html_ssot.path, "week12-studio.html");
  assert.equal(manifest.single_html_ssot.layout, "linear-editorial-manifest");
  assert.equal(manifest.single_html_ssot.embedded_svgs, 14);
  assert.equal(manifest.single_html_ssot.embedded_corpora, 4);
  assert.equal(manifest.single_html_ssot.offline_zero_external_deps, true);
  assert.equal(manifest.single_html_ssot.sha256, sha256File(ssotPath));
  assert.equal(manifest.single_html_ssot.size_bytes, fs.statSync(ssotPath).size);

  for (const item of manifest.deliverables) {
    const abs = path.join(ROOT_DIR, item.path);
    assert.equal(fs.existsSync(abs), true, `Missing deliverable in MANIFEST.json: ${item.path}`);
    assert.equal(sha256File(abs), item.sha256, `SHA-256 mismatch for ${item.path}`);
    assert.equal(fs.statSync(abs).size, item.size_bytes, `Size mismatch for ${item.path}`);
  }

  const expectedDigest = manifest.manifest_sha256;
  const unsealed = Object.assign({}, manifest, { manifest_sha256: "" });
  const computedDigest = crypto.createHash("sha256").update(stableJsonStringify(unsealed), "utf8").digest("hex");
  assert.equal(computedDigest, expectedDigest, "MANIFEST.json manifest_sha256 verification failed");

  const ssotHtml = fs.readFileSync(ssotPath, "utf8");
  assert.ok(ssotHtml.includes('data-ssot="true"'));
  assert.ok(ssotHtml.includes('data-portable="true"'));
  assert.ok(ssotHtml.includes('data-manifest-doc="true"'));
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(ssotHtml),
    false,
    "week12-studio.html must have zero external script or link URLs"
  );
  // Prove it is NOT a hidden-tab dashboard
  assert.equal(ssotHtml.includes('role="tablist"'), false, "week12-studio.html must not contain dashboard tablist");
  assert.equal(ssotHtml.includes('class="view-tabs"'), false, "week12-studio.html must not contain dashboard view-tabs");
  assert.equal(ssotHtml.includes("data-helper-panel="), false, "§1-§5 reading sections must remain linearly visible without data-helper-panel hiding");

  for (const secId of [
    "part-1-before-reading",
    "part-2-main-reading",
    "sec-1",
    "sec-2",
    "sec-3",
    "sec-4",
    "sec-5",
    "part-3-modern-llms",
    "part-4-code-and-ml5",
    "part-5-homework-notes",
    "part-6-manifest",
  ]) {
    assert.ok(ssotHtml.includes(`id="${secId}"`), `Missing linear manifest section #${secId}`);
  }
  assert.ok(ssotHtml.includes("lang-en") && ssotHtml.includes("lang-zh") && ssotHtml.includes("中文"));
  assert.ok(ssotHtml.includes("window.__W12_CORPORA__"));
  assert.ok(ssotHtml.includes("bpeToyTokenize") && ssotHtml.includes("computeSyntaxAttention") && ssotHtml.includes("simulateCueScrub"));
  assert.ok(ssotHtml.includes("formatWeek12BlogPost"));
  const embeddedSvgCount = (ssotHtml.match(/<img[^>]+src="data:image\/svg\+xml;base64,/g) || []).length;
  assert.equal(embeddedSvgCount, 14, `Expected 14 base64-inlined SVGs in week12-studio.html, found ${embeddedSvgCount}`);

  // Verify zero legacy D2 / #1E1E2E in decoded embedded SVGs
  const svgMatches = [...ssotHtml.matchAll(/src="data:image\/svg\+xml;base64,([^"]+)"/g)];
  for (const m of svgMatches) {
    const decoded = Buffer.from(m[1], "base64").toString("utf8");
    assert.equal(decoded.includes("#1E1E2E"), false, "Embedded SVG must not contain #1E1E2E");
    assert.equal(decoded.includes("data-d2-version"), false, "Embedded SVG must not contain data-d2-version");
    assert.equal(decoded.includes("@font-face"), false, "Embedded SVG must not contain @font-face");
  }

  // Verify Part II main reading prose has ZERO inline .term-chip / .pick-strip buttons
  const part2Start = ssotHtml.indexOf('id="part-2-main-reading"');
  const part3Start = ssotHtml.indexOf('id="part-3-modern-llms"');
  assert.ok(part2Start !== -1 && part3Start > part2Start);
  const part2Slice = ssotHtml.slice(part2Start, part3Start);
  assert.equal(part2Slice.includes("term-chip"), false, "Part II reading must not contain .term-chip buttons");
  assert.equal(part2Slice.includes("pick-strip"), false, "Part II reading must not contain .pick-strip action bars");
  assert.equal(/<button\b/i.test(part2Slice), false, "Part II reading must contain zero inline <button> controls");

  // Verify ALL Homework-Mimi-04 resource links are present
  for (const urlFrag of [
    "ITPNYU/ICM-2026-Media/blob/master/weeks/05_text.md",
    "developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String",
    "regex101.com/substitution",
    "editor.p5js.org/icm4.0/sketches/Bx95ZWp2z",
    "editor.p5js.org/icm4.0/sketches/cgHx2OeKd",
    "drive.google.com/drive/folders/11CFgDQy2kaVU-VzTbNnmZjMqIVT1Im-m",
    "editor.p5js.org/icm4.0/sketches/-mE9aOLiU",
    "editor.p5js.org/icm4.0/sketches/gqA1THrae",
    "quantamagazine.org/machines-beat-humans-on-a-reading-test-but-do-they-understand-20191017/",
    "docs.google.com/document/d/1WF1rGVh9t6jCggUFQTteHmirTyC9Mp_6ZT8v11VmlbI",
    "medium.com/@b.terryjack/deep-learning-the-transformer-9ae5e9c5a190",
    "youtube.com/watch?v=kwcillcWOg0",
    "editor.p5js.org/ml5/collections/pUzWMkdmE",
    "github.com/ml5js/ml5-next-gen/blob/main/documentation.md",
    "docs.google.com/document/d/16xsTwD2CBUP5Te9x__YleCrIHl8PmCXa",
    "github.com/ITPNYU/ICM-2026-Media/wiki/Homework-Mimi-04",
  ]) {
    assert.ok(ssotHtml.includes(urlFrag), `week12-studio.html missing Homework-Mimi-04 link: ${urlFrag}`);
  }

  // Verify bilingual .zh-note coverage across Parts I-VI and collapsed <details> drawers
  const partMarkers = [
    "part-1-before-reading",
    "sec-1",
    "sec-2",
    "sec-3",
    "sec-4",
    "sec-5",
    "part-3-modern-llms",
    "part-4-code-and-ml5",
    "part-5-homework-notes",
    "part-6-manifest",
  ];
  for (let i = 0; i < partMarkers.length; i++) {
    const start = ssotHtml.indexOf(`id="${partMarkers[i]}"`);
    const end = i + 1 < partMarkers.length ? ssotHtml.indexOf(`id="${partMarkers[i + 1]}"`) : ssotHtml.length;
    const chunk = ssotHtml.slice(start, end);
    assert.ok(chunk.includes("zh-note"), `Missing bilingual .zh-note in #${partMarkers[i]}`);
  }
  assert.ok(ssotHtml.includes('<details class="appendix-drawer">'), "Part V interactive exporter must be inside closed <details class=\"appendix-drawer\">");
  assert.equal((ssotHtml.match(/<details class="appendix-lab">/g) || []).length, 4, "Expected 4 closed <details class=\"appendix-lab\"> micro-labs");
});
