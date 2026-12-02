"use strict";

const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const test = require("node:test");
const vm = require("node:vm");

const ROOT_DIR = __dirname;
const textCore = require(path.join(ROOT_DIR, "text-core.js"));
const readerApp = require(path.join(ROOT_DIR, "reader-app.js"));
const homeworkApp = require(path.join(ROOT_DIR, "homework-app.js"));
const { buildAll } = require(path.join(ROOT_DIR, "scripts", "build.cjs"));

test("build.cjs promotes week12-studio.html to dist/index.html alongside Zensical dist/portal/ without clobbering", () => {
  const res = buildAll();
  assert.ok(res.portableBytes > 100000, "portable.html must inline assets cleanly");
  for (const rel of [
    "week12-studio.html",
    "index.html",
    "reader.html",
    "MANIFEST.json",
    "portable.html",
    "dist/index.html",
    "dist/week12-studio.html",
    "dist/MANIFEST.json",
    "dist/portal/index.html",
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
  for (const dup of [
    "homework.html",
    "studio.html",
    "reader.html",
    "week12-studio.html",
    "portable.html",
    "sw.js",
    "MANIFEST.json",
  ]) {
    assert.equal(
      fs.existsSync(path.join(ROOT_DIR, "dist", "portal", dup)),
      false,
      `Duplicate artifact must not exist inside dist/portal/: ${dup}`
    );
  }
  const ssotHtml = fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
  for (const rel of [
    "index.html",
    "portable.html",
    "dist/index.html",
    "dist/week12-studio.html",
    "dist/portable.html",
  ]) {
    assert.equal(
      fs.readFileSync(path.join(ROOT_DIR, rel), "utf8"),
      ssotHtml,
      `${rel} must be byte-identical to week12-studio.html`
    );
  }
  const readerHtml = fs.readFileSync(path.join(ROOT_DIR, "reader.html"), "utf8");
  assert.equal(
    fs.readFileSync(path.join(ROOT_DIR, "dist/reader.html"), "utf8"),
    readerHtml,
    "dist/reader.html must match reader.html"
  );
});

test("Zensical SOTA portal builds cleanly into dist/portal/ with bilingual tabs, LLM Foundations & EPUB3", () => {
  assert.equal(fs.existsSync(path.join(ROOT_DIR, "zensical.toml")), true, "Missing zensical.toml");
  const zensicalHome = fs.readFileSync(path.join(ROOT_DIR, "dist", "portal", "index.html"), "utf8");
  assert.ok(zensicalHome.includes("md-sidebar"), "dist/portal/index.html must be Zensical SOTA multi-page portal");
  assert.ok(zensicalHome.includes("Modern LLM"), "dist/portal/index.html must include Modern LLM navigation");
  assert.ok(zensicalHome.includes("中文 Reading Helper"), "dist/portal/index.html must include bilingual 中文 tab");

  const llmIndex = path.join(ROOT_DIR, "dist", "portal", "llm-foundations", "index.html");
  const sec1Index = path.join(ROOT_DIR, "dist", "portal", "reading", "sec1-glue-leap", "index.html");
  const sotaStackIndex = path.join(ROOT_DIR, "dist", "portal", "tools", "sota-stack", "index.html");
  assert.equal(fs.existsSync(llmIndex), true, "Missing dist/portal/llm-foundations/index.html");
  assert.equal(fs.existsSync(sec1Index), true, "Missing dist/portal/reading/sec1-glue-leap/index.html");
  assert.equal(fs.existsSync(sotaStackIndex), true, "Missing dist/portal/tools/sota-stack/index.html");

  const epubPath = path.join(ROOT_DIR, "downloads", "week12-modern-llm-guide.epub");
  assert.equal(fs.existsSync(epubPath), true, "Missing Readest EPUB3 book");
  execFileSync("python3", ["-c", "from scripts.build_epub import validate_epub; from pathlib import Path; validate_epub(Path('downloads/week12-modern-llm-guide.epub'))"], {
    cwd: ROOT_DIR,
    stdio: "pipe",
  });

  const portalHtmlFiles = walkHtmlFiles(path.join(ROOT_DIR, "dist", "portal"));
  assert.ok(portalHtmlFiles.length >= 17, `Expected >= 17 HTML files in dist/portal/, got ${portalHtmlFiles.length}`);
  for (const htmlFile of portalHtmlFiles) {
    const html = fs.readFileSync(htmlFile, "utf8");
    assert.equal(
      /fonts\.(?:googleapis|gstatic)\.com/i.test(html),
      false,
      `${path.relative(ROOT_DIR, htmlFile)} must not reference external Google Fonts`
    );
  }
});

test("reader.html holds Classic Reading Room while index.html and portable.html mirror Single-Truth SSOT", () => {
  const readerHtml = fs.readFileSync(path.join(ROOT_DIR, "reader.html"), "utf8");
  const distReaderHtml = fs.readFileSync(path.join(ROOT_DIR, "dist", "reader.html"), "utf8");
  const indexHtml = fs.readFileSync(path.join(ROOT_DIR, "index.html"), "utf8");
  const portable = fs.readFileSync(path.join(ROOT_DIR, "portable.html"), "utf8");

  assert.equal(distReaderHtml, readerHtml);
  assert.ok(readerHtml.includes('<meta name="color-scheme" content="dark">'));
  assert.ok(readerHtml.includes('href="./manifest.webmanifest"'));
  assert.ok(readerHtml.includes('class="mobile-bottom-nav"'));
  assert.ok(readerHtml.includes('class="manifest-grid"'));
  assert.ok(readerHtml.includes('href="./"') && readerHtml.includes("Manifest (SSOT)"));

  for (const figId of [
    "fig-glue-leap",
    "fig-word-order",
    "fig-treelike-bert",
    "fig-recipe-vs-science",
    "fig-clever-hans-drop",
  ]) {
    assert.ok(readerHtml.includes(`id="${figId}"`), `Missing inline figure ${figId} in reader.html`);
  }
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(readerHtml),
    false,
    "reader.html must not load external HTTP/HTTPS scripts or stylesheets"
  );

  for (const [label, html] of [["index.html", indexHtml], ["portable.html", portable]]) {
    assert.ok(html.includes('data-ssot="true"'), `${label} must be Single-Truth SSOT`);
    assert.ok(html.includes('data-portable="true"'), `${label} must include data-portable="true"`);
    assert.ok(html.includes('href="./manifest.webmanifest"'), `${label} must link manifest.webmanifest`);
    assert.ok(html.includes("window.__W12_CORPORA__"), `${label} must embed corpora`);
    assert.equal(
      /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(html),
      false,
      `${label} must not load external HTTP/HTTPS scripts or stylesheets`
    );
  }
});

test("Web App Manifest, dark SVGs, and CSS design tokens are valid", () => {
  const manifest = JSON.parse(fs.readFileSync(path.join(ROOT_DIR, "manifest.webmanifest"), "utf8"));
  assert.equal(manifest.display, "standalone");
  assert.equal(manifest.theme_color, "#0f1012");
  assert.equal(manifest.background_color, "#0f1012");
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

  assert.ok(swText.includes("week12-text-studio-v13"), "sw.js must bump cache to v13");
  assert.ok(swText.includes('cache: "no-store"'), "sw.js must bypass HTTP cache for precache/navigations");
  assert.ok(swText.includes("./portal/") && swText.includes("./week12-studio.html") && swText.includes("./MANIFEST.json"), "sw.js must precache portal & SSOT");
  assert.ok(
    swText.indexOf("fetch(") < swText.indexOf("caches.match(event.request)"),
    "sw.js must use network-first fetch before falling back to cache"
  );
  assert.equal(
    fs.readFileSync(path.join(ROOT_DIR, "dist", "sw.js"), "utf8"),
    swText,
    "dist/sw.js must be byte-identical to sw.js"
  );
  assert.equal(
    fs.readFileSync(path.join(ROOT_DIR, "dist", "MANIFEST.json"), "utf8"),
    fs.readFileSync(path.join(ROOT_DIR, "MANIFEST.json"), "utf8"),
    "dist/MANIFEST.json must be byte-identical to MANIFEST.json"
  );
  assert.ok(swText.includes("PORTAL_PREFIX") && swText.includes("isPortalPathname"), "sw.js must scope portal routes via PORTAL_PREFIX/isPortalPathname");
  assert.match(
    swText,
    /caches\s*\.\s*match\(\s*["']\.\/portal\/index\.html["']\s*\)/,
    "sw.js must fall back to ./portal/index.html for /portal/ navigations"
  );
  assert.ok(swText.includes("Response.redirect("), "sw.js must use Response.redirect( for /portal/ subpath fallback routing");
  assert.ok(swText.includes("Response.error()"), "sw.js must return Response.error() on non-navigate offline misses");

  const swExports = vm.runInNewContext(
    `${swText}\n;({ CACHE_NAME, PRECACHE_URLS });`,
    {
      self: { location: "https://example.test/sw.js", addEventListener() {} },
      URL,
    }
  );
  assert.equal(swExports.CACHE_NAME, "week12-text-studio-v13");
  const precacheSet = new Set(swExports.PRECACHE_URLS);
  const svgNames = fs
    .readdirSync(path.join(ROOT_DIR, "diagrams"))
    .filter((f) => f.endsWith(".svg"))
    .sort();
  assert.equal(svgNames.length, 14);
  for (const requiredPortalAsset of [
    "./portal/",
    "./portal/index.html",
    "./portal/stylesheets/editorial-dark.css",
    "./portal/javascripts/pwa-register.js",
    "./portal/assets/stylesheets/modern/main.5cb9f1ba.min.css",
    "./portal/assets/stylesheets/modern/palette.b60ce83d.min.css",
    "./portal/assets/javascripts/bundle.ef37db6d.min.js",
    "./portal/assets/javascripts/workers/search.719e0d91.min.js",
    "./portal/assets/images/favicon.png",
    "./portal/search.json",
    "./portal/sitemap.xml",
    ...svgNames.map((name) => `./portal/assets/diagrams/${name}`),
  ]) {
    assert.ok(precacheSet.has(requiredPortalAsset), `PRECACHE_URLS missing portal asset ${requiredPortalAsset}`);
  }
  const distPortalDir = path.join(ROOT_DIR, "dist", "portal");
  const distPortal404 = path.join(distPortalDir, "404.html");
  for (const htmlFile of walkHtmlFiles(distPortalDir).filter((f) => f !== distPortal404)) {
    const rel = "./" + path.relative(path.join(ROOT_DIR, "dist"), htmlFile).split(path.sep).join("/");
    assert.ok(precacheSet.has(rel), `PRECACHE_URLS missing portal page ${rel}`);
  }
  for (const entry of swExports.PRECACHE_URLS) {
    assert.ok(entry.startsWith("./"), `PRECACHE_URLS entry must be relative: ${entry}`);
    const cleanRel = entry.slice(2);
    const target = entry.endsWith("/")
      ? path.join(ROOT_DIR, "dist", cleanRel, "index.html")
      : path.join(ROOT_DIR, "dist", cleanRel);
    assert.equal(fs.existsSync(target), true, `PRECACHE_URLS entry does not resolve in dist/: ${entry} -> ${target}`);
  }
  for (const regFile of ["week12-studio.html", "homework-app.js", "reader-app.js", "studio-app.js", "portal/javascripts/pwa-register.js"]) {
    const regText = fs.readFileSync(path.join(ROOT_DIR, regFile), "utf8");
    assert.ok(regText.includes('updateViaCache: "none"'), `${regFile} must register SW with updateViaCache: "none"`);
    assert.ok(regText.includes("controllerchange"), `${regFile} must listen for controllerchange to reload stale tabs`);
  }
  assert.ok(hwHtml.includes('href="./"') && hwHtml.includes("Manifest (SSOT)") && hwHtml.includes('href="./portal/"'));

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
  assert.equal(homeworkApp.DEFAULT_STARTER_DRAFT.studentName, "Your Name");
  assert.equal(homeworkApp.DEFAULT_STARTER_DRAFT_ZH.studentName, "Your Name");

  const blog = homeworkApp.formatWeek12BlogPost(homeworkApp.DEFAULT_STARTER_DRAFT);
  assert.ok(blog.includes("## 1. Before Reading: Improving Random Word Scramble"));
  assert.ok(blog.includes("## 5. Wiki Submission Line"));

  const wiki = homeworkApp.formatWikiLink({
    studentName: "Alex",
    postTitle: "Week 12 Reflection",
    blogUrl: "https://example.org/w12",
  });
  assert.equal(wiki, "Alex -- [Week 12 Reflection](https://example.org/w12)");

  assert.ok(homeworkApp.ML5_STARTERS?.en && homeworkApp.ML5_STARTERS?.zh, "Expected bilingual ML5_STARTERS");
  assert.ok(homeworkApp.WORKSHEET_STARTERS?.en && homeworkApp.WORKSHEET_STARTERS?.zh, "Expected bilingual WORKSHEET_STARTERS");
  assert.ok(
    homeworkApp.FINAL_PROJECT_STARTERS?.en?.fpQuestions && homeworkApp.FINAL_PROJECT_STARTERS?.zh?.fpText,
    "Expected bilingual 6-bucket FINAL_PROJECT_STARTERS"
  );
  assert.ok(homeworkApp.BLOG_POST_STARTERS?.en && homeworkApp.BLOG_POST_STARTERS?.zh, "Expected bilingual BLOG_POST_STARTERS");
  const filledZh = homeworkApp.computeHomeworkProgress(homeworkApp.DEFAULT_STARTER_DRAFT_ZH);
  assert.equal(filledZh.doneCount, 5);
  assert.equal(filledZh.percent, 100);
  const blogZh = homeworkApp.formatWeek12BlogPost(homeworkApp.DEFAULT_STARTER_DRAFT_ZH, { lang: "zh" });
  assert.ok(blogZh.includes("## 1. 读前思考：改进 Random Word Scramble"));
  assert.ok(blogZh.includes("## 5. Wiki 提交行"));
  assert.ok(hwHtml.includes('id="hw-autofill-zh-btn"'), "homework.html must include #hw-autofill-zh-btn");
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
  assert.ok(studioHtml.includes('href="./"') && studioHtml.includes("Manifest (SSOT)") && studioHtml.includes('href="./portal/"'));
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

test("Tufte + Distill SSOT (week12-studio.html) and sealed MANIFEST.json verify hashes and SOTA design", () => {
  const manifestPath = path.join(ROOT_DIR, "MANIFEST.json");
  const ssotPath = path.join(ROOT_DIR, "week12-studio.html");
  assert.equal(fs.existsSync(manifestPath), true, "Missing MANIFEST.json");
  assert.equal(fs.existsSync(ssotPath), true, "Missing week12-studio.html");

  const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
  assert.equal(manifest.schema_version, "week12.master-manifest.v1");
  assert.equal(manifest.single_html_ssot.path, "week12-studio.html");
  assert.equal(manifest.single_html_ssot.layout, "tufte-distill-explorable-manifest");
  assert.deepEqual(manifest.single_html_ssot.themes, ["dark", "paper"]);
  assert.equal(manifest.single_html_ssot.inline_plates, 8);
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
  assert.ok(ssotHtml.includes('data-philosophy="tufte-distill-explorable"'));
  assert.ok(ssotHtml.includes('data-theme="dark"'));
  assert.ok(ssotHtml.includes("#0f1012") && ssotHtml.includes("#f7f4ec"), "Must define both Darkroom and Warm Paper themes");
  assert.ok(ssotHtml.includes('class="tufte-row"') && ssotHtml.includes('class="sidenote'));
  assert.equal(
    /<(?:script|link)\b[^>]*(?:src|href)=["']https?:\/\//i.test(ssotHtml),
    false,
    "week12-studio.html must have zero external script or link URLs"
  );
  // Prove it is NOT a hidden-tab dashboard or docs-sidebar page
  assert.equal(ssotHtml.includes('role="tablist"'), false, "week12-studio.html must not contain dashboard tablist");
  assert.equal(ssotHtml.includes('class="view-tabs"'), false, "week12-studio.html must not contain dashboard view-tabs");
  assert.equal(ssotHtml.includes("toc-rail"), false, "Tufte design uses right-margin sidenotes, not a docs sidebar");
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
  assert.ok(ssotHtml.includes("window.__W12_CORPORA__"));
  assert.ok(ssotHtml.includes("bpeToyTokenize") && ssotHtml.includes("computeSyntaxAttention") && ssotHtml.includes("simulateCueScrub"));
  assert.ok(ssotHtml.includes("formatWeek12BlogPost"));
  assert.equal((ssotHtml.match(/<figure\b[^>]*class="full-plate"/g) || []).length, 8, "Expected 8 Tufte/Distill full-bleed plates");

  // Verify §1-§5 reading prose articles contain ZERO inline <button> controls and ZERO <details> quiz folds
  for (const secArt of ["sec-1", "sec-2", "sec-3", "sec-4", "sec-5"]) {
    const m = ssotHtml.match(new RegExp(`<article id="${secArt}"[\\s\\S]*?<\\/article>`));
    assert.ok(m, `Missing reading article #${secArt}`);
    assert.equal(/<button\b/i.test(m[0]), false, `#${secArt} reading prose must contain zero inline <button> controls`);
    assert.equal(/<details\b/i.test(m[0]), false, `#${secArt} reading prose must contain zero <details> quiz folds`);
  }
  assert.ok(ssotHtml.includes("--tint-understand:") && ssotHtml.includes("--tint-question:"), "Must define marginalia tint CSS variables");
  assert.ok(ssotHtml.includes("plate-desktop") && ssotHtml.includes("plate-mobile"), "Must include paired desktop & mobile SVG plates");
  assert.equal(ssotHtml.includes('id="hw-autofill-btn" class="distill-inline-btn" aria-pressed="true"'), false);
  assert.equal(ssotHtml.includes('id="hw-copy-blog-btn" class="distill-inline-btn" aria-pressed="true"'), false);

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

  const partOrder = [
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
  for (let i = 0; i < partOrder.length; i += 1) {
    const start = ssotHtml.indexOf(`id="${partOrder[i]}"`);
    const end = i + 1 < partOrder.length ? ssotHtml.indexOf(`id="${partOrder[i + 1]}"`) : ssotHtml.length;
    assert.ok(start !== -1 && end > start, `Invalid section slice for #${partOrder[i]}`);
    const chunk = ssotHtml.slice(start, end);
    assert.ok(chunk.includes("zh-sidenote"), `Missing bilingual .zh-sidenote inside #${partOrder[i]}`);
  }
  assert.ok(ssotHtml.includes('<details id="hw-drawer" class="editorial-fold">'), "Part V interactive exporter must sit inside collapsed <details id=\"hw-drawer\">");
  assert.equal((ssotHtml.match(/id="hw-overall-pill"/g) || []).length, 1, "Unique #hw-overall-pill must appear once in SSOT HTML");
  assert.equal(ssotHtml.includes("html[data-lang-mode=\"zh\"] .lang-en"), true, "ZH mode must hide .lang-en starter blocks");
  assert.ok(ssotHtml.includes("[Editable Starter · EN / 中文]"), "Missing bilingual [Editable Starter · EN / 中文] markers");
  assert.ok(ssotHtml.includes('class="lang-en"') && ssotHtml.includes('class="lang-zh"'), "Missing paired .lang-en and .lang-zh starter containers");
  for (const term of [
    "Positional Encoding",
    "RoPE",
    "LayerNorm",
    "Chinchilla",
    "Sycophancy",
    "Reversal Curse",
    "flipped: true",
    "docs.ml5js.org/reference/image-classifier-tm",
    "Questions",
    "Code Samples",
    "Images",
    "Sounds",
    "Colors",
    "Text",
    "Siyin",
    "Yuyuan",
    "32 cards",
    "32 张",
  ]) {
    assert.ok(ssotHtml.includes(term), `week12-studio.html missing R1 requirement term: ${term}`);
  }
  for (const coreFn of [
    "tokenize",
    "countWords",
    "buildMarkovChain",
    "generateMarkov",
    "scrambleWords",
    "bpeToyTokenize",
    "computeSyntaxAttention",
    "simulateCueScrub",
  ]) {
    assert.equal(typeof textCore[coreFn], "function", `window.Week12Core missing ${coreFn}`);
  }
  const homePathLeakRe = new RegExp("/" + "Users/");
  assert.equal(homePathLeakRe.test(ssotHtml), false, "week12-studio.html must contain zero home path leaks");
});

test("M1 finalization: Grand Orientation, 中文 parity, hierarchy, worked bridges, and starter/notebook UX invariants hold", () => {
  const ssotHtml = fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
  const hwHtml = fs.readFileSync(path.join(ROOT_DIR, "homework.html"), "utf8");

  // 1. Grand Orientation covers all 5 parts (including dedicated Part III row) in both EN & ZH
  const openingMatch = ssotHtml.match(/<section id="top"[\s\S]*?<figure class="full-plate"/);
  assert.ok(openingMatch, "Missing opening spread section #top");
  const openingChunk = openingMatch[0];
  for (const hrefTarget of [
    'href="#part-1-before-reading"',
    'href="#part-2-main-reading"',
    'href="#part-3-modern-llms"',
    'href="#part-4-code-and-ml5"',
    'href="#part-4-ml5-worksheet"',
    'href="#part-5-homework-notes"',
  ]) {
    assert.equal((openingChunk.match(new RegExp(hrefTarget, "g")) || []).length >= 2, true, `Opening spread must route ${hrefTarget} in both EN and 中文 tables`);
  }
  assert.ok(openingChunk.includes("机器真的理解语言吗？"), "Opening spread <h1> must localize for 中文 mode");

  // 2. 中文 parity: shared code walkthroughs visible outside .en-main-prose, 15 .term-trigger spans in .zh-main-prose §1-§5, bilingual MARGIN_GLOSSARY
  const codeBlockCount = (ssotHtml.match(/<pre class="code-walkthrough"><code>\/\/ (?:Core Week 12 Pipeline|ml5\.js 1\.x)/g) || []).length;
  assert.equal(codeBlockCount, 2, "Expected both shared code-walkthrough blocks in week12-studio.html");
  for (const secArt of ["sec-1", "sec-2", "sec-3", "sec-4", "sec-5"]) {
    const artMatch = ssotHtml.match(new RegExp(`<article id="${secArt}"[\\s\\S]*?<\\/article>`));
    assert.ok(artMatch, `Missing #${secArt}`);
    const zhMatches = artMatch[0].match(/<div class="zh-main-prose">[\s\S]*?<\/div>/g) || [];
    const zhJoined = zhMatches.join("\n");
    assert.ok(zhJoined.includes('class="term-trigger"'), `.zh-main-prose inside #${secArt} must include interactive .term-trigger spans`);
    assert.equal(/<button\b/i.test(artMatch[0]), false, `#${secArt} must contain zero <button> elements`);
  }
  const allZhTriggers = new Set();
  for (const m of ssotHtml.matchAll(/<div class="zh-main-prose">[\s\S]*?<\/div>/g)) {
    for (const t of m[0].matchAll(/class="term-trigger"\s+data-term="([^"]+)"/g)) {
      allZhTriggers.add(t[1]);
    }
  }
  assert.equal(allZhTriggers.size, 15, `Expected all 15 glossary terms in .zh-main-prose, found ${allZhTriggers.size}`);
  assert.ok(ssotHtml.includes("聪明汉斯：二十世纪初柏林"), "MARGIN_GLOSSARY must include 中文 definitions");

  // 3. Eyebrow divider, scroll-margin-top, Plate I seed readout, Plate III mobile spacing, glossary margin
  assert.match(ssotHtml, /\.part-numeral\s*\{[\s\S]*?border-top:\s*1px solid var\(--hairline\)/);
  assert.match(ssotHtml, /\.part-numeral\s*\+\s*h2\s*\{[\s\S]*?border-top:\s*none/);
  assert.ok(ssotHtml.includes('#top, [id^="part-"], .reading-sec, figure.full-plate[id], #hw-drawer { scroll-margin-top: 58px; }'));
  assert.ok(ssotHtml.includes('id="lab-seed-readout"'), "Plate I must include visible #lab-seed-readout");
  assert.ok(ssotHtml.includes('cx="180" cy="68" r="36"'), "Plate III mobile SVG must use spaced circle cy=68 r=36");
  assert.ok(ssotHtml.includes('<text x="188" y="55" text-anchor="middle" fill="var(--ink-2)" font-family="Charter, Georgia, serif" font-size="13">man</text>'), "Plate III mobile SVG 'man' must sit strictly inside r=36");
  assert.ok(ssotHtml.includes('动词 "${res.verbToken || "bit"}"'), "Plate III #lab-attn-note must localize in 中文 mode");
  assert.ok(ssotHtml.includes("${res.charCount} 个字符 → ${res.tokenCount} 个子词"), "Plate VI #lab-bpe-summary must localize in 中文 mode");
  assert.match(ssotHtml, /\.inline-glossary-note\s*\{[\s\S]*?margin-bottom:\s*14px/);

  // 4. Worked bridges & worksheet edge cases
  assert.ok(ssotHtml.includes("The animal didn't cross the street because"), "Part III must include worked Transformer coreference walkthrough");
  assert.ok(ssotHtml.includes("Teachable Machine ↔ BERT"), "Part IV must include Teachable Machine <-> Clever Hans conceptual bridge");
  assert.ok(ssotHtml.includes("indexOf() === -1"), "Part IV Worksheet guide must document indexOf() === -1 edge case");

  // 5. Starter switcher, auto-grow rows >= 3, color swatches, outline badge, notebook copy unification
  assert.equal((ssotHtml.match(/data-starter-tab="en"/g) || []).length >= 5, true, "Each .starter-box must include inline EN switcher");
  assert.equal((ssotHtml.match(/data-starter-tab="zh"/g) || []).length >= 5, true, "Each .starter-box must include inline 中文 switcher");
  assert.equal(/class="starter-textarea"[^>]*rows="2"/.test(ssotHtml), false, "Starter textareas must use rows >= 3 to prevent clipping");
  assert.equal(/id="hw-(?:theory|understand|question|meaning|ml5|worksheet)-input"[^>]*rows="2"/.test(ssotHtml), false, "Notebook textareas must use rows >= 3 to prevent clipping");
  assert.ok(ssotHtml.includes('id="inline-color-swatches"'), "Part V inline 6-bucket starter must render #inline-color-swatches");
  assert.ok(ssotHtml.includes("[Outline Preview · Edit in Notebook Below]"), "Part V outline box must use clear preview badge");
  assert.ok(ssotHtml.includes('id="jump-open-hw-drawer-btn"'), "Part V outline box must provide jump/open button to #hw-drawer");
  assert.equal((ssotHtml.match(/data-load-sec-pair="sec-[1-5]"/g) || []).length, 5, "#hw-drawer must include curated §1-§5 starter pair loaders");
  assert.equal((ssotHtml.match(/class="starter-bucket-textarea"/g) || []).length, 12, "Part V 6-bucket inline starters must use 12 wrapping auto-grow textareas (6 EN + 6 中文)");
  assert.equal(/<input[^>]*data-sync-hw-field="fpQuestions"/.test(ssotHtml), false, "Part V 6-bucket inline starters must not truncate inside single-line <input>");
  assert.ok(ssotHtml.includes("5-Section Notebook &amp; Exporter") && ssotHtml.includes("All 8 Syllabus Components"));
  assert.ok(hwHtml.includes("5-Section Notebook &amp; Exporter") && hwHtml.includes("8-Component Guide"));
});

test("week12-studio.html has zero nested .tufte-row containers, balanced tags, and #part-4-ml5-worksheet as sibling section", () => {
  const ssotHtml = fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
  assert.match(
    ssotHtml,
    /\.tufte-row\s*>\s*\.tufte-row\s*\{\s*grid-column:\s*1\s*\/\s*-1\s*;?\s*\}/,
    "CSS must include .tufte-row > .tufte-row { grid-column: 1 / -1; } safeguard"
  );

  const stripped = ssotHtml
    .replace(/<!--[\s\S]*?-->/g, "")
    .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, "")
    .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, "");
  const voidTags = new Set([
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr", "!doctype",
  ]);
  const stack = [];
  const tufteRows = [];
  const nestedTufteRows = [];
  const unbalanced = [];
  const tagRe = /<(\/?)([a-zA-Z!][a-zA-Z0-9:-]*)([^>]*)>/g;
  let m;
  while ((m = tagRe.exec(stripped)) !== null) {
    const isClose = m[1] === "/";
    const tag = m[2].toLowerCase();
    const rest = m[3];
    const selfClose = rest.trimEnd().endsWith("/") || voidTags.has(tag);
    if (!isClose) {
      const idM = rest.match(/\bid=["']([^"']+)["']/);
      const clsM = rest.match(/\bclass=["']([^"']+)["']/);
      const classes = clsM ? clsM[1].split(/\s+/) : [];
      const node = {
        tag,
        id: idM ? idM[1] : "",
        classes,
        isTufte: classes.includes("tufte-row"),
      };
      if (node.isTufte) {
        const tufteAncestors = stack.filter((n) => n.isTufte);
        const parent = stack[stack.length - 1] || null;
        tufteRows.push({ node, parent, tufteAncestors });
        if (tufteAncestors.length > 0) {
          nestedTufteRows.push({
            id: node.id || "(no-id)",
            tag: node.tag,
            ancestors: tufteAncestors.map((a) => `${a.tag}#${a.id}`),
          });
        }
      }
      if (!selfClose) stack.push(node);
    } else if (!voidTags.has(tag)) {
      if (!stack.length || stack[stack.length - 1].tag !== tag) {
        unbalanced.push({ closing: tag, top: stack[stack.length - 1] || null });
      } else {
        stack.pop();
      }
    }
  }

  assert.deepEqual(unbalanced, [], `Unbalanced HTML tags in week12-studio.html: ${JSON.stringify(unbalanced)}`);
  assert.equal(stack.length, 0, `Unclosed HTML tags remaining: ${JSON.stringify(stack)}`);
  assert.deepEqual(
    nestedTufteRows,
    [],
    `Found nested .tufte-row inside another .tufte-row: ${JSON.stringify(nestedTufteRows)}`
  );

  const part4Row = tufteRows.find((r) => r.node.id === "part-4-code-and-ml5");
  const worksheetRow = tufteRows.find((r) => r.node.id === "part-4-ml5-worksheet");
  assert.ok(part4Row, "Missing #part-4-code-and-ml5 .tufte-row");
  assert.ok(worksheetRow, "Missing #part-4-ml5-worksheet .tufte-row");
  assert.equal(worksheetRow.node.tag, "section", "#part-4-ml5-worksheet should be a <section>");
  assert.equal(worksheetRow.parent?.tag, "main", "#part-4-ml5-worksheet parent must be <main>");
  assert.ok(
    worksheetRow.tufteAncestors.length === 0,
    "#part-4-ml5-worksheet must NOT be nested inside #part-4-code-and-ml5 or any .tufte-row"
  );
});

function walkHtmlFiles(dirPath) {
  const results = [];
  for (const entry of fs.readdirSync(dirPath, { withFileTypes: true })) {
    const abs = path.join(dirPath, entry.name);
    if (entry.isDirectory()) {
      results.push(...walkHtmlFiles(abs));
    } else if (entry.isFile() && entry.name.endsWith(".html")) {
      results.push(abs);
    }
  }
  return results;
}

function resolveDistLocalRef(htmlFile, rawRef, distDir) {
  const clean = rawRef.split("#")[0].split("?")[0].trim();
  if (!clean) return null;
  let target = clean.startsWith("/")
    ? path.resolve(distDir, "." + clean)
    : path.resolve(path.dirname(htmlFile), clean);
  if (clean.endsWith("/") || (fs.existsSync(target) && fs.statSync(target).isDirectory())) {
    target = path.join(target, "index.html");
  }
  return target;
}

test("dist/*.html and dist/portal/**/*.html have zero broken local links and companion nav resolves to root SSOT and portal", () => {
  const distDir = path.join(ROOT_DIR, "dist");
  const distPortal404 = path.join(distDir, "portal", "404.html");
  const htmlFiles = [
    ...["index.html", "week12-studio.html", "portable.html", "homework.html", "studio.html", "reader.html"].map((f) =>
      path.join(distDir, f)
    ),
    ...walkHtmlFiles(path.join(distDir, "portal")).filter((f) => f !== distPortal404),
  ];

  assert.ok(htmlFiles.length >= 10, "Expected root and portal HTML files in dist/");
  const broken = [];
  const attrRe = /\b(?:href|src)=["']([^"']+)["']/gi;

  for (const htmlFile of htmlFiles) {
    const rawHtml = fs
      .readFileSync(htmlFile, "utf8")
      .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, "")
      .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, "");
    let match;
    while ((match = attrRe.exec(rawHtml)) !== null) {
      const ref = match[1].trim();
      if (
        !ref ||
        ref.startsWith("#") ||
        /^(?:https?:|data:|mailto:|javascript:|tel:)/i.test(ref)
      ) {
        continue;
      }
      const target = resolveDistLocalRef(htmlFile, ref, distDir);
      if (!target) continue;
      const relFromDist = path.relative(distDir, target);
      if (relFromDist.startsWith("..") || path.isAbsolute(relFromDist) || !fs.existsSync(target)) {
        broken.push(`${path.relative(ROOT_DIR, htmlFile)} -> ${ref} (resolved: ${relFromDist})`);
      }
    }
  }
  assert.deepEqual(broken, [], `Broken local links found in dist/: ${broken.join("; ")}`);

  const homePathLeakRe = new RegExp("/" + "Users/");
  for (const absCheck of [
    path.join(ROOT_DIR, "week12-studio.html"),
    path.join(ROOT_DIR, "homework.html"),
    path.join(ROOT_DIR, "homework-app.js"),
    path.join(ROOT_DIR, "text-core.js"),
    path.join(ROOT_DIR, "sw.js"),
    path.join(ROOT_DIR, "MANIFEST.json"),
    ...htmlFiles,
  ]) {
    const content = fs.readFileSync(absCheck, "utf8");
    assert.equal(homePathLeakRe.test(content), false, `${path.relative(ROOT_DIR, absCheck)} must contain zero home path leaks`);
  }

  for (const companion of ["homework.html", "studio.html", "reader.html"]) {
    const absCompanion = path.join(distDir, companion);
    const html = fs.readFileSync(absCompanion, "utf8");
    assert.ok(html.includes('href="./"'), `${companion} must include href="./"`);
    assert.ok(html.includes('href="./portal/"'), `${companion} must include href="./portal/"`);

    const ssotTarget = resolveDistLocalRef(absCompanion, "./", distDir);
    assert.equal(ssotTarget, path.join(distDir, "index.html"));
    assert.ok(fs.readFileSync(ssotTarget, "utf8").includes('data-ssot="true"'));

    const portalTarget = resolveDistLocalRef(absCompanion, "./portal/", distDir);
    assert.equal(portalTarget, path.join(distDir, "portal", "index.html"));
    assert.ok(fs.readFileSync(portalTarget, "utf8").includes("md-sidebar"));
  }
});

test("EPUB3 guide has 0 leftover .md hrefs, 0 broken relative links/fragments, and 0 dead Pages URLs", () => {
  const probePy = `
import posixpath, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(".")
dist = root / "dist"
epub_path = root / "downloads" / "week12-modern-llm-guide.epub"
base_url = "https://noesis-atelier.github.io/week12-text-studio/"

dead_pages = []
dead_rel = []
md_hrefs = []
internal_chapter_links = 0

with zipfile.ZipFile(epub_path, "r") as zf:
    names = set(zf.namelist())
    ids_by_file = {}
    for n in sorted(names):
        if n.endswith(".xhtml"):
            doc = ET.fromstring(zf.read(n))
            ids_by_file[n] = {el.get("id") for el in doc.iter() if el.get("id")}
    for n in sorted(names):
        if n.endswith(".xhtml") and (n.startswith("EPUB/text/") or n == "EPUB/nav.xhtml"):
            doc = ET.fromstring(zf.read(n))
            for el in doc.iter():
                href = el.get("href")
                if not href:
                    continue
                path_only = href.split("#")[0].split("?")[0]
                if (not href.startswith(("http://", "https://")) or href.startswith(base_url)) and path_only.lower().endswith(".md"):
                    md_hrefs.append(f"{n}: {href}")
                if href.startswith(base_url):
                    rel = href.removeprefix(base_url).split("#")[0]
                    target = dist / rel / ("index.html" if (rel == "" or rel.endswith("/")) else "")
                    if not target.is_file():
                        dead_pages.append(f"{n}: {href} -> {target}")
                elif not href.startswith(("http://", "https://", "#", "mailto:", "data:")):
                    clean, has_f, frag = href.partition("#")
                    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(n), clean)) if clean else n
                    if resolved not in names:
                        dead_rel.append(f"{n}: {href} -> {resolved}")
                    elif has_f and frag and resolved.endswith(".xhtml") and frag not in ids_by_file.get(resolved, set()):
                        dead_rel.append(f"{n}: {href} missing #{frag} in {resolved}")
                    elif n.startswith("EPUB/text/") and resolved.startswith("EPUB/text/"):
                        internal_chapter_links += 1

assert not md_hrefs, f"Leftover .md hrefs: {md_hrefs}"
assert not dead_rel, f"Broken EPUB relative links/fragments: {dead_rel}"
assert not dead_pages, f"Dead Pages URLs in EPUB: {dead_pages}"
assert internal_chapter_links >= 20, f"Expected >= 20 internal chapter links, got {internal_chapter_links}"
`;
  execFileSync("python3", ["-c", probePy], { cwd: ROOT_DIR, stdio: "pipe" });
});

test("initInlineStarterSync in week12-studio.html supports two-way #hw-* sync, button sync, and reload hydration", () => {
  const ssotHtml = fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
  const scripts = [...ssotHtml.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]);
  assert.ok(scripts.length >= 4, "Expected inline corpora, core, homework, and controller scripts in week12-studio.html");
  const [, coreScript, hwScript, controllerScript] = scripts;

  function makeStorage(initial = {}) {
    const store = new Map(Object.entries(initial));
    return {
      getItem(k) { return store.has(k) ? store.get(k) : null; },
      setItem(k, v) { store.set(k, String(v)); },
      removeItem(k) { store.delete(k); },
      snapshot() { return Object.fromEntries(store.entries()); },
    };
  }

  function bootStudioContext(storage, langMode = "both") {
    const elementsById = new Map();
    const inlineElements = [];
    const windowListeners = new Map();

    function createEl({ id = "", dataset = {}, value = "", checked = false } = {}) {
      const listeners = new Map();
      const el = {
        id,
        dataset: { ...dataset },
        value,
        checked,
        hidden: false,
        textContent: "",
        style: {},
        classList: { toggle() {} },
        attributes: {},
        setAttribute(k, v) { this.attributes[k] = String(v); },
        getAttribute(k) { return this.attributes[k]; },
        removeAttribute(k) { delete this.attributes[k]; },
        addEventListener(type, fn) {
          if (!listeners.has(type)) listeners.set(type, []);
          listeners.get(type).push(fn);
        },
        dispatchEvent(evt) {
          const list = listeners.get(evt.type) || [];
          for (const fn of list) fn({ ...evt, target: el, currentTarget: el, stopPropagation() {} });
        },
        closest() { return null; },
        querySelector() { return null; },
        querySelectorAll() { return []; },
      };
      if (id) elementsById.set(id, el);
      return el;
    }

    for (const id of [
      "hw-student-name", "hw-post-title", "hw-blog-url", "hw-theory-input",
      "hw-understand-input", "hw-question-input", "hw-meaning-input", "hw-gdoc-check",
      "hw-ml5-check", "hw-ml5-input", "hw-worksheet-check", "hw-worksheet-input",
      "hw-fp-questions", "hw-fp-code", "hw-fp-images", "hw-fp-sounds", "hw-fp-colors",
      "hw-fp-text", "hw-wiki-check", "hw-autofill-btn", "hw-autofill-zh-btn", "hw-reset-btn",
      "hw-overall-pill", "hw-blog-preview", "hw-wiki-preview",
    ]) {
      createEl({ id });
    }

    const syncFields = [
      "theory", "understandHighlight", "questionHighlight", "meaningAnswer",
      "ml5Takeaway", "worksheetNotes", "fpQuestions", "fpCodeSamples",
      "fpImages", "fpSounds", "fpColors", "fpText",
    ];
    for (const field of syncFields) {
      for (const lang of ["en", "zh"]) {
        inlineElements.push(createEl({ dataset: { syncHwField: field, starterLang: lang } }));
      }
    }

    const docEl = { dataset: { langMode, theme: "dark", portable: "true" }, scrollHeight: 1000 };
    const document = {
      documentElement: docEl,
      getElementById(id) { return elementsById.get(id) || null; },
      querySelector(sel) {
        const m = sel.match(/^\[data-sync-hw-field="([^"]+)"\]\[data-starter-lang="([^"]+)"\]$/);
        if (m) {
          return inlineElements.find((e) => e.dataset.syncHwField === m[1] && e.dataset.starterLang === m[2]) || null;
        }
        return null;
      },
      querySelectorAll(sel) {
        if (sel === "[data-sync-hw-field]") return inlineElements;
        return [];
      },
      addEventListener() {},
      createElement() { return createEl(); },
    };

    const sandbox = {
      document,
      localStorage: storage,
      location: { protocol: "file:", hostname: "" },
      scrollY: 0,
      innerHeight: 900,
      addEventListener(type, fn) {
        if (!windowListeners.has(type)) windowListeners.set(type, []);
        windowListeners.get(type).push(fn);
      },
      Event: class Event { constructor(type, opts = {}) { this.type = type; this.bubbles = Boolean(opts.bubbles); } },
      navigator: {},
      console,
      Math, Number, String, Boolean, Array, Object, JSON, RegExp, Date, Set, Map,
    };
    sandbox.window = sandbox;
    sandbox.globalThis = sandbox;
    const ctx = vm.createContext(sandbox);
    vm.runInContext("window.__W12_CORPORA__ = { virgeon: 'a b c d', america: 'x y z', turkey: 't', bang: 'b' };", ctx);
    vm.runInContext(coreScript, ctx);
    vm.runInContext(hwScript, ctx);
    vm.runInContext(controllerScript, ctx);

    for (const fn of windowListeners.get("DOMContentLoaded") || []) {
      fn({ type: "DOMContentLoaded" });
    }
    return { windowObj: sandbox, document, elementsById, inlineElements };
  }

  // 1. Fresh load keeps EN/ZH default starters while #hw-theory-input is empty
  const storage = makeStorage();
  const s1 = bootStudioContext(storage, "both");
  const hwTheory1 = s1.elementsById.get("hw-theory-input");
  const enTheory1 = s1.document.querySelector('[data-sync-hw-field="theory"][data-starter-lang="en"]');
  const zhTheory1 = s1.document.querySelector('[data-sync-hw-field="theory"][data-starter-lang="zh"]');
  assert.equal(hwTheory1.value, "");
  assert.equal(enTheory1.value, homeworkApp.DEFAULT_STARTER_DRAFT.theory);
  assert.equal(zhTheory1.value, homeworkApp.DEFAULT_STARTER_DRAFT_ZH.theory);

  // 2. Reverse sync: direct edit inside #hw-drawer (#hw-theory-input) updates inline starter without recursion
  hwTheory1.value = "Drawer Reverse Sync Probe 123";
  hwTheory1.dispatchEvent({ type: "input", bubbles: true });
  assert.equal(enTheory1.value, "Drawer Reverse Sync Probe 123");

  // 3. Reload hydration: editing inline EN starter -> reload restores both #hw-theory-input and inline EN starter
  enTheory1.value = "Reload Persistence Probe Value 98765";
  enTheory1.dispatchEvent({ type: "input", bubbles: true });
  assert.equal(hwTheory1.value, "Reload Persistence Probe Value 98765");

  const s2 = bootStudioContext(storage, "both");
  assert.equal(s2.elementsById.get("hw-theory-input").value, "Reload Persistence Probe Value 98765");
  assert.equal(
    s2.document.querySelector('[data-sync-hw-field="theory"][data-starter-lang="en"]').value,
    "Reload Persistence Probe Value 98765"
  );
  assert.equal(
    s2.document.querySelector('[data-sync-hw-field="theory"][data-starter-lang="zh"]').value,
    homeworkApp.DEFAULT_STARTER_DRAFT_ZH.theory
  );

  // 4. Programmatic #hw-autofill-zh-btn and #hw-reset-btn sync inline starters cleanly
  s2.elementsById.get("hw-autofill-zh-btn").dispatchEvent({ type: "click" });
  assert.equal(
    s2.document.querySelector('[data-sync-hw-field="theory"][data-starter-lang="zh"]').value,
    homeworkApp.DEFAULT_STARTER_DRAFT_ZH.theory
  );
  s2.elementsById.get("hw-reset-btn").dispatchEvent({ type: "click" });
  assert.equal(s2.elementsById.get("hw-theory-input").value, "");
  assert.equal(
    s2.document.querySelector('[data-sync-hw-field="theory"][data-starter-lang="en"]').value,
    homeworkApp.DEFAULT_STARTER_DRAFT.theory
  );

  // 5. 中文 mode reverse sync & reload hydration
  const zhStorage = makeStorage({ "week12-text-studio:lang-mode:v1": "zh" });
  const s3 = bootStudioContext(zhStorage, "zh");
  const hwMeaning3 = s3.elementsById.get("hw-meaning-input");
  hwMeaning3.value = "理解意味着能跨语境迁移推理，而非靠表面词汇捷径。";
  hwMeaning3.dispatchEvent({ type: "input", bubbles: true });
  assert.equal(
    s3.document.querySelector('[data-sync-hw-field="meaningAnswer"][data-starter-lang="zh"]').value,
    "理解意味着能跨语境迁移推理，而非靠表面词汇捷径。"
  );
  const s4 = bootStudioContext(zhStorage, "zh");
  assert.equal(
    s4.document.querySelector('[data-sync-hw-field="meaningAnswer"][data-starter-lang="zh"]').value,
    "理解意味着能跨语境迁移推理，而非靠表面词汇捷径。"
  );
});

test("Plate III #lab-attn-note and Plate VI #lab-bpe-summary preserve active input and localize on lang toggle", () => {
  const ssotHtml = fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
  const scripts = [...ssotHtml.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]);
  const [, coreScript, hwScript, controllerScript] = scripts;

  const elementsById = new Map();
  const bySelectorAll = new Map();
  const windowListeners = new Map();

  function makeEl({ id = "", dataset = {}, value = "" } = {}) {
    const listeners = new Map();
    const el = {
      id,
      dataset: { ...dataset },
      value,
      hidden: false,
      textContent: "",
      innerHTML: "",
      style: {},
      attributes: {},
      classList: { contains() { return false; }, toggle() {} },
      setAttribute(k, v) { this.attributes[k] = String(v); },
      getAttribute(k) { return this.attributes[k]; },
      addEventListener(type, fn) {
        if (!listeners.has(type)) listeners.set(type, []);
        listeners.get(type).push(fn);
      },
      dispatchEvent(evt) {
        for (const fn of listeners.get(evt.type) || []) {
          fn({ ...evt, target: el, currentTarget: el, stopPropagation() {} });
        }
      },
      appendChild() {},
      closest() { return null; },
      querySelector() { return null; },
      querySelectorAll() { return []; },
    };
    if (id) elementsById.set(id, el);
    return el;
  }

  for (const id of ["lab-attn-note", "lab-bpe-tokens", "lab-bpe-summary"]) {
    makeEl({ id });
  }
  const bpeInput = makeEl({ id: "lab-bpe-input", value: "strawberry" });
  const langEnBtn = makeEl({ dataset: { langBtn: "en" } });
  const langZhBtn = makeEl({ dataset: { langBtn: "zh" } });
  const sentDogBtn = makeEl({ dataset: { attnSentence: "a dog bit the man" } });
  const bpePresetBtn = makeEl({ dataset: { bpePreset: "transformers" } });
  bySelectorAll.set("[data-lang-btn]", [langEnBtn, langZhBtn]);
  bySelectorAll.set("[data-attn-sentence]", [sentDogBtn]);
  bySelectorAll.set("[data-bpe-preset]", [bpePresetBtn]);

  const store = new Map();
  const docEl = { dataset: { langMode: "both", theme: "dark", portable: "true" }, scrollHeight: 1000 };
  const document = {
    documentElement: docEl,
    getElementById(id) { return elementsById.get(id) || null; },
    querySelector() { return null; },
    querySelectorAll(sel) { return bySelectorAll.get(sel) || []; },
    addEventListener() {},
    createElement() { return makeEl(); },
  };
  const sandbox = {
    document,
    localStorage: {
      getItem(k) { return store.has(k) ? store.get(k) : null; },
      setItem(k, v) { store.set(k, String(v)); },
      removeItem(k) { store.delete(k); },
    },
    location: { protocol: "file:", hostname: "" },
    scrollY: 0,
    innerHeight: 900,
    addEventListener(type, fn) {
      if (!windowListeners.has(type)) windowListeners.set(type, []);
      windowListeners.get(type).push(fn);
    },
    Event: class Event { constructor(type, opts = {}) { this.type = type; this.bubbles = Boolean(opts.bubbles); } },
    navigator: {},
    console,
    Math, Number, String, Boolean, Array, Object, JSON, RegExp, Date, Set, Map,
  };
  sandbox.window = sandbox;
  sandbox.globalThis = sandbox;
  const ctx = vm.createContext(sandbox);
  vm.runInContext("window.__W12_CORPORA__ = { virgeon: 'a b c d', america: 'x y z', turkey: 't', bang: 'b' };", ctx);
  vm.runInContext(coreScript, ctx);
  vm.runInContext(hwScript, ctx);
  vm.runInContext(controllerScript, ctx);
  for (const fn of windowListeners.get("DOMContentLoaded") || []) {
    fn({ type: "DOMContentLoaded" });
  }

  sentDogBtn.dispatchEvent({ type: "click" });
  bpePresetBtn.dispatchEvent({ type: "click" });
  assert.match(elementsById.get("lab-attn-note").textContent, /Subject "dog"/);
  assert.match(elementsById.get("lab-bpe-summary").textContent, /12 chars -> 3 subwords/);

  langZhBtn.dispatchEvent({ type: "click" });
  assert.match(elementsById.get("lab-attn-note").textContent, /动词 "bit" → 主语 "dog"/);
  assert.match(elementsById.get("lab-bpe-summary").textContent, /12 个字符 → 3 个子词/);

  langEnBtn.dispatchEvent({ type: "click" });
  assert.match(elementsById.get("lab-attn-note").textContent, /Verb "bit" -> Subject "dog"/);
  assert.match(elementsById.get("lab-bpe-summary").textContent, /12 chars -> 3 subwords/);
  assert.equal(bpeInput.value, "transformers");
});

test("sw.js offline routing redirects nonexistent /portal/ subpaths, serves precached /portal/ pages, and errors on missing assets", async () => {
  const swText = fs.readFileSync(path.join(ROOT_DIR, "sw.js"), "utf8");

  function bootSw(swScriptUrl, omittedEntries = []) {
    const locationUrl = new URL(swScriptUrl);
    const listeners = new Map();
    const omitted = new Set(omittedEntries);
    const cacheEntries = new Map();

    const makeReq = (url, init = {}) => ({
      url: new URL(url, locationUrl).href,
      method: init.method || "GET",
      mode: init.mode || "cors",
      cache: init.cache || "default",
    });

    const ResponseStub = {
      error() {
        return { type: "error", status: 0, ok: false };
      },
      redirect(url, status = 302) {
        return { type: "opaqueredirect", status, ok: false, location: String(url) };
      },
    };

    const cachesStub = {
      async open() {
        return { async put() {} };
      },
      async keys() {
        return [];
      },
      async delete() {
        return true;
      },
      async match(reqOrKey, opts = {}) {
        const raw = typeof reqOrKey === "string" ? reqOrKey : reqOrKey.url;
        const target = new URL(raw, locationUrl);
        if (opts && opts.ignoreSearch) {
          for (const [href, val] of cacheEntries.entries()) {
            const candidate = new URL(href);
            if (candidate.origin === target.origin && candidate.pathname === target.pathname) {
              return val;
            }
          }
          return undefined;
        }
        return cacheEntries.get(target.href);
      },
    };

    const sandbox = {
      URL,
      Promise,
      RegExp,
      Set,
      Map,
      Request: class Request {
        constructor(url, init = {}) {
          Object.assign(this, makeReq(url, init));
        }
      },
      Response: ResponseStub,
      caches: cachesStub,
      fetch: () => Promise.reject(new Error("offline")),
      self: {
        location: locationUrl,
        skipWaiting() {},
        clients: { claim() {} },
        addEventListener(type, fn) {
          listeners.set(type, fn);
        },
      },
    };

    const exported = vm.runInNewContext(`${swText}\n;({ PRECACHE_URLS });`, sandbox);
    for (const rel of exported.PRECACHE_URLS) {
      if (omitted.has(rel)) continue;
      const absHref = new URL(rel, locationUrl).href;
      cacheEntries.set(absHref, { type: "basic", status: 200, ok: true, precacheKey: rel });
    }

    const fetchHandler = listeners.get("fetch");
    assert.equal(typeof fetchHandler, "function", "sw.js must register a fetch listener");

    return async function dispatchFetch(reqPath, mode = "navigate") {
      let respondedPromise = null;
      const req = makeReq(reqPath, { method: "GET", mode });
      fetchHandler({
        request: req,
        respondWith(p) {
          respondedPromise = p;
        },
      });
      assert.ok(respondedPromise, `Expected sw.js respondWith() for ${reqPath}`);
      return await respondedPromise;
    };
  }

  for (const [swUrl, basePrefix] of [
    ["http://127.0.0.1:4173/sw.js", "http://127.0.0.1:4173"],
    ["https://noesis-atelier.github.io/week12-text-studio/sw.js", "https://noesis-atelier.github.io/week12-text-studio"],
  ]) {
    const runFetch = bootSw(swUrl);

    const redirectSub = await runFetch(`${basePrefix}/portal/nonexistent-subpath/`, "navigate");
    assert.equal(redirectSub.status, 302);
    assert.equal(redirectSub.location, `${basePrefix}/portal/`);

    const redirectDeep = await runFetch(`${basePrefix}/portal/nonexistent/deep/subpath/`, "navigate");
    assert.equal(redirectDeep.status, 302);
    assert.equal(redirectDeep.location, `${basePrefix}/portal/`);

    const cachedStep1 = await runFetch(`${basePrefix}/portal/homework/step1-scramble-and-code/`, "navigate");
    assert.equal(cachedStep1.status, 200);
    assert.equal(cachedStep1.precacheKey, "./portal/homework/step1-scramble-and-code/index.html");

    const portalHome = await runFetch(`${basePrefix}/portal/`, "navigate");
    assert.equal(portalHome.status, 200);
    assert.equal(portalHome.precacheKey, "./portal/");

    const slashlessPortal = await runFetch(`${basePrefix}/portal`, "navigate");
    assert.equal(slashlessPortal.status, 302);
    assert.equal(slashlessPortal.location, `${basePrefix}/portal/`);

    const slashlessStep1 = await runFetch(`${basePrefix}/portal/homework/step1-scramble-and-code`, "navigate");
    assert.equal(slashlessStep1.status, 302);
    assert.equal(slashlessStep1.location, `${basePrefix}/portal/homework/step1-scramble-and-code/`);

    const slashlessStep1Query = await runFetch(`${basePrefix}/portal/homework/step1-scramble-and-code?q=1`, "navigate");
    assert.equal(slashlessStep1Query.status, 302);
    assert.equal(slashlessStep1Query.location, `${basePrefix}/portal/homework/step1-scramble-and-code/?q=1`);

    const slashlessNonexistent = await runFetch(`${basePrefix}/portal/nonexistent-subpath`, "navigate");
    assert.equal(slashlessNonexistent.status, 302);
    assert.equal(slashlessNonexistent.location, `${basePrefix}/portal/`);

    const missingAsset = await runFetch(`${basePrefix}/portal/missing.css`, "no-cors");
    assert.equal(missingAsset.type, "error");
  }

  const partialPortalSw = bootSw("http://127.0.0.1:4173/sw.js", ["./portal/index.html", "./portal/"]);
  const portalCacheMiss = await partialPortalSw("http://127.0.0.1:4173/portal/nonexistent-subpath/", "navigate");
  assert.equal(portalCacheMiss.type, "error");
  const slashlessPortalCacheMiss = await partialPortalSw("http://127.0.0.1:4173/portal/nonexistent-subpath", "navigate");
  assert.equal(slashlessPortalCacheMiss.type, "error");

  const partialRootSw = bootSw("http://127.0.0.1:4173/sw.js", ["./index.html", "./week12-studio.html"]);
  const rootHwFallback = await partialRootSw("http://127.0.0.1:4173/nonexistent-page/", "navigate");
  assert.equal(rootHwFallback.status, 200);
  assert.equal(rootHwFallback.precacheKey, "./homework.html");

  const emptyRootSw = bootSw("http://127.0.0.1:4173/sw.js", ["./index.html", "./week12-studio.html", "./homework.html"]);
  const rootCacheMiss = await emptyRootSw("http://127.0.0.1:4173/nonexistent-page/", "navigate");
  assert.equal(rootCacheMiss.type, "error");
});

test("sw.js online redirected navigation returns 302 without caching pre-redirect slashless URL", async () => {
  const swText = fs.readFileSync(path.join(ROOT_DIR, "sw.js"), "utf8");

  function bootOnlineSw(swScriptUrl, fetchImpl) {
    const locationUrl = new URL(swScriptUrl);
    const listeners = new Map();
    const cachePutCalls = [];

    const makeReq = (url, init = {}) => ({
      url: new URL(url, locationUrl).href,
      method: init.method || "GET",
      mode: init.mode || "cors",
      cache: init.cache || "default",
    });

    const ResponseStub = {
      error() {
        return { type: "error", status: 0, ok: false };
      },
      redirect(url, status = 302) {
        return { type: "opaqueredirect", status, ok: false, redirected: false, location: String(url) };
      },
    };

    const cachesStub = {
      async open(cacheName) {
        return {
          async put(reqOrKey, res) {
            const keyUrl = typeof reqOrKey === "string" ? reqOrKey : reqOrKey.url;
            cachePutCalls.push({ cacheName, keyUrl, res });
          },
        };
      },
      async keys() { return []; },
      async delete() { return true; },
      async match() { return undefined; },
    };

    const sandbox = {
      URL,
      Promise,
      RegExp,
      Set,
      Map,
      Request: class Request {
        constructor(url, init = {}) {
          Object.assign(this, makeReq(url, init));
        }
      },
      Response: ResponseStub,
      caches: cachesStub,
      fetch: fetchImpl,
      self: {
        location: locationUrl,
        skipWaiting() {},
        clients: { claim() {} },
        addEventListener(type, fn) {
          listeners.set(type, fn);
        },
      },
    };

    vm.runInNewContext(swText, sandbox);
    const fetchHandler = listeners.get("fetch");
    assert.equal(typeof fetchHandler, "function", "sw.js must register a fetch listener");

    return {
      cachePutCalls,
      async dispatchFetch(reqPath, mode = "navigate") {
        let respondedPromise = null;
        const req = makeReq(reqPath, { method: "GET", mode });
        fetchHandler({
          request: req,
          respondWith(p) {
            respondedPromise = p;
          },
        });
        assert.ok(respondedPromise, `Expected sw.js respondWith() for ${reqPath}`);
        const result = await respondedPromise;
        await new Promise((resolve) => setTimeout(resolve, 0));
        return result;
      },
    };
  }

  for (const [swUrl, basePrefix] of [
    ["http://127.0.0.1:4173/sw.js", "http://127.0.0.1:4173"],
    ["https://noesis-atelier.github.io/week12-text-studio/sw.js", "https://noesis-atelier.github.io/week12-text-studio"],
  ]) {
    const mockResponses = new Map([
      [
        `${basePrefix}/portal`,
        { ok: true, status: 200, type: "basic", redirected: true, url: `${basePrefix}/portal/`, clone() { return { ...this }; } },
      ],
      [
        `${basePrefix}/portal/homework/step1-scramble-and-code`,
        {
          ok: true,
          status: 200,
          type: "basic",
          redirected: true,
          url: `${basePrefix}/portal/homework/step1-scramble-and-code/`,
          clone() { return { ...this }; },
        },
      ],
      [
        `${basePrefix}/portal?q=1`,
        { ok: true, status: 200, type: "basic", redirected: true, url: `${basePrefix}/portal/?q=1`, clone() { return { ...this }; } },
      ],
      [
        `${basePrefix}/portal/`,
        { ok: true, status: 200, type: "basic", redirected: false, url: `${basePrefix}/portal/`, clone() { return { ...this }; } },
      ],
      [
        `${basePrefix}/portal/assets/redirected.css`,
        {
          ok: true,
          status: 200,
          type: "basic",
          redirected: true,
          url: `${basePrefix}/portal/assets/final.css`,
          clone() { return { ...this }; },
        },
      ],
    ]);

    const sw = bootOnlineSw(swUrl, async (req) => {
      const hit = mockResponses.get(req.url);
      if (!hit) throw new Error(`Unexpected fetch URL: ${req.url}`);
      return hit;
    });

    const portalRes = await sw.dispatchFetch(`${basePrefix}/portal`, "navigate");
    assert.equal(portalRes.status, 302);
    assert.equal(portalRes.type, "opaqueredirect");
    assert.equal(portalRes.redirected, false);
    assert.equal(portalRes.location, `${basePrefix}/portal/`);

    const step1Res = await sw.dispatchFetch(`${basePrefix}/portal/homework/step1-scramble-and-code`, "navigate");
    assert.equal(step1Res.status, 302);
    assert.equal(step1Res.location, `${basePrefix}/portal/homework/step1-scramble-and-code/`);

    const queryRes = await sw.dispatchFetch(`${basePrefix}/portal?q=1`, "navigate");
    assert.equal(queryRes.status, 302);
    assert.equal(queryRes.location, `${basePrefix}/portal/?q=1`);

    assert.equal(
      sw.cachePutCalls.some((c) =>
        [
          `${basePrefix}/portal`,
          `${basePrefix}/portal/homework/step1-scramble-and-code`,
          `${basePrefix}/portal?q=1`,
        ].includes(c.keyUrl)
      ),
      false,
      "sw.js must NOT call cache.put under pre-redirect slashless URLs"
    );

    const redirectedAssetRes = await sw.dispatchFetch(`${basePrefix}/portal/assets/redirected.css`, "cors");
    assert.equal(redirectedAssetRes.status, 200);
    assert.equal(redirectedAssetRes.redirected, true);
    assert.equal(
      sw.cachePutCalls.some((c) => c.keyUrl === `${basePrefix}/portal/assets/redirected.css`),
      false,
      "sw.js must NOT cache redirected subresources under pre-redirect URL"
    );

    const directPortalRes = await sw.dispatchFetch(`${basePrefix}/portal/`, "navigate");
    assert.equal(directPortalRes.status, 200);
    assert.equal(directPortalRes.redirected, false);
    assert.equal(
      sw.cachePutCalls.some((c) => c.keyUrl === `${basePrefix}/portal/`),
      true,
      "sw.js must still cache non-redirected 200 OK navigation responses"
    );
  }
});

test("Service Worker registration resolves ../../sw.js under /studies/week12/, ../sw.js under /portal/, ./sw.js at root, skips file://, and reloads once on controllerchange", () => {
  const ssotHtml = fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
  const scripts = [...ssotHtml.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]);
  assert.ok(scripts.length >= 4, "Expected inline scripts in week12-studio.html");
  const [, coreScript, hwScript, controllerScript] = scripts;

  const standaloneHw = fs.readFileSync(path.join(ROOT_DIR, "homework-app.js"), "utf8");
  const standaloneReader = fs.readFileSync(path.join(ROOT_DIR, "reader-app.js"), "utf8");
  const standaloneStudio = fs.readFileSync(path.join(ROOT_DIR, "studio-app.js"), "utf8");

  function runSwRegistrationVm({ mode, protocol = "https:", hostname = "noesis-atelier.github.io", pathname = "/", portable = true, hasController = false }) {
    const registerCalls = [];
    const swListeners = new Map();
    const docListeners = new Map();
    const winListeners = new Map();
    let reloadCalls = 0;

    function createStubEl(id = "") {
      return {
        id,
        dataset: {},
        value: "",
        checked: false,
        hidden: false,
        textContent: "",
        innerHTML: "",
        style: { setProperty() {} },
        classList: { toggle() {}, add() {}, remove() {} },
        attributes: {},
        setAttribute(k, v) { this.attributes[k] = String(v); },
        getAttribute(k) { return this.attributes[k]; },
        removeAttribute(k) { delete this.attributes[k]; },
        addEventListener() {},
        appendChild() {},
        prepend() {},
        insertBefore() {},
        remove() {},
        closest() { return null; },
        querySelector() { return null; },
        querySelectorAll() { return []; },
        scrollIntoView() {},
      };
    }

    const docEl = {
      dataset: portable ? { langMode: "both", theme: "dark", portable: "true" } : { langMode: "both", theme: "dark" },
      style: { setProperty() {} },
      scrollHeight: 1000,
    };

    const document = {
      documentElement: docEl,
      body: createStubEl("body"),
      visibilityState: "visible",
      activeElement: null,
      getElementById() { return null; },
      querySelector() { return null; },
      querySelectorAll() { return []; },
      createElement() { return createStubEl(); },
      createTextNode(t) { return { textContent: String(t) }; },
      addEventListener(type, fn) {
        if (!docListeners.has(type)) docListeners.set(type, []);
        docListeners.get(type).push(fn);
      },
    };

    const store = new Map();
    const sandbox = {
      document,
      localStorage: {
        getItem(k) { return store.has(k) ? store.get(k) : null; },
        setItem(k, v) { store.set(k, String(v)); },
        removeItem(k) { store.delete(k); },
      },
      location: {
        protocol,
        hostname,
        pathname,
        hash: "",
        reload() { reloadCalls += 1; },
      },
      scrollY: 0,
      innerHeight: 900,
      scrollTo() {},
      fetch: () => Promise.resolve({ ok: false, text: async () => "" }),
      addEventListener(type, fn) {
        if (!winListeners.has(type)) winListeners.set(type, []);
        winListeners.get(type).push(fn);
      },
      Event: class Event { constructor(type, opts = {}) { this.type = type; this.bubbles = Boolean(opts.bubbles); } },
      navigator: {
        serviceWorker: {
          controller: hasController ? {} : null,
          addEventListener(type, fn) {
            if (!swListeners.has(type)) swListeners.set(type, []);
            swListeners.get(type).push(fn);
          },
          register(url, opts) {
            registerCalls.push({ url, opts });
            return Promise.resolve({ update() { return Promise.resolve(); } });
          },
        },
      },
      console,
      Math, Number, String, Boolean, Array, Object, JSON, RegExp, Date, Set, Map, Promise, URL,
    };
    sandbox.window = sandbox;
    sandbox.globalThis = sandbox;

    const ctx = vm.createContext(sandbox);
    vm.runInContext("window.__W12_CORPORA__ = { virgeon: 'a b c d', america: 'x y z', turkey: 't', bang: 'b' };", ctx);
    vm.runInContext(coreScript, ctx);

    if (mode === "studio-html") {
      vm.runInContext(hwScript, ctx);
      vm.runInContext(controllerScript, ctx);
    } else if (mode === "homework-app") {
      vm.runInContext(standaloneHw, ctx);
    } else if (mode === "reader-app") {
      vm.runInContext(standaloneReader, ctx);
    } else if (mode === "studio-app") {
      vm.runInContext(standaloneStudio, ctx);
    }

    for (const fn of winListeners.get("DOMContentLoaded") || []) {
      fn({ type: "DOMContentLoaded" });
    }
    for (const fn of docListeners.get("DOMContentLoaded") || []) {
      fn({ type: "DOMContentLoaded" });
    }

    return {
      registerCalls,
      fireControllerChange() {
        for (const fn of swListeners.get("controllerchange") || []) {
          fn({ type: "controllerchange" });
        }
      },
      getReloadCalls() {
        return reloadCalls;
      },
    };
  }

  for (const mode of ["studio-html", "homework-app", "reader-app", "studio-app"]) {
    const portable = mode === "studio-html";

    for (const [pathname, hostOpts] of [
      ["/studies/week12/week12-studio.html", { protocol: "https:", hostname: "noesis-atelier.github.io" }],
      ["/studies/week12/homework.html", { protocol: "http:", hostname: "127.0.0.1" }],
      ["/study-harness/studies/week12/week12-studio.html", { protocol: "https:", hostname: "noesis-atelier.github.io" }],
    ]) {
      const res = runSwRegistrationVm({ mode, pathname, portable, ...hostOpts });
      assert.equal(res.registerCalls.length, 1, `${mode} at ${pathname} should register SW once`);
      assert.equal(res.registerCalls[0].url, "../../sw.js", `${mode} at ${pathname} must resolve ../../sw.js`);
      assert.deepEqual(JSON.parse(JSON.stringify(res.registerCalls[0].opts)), { updateViaCache: "none" });
    }

    const portalRes = runSwRegistrationVm({ mode, pathname: "/week12-text-studio/portal/", portable });
    assert.equal(portalRes.registerCalls.length, 1, `${mode} under /portal/ should register SW once`);
    assert.equal(portalRes.registerCalls[0].url, "../sw.js", `${mode} under /portal/ must resolve ../sw.js`);
    assert.deepEqual(JSON.parse(JSON.stringify(portalRes.registerCalls[0].opts)), { updateViaCache: "none" });

    for (const rootPath of ["/", "/week12-studio.html", "/week12-text-studio/"]) {
      const rootRes = runSwRegistrationVm({ mode, pathname: rootPath, portable });
      assert.equal(rootRes.registerCalls.length, 1, `${mode} at ${rootPath} should register SW once`);
      assert.equal(rootRes.registerCalls[0].url, "./sw.js", `${mode} at ${rootPath} must resolve ./sw.js`);
      assert.deepEqual(JSON.parse(JSON.stringify(rootRes.registerCalls[0].opts)), { updateViaCache: "none" });
    }

    const fileRes = runSwRegistrationVm({ mode, protocol: "file:", hostname: "", pathname: "/portable.html", portable });
    assert.equal(fileRes.registerCalls.length, 0, `${mode} must not register SW on file://`);

    const reloadOnce = runSwRegistrationVm({ mode, pathname: "/studies/week12/week12-studio.html", portable, hasController: true });
    reloadOnce.fireControllerChange();
    reloadOnce.fireControllerChange();
    assert.equal(reloadOnce.getReloadCalls(), 1, `${mode} controllerchange must reload only once when controller already existed`);

    const noInitialController = runSwRegistrationVm({ mode, pathname: "/", portable, hasController: false });
    noInitialController.fireControllerChange();
    assert.equal(noInitialController.getReloadCalls(), 0, `${mode} controllerchange must not reload on first-time install`);
  }
});
