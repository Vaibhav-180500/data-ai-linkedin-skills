---
name: pdf-post-writer
description: Create a PDF post, long-form guide, downloadable, in-depth breakdown, prompt library, reference document, cheat sheet. Calls data-insight-post-writer for the core insight, pulls source content from Notion, builds an 8–12 page structured PDF via Canva, exports to outputs/pdf/.
allowed-tools: Read, mcp__claude_ai_Canva__generate-design, mcp__claude_ai_Canva__export-design, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-search
---

## Instructions

Read before starting:
- `templates/brand-config.md` — §5.3 PDF Post spec (1080×1350px, light mode, cover + content + CTA pages)
- `references/voice-rules.md` — writing rules; PDF body uses feature list style (→ lead-ins), not bullets
- `references/algo-rules-2026.md` — §Format Performance: document/PDF = 1.8–2.2x reach multiplier; completion drops sharply after 8 pages

**Page range: 8–12 pages.** Target 8–10. Never exceed 12.

**Step 0 always runs first:** invoke `data-insight-post-writer` to get the post copy and confirm FORMAT is `PDF`. If FORMAT is carousel, redirect. If FORMAT is text-only, ask whether a PDF is appropriate for this content.

## Steps

1. **Run data-insight-post-writer.** Extract the core insight, hook, post body, and closing question.

2. **Pull Notion source (if available).** Use `mcp__claude_ai_Notion__notion-search` to find relevant Notion pages for this topic. If found, fetch with `mcp__claude_ai_Notion__notion-fetch` to pull structured content — prompts, tables, step-by-step notes. If no Notion source exists, proceed from the post body alone and ask for additional depth if needed.

3. **Map content to pages.** Distribute across this structure:

   | Page | Role | Notes |
   |---|---|---|
   | 1 — Cover | Title + author + date | §5.3 cover spec — warm off-white (#F7F6F1) |
   | 2 — TOC | Table of contents | List page titles with page numbers; Inter 400 15px |
   | 3–[N-1] — Content | One section per page | 1–3 content pages per major topic; max 3 → items per page |
   | Last — CTA | Follow + closing question | Signal yellow CTA block; link to portfolio or newsletter |

   Content page limit: **pages 3–(N-1) must not exceed 8 content pages.** If content requires more, condense or split into two separate PDFs.

4. **Write per-page copy.** For each content page:
   - **Eyebrow** — section label in Barlow 12px ALL CAPS (e.g. "PROMPT TEMPLATE", "USE CASE", "KEY FINDING")
   - **Heading** — one topic, Plus Jakarta Sans 800 32–36px
   - **Body** — Inter 400 15px; use feature list style (→ lead-in, not bullets); max 4 items per page
   - **Code blocks** — JetBrains Mono 13px on #1E1E2A panel, 4px radius (for prompts)
   - **Alternate page backgrounds** — alternate between #FFFFFF and #F2F1EE across content pages

5. **Autofill the Canva template.** Use `mcp__claude_ai_Canva__generate-design` with:
   - Full page map (all pages as a single multi-page design)
   - Cover: #F7F6F1, title, subtitle, author block, date per §5.3
   - Content pages: #FFFFFF or #F2F1EE alternating, 3px #E7EC0C left border, eyebrow, heading, body
   - CTA page: signal yellow CTA block, portfolio URL, closing question, handle

6. **Export PDF.** Use `mcp__claude_ai_Canva__export-design` with:
   - Format: PDF
   - Dimensions: 1080×1350px per page
   - Output path: `outputs/pdf/pdf-{topic-slug}-{YYYY-MM-DD}.pdf`

7. **Write the LinkedIn post caption.** This is separate from the PDF body — use the draft from data-insight-post-writer. The PDF download link goes in the first comment.

8. **Run quality gate.**

## Output format

```
FORMAT: PDF ([n] pages)
FILE: outputs/pdf/pdf-{topic-slug}-{YYYY-MM-DD}.pdf

PAGE MAP:
  Page 1  (Cover):   [title]
  Page 2  (TOC):     [section list]
  Page 3  ([label]): [heading]
  ...
  Page N  (CTA):     FOLLOW + closing question

---POST COPY (LinkedIn caption)---
[from data-insight-post-writer]

---FIRST COMMENT---
Full PDF: [portfolio URL or direct link]
[one sentence: what the PDF contains]
```

## Quality gate

Post copy quality gate runs inside `data-insight-post-writer` (domain-humanizer + post-auditor).
Visual output: confirm PDF exists at declared path before reporting complete.
Page count: FAIL if < 8 or > 12 pages.
