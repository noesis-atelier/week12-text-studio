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


def _build_knowledge_graph_svg() -> str:
    """Return a clean static dark SVG replacing the Week 12 Mermaid knowledge graph."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 350" role="img" aria-label="Understand-Anything Concept Knowledge Graph linking Week 12 Quanta and p5.js roots to Modern LLM Pillars">
  <defs>
    <marker id="kg-arrow" markerWidth="7" markerHeight="7" refX="5.5" refY="3.5" orient="auto" markerUnits="strokeWidth">
      <path d="M 1 1 L 6 3.5 L 1 6 z" fill="#787d87"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="880" height="350" rx="10" fill="#111214" stroke="#262b33" stroke-width="1.5"/>
  <text x="20" y="28" fill="#a8abb2" font-family="ui-monospace, Menlo, monospace" font-size="11.5" letter-spacing="0.8">CONCEPT KNOWLEDGE GRAPH · 知识图谱 (WEEK 12 ROOTS → MODERN LLMS)</text>

  <!-- Left Cluster: Week 12 Roots -->
  <rect x="18" y="42" width="380" height="292" rx="8" fill="#14171c" stroke="#2f3b4c" stroke-width="1.2"/>
  <text x="32" y="62" fill="#7aa7d9" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700">Week 12 · Quanta &amp; p5.js Roots</text>

  <rect x="32" y="74" width="166" height="44" rx="6" fill="#191c21" stroke="#7aa7d9" stroke-width="1.3"/>
  <text x="115" y="93" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">Random Scramble</text>
  <text x="115" y="109" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">0-word memory (cgHx2OeKd)</text>

  <rect x="218" y="74" width="166" height="44" rx="6" fill="#191c21" stroke="#7aa7d9" stroke-width="1.3"/>
  <text x="301" y="93" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">Markov Chain</text>
  <text x="301" y="109" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">1-word transitions (gqA1THrae)</text>

  <rect x="32" y="136" width="352" height="44" rx="6" fill="#191c21" stroke="#7aa7d9" stroke-width="1.3"/>
  <text x="208" y="155" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">Word Order &amp; Syntax (HANS)</text>
  <text x="208" y="171" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">"a man bit the dog" vs. "a dog bit the man"</text>

  <rect x="32" y="198" width="352" height="44" rx="6" fill="#191c21" stroke="#7aa7d9" stroke-width="1.3"/>
  <text x="208" y="217" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">GLUE Benchmark (69 → 87+)</text>
  <text x="208" y="233" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">Pretraining + Bidirectional BERT → SuperGLUE</text>

  <rect x="32" y="264" width="352" height="54" rx="6" fill="#241d15" stroke="#d9a45b" stroke-width="1.4"/>
  <text x="208" y="286" text-anchor="middle" fill="#d9a45b" font-family="system-ui, sans-serif" font-size="11.5" font-weight="700">Clever Hans Cue Scrub (77 → 53)</text>
  <text x="208" y="304" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="10">Spurious "not" cue &amp; Adversarial Filtering</text>

  <!-- Right Cluster: Modern LLM Pillars -->
  <rect x="422" y="42" width="440" height="292" rx="8" fill="#131a19" stroke="#2c4a44" stroke-width="1.2"/>
  <text x="436" y="62" fill="#5fb8a6" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700">Modern LLM Pillars (GPT · Claude · Gemini)</text>

  <rect x="436" y="74" width="200" height="44" rx="6" fill="#15171a" stroke="#5fb8a6" stroke-width="1.3"/>
  <text x="536" y="93" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">1. BPE Tokenization</text>
  <text x="536" y="109" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">strawberry → ["str","aw","berry"]</text>

  <rect x="436" y="136" width="190" height="44" rx="6" fill="#15171a" stroke="#5fb8a6" stroke-width="1.3"/>
  <text x="531" y="155" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">2. Vector Embeddings</text>
  <text x="531" y="171" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">king − man + woman ≈ queen</text>

  <rect x="644" y="136" width="204" height="44" rx="6" fill="#15171a" stroke="#5fb8a6" stroke-width="1.3"/>
  <text x="746" y="155" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">3. Self-Attention Q/K/V</text>
  <text x="746" y="171" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">RoPE + Residual + treelike links</text>

  <rect x="436" y="198" width="190" height="44" rx="6" fill="#15171a" stroke="#5fb8a6" stroke-width="1.3"/>
  <text x="531" y="217" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">4a. Encoder BERT</text>
  <text x="531" y="233" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">Bidirectional [MASK] comprehension</text>

  <rect x="644" y="198" width="204" height="44" rx="6" fill="#15171a" stroke="#5fb8a6" stroke-width="1.3"/>
  <text x="746" y="217" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">4b. Decoder LLMs</text>
  <text x="746" y="233" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">Causal left-to-right generation</text>

  <rect x="436" y="264" width="190" height="54" rx="6" fill="#15171a" stroke="#5fb8a6" stroke-width="1.3"/>
  <text x="531" y="286" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">5. Pretrain → SFT → RLHF</text>
  <text x="531" y="304" text-anchor="middle" fill="#a8abb2" font-family="system-ui, sans-serif" font-size="10">Chinchilla scaling &amp; alignment</text>

  <rect x="644" y="264" width="204" height="54" rx="6" fill="#241d15" stroke="#d9a45b" stroke-width="1.4"/>
  <text x="746" y="286" text-anchor="middle" fill="#d9a45b" font-family="system-ui, sans-serif" font-size="11.5" font-weight="700">6. Tool Grounding</text>
  <text x="746" y="304" text-anchor="middle" fill="#eceae4" font-family="system-ui, sans-serif" font-size="10">Resist Goodhart &amp; hallucinations</text>

  <!-- Connecting Arrows -->
  <path d="M 198 96 L 214 96" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 384 96 L 432 96" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 384 158 L 432 158" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 626 158 L 640 158" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 384 220 L 432 220" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 746 180 L 746 194" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 644 176 L 560 196" stroke="#787d87" stroke-width="1.4" marker-end="url(#kg-arrow)"/>
  <path d="M 644 242 L 560 262" stroke="#787d87" stroke-width="1.4" marker-end="url(#kg-arrow)"/>
  <path d="M 626 291 L 640 291" stroke="#787d87" stroke-width="1.6" marker-end="url(#kg-arrow)"/>
  <path d="M 384 304 C 460 336, 610 336, 644 304" fill="none" stroke="#d9a45b" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#kg-arrow)"/>
</svg>
"""


def _transform_chapter(raw_md: str, rel: str = "index.md", *, mermaid_img: str | None = None) -> str:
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

        if line.strip().lower() == "```mermaid":
            i += 1
            mermaid_body: list[str] = []
            while i < len(lines) and lines[i].strip() != "```":
                mermaid_body.append(lines[i])
                i += 1
            if i < len(lines) and lines[i].strip() == "```":
                i += 1
            if mermaid_img:
                out.append(f"![Understand-Anything Concept Knowledge Graph]({mermaid_img})")
                out.append("")
            else:
                out.append("> **Concept Knowledge Graph (`知识图谱`):** Links Week 12 roots (`Random Scramble`, `Markov Chain`, `Word Order`, `GLUE`, `Clever Hans`) to Modern LLM pillars (`BPE`, `Embeddings`, `Self-Attention Q/K/V`, `Encoder BERT`, `Decoder LLMs`, `Pretraining → SFT → RLHF`, and `Tool Grounding`).")
                out.append("")
            continue

        tab_m = re.match(r'^===\s+"([^"]+)"\s*$', line)
        if tab_m:
            title = tab_m.group(1)
            body, i = _dedent_block(lines, i + 1)
            out.append(f"### {title}")
            out.append("")
            out.extend(body)
            out.append("")
            continue

        adm_m = re.match(r'^!!!\s+(\w+)(?:\s+"([^"]*)")?\s*$', line)
        if adm_m:
            kind = adm_m.group(1)
            title = (adm_m.group(2) or "").strip() or kind.capitalize()
            body, i = _dedent_block(lines, i + 1)
            out.append(f"> **{title}**")
            out.append(">")
            for b in body:
                out.append(f"> {b}" if b.strip() else ">")
            out.append("")
            continue

        q_m = re.match(r'^\?\?\?\+?\s+(\w+)(?:\s+"([^"]*)")?\s*$', line)
        if q_m:
            kind = q_m.group(1)
            title = (q_m.group(2) or "").strip() or kind.capitalize()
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
    assert "sourceCode mermaid" not in joined, "Raw Mermaid code block leaked into EPUB XHTML"
    assert "flowchart LR" not in joined, "Raw Mermaid syntax leaked into EPUB XHTML"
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

    with tempfile.TemporaryDirectory() as tmp_res_dir:
        tmp_res_path = Path(tmp_res_dir)
        kg_svg_name = "llm-knowledge-graph.svg"
        (tmp_res_path / kg_svg_name).write_text(_build_knowledge_graph_svg(), encoding="utf-8")

        combined_parts: list[str] = []
        for rel in ORDERED_CHAPTERS:
            src = PORTAL_DIR / rel
            assert src.is_file(), f"Missing chapter source: {src}"
            combined_parts.append(
                _transform_chapter(src.read_text(encoding="utf-8"), rel, mermaid_img=kg_svg_name)
            )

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
                f"--resource-path={tmp_res_path}:{DIAGRAMS_DIR}:{PORTAL_DIR / 'assets' / 'diagrams'}:{ROOT_DIR}",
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
