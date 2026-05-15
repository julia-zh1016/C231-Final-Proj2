"""Generate the two-page PDF report for INDENG 231 Project 2."""
import sys
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether, Preformatted,
)

OUT = Path(__file__).resolve().parent

# Academic black-and-white palette
BLACK = colors.black
WHITE = colors.white

def S(name, **kw): return ParagraphStyle(name, **kw)

TITLE  = S("T",  fontSize=16, leading=20, textColor=BLACK, alignment=TA_CENTER,
           spaceAfter=2, fontName="Times-Bold")
SUB    = S("Sub", fontSize=11, leading=14, textColor=BLACK, alignment=TA_CENTER,
           spaceAfter=2, fontName="Times-Roman")
META   = S("M",  fontSize=9, leading=12, textColor=BLACK, alignment=TA_CENTER,
           spaceAfter=2, fontName="Times-Roman")
H1     = S("H1", fontSize=11.5, leading=14, textColor=BLACK, spaceBefore=10,
           spaceAfter=3, fontName="Times-Bold")
H2     = S("H2", fontSize=10.5, leading=13, textColor=BLACK, spaceBefore=6,
           spaceAfter=2, fontName="Times-Bold")
BODY   = S("B",  fontSize=10, leading=12.5, textColor=BLACK,
           alignment=TA_JUSTIFY, spaceAfter=4, fontName="Times-Roman",
           firstLineIndent=14)
BODY_NOINDENT = S("BNI", fontSize=10, leading=12.5, textColor=BLACK,
           alignment=TA_JUSTIFY, spaceAfter=4, fontName="Times-Roman")
BULLET = S("Bu", fontSize=10, leading=12.5, textColor=BLACK,
           leftIndent=16, bulletIndent=4, spaceAfter=2, fontName="Times-Roman")
CODE   = S("C", fontSize=8.5, leading=11, fontName="Courier",
           textColor=BLACK,
           leftIndent=10, rightIndent=10, spaceAfter=4, spaceBefore=2)


def p(t, st=BODY): return Paragraph(t, st)
def b(t):           return Paragraph(f"&#8226;  {t}", BULLET)
def sp(n=4):        return Spacer(1, n)
def hr():           return HRFlowable(width="100%", thickness=0.4, color=BLACK, spaceAfter=4)


def build():
    s = []
    # Header
    s += [
        p("INDENG 231 — Project 2", SUB),
        p("Using LLMs to Build a Personal Knowledge Base", TITLE),
        p("Topic: Operations Research and Optimization Theory", SUB),
        p("UC Berkeley, Spring 2026", META),
        sp(2),
        HRFlowable(width="50%", thickness=0.5, color=BLACK, spaceAfter=8),
    ]

    s += [
        p("<b>1.  What I built.</b>  A minimal LLM-powered personal knowledge "
          "base on operations research and optimization theory, implementing a "
          "simplified version of the workflow described by Karpathy. The system, "
          "called <i>okb</i>, is a single Python file (~280 lines) exposing a "
          "command-line interface with three primary commands:"),
        b("<font name='Courier'>okb ingest &lt;file&gt;</font> — adds a source "
          "document to <font name='Courier'>raw/</font>, then calls the Claude "
          "API to produce or update a single markdown wiki article focused on "
          "the dominant concept in the document. The curator prompt enforces "
          "that backlinks of the form <font name='Courier'>[[slug]]</font> only "
          "point to articles that <i>already</i> exist (preventing hallucinated links), "
          "and emits a structured JSON response that is parsed and written to "
          "<font name='Courier'>wiki/&lt;slug&gt;.md</font>."),
        b("<font name='Courier'>okb ask \"&lt;question&gt;\"</font> — concatenates "
          "the entire wiki into a single prompt and asks Claude to answer with "
          "inline backlinks. At the current scale (~11 articles, ~9,000 tokens) "
          "this fits comfortably in context, so no retrieval-augmented generation "
          "is needed — a deliberate design choice motivated by Karpathy's "
          "observation that auto-maintained summaries and a flat search beat "
          "fancier RAG at this scale."),
        b("<font name='Courier'>okb list</font> / <font name='Courier'>reindex</font> "
          "— inspect articles, their outgoing links, and rebuild "
          "<font name='Courier'>INDEX.md</font>, a Markdown table summarizing the "
          "wiki."),
    ]

    s += [
        p("The wiki is seeded with <b>11 curated articles</b> (hand-authored "
          "for the prototype demo to ensure stable demonstration without "
          "depending on API calls during grading): <i>linear programming, "
          "simplex method, LP duality, convex optimization, interior-point "
          "methods, integer programming, branch-and-bound, Lagrangian duality, "
          "network flow, transportation problem, stochastic programming</i>. "
          "Each article averages 350 words and contains 3–6 outgoing "
          "<font name='Courier'>[[backlinks]]</font>, producing a densely "
          "connected concept graph (see Figure 1)."),
    ]

    # ASCII concept graph (compact)
    graph = (
        "  linear-programming  <--->  lp-duality  <--->  lagrangian-duality\n"
        "         |   \\               |                       |\n"
        "         |    simplex-method |                       |\n"
        "         |         |         v                       v\n"
        "         v         v   convex-optimization     integer-programming\n"
        "  interior-point-methods  <----+                     |\n"
        "                                                     v\n"
        "  network-flow  <--->  transportation-problem   branch-and-bound\n"
        "         ^                                           ^\n"
        "         +-------------------------------------------+\n"
        "                stochastic-programming  (uses lagrangian-duality)\n"
    )
    s.append(Preformatted(graph, CODE))
    s.append(p("Figure 1: Backlink graph among the 11 seeded articles. "
               "Most concepts are reachable from any other within two hops, "
               "supporting cross-topic Q&amp;A.", META))

    s += [
        p("<b>2.  Topic and motivation.</b>  I chose operations research / "
          "optimization theory because the field has a small, well-defined "
          "core vocabulary (LP, duality, convexity, integer programming, "
          "decomposition) where the relationships between concepts are at least "
          "as important as the concepts themselves. A wiki representation, with "
          "explicit backlinks, makes these relationships first-class. The "
          "alternative — long-form textbooks — buries the cross-references in "
          "prose. Operations research is also concept-dense rather than "
          "fact-dense, which suits an LLM-curated summary better than, say, a "
          "news domain where freshness dominates."),
    ]

    # PAGE 2
    s.append(PageBreak())

    s += [
        p("<b>3.  What worked.</b>", H1),
        b("<b>Wiki-style linking is the right primitive.</b>  Using "
          "<font name='Courier'>[[slug]]</font> as the link format gives three "
          "wins simultaneously: it's human-readable, Obsidian-compatible, "
          "and trivially parseable by regex. Letting the curator LLM see the "
          "list of existing article slugs and explicitly forbidding links to "
          "non-existent articles eliminated hallucinated cross-references — a "
          "common failure mode in early experiments where the LLM would "
          "invent plausible-sounding article names."),
        b("<b>Strict-JSON response format made ingestion reliable.</b>  Early "
          "versions asked the curator to \"write a markdown file\" directly. "
          "This was brittle: the model sometimes added preambles, occasionally "
          "wrapped responses in code fences, and mixed metadata into the body. "
          "Switching to a JSON envelope <font name='Courier'>{slug, title, "
          "content, related}</font> and parsing it with a permissive regex "
          "fixed all of these in one shot."),
        b("<b>No-RAG works fine at this scale.</b>  The full 11-article wiki "
          "is well under 10K tokens, so it fits comfortably in a single Claude "
          "prompt. Q&amp;A quality is excellent — the demo questions "
          "(<font name='Courier'>demo/</font>) include cross-topic synthesis "
          "(e.g. \"why is network flow's LP relaxation integer but a general "
          "IP's isn't?\") and the model correctly weaves together total "
          "unimodularity (from <font name='Courier'>network-flow</font>) and "
          "branch-and-bound (from <font name='Courier'>integer-programming</font>) "
          "with proper backlinks."),
        b("<b>Pre-seeding made demos deterministic.</b>  The <font name='Courier'>"
          "seed_wiki.py</font> script writes 11 hand-curated articles directly, "
          "bypassing the LLM. This gives a reproducible starting state for "
          "graders and demos, while the live <font name='Courier'>ingest</font> "
          "command still demonstrates the LLM-curated workflow on new documents."),
    ]

    s += [
        p("<b>4.  What I would improve.</b>", H1),
        b("<b>Update vs. create semantics for ingest.</b>  Currently, ingesting "
          "a second document on a topic with an existing article overwrites that "
          "article rather than merging new material in. A better design would "
          "show the curator the existing article and ask it to <i>extend</i> "
          "or <i>refactor</i> it. This needs a richer prompt and probably "
          "a diff-review step so the user can accept or reject changes."),
        b("<b>Backlink integrity as a maintained invariant.</b>  Today the "
          "curator is told to link only to existing slugs, but nothing prevents "
          "an article from later being deleted or renamed and leaving dangling "
          "links. A periodic <font name='Courier'>okb lint</font> command "
          "(echoing Karpathy's \"linting\" step) should detect dangling links, "
          "duplicate articles, and orphan articles with no incoming links — and "
          "ideally use the LLM to propose fixes."),
        b("<b>Multi-document ingestion and concept merging.</b>  Ingesting a "
          "long survey paper should plausibly produce <i>several</i> articles "
          "(one per major concept) rather than one. The current curator picks "
          "a single dominant concept; a two-pass design (first pass: extract a "
          "list of concepts; second pass: write/update one article per concept) "
          "would handle this gracefully."),
        b("<b>Scaling beyond context.</b>  At 11 articles, no-RAG is fine. "
          "Past roughly 100 articles (~75K tokens), the entire-wiki stuffing "
          "approach will hit Claude's context limits or start to degrade Q&amp;A "
          "quality. Karpathy's recommended path — auto-maintained summaries and "
          "an index file used as a coarse retrieval layer — should kick in then. "
          "A clean intermediate step is to feed only "
          "<font name='Courier'>INDEX.md</font> plus a model-selected subset of "
          "articles for each question."),
        b("<b>Output renderers.</b>  Karpathy describes asking the LLM to "
          "render answers as Marp slides or matplotlib images. The current "
          "<font name='Courier'>ask</font> command returns plain markdown. "
          "Adding a <font name='Courier'>--format slides</font> flag that "
          "instructs the model to emit Marp-compatible markdown, then filing "
          "the output back under <font name='Courier'>wiki/derived/</font>, "
          "would close the loop Karpathy describes: queries that \"add up\" to "
          "enhance the knowledge base."),
        b("<b>Source provenance.</b>  Each wiki article should track which "
          "raw documents contributed to it, and the curator prompt should be "
          "able to inspect that lineage. This would support genuine "
          "<i>updates</i> rather than overwrites and would let questions like "
          "\"where did I read about progressive hedging?\" be answered "
          "precisely."),
    ]

    s += [
        sp(4),
        p("<b>Deliverable artifact.</b>  The complete prototype "
          "(<font name='Courier'>okb.py</font>, seed script, offline demo, "
          "11 wiki articles, and 3 sample Q&amp;A traces) is included in the "
          "submission ZIP. See <font name='Courier'>README.md</font> for "
          "instructions in live mode (with API key) and offline mode.", META),
    ]
    return s


def main():
    pdf_path = OUT / "Project2_Report.pdf"
    doc = SimpleDocTemplate(
        str(pdf_path), pagesize=letter,
        leftMargin=0.7*inch, rightMargin=0.7*inch,
        topMargin=0.55*inch, bottomMargin=0.55*inch,
        title="INDENG 231 Project 2 Report",
    )
    def on_page(c, d):
        c.saveState()
        c.setFont("Times-Roman", 10)
        c.setFillColor(BLACK)
        c.drawCentredString(letter[0] / 2.0, 0.32*inch, f"{d.page}")
        c.restoreState()
    doc.build(build(), onFirstPage=on_page, onLaterPages=on_page)
    print(f"Wrote {pdf_path}")


if __name__ == "__main__":
    main()
