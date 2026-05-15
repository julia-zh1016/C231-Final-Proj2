"""
okb — a minimal personal knowledge base built on top of an LLM.

Design (following Karpathy's workflow, simplified for a course project):

  raw/          source documents (.txt, .md, .pdf, web pages converted to .md)
  wiki/         LLM-curated markdown articles, one concept per file
  wiki/INDEX.md auto-maintained list of all articles with one-line summaries

The CLI exposes three commands:
  okb ingest <path-or-url> [--title TITLE]
        - Save source to raw/, call the LLM to write/update a wiki article
          for the dominant concept, and ask it to add backlinks where
          relevant articles already exist.

  okb ask "<question>"
        - Stuff the entire wiki into the LLM's context (small-scale,
          no RAG needed) and have it answer.

  okb list
        - Print every article and its outgoing wiki-links.

This file is intentionally short and dependency-light. The point is the
*workflow*, not the engineering.
"""

from __future__ import annotations

import os
import re
import sys
import json
import argparse
import datetime as dt
from pathlib import Path
from typing import Optional

try:
    import anthropic
except ImportError:
    anthropic = None


# --------------------------------------------------------------------------
# Paths
# --------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "raw"
WIKI_DIR = ROOT / "wiki"
INDEX_PATH = WIKI_DIR / "INDEX.md"

MODEL = "claude-opus-4-5"   # default model; can be overridden by env var
MODEL = os.environ.get("OKB_MODEL", MODEL)


# --------------------------------------------------------------------------
# LLM
# --------------------------------------------------------------------------

def _client():
    if anthropic is None:
        raise RuntimeError(
            "anthropic package not installed. Run: pip install anthropic"
        )
    if "ANTHROPIC_API_KEY" not in os.environ:
        raise RuntimeError(
            "ANTHROPIC_API_KEY not set in environment."
        )
    return anthropic.Anthropic()


def llm(prompt: str, system: Optional[str] = None,
        max_tokens: int = 4000) -> str:
    """One-shot LLM call returning the assistant's text."""
    client = _client()
    msg = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system or "",
        messages=[{"role": "user", "content": prompt}],
    )
    # Concatenate text blocks (ignore tool use etc.)
    return "".join(b.text for b in msg.content if hasattr(b, "text"))


# --------------------------------------------------------------------------
# Wiki management
# --------------------------------------------------------------------------

def slugify(title: str) -> str:
    """Map a concept title to a safe filename stem."""
    s = title.lower().strip()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s[:60] or "untitled"


def list_articles() -> list[Path]:
    return sorted(
        [p for p in WIKI_DIR.glob("*.md") if p.name != "INDEX.md"]
    )


def extract_links(content: str) -> list[str]:
    """Return wiki-style backlinks of the form [[slug]] in `content`."""
    return re.findall(r"\[\[([^\]\n]+)\]\]", content)


def read_wiki() -> dict[str, str]:
    """Return a dict {slug: content} for all wiki articles."""
    return {p.stem: p.read_text() for p in list_articles()}


def rebuild_index() -> None:
    """Write INDEX.md from the current set of articles.

    The index includes, for each article, its title (first H1) and a
    one-line excerpt (the first non-empty body line).
    """
    rows = []
    for path in list_articles():
        text = path.read_text()
        # First H1
        m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        title = m.group(1).strip() if m else path.stem
        # First non-empty line that is NOT the H1.
        body_lines = [
            ln.strip() for ln in text.splitlines()
            if ln.strip() and not ln.startswith("#")
        ]
        excerpt = body_lines[0] if body_lines else ""
        # Trim excerpt
        if len(excerpt) > 110:
            excerpt = excerpt[:107] + "..."
        rows.append((path.stem, title, excerpt))

    lines = ["# Knowledge Base Index", "",
             f"Total articles: **{len(rows)}**",
             f"Last updated: {dt.date.today().isoformat()}",
             "", "| Article | Title | Summary |",
             "|---------|-------|---------|"]
    for slug, title, excerpt in rows:
        lines.append(f"| [[{slug}]] | {title} | {excerpt} |")
    INDEX_PATH.write_text("\n".join(lines) + "\n")


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

INGEST_SYSTEM = """\
You are the curator of a personal knowledge base on Operations Research and \
Optimization Theory. The user gives you a new source document. Your job is to \
write or update a single markdown wiki article focused on the dominant \
concept of the document.

Rules:
1. Pick ONE concept that is the principal subject of the document. Prefer a \
   precise, canonical name (e.g. "Lagrangian Duality" rather than "duality").
2. The article must be self-contained and pedagogical: definition, key \
   results / theorems, intuition, and a worked example or pointer to one.
3. Use wiki-style links of the form [[slug]] to refer to other concepts that \
   already exist in the knowledge base. Slugs are kebab-case article names \
   without the .md extension.
4. Only link to articles whose slugs appear in the EXISTING ARTICLES list.
5. If a concept appears that does NOT yet have an article, mention it in \
   plain text — do NOT invent backlinks to non-existent articles.
6. Output STRICTLY in this JSON shape (no prose before or after):

{
  "slug": "kebab-case-slug",
  "title": "Human Readable Title",
  "content": "# Title\\n\\nFull markdown body of the article...",
  "related": ["other-slug-1", "other-slug-2"]
}
"""


def ingest(path: str, title_hint: Optional[str] = None) -> None:
    """Ingest a single source file."""
    src = Path(path)
    if not src.exists():
        sys.exit(f"File not found: {src}")
    text = src.read_text(errors="replace")
    raw_dest = RAW_DIR / src.name
    raw_dest.write_text(text)

    existing = sorted(read_wiki().keys())
    user_prompt = (
        f"EXISTING ARTICLES in the knowledge base: {existing}\n\n"
        f"SOURCE DOCUMENT (filename: {src.name}"
        + (f", user-suggested topic: {title_hint}" if title_hint else "")
        + f"):\n\n{text}\n\n"
        "Now produce the JSON article."
    )
    raw_response = llm(user_prompt, system=INGEST_SYSTEM, max_tokens=4000)

    # Robust JSON extraction
    try:
        m = re.search(r"\{.*\}", raw_response, re.DOTALL)
        data = json.loads(m.group(0))
    except Exception as e:
        sys.exit(f"Failed to parse LLM JSON: {e}\nRaw response:\n{raw_response}")

    slug = slugify(data["slug"])
    out_path = WIKI_DIR / f"{slug}.md"
    out_path.write_text(data["content"].strip() + "\n")
    rebuild_index()
    print(f"[ingested] {src.name} -> {out_path.relative_to(ROOT)}")
    print(f"  related: {data.get('related', [])}")


ASK_SYSTEM = """\
You are answering questions against the user's personal knowledge base on \
Operations Research and Optimization Theory. The full wiki is provided below.

Rules:
- Answer concisely and accurately, citing article slugs in the form [[slug]] \
  for every claim drawn from the wiki.
- If the wiki does not contain the answer, say so clearly. Do not fabricate.
- Prefer the wiki's own framings and notation when available.
- If the question is exploratory, suggest 1-3 related articles to read.
"""


def ask(question: str) -> None:
    """Answer a question by stuffing the whole wiki into context."""
    articles = list_articles()
    if not articles:
        sys.exit("Wiki is empty. Run `okb ingest <file>` first.")

    bundle = []
    for p in articles:
        bundle.append(f"---\n## FILE: wiki/{p.name}\n\n{p.read_text()}")
    wiki_blob = "\n\n".join(bundle)

    prompt = (
        f"WIKI CONTENTS ({len(articles)} articles):\n\n{wiki_blob}\n\n"
        f"---\nQUESTION: {question}\n"
    )
    out = llm(prompt, system=ASK_SYSTEM, max_tokens=2000)
    print(out)


def list_cmd() -> None:
    articles = list_articles()
    if not articles:
        print("(empty)")
        return
    print(f"{len(articles)} articles in wiki/")
    for p in articles:
        text = p.read_text()
        links = sorted(set(extract_links(text)))
        m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        title = m.group(1).strip() if m else p.stem
        line = f"  {p.stem:30s}  {title}"
        if links:
            line += f"   -> {', '.join(links)}"
        print(line)


def main():
    parser = argparse.ArgumentParser(prog="okb",
        description="Personal optimization knowledge base.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    s_ing = sub.add_parser("ingest", help="Add a source document to the wiki.")
    s_ing.add_argument("path")
    s_ing.add_argument("--title", default=None,
                       help="Optional topic hint for the curator.")

    s_ask = sub.add_parser("ask", help="Ask a question against the wiki.")
    s_ask.add_argument("question")

    sub.add_parser("list", help="List wiki articles and their links.")
    sub.add_parser("reindex", help="Rebuild INDEX.md from current articles.")

    args = parser.parse_args()
    RAW_DIR.mkdir(exist_ok=True)
    WIKI_DIR.mkdir(exist_ok=True)

    if args.cmd == "ingest":
        ingest(args.path, args.title)
    elif args.cmd == "ask":
        ask(args.question)
    elif args.cmd == "list":
        list_cmd()
    elif args.cmd == "reindex":
        rebuild_index()
        print("Rebuilt INDEX.md")


if __name__ == "__main__":
    main()
