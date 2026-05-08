# Animation Spec — animated-post-writer
# Authoritative technical reference for the swim lane diagram animation system.
# Source: brand-config.md §5.4 + FFmpeg rendering requirements.
# Do not deviate from any value in this document.
---

## Viewport

| Property | Value |
|---|---|
| Width | 1080px |
| Height | 1080px |
| Overflow | hidden |
| Background | #111118 |
| Background texture | Diamond grid SVG, fill #FFFFFF at 0.05 opacity, 20×20px tile |

---

## Layout

The canvas is divided vertically into equal-height swim lanes plus a fixed title bar at the bottom.

```
┌─────────────────────────────────────────┐
│  Lane 1                                 │  flex: 1
├─────────────────────────────────────────┤
│  Lane 2                                 │  flex: 1
├─────────────────────────────────────────┤
│  Lane 3 (optional)                      │  flex: 1
├─────────────────────────────────────────┤
│  Title bar (fixed, 88px)                │  position: absolute, bottom: 0
└─────────────────────────────────────────┘
```

**Body padding:** 48px top/left/right, 96px bottom (title bar clearance)
**Lane gap:** 20px between lanes

| Constraint | Rule |
|---|---|
| Min lanes | 1 |
| Max lanes | 3 |
| Max nodes per lane | 4 |
| Max total nodes | 8 |
| Min nodes per lane | 1 |

---

## Swim Lane

```css
background:    #1E1E2A
border:        1px solid #2A2A2A
border-radius: 8px
padding:       16px 20px
```

**Lane label:**
```css
font-family:    Barlow, sans-serif
font-weight:    600
font-size:      12px
letter-spacing: 0.12em
text-transform: uppercase
color:          #E7EC0C
margin-bottom:  4px
```

---

## Node Box

```css
background:    #0E0E0E
border:        1px solid #2A2A2A
border-radius: 4px
padding:       10px 14px
font-family:   Inter, sans-serif
font-weight:   600
font-size:     13px
color:         #CFCDC8
white-space:   nowrap
```

**Highlight state** (the key step — one node per diagram maximum):
```css
border-color:  #E7EC0C   /* replaces #2A2A2A */
```

Apply via class: `<div class="node highlight">`

---

## Connector

Connectors are SVG elements between nodes. They carry the animated dashed stroke.

```css
/* Container */
flex:       1
height:     2px
min-width:  24px
display:    flex
align-items: center

/* SVG line */
stroke:           #E7EC0C
stroke-width:     1.5
stroke-dasharray: 5 5
animation:        dash 1.4s linear infinite

/* SVG arrowhead */
fill: #E7EC0C

@keyframes dash {
  to { stroke-dashoffset: -20; }
}
```

**Critical values — do not change:**
| Value | Rationale |
|---|---|
| `stroke-dasharray: 5 5` | 5px dash, 5px gap — visible at 1080px at 30fps |
| `stroke-dashoffset: -20` | Full dash cycle = dasharray × 2 = 20; negative = left-to-right flow |
| `1.4s linear infinite` | Completes ~3.5 cycles per 5s loop; smooth, not jittery |
| `stroke-width: 1.5` | Crisp at 1080px without looking thick |

---

## Icon Circle

Used when a lane contains a process start point or tool icon rather than a text node.

```css
width:         36px
height:        36px
border-radius: 9999px
background:    #E7EC0C
display:       flex
align-items:   center
justify-content: center
flex-shrink:   0
font-size:     16px
color:         #0E0E0E
```

Use a single emoji or Unicode symbol. No SVG icons — emoji renders consistently across platforms at this size.

---

## Title Bar

Fixed overlay at the bottom of the canvas. Always present.

```css
position:   absolute
bottom:     0
left:       0
right:      0
height:     88px
background: rgba(10, 10, 16, 0.85)
display:    flex
flex-direction: column
justify-content: center
padding:    0 48px
gap:        4px
```

**Title (condensed hook):**
```css
font-family: Plus Jakarta Sans, sans-serif
font-weight: 800
font-size:   20px
color:       #FFFFFF
line-height: 1.2
```
Max ≤ 8 words. Must be legible at 20px — cut from the hook, not paraphrased.

**Subtitle (topic descriptor):**
```css
font-family: Inter, sans-serif
font-weight: 400
font-size:   13px
color:       #6B6B65
```
Tool stack or context. e.g. `BigQuery → dbt → Looker`

**Handle:**
```css
position:    absolute
right:       48px
bottom:      20px
font-family: Barlow, sans-serif
font-weight: 600
font-size:   11px
text-transform: uppercase
letter-spacing: 0.08em
color:       #6B6B65
```
Always: `@VAIBHAV-KUMAR1805`

---

## Loop Duration and Frame Rate

| Property | Value |
|---|---|
| Loop duration | 5 seconds |
| Frame rate | 30fps |
| Total frames | 150 |
| Animation cycles (connector) | ~3.5 at 1.4s per cycle |
| File format | MP4 (H.264) |

The HTML animation loops infinitely via CSS. `html_to_mp4.js` captures exactly 5 seconds (150 frames at 30fps) and encodes to MP4. The loop is seamless because `stroke-dashoffset: -20` completes in 1.4s and CSS `infinite` restarts with no gap.

---

## FFmpeg Output Spec

`html_to_mp4.js` calls FFmpeg internally. Expected output parameters:

```
Codec:      libx264
CRF:        18  (high quality, LinkedIn-compatible)
Preset:     slow
Pixel fmt:  yuv420p  (required for LinkedIn video upload)
Resolution: 1080×1080
Duration:   5.0s
FPS:        30
Audio:      none (silent — 80% of LinkedIn video watched without sound)
```

Final file size target: under 15MB. If over, increase CRF to 22.

---

## File Paths

| Stage | Path |
|---|---|
| HTML source | `outputs/animated/raw/animated-{topic-slug}-{YYYY-MM-DD}.html` |
| Raw MP4 (pre-Canva) | `outputs/animated/raw/animated-{topic-slug}-{YYYY-MM-DD}.mp4` |
| Final MP4 (post-Canva) | `outputs/animated/final/animated-{topic-slug}-{YYYY-MM-DD}.mp4` |

---

## What to Reject

Regenerate the HTML if any of the following appear in the output:

| Issue | Fix |
|---|---|
| Connector animation direction is right-to-left | Change `stroke-dashoffset` to `-20` (negative) |
| Nodes overflow lane boundaries | Reduce label length or node count |
| Title bar text is cut off | Trim title to ≤ 8 words; trim subtitle to ≤ 6 words |
| Background is plain black with no texture | Re-add diamond grid SVG background-image |
| Any color not in the brand palette | Replace with nearest brand color |
| More than one highlight node | Remove `.highlight` class from all but one node |
