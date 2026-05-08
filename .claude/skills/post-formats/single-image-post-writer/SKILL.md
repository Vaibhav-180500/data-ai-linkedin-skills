---
name: single-image-post-writer
description: Create a single image post, stat post, one-slide visual, tool verdict image, make a LinkedIn image, generate a post image. Calls data-insight-post-writer for copy, generates a hero image via Recraft, autofills the Canva template, exports PNG to outputs/single-image/.
allowed-tools: Read, mcp__claude_ai_Canva__generate-design, mcp__claude_ai_Canva__export-design, mcp__recraft-mcp__generate_image
---

## Instructions

Read before starting:
- `templates/brand-config.md` — §5.1 Single Image Post spec (1080×1080px, light/dark variants, typography rules)
- `references/voice-rules.md` — writing rules for headline and sub-line copy
- `references/algo-rules-2026.md` — §Format Performance: single image best for tool verdicts and stat callouts

Single image posts carry one idea. One headline, one sub-line, one stat (optional). If the content needs more than that, use carousel-post-writer instead.

**Step 0 always runs first:** invoke `data-insight-post-writer` to produce the post copy and confirm the format is correct for single image before proceeding.

## Steps

1. **Run data-insight-post-writer.** Get the full post draft. Confirm FORMAT is `single image`. If FORMAT is carousel or text-only, stop and redirect to the correct skill.

2. **Extract image copy from the post draft:**
   - **Headline** — the verdict or core finding in ≤ 8 words (Plus Jakarta Sans 800, 48–60px)
   - **Sub-line** — the specific condition or use case in ≤ 12 words (Inter 400, 17px)
   - **Stat** — one number to highlight in signal yellow (#E7EC0C), if one exists in the post body
   - **Variant** — light (default, #F7F6F1 background) or dark (#111118, for myth-busting or failure posts)

3. **Generate hero image via Recraft.** Use `mcp__recraft-mcp__generate_image` with the prompt from `prompt.md`. Pass: topic slug, variant (light/dark), any stat value. Style: no gradients, no stock photo aesthetics, data visualization or abstract geometric only.

4. **Autofill the Canva template.** Use `mcp__claude_ai_Canva__generate-design` with:
   - Headline text
   - Sub-line text
   - Stat value + label (if applicable)
   - Handle: `@VAIBHAV-KUMAR1805` (Barlow 600 ALL CAPS, bottom-left)
   - CTA block: `SAVE THIS` (Barlow 700 ALL CAPS, #E7EC0C fill, bottom-right)
   - Eyebrow: `AI FOR ANALYSTS` (Barlow 600 ALL CAPS, top-left)
   - Hero image from step 3 placed per §5.1 layout

5. **Export PNG.** Use `mcp__claude_ai_Canva__export-design` with:
   - Format: PNG
   - Dimensions: 1080×1080px
   - Output path: `outputs/single-image/single-image-{topic-slug}-{YYYY-MM-DD}.png`

6. **Confirm output.** Report the file path and copy the post draft + first comment from data-insight-post-writer output.

## Output format

```
FORMAT: Single image
FILE: outputs/single-image/single-image-{topic-slug}-{YYYY-MM-DD}.png
VARIANT: [light / dark]

IMAGE COPY USED:
  Headline:  [text]
  Sub-line:  [text]
  Stat:      [value + label, or none]

---POST COPY (from data-insight-post-writer)---
[full post draft]

---FIRST COMMENT---
[link line]
```

## Quality gate

Post copy quality gate runs inside `data-insight-post-writer` (domain-humanizer + post-auditor).
Visual output: confirm PNG exists at the declared path before reporting complete.
