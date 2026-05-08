---
name: carousel-post-writer
description: Create a carousel, make slides, swipe post, multi-slide post, prompt walkthrough carousel, tool comparison carousel, build a carousel. Calls data-insight-post-writer for copy, maps content to a 6-slide structure, autofills the Canva template, exports PDF to outputs/carousel/.
allowed-tools: Read, mcp__claude_ai_Canva__generate-design, mcp__claude_ai_Canva__export-design
---

## Instructions

Read before starting:
- `templates/brand-config.md` — §5.2 Carousel Slides spec (1080×1080px, cover + content + CTA slides)
- `references/voice-rules.md` — max 3 bullets per slide, active voice, no banned vocabulary
- `references/algo-rules-2026.md` — §Format Performance: 5–7 slides optimal; completion drops after slide 6; slides 1–3 carry 70% of dwell signal

**Optimal slide count: 6.** Structure: 1 cover + 4 content slides + 1 CTA. Never exceed 7 slides. Never go below 5.

**Step 0 always runs first:** invoke `data-insight-post-writer` to get the post copy and confirm FORMAT is `carousel`. If FORMAT is text-only or single image, stop and redirect.

## Steps

1. **Run data-insight-post-writer.** Confirm FORMAT is `carousel`. Extract the hook, post body, and closing question.

2. **Map content to 6 slides.** Distribute the post body across this structure:

   | Slide | Role | Brand spec |
   |---|---|---|
   | 1 — Cover | Hook statement | Two-tone headline (§5.2 cover): primary #FFFFFF + secondary #A8A8A0, same font and size |
   | 2 — Context | Why this matters / the problem | One headline + max 3 bullets or 2 short paragraphs |
   | 3 — Core insight | The main finding or technique | One headline + max 3 bullets; key stat in #E7EC0C if one exists |
   | 4 — Detail / proof | Supporting evidence or step-by-step | One headline + max 3 bullets; code block if showing a prompt |
   | 5 — Takeaway | What to do with this / the verdict | One headline + 1–3 bullets; bold lead-ins (Inter 700 #FFFFFF + regular #CFCDC8) |
   | 6 — CTA | Follow + closing question | "Follow for more." + sub-line + #E7EC0C CTA block "FOLLOW @VAIBHAV-KUMAR1805" |

3. **Write per-slide copy.** For each slide 1–5:
   - Headline: Plus Jakarta Sans 800, one insight, max 1 line
   - Body: Inter 400, max 3 bullets OR 2 short paragraphs
   - Slide number: Barlow 11px ALL CAPS top-left (e.g. "02")
   - Eyebrow: "AI FOR ANALYSTS" Barlow 11px ALL CAPS top-right
   - Place the closing question from data-insight-post-writer on slide 5, before the CTA

4. **Dwell-time check.** Slides 1–3 carry 70% of the dwell signal. Verify:
   - Slide 1 hook delivers the insight, not a tease
   - Slide 2 gives enough context to pull the reader to slide 3
   - Slide 3 contains the highest-value content (stat, prompt, or key finding)

5. **Autofill the Canva template.** Use `mcp__claude_ai_Canva__generate-design` with per-slide copy, brand colors, and typography from §5.2. Pass slide deck as a single design with 6 pages.

6. **Export PDF.** Use `mcp__claude_ai_Canva__export-design` with:
   - Format: PDF
   - Dimensions: 1080×1080px per page
   - Output path: `outputs/carousel/carousel-{topic-slug}-{YYYY-MM-DD}.pdf`

7. **Confirm output.** Report file path and copy the LinkedIn post text + first comment.

## Output format

```
FORMAT: Carousel (6 slides)
FILE: outputs/carousel/carousel-{topic-slug}-{YYYY-MM-DD}.pdf

SLIDE MAP:
  Slide 1 (Cover):    [headline — two-tone]
  Slide 2 (Context):  [headline] + [bullet count]
  Slide 3 (Insight):  [headline] + [stat if any]
  Slide 4 (Detail):   [headline] + [prompt block: yes/no]
  Slide 5 (Takeaway): [headline] + [closing question]
  Slide 6 (CTA):      FOLLOW @VAIBHAV-KUMAR1805

---POST COPY (LinkedIn caption — from data-insight-post-writer)---
[full post draft]

---FIRST COMMENT---
[link line]
```

## Quality gate

Post copy quality gate runs inside `data-insight-post-writer` (domain-humanizer + post-auditor).
Visual output: confirm PDF exists at the declared path before reporting complete.
Slide count: FAIL if < 5 or > 7 slides.
