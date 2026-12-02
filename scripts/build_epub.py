#!/usr/bin/env python3
"""Compile portal/*.md into a validated Readest-ready EPUB3 book via Pandoc CLI."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
PORTAL_DIR = ROOT_DIR / "portal"
DIAGRAMS_DIR = ROOT_DIR / "diagrams"
OUT_EPUB = ROOT_DIR / "downloads" / "week12-modern-llm-guide.epub"
PORTAL_EPUB = PORTAL_DIR / "downloads" / "week12-modern-llm-guide.epub"
EPUB_CSS = ROOT_DIR / "scripts" / "epub.css"

BASE_PAGES_URL = "https://noesis-atelier.github.io/week12-text-studio/"

ORDERED_CHAPTERS: tuple[str, ...] = (
    "index.md",
    "reading/index.md",
    "reading/sec1-glue-leap.md",
    "reading/sec2-word-order.md",
    "reading/sec3-bert-recipe.md",
    "reading/sec4-recipe-vs-science.md",
    "reading/sec5-clever-hans.md",
    "llm-foundations/index.md",
    "llm-foundations/tokenization-and-embeddings.md",
    "llm-foundations/attention-and-architectures.md",
    "llm-foundations/training-scaling-and-hallucinations.md",
    "homework/index.md",
    "homework/step1-scramble-and-code.md",
    "homework/step2-worksheet-and-submit.md",
    "tools/index.md",
    "tools/glossary-and-facts.md",
    "tools/sota-stack.md",
)


def _strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :]
    return text


def _dedent_block(lines: list[str], start_idx: int) -> tuple[list[str], int]:
    body: list[str] = []
    i = start_idx
    while i < len(lines):
        line = lines[i]
        if line.startswith("    "):
            body.append(line[4:])
            i += 1
        elif line.strip() == "":
            # Include blank line only if next non-blank line is indented.
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines) and lines[j].startswith("    "):
                body.append("")
                i += 1
            else:
                break
        else:
            break
    return body, i


def _transform_chapter(raw_md: str) -> str:
    text = _strip_frontmatter(raw_md).replace("\r\n", "\n")

    # Strip Zensical button attribute lists and EPUB self-download buttons.
    text = re.sub(r"^\[[^\]]*Download Readest EPUB3[^\]]*\]\([^\)]+\)\{[^\}]*\}\s*\n?", "", text, flags=re.MULTILINE)
    text = re.sub(r"\{[^\}\n]*\.md-button[^\}\n]*\}", "", text)

    # Point interactive standalone HTML and download links to the live HTTPS Pages studio.
    for tool in ("week12-studio.html", "MANIFEST.json", "homework.html", "studio.html", "reader.html", "portable.html"):
        text = re.sub(rf"\((?:\.\./|\./)*{re.escape(tool)}\)", f"({BASE_PAGES_URL}{tool})", text)
    text = re.sub(r"\(\.\./\)", f"({BASE_PAGES_URL})", text)
    text = re.sub(
        r"\((?:\.\./|\./)*downloads/([^)\s]+)\)",
        rf"({BASE_PAGES_URL}downloads/\1)",
        text,
    )

    # Point internal .md links to live Pages URLs cleanly so EPUB contains zero dead relative file links.
    text = re.sub(
        r"\((?:\.\./|\./)*([a-z0-9_-]+(?:/[a-z0-9_-]+)*)\.md\)",
        lambda m: f"({BASE_PAGES_URL}{'' if m.group(1) == 'index' else m.group(1).removesuffix('/index') + '/'})",
        text,
    )

    # Resolve SVG diagram paths cleanly against diagrams/.
    text = re.sub(r"\((?:\.\./|\./)*assets/diagrams/([^)\s]+)\)", r"(\1)", text)

    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]

        tab_m = re.match(r'^===\s+"([^"]+)"\s*$', line)
        if tab_m:
            title = tab_m.group(1)
            body, i = _dedent_block(lines, i + 1)
            out.append(f"### {title}")
            out.append("")
            out.extend(body)
            out.append("")
            continue

        adm_m = re.match(r'^!!!\s+\w+\s+"([^"]+)"\s*$', line)
        if adm_m:
            title = adm_m.group(1)
            body, i = _dedent_block(lines, i + 1)
            out.append(f"> **{title}**")
            out.append(">")
            for b in body:
                out.append(f"> {b}" if b.strip() else ">")
            out.append("")
            continue

        q_m = re.match(r'^\?\?\?\+?\s+\w+\s+"([^"]+)"\s*$', line)
        if q_m:
            title = q_m.group(1)
            body, i = _dedent_block(lines, i + 1)
            out.append("<details>")
            out.append(f"<summary>{title}</summary>")
            out.append("")
            out.extend(body)
            out.append("")
            out.append("</details>")
            out.append("")
            continue

        # Convert pymdownx tasklist [x] items into clean Unicode checkboxes for EPUB3.
        line = re.sub(r"^(\s*)-\s+\[x\]\s+", r"\1- ☑ ", line, flags=re.IGNORECASE)
        line = re.sub(r"^(\s*)-\s+\[ \]\s+", r"\1- ☐ ", line)
        out.append(line)
        i += 1

    return "\n".join(out).strip() + "\n"


def validate_epub(epub_path: Path) -> dict[str, int]:
    """Verify EPUB3 ZIP structure, mimetype storage, XHTML parsing, SVGs, and bilingual text."""
    assert epub_path.is_file(), f"Missing EPUB file: {epub_path}"
    svg_count = 0
    xhtml_count = 0
    all_text_chunks: list[str] = []

    with zipfile.ZipFile(epub_path, "r") as zf:
        infos = zf.infolist()
        assert infos, "EPUB archive is empty"
        assert infos[0].filename == "mimetype", f"First ZIP entry must be mimetype, got {infos[0].filename}"
        assert infos[0].compress_type == zipfile.ZIP_STORED, "mimetype must use ZIP_STORED"
        assert zf.read("mimetype") == b"application/epub+zip", "Invalid mimetype payload"

        names = set(zf.namelist())
        assert "META-INF/container.xml" in names, "Missing META-INF/container.xml"
        assert any(n.endswith(".opf") for n in names), "Missing OPF package document"
        assert any(n.endswith("nav.xhtml") for n in names), "Missing EPUB3 nav.xhtml"

        for name in names:
            raw = zf.read(name)
            if name.endswith(".svg"):
                svg_count += 1
                ET.fromstring(raw)
            elif name.endswith(".xhtml") or name.endswith(".opf") or name.endswith(".xml"):
                ET.fromstring(raw)
                if name.endswith(".xhtml"):
                    xhtml_count += 1
                    all_text_chunks.append(raw.decode("utf-8", errors="ignore"))

    joined = "\n".join(all_text_chunks)
    assert svg_count >= 12, f"Expected >= 12 embedded SVG diagrams in EPUB, got {svg_count}"
    assert xhtml_count >= 10, f"Expected >= 10 XHTML documents in EPUB, got {xhtml_count}"
    for required_term in ("中文", "Tokenization", "Self-Attention", "RLHF", "Clever Hans"):
        assert required_term in joined, f"EPUB missing expected bilingual/LLM term: {required_term}"

    return {"svg_count": svg_count, "xhtml_count": xhtml_count, "bytes": epub_path.stat().st_size}


def build_epub() -> dict[str, int]:
    pandoc_bin = shutil.which("pandoc")
    assert pandoc_bin, "pandoc CLI must be installed on PATH"

    OUT_EPUB.parent.mkdir(parents=True, exist_ok=True)
    PORTAL_EPUB.parent.mkdir(parents=True, exist_ok=True)

    combined_parts: list[str] = []
    for rel in ORDERED_CHAPTERS:
        src = PORTAL_DIR / rel
        assert src.is_file(), f"Missing chapter source: {src}"
        combined_parts.append(_transform_chapter(src.read_text(encoding="utf-8")))

    combined_md = "\n\n---\n\n".join(combined_parts)
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as tmp:
        tmp.write(combined_md)
        tmp_path = Path(tmp.name)

    try:
        cmd = [
            pandoc_bin,
            str(tmp_path),
            "--from=markdown",
            "--to=epub3",
            "--toc",
            "--toc-depth=2",
            "--split-level=1",
            "--embed-resources",
            f"--css={EPUB_CSS}",
            f"--resource-path={DIAGRAMS_DIR}:{PORTAL_DIR / 'assets' / 'diagrams'}:{ROOT_DIR}",
            "--metadata=title:Week 12: Text, Understanding & Modern LLMs",
            "--metadata=subtitle:Bilingual (EN + 中文) Guided Companion for NYU ITP ICM",
            "--metadata=author:Noeron · Noesis Atelier",
            "--metadata=lang:en",
            "--output",
            str(OUT_EPUB),
        ]
        subprocess.run(cmd, cwd=ROOT_DIR, check=True)
    finally:
        tmp_path.unlink(missing_ok=True)

    shutil.copy2(OUT_EPUB, PORTAL_EPUB)
    return validate_epub(OUT_EPUB)


if __name__ == "__main__":
    stats = build_epub()
    print(
        f"Built & validated {OUT_EPUB.relative_to(ROOT_DIR)} "
        f"({stats['bytes']} bytes, {stats['xhtml_count']} XHTML docs, {stats['svg_count']} embedded SVGs)"
    )
