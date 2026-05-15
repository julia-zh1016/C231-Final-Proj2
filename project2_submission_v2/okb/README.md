# okb — Optimization Knowledge Base

A minimal LLM-powered personal knowledge base for Operations Research and
Optimization Theory, built for INDENG 231 Project 2 (Spring 2026).

## Concept (after Karpathy)

Source documents go into `raw/`. An LLM compiles them into a set of
interlinked markdown wiki articles under `wiki/`. The user asks questions
against the wiki and the LLM synthesizes answers with `[[backlinks]]` to
relevant articles.

## Files

```
okb/
├── okb.py          # CLI: ingest, ask, list, reindex
├── seed_wiki.py    # Pre-populates wiki/ with 11 OR/optimization articles
├── demo_offline.py # Generates demo/ Q&A samples (no API key needed)
├── raw/            # Source documents ingested by the user
├── wiki/           # LLM-curated markdown articles + INDEX.md
└── demo/           # Pre-recorded sample question-answer pairs
```

## Quick start (live mode, requires API key)

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...

# Seed the wiki with 11 OR/optimization articles
python seed_wiki.py

# Inspect
python okb.py list

# Ingest a new source document
python okb.py ingest path/to/paper.txt --title "Cutting Planes for MIP"

# Ask a question
python okb.py ask "What is the relationship between LP duality and KKT?"
```

## Offline demo (no API key)

```bash
python seed_wiki.py
python demo_offline.py
cat demo/demo_01.md   # see a sample Q&A
```

## Why this design

- **Markdown + filesystem** is durable, viewable in Obsidian/any editor,
  diffable in git. No database.
- **No RAG.** With ~11 articles totaling under 10K tokens, the whole wiki
  fits in Claude's context window. The complexity-cost of vector search,
  embeddings, and chunking isn't justified at this scale.
- **Wiki-style `[[backlinks]]`** are Obsidian-compatible and human-readable.
- **One concept per article** (LLM-curated). The LLM chooses the title,
  writes the body, and adds backlinks to existing articles only — preventing
  hallucinated links to articles that don't exist.

See `report.pdf` for the project writeup.
