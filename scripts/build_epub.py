#!/usr/bin/env python3
"""Compile portal/*.md into a validated Readest-ready EPUB3 book via Pandoc CLI."""

from __future__ import annotations

import posixpath
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path, PurePosixPath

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

CHAPTER_TO_XHTML: dict[str, str] = {
    rel: f"ch{idx:03d}.xhtml" for idx, rel in enumerate(ORDERED_CHAPTERS, start=1)
}
ROOT_TOOLS: frozenset[str] = frozenset(
    {"week12-studio.html", "MANIFEST.json", "homework.html", "studio.html", "reader.html", "portable.html"}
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


def _rewrite_md_link(match: re.Match[str], base_dir: PurePosixPath) -> str:
    raw_href = match.group(1)
    if raw_href.startswith(("http://", "https://", "mailto:", "data:", "#")):
        return f"]({raw_href})"

    path_part, has_hash, frag = raw_href.partition("#")
    frag_suffix = f"#{frag}" if has_hash and frag else ""

    base_str = "." if base_dir == PurePosixPath(".") else base_dir.as_posix()
    resolved = posixpath.normpath(posixpath.join(base_str, path_part)) if path_part else "."

    if resolved.startswith("assets/diagrams/"):
        return f"]({resolved.removeprefix('assets/diagrams/')})"

    if resolved in ("..", "../index.html") or (path_part.endswith("../") and resolved == ".."):
        return f"]({BASE_PAGES_URL}{frag_suffix})"

    if resolved == "." and (path_part in (".", "./", "../") or path_part.endswith("/")):
        return f"]({CHAPTER_TO_XHTML['index.md']}{frag_suffix})"

    if resolved.startswith("../downloads/"):
        dl_name = resolved.removeprefix("../downloads/")
        return f"]({BASE_PAGES_URL}downloads/{dl_name}{frag_suffix})"

    if resolved.startswith("../"):
        root_rel = resolved.removeprefix("../")
        if root_rel in ROOT_TOOLS:
            return f"]({BASE_PAGES_URL}{root_rel}{frag_suffix})"

    if resolved.endswith(".md"):
        if resolved in CHAPTER_TO_XHTML:
            return f"]({CHAPTER_TO_XHTML[resolved]}{frag_suffix})"
        if (PORTAL_DIR / resolved).is_file():
            if resolved == "index.md":
                route = ""
            elif resolved.endswith("/index.md"):
                route = resolved.removesuffix("/index.md") + "/"
            else:
                route = resolved.removesuffix(".md") + "/"
            return f"]({BASE_PAGES_URL}portal/{route}{frag_suffix})"

    return f"]({raw_href})"


def _transform_chapter(raw_md: str, rel: str = "index.md") -> str:
    text = _strip_frontmatter(raw_md).replace("\r\n", "\n")

    # Strip Zensical button attribute lists and EPUB self-download buttons.
    text = re.sub(r"^\[[^\]]*Download Readest EPUB3[^\]]*\]\([^\)]+\)\{[^\}]*\}\s*\n?", "", text, flags=re.MULTILINE)
    text = re.sub(r"\{[^\}\n]*\.md-button[^\}\n]*\}", "", text)

    base_dir = PurePosixPath(rel).parent
    text = re.sub(r"\]\(([^)\s]+)\)", lambda m: _rewrite_md_link(m, base_dir), text)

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


def _reconcile_epub_fragments(epub_path: Path) -> None:
    """Reconcile Zensical-numbered heading fragments (e.g. #1-foo) to Pandoc EPUB IDs (#foo)."""
    with zipfile.ZipFile(epub_path, "r") as zf:
        entries: list[tuple[zipfile.ZipInfo, bytes]] = []
        ids_by_member: dict[str, set[str]] = {}
        for info in zf.infolist():
            data = zf.read(info.filename)
            entries.append((info, data))
            if info.filename.endswith(".xhtml"):
                doc = ET.fromstring(data)
                ids_by_member[info.filename] = {el.get("id") for el in doc.iter() if el.get("id")}

    updated_entries: list[tuple[zipfile.ZipInfo, bytes]] = []
    changed = False
    for info, data in entries:
        if info.filename.startswith("EPUB/text/") and info.filename.endswith(".xhtml"):
            text = data.decode("utf-8")
            doc = ET.fromstring(data)
            replacements: dict[str, str] = {}
            for el in doc.iter():
                href = el.get("href")
                if not href or href.startswith(("http://", "https://", "mailto:", "data:")):
                    continue
                clean, has_frag, frag = href.partition("#")
                if not has_frag or not frag:
                    continue
                target_member = posixpath.normpath(posixpath.join(posixpath.dirname(info.filename), clean)) if clean else info.filename
                target_ids = ids_by_member.get(target_member)
                if target_ids is None or frag in target_ids:
                    continue
                stripped = re.sub(r"^\d+-", "", frag)
                if stripped in target_ids:
                    new_href = f"{clean}#{stripped}" if clean else f"#{stripped}"
                    replacements[href] = new_href
                else:
                    raise AssertionError(f"Unresolved EPUB fragment #{frag} in {info.filename} -> {target_member}")
            if replacements:
                for old_href, new_href in replacements.items():
                    text = text.replace(f'href="{old_href}"', f'href="{new_href}"')
                data = text.encode("utf-8")
                changed = True
        updated_entries.append((info, data))

    if not changed:
        return

    with tempfile.NamedTemporaryFile(suffix=".epub", dir=epub_path.parent, delete=False) as tmp_f:
        tmp_name = tmp_f.name
    with zipfile.ZipFile(tmp_name, "w") as out_zf:
        for info, data in updated_entries:
            new_info = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            new_info.compress_type = info.compress_type
            new_info.external_attr = info.external_attr
            out_zf.writestr(new_info, data)
    shutil.move(tmp_name, epub_path)


def validate_epub(epub_path: Path) -> dict[str, int]:
    """Verify EPUB3 ZIP structure, mimetype storage, XHTML parsing, SVGs, links, and bilingual text."""
    assert epub_path.is_file(), f"Missing EPUB file: {epub_path}"
    svg_count = 0
    xhtml_count = 0
    all_text_chunks: list[str] = []
    xhtml_docs: dict[str, ET.Element] = {}
    ids_by_member: dict[str, set[str]] = {}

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
                parsed = ET.fromstring(raw)
                if name.endswith(".xhtml"):
                    xhtml_count += 1
                    all_text_chunks.append(raw.decode("utf-8", errors="ignore"))
                    xhtml_docs[name] = parsed
                    ids_by_member[name] = {el.get("id") for el in parsed.iter() if el.get("id")}

    dist_dir = ROOT_DIR / "dist"
    for member, doc in xhtml_docs.items():
        for el in doc.iter():
            href = el.get("href")
            if not href:
                continue
            path_only = href.split("#")[0].split("?")[0]
            if not href.startswith(("http://", "https://")) or href.startswith(BASE_PAGES_URL):
                assert not path_only.lower().endswith(".md"), f"Leftover .md href in {member}: {href}"
            if href.startswith(BASE_PAGES_URL):
                rel_url = href.removeprefix(BASE_PAGES_URL).split("#")[0]
                if rel_url == "":
                    assert (ROOT_DIR / "index.html").is_file() or (ROOT_DIR / "week12-studio.html").is_file()
                elif rel_url.startswith("portal/"):
                    portal_sub = rel_url.removeprefix("portal/").rstrip("/")
                    portal_exists = (
                        (portal_sub == "" and (PORTAL_DIR / "index.md").is_file())
                        or (PORTAL_DIR / f"{portal_sub}.md").is_file()
                        or (PORTAL_DIR / portal_sub / "index.md").is_file()
                    )
                    assert portal_exists, f"Dead portal Pages URL in {member}: {href}"
                    if dist_dir.is_dir():
                        dist_target = dist_dir / rel_url / ("index.html" if rel_url.endswith("/") else "")
                        assert dist_target.is_file(), f"Missing dist/ portal target for {member}: {href}"
                else:
                    assert (ROOT_DIR / rel_url).is_file(), f"Dead Pages URL in {member}: {href}"
                    if dist_dir.is_dir():
                        assert (dist_dir / rel_url).is_file(), f"Missing dist/ target for {member}: {href}"
            elif not href.startswith(("http://", "https://", "mailto:", "data:")):
                clean, has_frag, frag = href.partition("#")
                target_member = posixpath.normpath(posixpath.join(posixpath.dirname(member), clean)) if clean else member
                assert target_member in names, f"Broken relative EPUB href in {member}: {href} -> {target_member}"
                if has_frag and frag and target_member.endswith(".xhtml"):
                    assert frag in ids_by_member.get(target_member, set()), (
                        f"Broken EPUB fragment #{frag} in {member} -> {target_member}"
                    )

    joined = "\n".join(all_text_chunks)
    assert svg_count >= 12, f"Expected >= 12 embedded SVG diagrams in EPUB, got {svg_count}"
    assert xhtml_count >= 10, f"Expected >= 10 XHTML documents in EPUB, got {xhtml_count}"
    for required_term in ("中文", "Tokenization", "Self-Attention", "RLHF", "Clever Hans", "Homework-Mimi-04", "Teachable Machine"):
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
        combined_parts.append(_transform_chapter(src.read_text(encoding="utf-8"), rel))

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

    _reconcile_epub_fragments(OUT_EPUB)
    shutil.copy2(OUT_EPUB, PORTAL_EPUB)
    return validate_epub(OUT_EPUB)


if __name__ == "__main__":
    stats = build_epub()
    print(
        f"Built & validated {OUT_EPUB.relative_to(ROOT_DIR)} "
        f"({stats['bytes']} bytes, {stats['xhtml_count']} XHTML docs, {stats['svg_count']} embedded SVGs)"
    )
