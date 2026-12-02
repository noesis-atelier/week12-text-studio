"use strict";

const fs = require("node:fs");
const path = require("node:path");

const ROOT_DIR = path.resolve(__dirname, "..");
const DIST_DIR = path.join(ROOT_DIR, "dist");

function encodeSvgDataUri(svgPath) {
  const payload = fs.readFileSync(svgPath).toString("base64");
  return `data:image/svg+xml;base64,${payload}`;
}

function buildPortableHtml() {
  let html = fs.readFileSync(path.join(ROOT_DIR, "index.html"), "utf8");
  const css = fs.readFileSync(path.join(ROOT_DIR, "reader.css"), "utf8");
  const coreJs = fs.readFileSync(path.join(ROOT_DIR, "text-core.js"), "utf8");
  const appJs = fs.readFileSync(path.join(ROOT_DIR, "reader-app.js"), "utf8");

  const corpora = {};
  for (const name of ["turkey", "america", "virgeon", "bang"]) {
    corpora[name] = fs.readFileSync(path.join(ROOT_DIR, "corpora", `${name}.txt`), "utf8");
  }
  const corporaScript = `<script>window.__PORTABLE_CORPORA__ = ${JSON.stringify(corpora)};</script>`;

  html = html.replace('<html lang="en">', '<html lang="en" data-portable="true">');
  html = html.replace(/\s*<link rel="manifest" href="\.\/manifest\.webmanifest">\n?/, "\n");
  const iconUri = encodeSvgDataUri(path.join(ROOT_DIR, "icons", "icon.svg"));
  html = html.replace(
    '<link rel="icon" type="image/svg+xml" href="./icons/icon.svg">',
    `<link rel="icon" type="image/svg+xml" href="${iconUri}">`
  );
  html = html.replace(/\s*<link rel="apple-touch-icon" href="\.\/icons\/apple-touch-icon\.png">\n?/, "\n");
  html = html.replace('<link rel="stylesheet" href="./reader.css">', `<style>\n${css}\n  </style>`);
  html = html.replace(
    '<script defer src="./text-core.js"></script>\n  <script defer src="./reader-app.js"></script>',
    `${corporaScript}\n  <script>\n${coreJs}\n  </script>\n  <script>\n${appJs}\n  </script>`
  );

  for (const svgRel of [
    "./diagrams/week12-big-idea.svg",
    "./diagrams/scramble-to-attention.svg",
    "./diagrams/clever-hans-vs-understanding.svg",
    "./diagrams/p5-async-and-ml5-pipeline.svg",
  ]) {
    const svgPath = path.join(ROOT_DIR, svgRel);
    if (fs.existsSync(svgPath)) {
      html = html.replaceAll(`src="${svgRel}"`, `src="${encodeSvgDataUri(svgPath)}"`);
    }
  }

  html = html.replace(
    '<a class="btn" href="./portable.html" download="week12-portable-reader.html">Download Portable HTML</a>',
    '<span class="week-badge">OFFLINE PORTABLE EDITION</span>'
  );
  html = html.replace(
    '<a class="quick-manifest-item" href="./portable.html">Offline Portable HTML</a>',
    '<span class="quick-manifest-item is-active">Offline Portable HTML</span>'
  );
  html = html.replaceAll(
    'href="./homework.html"',
    'href="https://noesis-atelier.github.io/week12-text-studio/homework.html"'
  );
  html = html.replace('<a href="./portable.html">Portable Offline Copy</a> ·\n', "");

  return html;
}

function copyTree(srcDir, dstDir) {
  fs.mkdirSync(dstDir, { recursive: true });
  for (const entry of fs.readdirSync(srcDir, { withFileTypes: true })) {
    const srcPath = path.join(srcDir, entry.name);
    const dstPath = path.join(dstDir, entry.name);
    if (entry.isDirectory()) {
      copyTree(srcPath, dstPath);
    } else if (entry.isFile()) {
      fs.copyFileSync(srcPath, dstPath);
    }
  }
}

function buildAll() {
  const portalDiagrams = path.join(ROOT_DIR, "portal", "assets", "diagrams");
  copyTree(path.join(ROOT_DIR, "diagrams"), portalDiagrams);

  const downloadsDir = path.join(ROOT_DIR, "downloads");
  const portalDownloads = path.join(ROOT_DIR, "portal", "downloads");
  if (fs.existsSync(downloadsDir)) {
    copyTree(downloadsDir, portalDownloads);
  }

  const portableHtml = buildPortableHtml();
  fs.writeFileSync(path.join(ROOT_DIR, "portable.html"), portableHtml, "utf8");

  // Preserve Zensical-generated dist/portal/ files cleanly without calling rmSync on DIST_DIR.
  fs.mkdirSync(DIST_DIR, { recursive: true });
  const portalDist = path.join(DIST_DIR, "portal");

  // Promote week12-studio.html as the front page (dist/index.html) AND dist/week12-studio.html.
  const ssotPath = path.join(ROOT_DIR, "week12-studio.html");
  if (fs.existsSync(ssotPath)) {
    fs.copyFileSync(ssotPath, path.join(DIST_DIR, "index.html"));
    fs.copyFileSync(ssotPath, path.join(DIST_DIR, "week12-studio.html"));
  }
  const readerSrc = path.join(ROOT_DIR, "index.html");
  fs.copyFileSync(readerSrc, path.join(DIST_DIR, "reader.html"));
  if (fs.existsSync(portalDist)) {
    fs.copyFileSync(readerSrc, path.join(portalDist, "reader.html"));
  }

  for (const fileName of [
    "MANIFEST.json",
    "homework.html",
    "homework-app.js",
    "studio.html",
    "portable.html",
    "reader.css",
    "reader-app.js",
    "studio.css",
    "studio-app.js",
    "text-core.js",
    "manifest.webmanifest",
    "sw.js",
    "LICENSE",
  ]) {
    const srcFile = path.join(ROOT_DIR, fileName);
    if (fs.existsSync(srcFile)) {
      fs.copyFileSync(srcFile, path.join(DIST_DIR, fileName));
      if (fs.existsSync(portalDist)) {
        fs.copyFileSync(srcFile, path.join(portalDist, fileName));
      }
    }
  }

  for (const dirName of ["corpora", "diagrams", "downloads", "icons", "vendor"]) {
    const srcDir = path.join(ROOT_DIR, dirName);
    if (fs.existsSync(srcDir)) {
      copyTree(srcDir, path.join(DIST_DIR, dirName));
      if (fs.existsSync(portalDist)) {
        copyTree(srcDir, path.join(portalDist, dirName));
      }
    }
  }

  fs.writeFileSync(path.join(DIST_DIR, ".nojekyll"), "", "utf8");
  return {
    distDir: DIST_DIR,
    portableBytes: Buffer.byteLength(portableHtml, "utf8"),
  };
}

if (require.main === module) {
  const res = buildAll();
  console.log(`Built ${res.distDir} and portable.html (${res.portableBytes} bytes)`);
}

module.exports = { buildPortableHtml, buildAll };
