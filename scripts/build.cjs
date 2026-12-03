"use strict";

const fs = require("node:fs");
const path = require("node:path");

const ROOT_DIR = path.resolve(__dirname, "..");
const DIST_DIR = path.join(ROOT_DIR, "dist");

function buildPortableHtml() {
  return fs.readFileSync(path.join(ROOT_DIR, "week12-studio.html"), "utf8");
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

  const ssotPath = path.join(ROOT_DIR, "week12-studio.html");
  const ssotHtml = buildPortableHtml();
  for (const rootMirror of [path.join(ROOT_DIR, "index.html"), path.join(ROOT_DIR, "portable.html")]) {
    const existing = fs.existsSync(rootMirror) ? fs.readFileSync(rootMirror, "utf8") : null;
    if (existing !== ssotHtml) {
      fs.writeFileSync(rootMirror, ssotHtml, "utf8");
    }
  }

  // Preserve Zensical-generated dist/portal/ files cleanly without calling rmSync on DIST_DIR.
  fs.mkdirSync(DIST_DIR, { recursive: true });

  // Promote week12-studio.html as the front page (dist/index.html), dist/week12-studio.html, and dist/portable.html.
  fs.copyFileSync(ssotPath, path.join(DIST_DIR, "index.html"));
  fs.copyFileSync(ssotPath, path.join(DIST_DIR, "week12-studio.html"));
  fs.copyFileSync(ssotPath, path.join(DIST_DIR, "portable.html"));
  const readerSrc = path.join(ROOT_DIR, "reader.html");
  fs.copyFileSync(readerSrc, path.join(DIST_DIR, "reader.html"));

  for (const fileName of [
    "MANIFEST.json",
    "assignment.html",
    "homework.html",
    "homework-app.js",
    "studio.html",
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
    }
  }

  for (const dirName of ["corpora", "diagrams", "downloads", "icons", "vendor"]) {
    const srcDir = path.join(ROOT_DIR, dirName);
    if (fs.existsSync(srcDir)) {
      copyTree(srcDir, path.join(DIST_DIR, dirName));
    }
  }

  fs.writeFileSync(path.join(DIST_DIR, ".nojekyll"), "", "utf8");
  return {
    distDir: DIST_DIR,
    portableBytes: Buffer.byteLength(ssotHtml, "utf8"),
  };
}

if (require.main === module) {
  const res = buildAll();
  console.log(`Built ${res.distDir} and portable.html (${res.portableBytes} bytes)`);
}

module.exports = { buildPortableHtml, buildAll };
