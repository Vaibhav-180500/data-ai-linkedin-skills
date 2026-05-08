# Canva Slide Specs — carousel-post-writer
# Exact parameters to pass to mcp__claude_ai_Canva__generate-design for each slide type.
# Source: brand-config.md §5.2. Do not deviate from these specs.
---

## How to Use

Pass the full 6-slide spec as a single design request with 6 pages. Each page maps to one slide type below. Fill all [BRACKETED] slots with values from the slide map in SKILL.md step 2 before calling Canva.

---

## Slide 1 — Cover

```
Canvas:     1080×1080px
Background: #0A0A10 + diamond grid texture, 0.05 opacity

Top bar (left to right):
  "01 / 06"              Barlow SemiBold 12px ALL CAPS  #6B6B65
  "AI FOR ANALYSTS"      Barlow SemiBold 12px ALL CAPS  #E7EC0C
  1px horizontal rule    #2A2A2A  full width

Center block (two-tone headline):
  Line 1: [PRIMARY HEADLINE]   Plus Jakarta Sans ExtraBold 56px  #FFFFFF
  Line 2: [SECONDARY LINE]     Plus Jakarta Sans ExtraBold 56px  #A8A8A0
  Line height: 1.05  Letter spacing: -0.01em  Max 2 lines total

Bottom row:
  Left:  "@VAIBHAV-KUMAR1805"  Barlow SemiBold 12px ALL CAPS  #6B6B65
  Right: #E7EC0C block 4px radius  "SWIPE →"  Barlow Bold 12px ALL CAPS  #0E0E0E
```

**Slot values to fill:**
- `[PRIMARY HEADLINE]` — first line of hook (the verdict or finding)
- `[SECONDARY LINE]` — second line of hook (the qualifier or condition), or leave as #A8A8A0 version of the same line

---

## Slides 2–5 — Content Slides

```
Canvas:     1080×1080px
Background: #111118 + diamond grid texture, 0.06 opacity

Top bar:
  Left:  "[SLIDE NUMBER]"     Barlow SemiBold 11px ALL CAPS  #6B6B65  (e.g. "02")
  Right: "AI FOR ANALYSTS"   Barlow SemiBold 11px ALL CAPS  #6B6B65

Headline:
  [SLIDE HEADLINE]            Plus Jakarta Sans ExtraBold 36–44px  #FFFFFF
  One insight. Max 1 line. Full stop if standalone statement.

Divider: 1px rule  #2A2A2A  full width  below headline

Body (choose one layout):
  Option A — Bullets:
    Max 3 bullets. Inter Regular 16px  #CFCDC8  line-height 1.65
    Bold lead-in pattern: Inter Bold 700 #FFFFFF + Inter Regular #CFCDC8 continuation
  Option B — Paragraph:
    Max 2 short paragraphs. Inter Regular 16px  #CFCDC8  line-height 1.65

Key stat block (optional — use only if a number exists):
  Number:  Plus Jakarta Sans ExtraBold 48–64px  #E7EC0C
  Label:   Inter Regular 13px  #6B6B65  (below the number)

Bottom:
  "@VAIBHAV-KUMAR1805"  Barlow SemiBold 12px ALL CAPS  #6B6B65  bottom-left
```

**Slot values per slide:**
- `[SLIDE NUMBER]` — "02", "03", "04", "05"
- `[SLIDE HEADLINE]` — one insight from the slide map
- Body — bullets or paragraphs from slide map content
- Key stat — signal yellow number only if the post body contains a real metric

**Slide 4 — Code block variant** (use when slide content is a prompt):
```
Replace body with code block:
  Background panel: #0A0A10  border-radius 6px  padding 20px
  Code text: JetBrains Mono Regular 13px  #CFCDC8
  Block label: "PROMPT"  Barlow SemiBold 11px ALL CAPS  #E7EC0C  above block
```

**Slide 5 — Closing question placement:**
Add the closing question as a final bullet or short paragraph after the takeaway content. Style: Inter Regular 16px #CFCDC8, preceded by a 1px #2A2A2A rule.

---

## Slide 6 — CTA

```
Canvas:     1080×1080px
Background: #0A0A10 + diamond grid texture

Center block:
  "Follow for more."                       Plus Jakarta Sans ExtraBold 44px  #FFFFFF
  "AI tools and workflows for data analysts."  Inter Regular 17px  #A8A8A0
  1px rule  #2A2A2A  full width

CTA button (below rule):
  Background: #E7EC0C  border-radius 4px  full width minus 40px padding each side
  "FOLLOW @VAIBHAV-KUMAR1805"  Barlow Bold 13px ALL CAPS  #0E0E0E  centered

Bottom:
  "linkedin.com/in/vaibhav-kumar1805"  Inter Regular 12px  #6B6B65  centered
```

---

## Export Parameters

```
Format:     PDF (single file, 6 pages — LinkedIn treats as one dwell-time asset)
Dimensions: 1080×1080px per page
Output:     outputs/carousel/carousel-{topic-slug}-{YYYY-MM-DD}.pdf
```

**Never export as individual images.** LinkedIn's PDF upload gives 1.8–2.2x reach multiplier vs. individual image posts (algo-rules-2026.md §Format Performance).

---

## Slide Count Rules

| Count | Status |
|---|---|
| < 5 slides | FAIL — too little content; expand or switch to single image |
| 5 slides | WARN — acceptable only if content is genuinely dense |
| 6 slides | TARGET — cover + 4 content + CTA |
| 7 slides | ACCEPTABLE — add only if slide 4 needs splitting |
| > 7 slides | FAIL — completion rate drops sharply; cut content, don't add slides |
