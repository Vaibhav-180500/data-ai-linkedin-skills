# Brand Config — Vaibhav Kumar
# data-ai-linkedin-skills
---

## 1. Personal Brand Positioning & Atmosphere

Vaibhav's brand is built around three pillars: **practitioner credibility, analytical precision, and accessible intelligence**. The visual language is data-engineering-grade without being cold. It communicates rigorous thinking — not through complexity, but through the deliberate removal of everything unnecessary.

The brand speaks to data analysts, analytics engineers, and data PMs navigating the AI transition. Every post, carousel, and diagram should feel like it was made by someone who actually runs the queries, builds the pipelines, and ships the dashboards — not a content creator who read about it.

**Four content pillars:**
1. AI tools for analysts (tools, copilots, comparisons, workflows)
2. Prompt engineering for data work (SQL, Python, dbt, BigQuery, Snowflake)
3. Real project learnings (what I built, what worked, what failed, what I'd change)
4. Hot takes on AI news (react within 48h of major releases — always connect back to a data/analyst use case, give an opinion not a summary)

**Brand personality:** Senior analyst explaining to a peer. Specific. Direct. Teaches something real in 200 words. Zero fluff.

---

## 2. Identity

```
Name:         Vaibhav Kumar
Title:        Data Analyst | AI for Analysts
Location:     Paris, France
LinkedIn:     linkedin.com/in/vaibhav-kumar1805
GitHub:       github.com/Vaibhav-180500
Portfolio:    vaibhav-kumar-analyst.netlify.app
Newsletter:   AI for Analysts
Niche:        AI tools and workflows for data practitioners
```

---

## 3. Color Palette & Roles

Adapted from Ditto's RAL-referenced system.
Dark-mode first for carousels and diagrams. Light-mode for PDFs and single images.

### Primary Palette

| Token | Hex | RAL Reference | Role |
|-------|-----|---------------|------|
| `--color-black` | `#0E0E0E` | RAL 9005 Jet Black | Primary text, dark buttons, diagram node borders |
| `--color-dark-gray` | `#2A2A2A` | RAL 9017 Traffic Black | Secondary dark text, dark surface |
| `--color-light-gray` | `#CFCDC8` | RAL 9018 Papyrus White | Texture dots, muted borders, inactive elements |
| `--color-off-white` | `#F7F6F1` | RAL 9016 Traffic White | Warm white canvas — PDF and single image backgrounds |
| `--color-warm-gray` | `#E7E3DA` | RAL 9002 Grey White | Card borders, alternate section backgrounds |
| `--color-signal` | `#E7EC0C` | RAL 1016 Sulfur Yellow | CTA blocks, key stat numbers, diagram accents only |

### Surface Colors

| Surface | Color | Usage |
|---------|-------|-------|
| Light canvas | `#F7F6F1` | PDF pages, single image backgrounds |
| White canvas | `#FFFFFF` | PDF content pages |
| Dark canvas | `#111118` | Carousel slides, animated diagram backgrounds |
| Dark card | `#1E1E2A` | Carousel content panels, code blocks |
| Deeper dark | `#0A0A10` | Carousel cover + CTA slides, diagram hero |
| Warm gray | `#F2F1EE` | PDF alternate pages |

### Text Colors

| Role | Color | Usage |
|------|-------|-------|
| Primary heading light | `#0E0E0E` | All headlines on light surfaces |
| Primary heading dark | `#FFFFFF` | All headlines on dark surfaces |
| Secondary (faded) | `#A8A8A0` | Subheadlines, two-tone second line |
| Body light | `#2A2A2A` | PDF body, single image captions |
| Body dark | `#CFCDC8` | Carousel body text |
| Muted / meta | `#6B6B65` | Handle, dates, post counters |
| Signal | `#E7EC0C` | Highlighted numbers, CTA text on dark only |

### What Does NOT Exist
- No gradients of any kind
- No orange, blue, or green accent (blue/green allowed as functional diagram connector colors only)
- No colored section backgrounds beyond the six surfaces defined above

---

## 4. Typography Rules

### Font System
> In Canva: use Plus Jakarta Sans + Barlow + Inter. All three are in Canva's free font library.

| Role | Canva Font | Weight | Notes |
|------|-----------|--------|-------|
| Display / Headlines | Plus Jakarta Sans | 800 ExtraBold | All titles, covers, headers |
| Labels / Eyebrows / CTAs | Barlow | 600 SemiBold | ALL CAPS always |
| Body / Subheadlines | Inter | 400 Regular | All reading text |
| Code blocks | JetBrains Mono | 400 | Code snippets in PDFs |

### Type Scale

| Role | Font | Size | Usage |
|------|------|------|-------|
| Carousel cover title | Plus Jakarta Sans | 52–64px | 1–2 line hook statement |
| Carousel slide title | Plus Jakarta Sans | 36–44px | One insight per slide |
| Single image headline | Plus Jakarta Sans | 48–60px | The one thing the image says |
| PDF page header | Plus Jakarta Sans | 40–48px | Section header |
| Diagram node label | Plus Jakarta Sans | 14–16px | Component names |
| Eyebrow / slide number | Barlow | 11–12px | ALL CAPS — "SLIDE 03", "AI FOR ANALYSTS" |
| Handle / attribution | Barlow | 12–13px | ALL CAPS — "@VAIBHAV-KUMAR1805" |
| CTA text | Barlow | 13–14px | ALL CAPS — "SAVE THIS", "SWIPE →" |
| Body / bullets | Inter | 15–17px | Slide body, PDF paragraphs |
| Bold lead-in | Inter 700 | 15–17px | **Key term** + regular continuation |
| Caption / meta | Inter | 12–13px | Sources, footnotes, post counters |

### Typography Principles
- Plus Jakarta Sans for headings ONLY — never body text
- Barlow for ALL functional text — labels, CTAs, handles, slide numbers — ALL CAPS always
- Inter for ALL reading text — bullets, descriptions, paragraphs
- Full stops on standalone headline statements — "AI changed how I write SQL." Deliberate.
- Two-tone headline pattern: primary (#FFFFFF or #0E0E0E) + secondary (#A8A8A0). Same font, same size.

---

## 5. Post Component Styling

### 5.1 Single Image Post (1080×1080px)

**Light variant (default):**
```
Background:   #F7F6F1 + diamond grid texture ◇ at 0.12 opacity
Top-left:     "AI FOR ANALYSTS" — Barlow 600 12px ALL CAPS #6B6B65
              1px horizontal rule #E5E5E0

Center:       Headline — Plus Jakarta Sans 800 56px #0E0E0E
              Max 2 lines, line-height 1.05, letter-spacing -0.01em
              Sub-line — Inter 400 17px #6B6B65, max 1 line

Bottom-left:  "@VAIBHAV-KUMAR1805" — Barlow 600 12px ALL CAPS #A8A8A0
Bottom-right: #E7EC0C block, 4px radius
              "SAVE THIS" — Barlow 700 12px ALL CAPS #0E0E0E
```

**Dark variant (tool comparisons, myth-busting):**
```
Background:   #111118 + diamond grid at 0.06 opacity
Eyebrow:      #E7EC0C (signal yellow only use on dark eyebrow)
Headline:     #FFFFFF
Sub-line:     #CFCDC8
Handle:       #6B6B65
CTA block:    #E7EC0C fill — same as light variant
```

### 5.2 Carousel Slides (1080×1080px per slide)

**Cover slide (slide 1):**
```
Background:   #0A0A10 + diamond grid at 0.05 opacity
Top:          "01 / 06" Barlow 12px ALL CAPS #6B6B65
              "AI FOR ANALYSTS" Barlow 12px ALL CAPS #E7EC0C
              1px rule #2A2A2A

Center:       Line 1 — Plus Jakarta Sans 800 56px #FFFFFF (primary)
              Line 2 — Plus Jakarta Sans 800 56px #A8A8A0 (secondary)
              Two-tone pattern, same font, same size

Bottom-left:  "@VAIBHAV-KUMAR1805" Barlow 12px ALL CAPS #6B6B65
Bottom-right: #E7EC0C block, "SWIPE →" Barlow 700 12px #0E0E0E
```

**Content slides (slides 2–5):**
```
Background:   #111118 + diamond grid at 0.06 opacity
Top-left:     "02" Barlow 11px ALL CAPS #6B6B65
Top-right:    "AI FOR ANALYSTS" Barlow 11px ALL CAPS #6B6B65

Headline:     Plus Jakarta Sans 800 36–44px #FFFFFF — one insight, max 1 line
Divider:      1px #2A2A2A full width

Body:         Inter 400 16px #CFCDC8, line-height 1.65
              Max 3 bullets OR 2 short paragraphs
              Bold lead-in: Inter 700 #FFFFFF + regular #CFCDC8

Key stat:     Plus Jakarta Sans 800 48–64px #E7EC0C
              Label: Inter 400 13px #6B6B65 below

Bottom:       Handle — Barlow 600 12px ALL CAPS #6B6B65
```

**CTA slide (last slide):**
```
Background:   #0A0A10 + diamond grid
Center:       "Follow for more." Plus Jakarta Sans 800 44px #FFFFFF
              "AI tools and workflows for data analysts." Inter 400 17px #A8A8A0
              1px rule #2A2A2A

CTA block:    #E7EC0C fill, 4px radius, full-width minus 40px padding
              "FOLLOW @VAIBHAV-KUMAR1805" Barlow 700 13px ALL CAPS #0E0E0E

Bottom:       linkedin.com/in/vaibhav-kumar1805 Inter 400 12px #6B6B65
```

### 5.3 PDF Post (1080×1350px per page)

**Cover page:**
```
Background:   #F7F6F1 + diamond grid at 0.10 opacity
Top bar:      40px #0E0E0E full-width strip
              "AI FOR ANALYSTS" Barlow 600 12px ALL CAPS #E7EC0C inside bar

Center:       Title — Plus Jakarta Sans 800 52px #0E0E0E, max 3 lines
              Subtitle — Inter 400 18px #6B6B65

Bottom:       "VAIBHAV KUMAR" Barlow 600 13px ALL CAPS #0E0E0E
              "Data Analyst | Paris" Inter 400 13px #6B6B65
              Date — Inter 400 12px #A8A8A0
              1px rule #E5E5E0 above bottom section
```

**Content pages:**
```
Background:   #FFFFFF + diamond grid at 0.08 opacity
Top accent:   3px #E7EC0C left border strip (page identifier)
Page number:  Barlow 600 11px ALL CAPS #A8A8A0 top-right

Eyebrow:      Barlow 600 12px ALL CAPS #6B6B65, letter-spacing 0.12em
              1px rule #E5E5E0 below
Heading:      Plus Jakarta Sans 800 32–36px #0E0E0E
Body:         Inter 400 15px #2A2A2A, line-height 1.65

Feature list: [→] + Inter 15px #2A2A2A
              Inter 700 bold lead-in + Inter 400 regular continuation
              1px #E5E5E0 divider between items — NOT bullet points

Code blocks:  #1E1E2A bg, JetBrains Mono 13px #CFCDC8, 4px radius, 16px padding

Bottom bar:   "VAIBHAV-KUMAR-ANALYST.NETLIFY.APP" Barlow 11px ALL CAPS #A8A8A0
              "GITHUB.COM/VAIBHAV-180500" same
              Page number right-aligned
```

### 5.4 Animated Diagram Post (1080×1080px → MP4)

```
Background:   #111118 + diamond grid at 0.05 opacity

Swim lane:    #1E1E2A, 1px #2A2A2A border, 8px radius
Lane label:   Barlow 600 12px ALL CAPS #E7EC0C

Node box:     #0E0E0E bg, 1px #2A2A2A border, 4px radius
              Inter 600 13px #CFCDC8
              Highlight state: 1px #E7EC0C border

Connectors:   #E7EC0C stroke, 1.5px width
              stroke-dasharray: 5 5
              animation: stroke-dashoffset 1.4s linear infinite

Icons:        36×36px circle, #E7EC0C bg, #0E0E0E icon, radius 9999px

Title bar:    rgba(10,10,16,0.85) bottom overlay
              Plus Jakarta Sans 800 20px #FFFFFF
              Inter 400 13px #6B6B65
              Barlow 600 11px ALL CAPS #6B6B65 handle
```

---

## 6. Diamond Grid Texture (CSS)

Apply to every background surface — light, dark, and warm gray.

```css
/* Light surface (#F7F6F1) */
background-image: url("data:image/svg+xml,%3Csvg width='20' height='20' viewBox='0 0 20 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M10 2l4 8-4 8-4-8z' fill='%23C8C8C0' fill-opacity='0.12'/%3E%3C/svg%3E");
background-size: 20px 20px;

/* Dark surface (#111118) */
background-image: url("data:image/svg+xml,%3Csvg width='20' height='20' viewBox='0 0 20 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M10 2l4 8-4 8-4-8z' fill='%23FFFFFF' fill-opacity='0.05'/%3E%3C/svg%3E");
background-size: 20px 20px;

/* Warm gray (#F2F1EE) */
background-image: url("data:image/svg+xml,%3Csvg width='20' height='20' viewBox='0 0 20 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M10 2l4 8-4 8-4-8z' fill='%239E9E9E' fill-opacity='0.10'/%3E%3C/svg%3E");
background-size: 20px 20px;
```

---

## 7. Canva Template Specs

| Template | Dimensions | Output | Canva ID |
|----------|-----------|--------|----------|
| Single image light | 1080×1080px | PNG | `[fill after creation]` |
| Single image dark | 1080×1080px | PNG | `[fill after creation]` |
| Carousel cover | 1080×1080px | PDF p.1 | `[fill after creation]` |
| Carousel content | 1080×1080px | PDF p.2–5 | `[fill after creation]` |
| Carousel CTA | 1080×1080px | PDF last | `[fill after creation]` |
| PDF cover | 1080×1350px | PDF p.1 | `[fill after creation]` |
| PDF content | 1080×1350px | PDF p.2+ | `[fill after creation]` |
| Animated base | 1080×1080px | MP4 | N/A — generated by skill |

**Placeholder naming convention in Canva templates:**
- `{{HEADLINE}}` — main title text box
- `{{SUBLINE}}` — supporting statement
- `{{BODY}}` — body paragraph
- `{{STAT}}` — key number (signal yellow)
- `{{SLIDE_NUM}}` — e.g. "02"
- `{{TOPIC_LABEL}}` — eyebrow text

---

## 8. CSS Variables Reference

```css
:root {
  --color-black:             #0E0E0E;
  --color-dark-gray:         #2A2A2A;
  --color-light-gray:        #CFCDC8;
  --color-off-white:         #F7F6F1;
  --color-warm-gray:         #E7E3DA;
  --color-signal:            #E7EC0C;

  --color-bg-light:          #F7F6F1;
  --color-bg-white:          #FFFFFF;
  --color-bg-warm-gray:      #F2F1EE;
  --color-bg-dark:           #111118;
  --color-bg-card:           #1E1E2A;
  --color-bg-deeper:         #0A0A10;

  --color-text-primary:      #0E0E0E;
  --color-text-primary-dark: #FFFFFF;
  --color-text-secondary:    #6B6B65;
  --color-text-muted:        #A8A8A0;
  --color-text-body-dark:    #CFCDC8;
  --color-text-signal:       #E7EC0C;

  --color-border:            #E5E5E0;
  --color-border-dark:       #2A2A2A;
  --color-border-signal:     #E7EC0C;

  --font-display:    'Plus Jakarta Sans', sans-serif;
  --font-functional: 'Barlow', sans-serif;
  --font-body:       'Inter', system-ui, sans-serif;
  --font-mono:       'JetBrains Mono', monospace;

  --space-1: 4px;   --space-2: 8px;   --space-3: 12px;
  --space-4: 16px;  --space-6: 24px;  --space-8: 32px;
  --space-10: 40px; --space-12: 48px; --space-16: 64px;

  --radius-none: 0px; --radius-xs: 4px;  --radius-sm: 6px;
  --radius-md: 8px;   --radius-lg: 12px; --radius-full: 9999px;
}
```

---

## 9. Voice & Writing System

| Element | Rule |
|---------|------|
| Post body | 900–1300 characters |
| Hook | First 210 characters — deliver core insight before "see more" |
| Comments | 200–350 characters |
| Paragraphs | 1–3 lines, then line break |
| Closing | Always one open genuine question |
| Link | First comment only — never in post body |
| Hot take timing | Pillar 4 posts must be drafted and posted within 48h of the triggering news event |

**Banned vocabulary:**
leverage, fundamentally, streamline, harness, delve, unlock, foster, actionable,
robust, seamless, cutting-edge, transformative, game-changing, revolutionary,
innovative, dynamic, synergy, groundbreaking, paradigm

**Hard rules:**
- No em dashes (—) → use `..` as soft pause
- No passive voice ("was conducted" → "I ran")
- No fake precision (47.3% → 47%)
- No hollow hedges ("it depends" → say what it depends on)
- No credentialing hook ("5 years in data" → lead with insight)
- Tool name casing always preserved: dbt, BigQuery, Snowflake, Python, SQL

---

## 10. Do's and Don'ts

### Do
- Plus Jakarta Sans ExtraBold for ALL headings across every format
- Barlow SemiBold ALL CAPS for ALL labels, handles, CTAs, eyebrows
- Inter for ALL body text and reading copy
- `#E7EC0C` signal yellow on CTA blocks, key stats, diagram accents only
- Diamond grid texture on every background surface
- 1px dividers between list items — not bullet points
- Two-tone headline pattern on every cover and single image
- Slide number + handle on every carousel slide
- Link in first comment, never in post body

### Don't
- Use gradients
- Use orange, blue, green as brand accents
- Apply signal yellow to backgrounds or decorative elements
- Mix Barlow into body paragraphs
- Use drop shadows — surface color shifts + 1px borders instead
- Skip the diamond texture
- Write vague hooks — first 210 chars must deliver the insight
- Post link in body

---

## 11. Agent Prompt Quick Reference

```
Display font:   Plus Jakarta Sans ExtraBold 800
Label font:     Barlow SemiBold 600 — ALL CAPS always
Body font:      Inter 400
Signal:         #E7EC0C — CTA + key stats only
Dark surfaces:  #111118 / #1E1E2A / #0A0A10
Light surfaces: #F7F6F1 / #FFFFFF / #F2F1EE
Texture:        Diamond grid ◇ on every surface
Hook limit:     210 characters
Post length:    900–1300 characters
Pillars:        4 — tools | prompts | project learnings | hot takes (48h news reaction)
Handle:         @vaibhav-kumar1805
LinkedIn:       linkedin.com/in/vaibhav-kumar1805
GitHub:         github.com/Vaibhav-180500
Portfolio:      vaibhav-kumar-analyst.netlify.app
```