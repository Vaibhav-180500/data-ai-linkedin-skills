# Recraft Prompt Templates — single-image-post-writer
# Pass one of these to mcp__recraft-mcp__generate_image based on variant and topic type.
# Replace [BRACKETED] slots with values from the post draft before calling Recraft.
# Never use stock photo aesthetics, photography, people, or gradients.
---

## How to Use

1. Select the base template (light or dark) based on the variant chosen in SKILL.md step 2.
2. Select the topic modifier based on the post's pillar and topic type.
3. Combine base + modifier into a single prompt string.
4. Pass to `mcp__recraft-mcp__generate_image` with style: `vector_illustration`.

---

## Base Templates

### Light variant (default)
Use for: tool comparisons, prompt walkthroughs, project breakdowns on a neutral background.

```
Flat vector graphic, 1080x1080px, warm off-white background (#F7F6F1), subtle diamond grid
texture overlay at low opacity. Abstract data visualization motif — [TOPIC MODIFIER].
Monochromatic palette: deep charcoal (#0E0E0E) lines and shapes, warm gray (#CFCDC8) secondary
elements. One accent element in sulfur yellow (#E7EC0C) at center-right or lower third.
No gradients. No photography. No human figures. No logos. Clean geometric composition with
deliberate negative space in the upper half for text overlay. Technical, precise, analytical aesthetic.
```

### Dark variant
Use for: myth-busting posts, failure reveals, contrarian takes, tool failure modes.

```
Flat vector graphic, 1080x1080px, deep navy-black background (#111118), subtle diamond grid
texture overlay at very low opacity. Abstract data visualization motif — [TOPIC MODIFIER].
Palette: white (#FFFFFF) primary lines, muted blue-gray (#CFCDC8) secondary elements.
One accent element in sulfur yellow (#E7EC0C) used sparingly — single node, connector, or
geometric highlight. No gradients. No photography. No human figures. No logos. High contrast,
deliberate composition with negative space in upper half for text overlay. Dark-mode data
engineering aesthetic — precise, structured, zero decoration.
```

---

## Topic Modifiers

Append one modifier to the base template. Pick the closest match to the post topic.

| Topic type | Modifier |
|---|---|
| Tool comparison / verdict | `two geometric shapes connected by a directed line, suggesting comparison or decision flow` |
| SQL / query generation | `abstract grid of rows and columns, some cells highlighted, suggesting query selection` |
| Pipeline / data flow | `horizontal flow diagram with 3–4 nodes connected by arrows, left to right` |
| dbt / data modeling | `layered rectangular blocks stacked at slight offset, suggesting model dependency` |
| Prompt engineering | `speech bubble outline containing geometric text-block placeholder shapes` |
| Dashboard / visualization | `minimal bar chart or line chart silhouette, no axis labels, pure geometric form` |
| AI model / LLM | `concentric circles or radial node graph, suggesting neural connectivity without cliché brain imagery` |
| Error / failure mode | `broken or incomplete geometric chain — one connector missing or misaligned` |
| Time savings / efficiency | `two horizontal bars of very different lengths, labeled with geometric placeholders` |
| Architecture decision | `branching path — one route highlighted, one faded — suggesting a choice made` |

---

## Full Prompt Examples

### Example 1 — Tool comparison, light variant
```
Flat vector graphic, 1080x1080px, warm off-white background (#F7F6F1), subtle diamond grid
texture overlay at low opacity. Abstract data visualization motif — two geometric shapes
connected by a directed line, suggesting comparison or decision flow. Monochromatic palette:
deep charcoal (#0E0E0E) lines and shapes, warm gray (#CFCDC8) secondary elements. One accent
element in sulfur yellow (#E7EC0C) at center-right. No gradients. No photography. No human
figures. No logos. Clean geometric composition with deliberate negative space in the upper half
for text overlay. Technical, precise, analytical aesthetic.
```

### Example 2 — Pipeline failure, dark variant
```
Flat vector graphic, 1080x1080px, deep navy-black background (#111118), subtle diamond grid
texture overlay at very low opacity. Abstract data visualization motif — broken or incomplete
geometric chain — one connector missing or misaligned. Palette: white (#FFFFFF) primary lines,
muted blue-gray (#CFCDC8) secondary elements. One accent element in sulfur yellow (#E7EC0C)
at the broken connector point. No gradients. No photography. No human figures. No logos.
High contrast, deliberate composition with negative space in upper half for text overlay.
Dark-mode data engineering aesthetic — precise, structured, zero decoration.
```

---

## Output Spec

- **Style parameter:** `vector_illustration`
- **Dimensions:** 1080×1080px
- **File format:** PNG
- **Filename:** `single-image-{topic-slug}-{YYYY-MM-DD}.png`
- **Save to:** `outputs/single-image/`

## What to Reject

If Recraft returns an image with any of the following, regenerate with a clearer prompt:
- Photographic or realistic style
- Human figures or faces
- Color gradients or glows
- Blue, green, or orange as a primary color (not in brand palette)
- Logos or recognizable brand marks
- Text rendered inside the image (text goes in Canva, not the Recraft asset)
