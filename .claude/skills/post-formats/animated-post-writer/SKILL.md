---
name: animated-post-writer
description: Create an animated post, video post, motion diagram, animated pipeline diagram, MP4 post, swimming lane animation, data flow video, diagram animation. Calls data-insight-post-writer for copy, generates an HTML/CSS swim lane diagram, renders to MP4 via html_to_mp4.js, adds branded frame via Canva, outputs to outputs/animated/final/.
allowed-tools: Read, Bash, mcp__claude_ai_Canva__generate-design, mcp__claude_ai_Canva__export-design, mcp__claude_ai_Canva__upload-asset-from-url
---

## Instructions

Read before starting:
- `templates/brand-config.md` — §5.4 Animated Diagram Post spec (swim lane, node, connector, icon, title bar)
- `.claude/skills/post-formats/animated-post-writer/animation-spec.md` — CSS animation rules, viewport, FFmpeg spec
- `references/algo-rules-2026.md` — §Format Performance: native video = 1.6–2.0x reach; requires subtitles (80% watched without sound)

Animated posts show a process, pipeline, or data flow — not a static statistic. If the content is a single insight with no flow or sequence, redirect to single-image-post-writer.

**Step 0 always runs first:** invoke `data-insight-post-writer` to get the post copy and confirm FORMAT is `animated`. If FORMAT is anything else, stop and redirect.

## Steps

1. **Run data-insight-post-writer.** Extract the hook, post body, and closing question.

2. **Map the diagram.** Identify the flow or process from the post content:
   - How many swim lanes? (max 3 — see animation-spec.md §Layout)
   - How many nodes per lane? (max 4 per lane, 8 total)
   - What are the connectors? (directed arrows between nodes showing sequence or data flow)
   - What node (if any) gets the highlight state (#E7EC0C border) to show the key step?

   If the content has no clear sequence or flow, redirect to carousel-post-writer.

3. **Generate the HTML/CSS diagram.** Write a self-contained HTML file following animation-spec.md exactly:
   - Viewport: 1080×1080px
   - Background: #111118 + diamond grid texture
   - Swim lanes, node boxes, connectors, icons per §5.4 brand-config.md
   - Animated connectors: `stroke-dashoffset` on #E7EC0C dashed stroke
   - Title bar: post hook condensed to ≤ 8 words, handle "@VAIBHAV-KUMAR1805"
   - Loop: 5 seconds at 30fps
   - Save to: `outputs/animated/raw/animated-{topic-slug}-{YYYY-MM-DD}.html`

4. **Render to MP4.** Run:
   ```
   node lib/html_to_mp4.js \
     --input outputs/animated/raw/animated-{topic-slug}-{YYYY-MM-DD}.html \
     --output outputs/animated/raw/animated-{topic-slug}-{YYYY-MM-DD}.mp4 \
     --width 1080 --height 1080 --fps 30 --duration 5
   ```

5. **Upload raw MP4 to Canva.** Use `mcp__claude_ai_Canva__upload-asset-from-url` with the local MP4 path to get a Canva asset ID.

6. **Add branded frame.** Use `mcp__claude_ai_Canva__generate-design` to create a 1080×1080px composition:
   - Embed the uploaded MP4 asset as the main layer
   - Overlay the title bar (from animation-spec.md §Title Bar) as a bottom strip
   - Add the #E7EC0C "SAVE THIS" CTA block bottom-right, same spec as single-image light variant

7. **Export final MP4.** Use `mcp__claude_ai_Canva__export-design` with:
   - Format: MP4
   - Dimensions: 1080×1080px
   - Output path: `outputs/animated/final/animated-{topic-slug}-{YYYY-MM-DD}.mp4`

8. **Upload asset for LinkedIn.** Run:
   ```
   python lib/upload_asset.py \
     --file outputs/animated/final/animated-{topic-slug}-{YYYY-MM-DD}.mp4 \
     --type video
   ```

9. **Confirm output.** Report file path and copy post draft + first comment.

## Output format

```
FORMAT: Animated (MP4, 5s loop, 30fps)
FILE: outputs/animated/final/animated-{topic-slug}-{YYYY-MM-DD}.mp4

DIAGRAM MAP:
  Lanes:    [n] — [lane labels]
  Nodes:    [total count] — [list node labels]
  Highlight: [node that gets #E7EC0C border treatment]
  Title bar: [condensed hook ≤8 words]

PIPELINE:
  HTML → [outputs/animated/raw/...html]
  MP4  → [outputs/animated/raw/...mp4]
  Canva → branded frame applied
  Final → [outputs/animated/final/...mp4]
  Upload → [DONE / FAILED]

---POST COPY (LinkedIn caption — from data-insight-post-writer)---
[full post draft]

---FIRST COMMENT---
[link line]
```

## Quality gate

Post copy quality gate runs inside `data-insight-post-writer` (domain-humanizer + post-auditor).
Visual output: confirm final MP4 exists at declared path before reporting complete.
Diagram gate: FAIL if > 3 lanes or > 8 total nodes — simplify the diagram, not the post.
