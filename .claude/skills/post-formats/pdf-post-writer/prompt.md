# Canva Page Specs — pdf-post-writer
# Exact parameters to pass to mcp__claude_ai_Canva__generate-design for each page type.
# Source: brand-config.md §5.3. Do not deviate from these specs.
# PDF is light-mode first. No dark surfaces on any page.
---

## How to Use

Pass the full page map as a single design request with N pages (8–12). Each page maps to one page type below. Fill all [BRACKETED] slots before calling Canva.

---

## Page 1 — Cover

```
Canvas:      1080×1350px
Background:  #F7F6F1 + diamond grid texture, 0.10 opacity

Top bar:     40px #0E0E0E full-width strip
             "AI FOR ANALYSTS"  Barlow SemiBold 12px ALL CAPS  #E7EC0C  inside bar, left-aligned

Center block:
  Title:     [PDF TITLE]         Plus Jakarta Sans ExtraBold 52px  #0E0E0E  max 3 lines
  Subtitle:  [PDF SUBTITLE]      Inter Regular 18px  #6B6B65  1 line

1px rule:    #E5E5E0  full width  above bottom section

Bottom block:
  "VAIBHAV KUMAR"               Barlow SemiBold 13px ALL CAPS  #0E0E0E
  "Data Analyst | Paris"        Inter Regular 13px  #6B6B65
  [DATE e.g. "May 2026"]        Inter Regular 12px  #A8A8A0
```

**Slot values:**
- `[PDF TITLE]` — the document title (not the LinkedIn hook — this is the PDF's own title, e.g. "The Schema-First Prompt Guide")
- `[PDF SUBTITLE]` — one-line description of what the reader gets

---

## Page 2 — Table of Contents

```
Canvas:      1080×1350px
Background:  #F2F1EE + diamond grid texture, 0.10 opacity

Top accent:  3px #E7EC0C left border strip (full page height)
Page number: "02"  Barlow SemiBold 11px ALL CAPS  #A8A8A0  top-right

Eyebrow:     "TABLE OF CONTENTS"  Barlow SemiBold 12px ALL CAPS  #6B6B65  letter-spacing 0.12em
1px rule:    #E5E5E0  below eyebrow

TOC list:    Inter Regular 15px  #2A2A2A  line-height 2.0
             Format: [Section title]  ·····  [page number]
             Section titles: Inter Bold 700 #0E0E0E
             Dot leaders: Inter Regular #CFCDC8
             Page numbers: Inter Regular #6B6B65  right-aligned

Bottom bar:  "VAIBHAV-KUMAR-ANALYST.NETLIFY.APP"  Barlow SemiBold 11px ALL CAPS  #A8A8A0  left
             "GITHUB.COM/VAIBHAV-180500"  same  center
             "02"  right-aligned  same style
```

---

## Pages 3–(N-1) — Content Pages

Alternate between **white** and **warm gray** backgrounds across content pages.

### White content page (pages 3, 5, 7, 9…)

```
Canvas:      1080×1350px
Background:  #FFFFFF + diamond grid texture, 0.08 opacity
Left accent: 3px #E7EC0C left border strip (full page height)
Page number: "[NN]"  Barlow SemiBold 11px ALL CAPS  #A8A8A0  top-right

Eyebrow:     "[SECTION LABEL]"    Barlow SemiBold 12px ALL CAPS  #6B6B65  letter-spacing 0.12em
1px rule:    #E5E5E0  below eyebrow
Heading:     [PAGE HEADING]       Plus Jakarta Sans ExtraBold 32–36px  #0E0E0E

Body (feature list — NOT bullets):
  → [Bold lead-in]:  Inter Bold 700 15px  #0E0E0E
     [Continuation]  Inter Regular 400 15px  #2A2A2A  line-height 1.65
  1px #E5E5E0 divider between list items
  Max 4 feature items per page

Code block (when page contains a prompt):
  Background panel: #1E1E2A  border-radius 4px  padding 16px
  Label:  "PROMPT"  Barlow SemiBold 11px ALL CAPS  #E7EC0C  above panel
  Code:   JetBrains Mono Regular 13px  #CFCDC8  line-height 1.5

Bottom bar:  "VAIBHAV-KUMAR-ANALYST.NETLIFY.APP"  Barlow SemiBold 11px ALL CAPS  #A8A8A0  left
             "GITHUB.COM/VAIBHAV-180500"  same  center
             "[NN]"  right-aligned  same style
```

### Warm gray content page (pages 4, 6, 8, 10…)

Identical to white content page except:
```
Background:  #F2F1EE + diamond grid texture, 0.10 opacity
```

**Slot values per content page:**
- `[SECTION LABEL]` — eyebrow text (e.g. "PROMPT TEMPLATE", "USE CASE", "KEY FINDING", "STEP-BY-STEP")
- `[PAGE HEADING]` — one clear topic, max 1 line
- Body — feature list items from SKILL.md page map

---

## Last Page — CTA

```
Canvas:      1080×1350px
Background:  #F7F6F1 + diamond grid texture, 0.10 opacity
Left accent: 3px #E7EC0C left border strip

Center block:
  Heading:   "Found this useful?"   Plus Jakarta Sans ExtraBold 40px  #0E0E0E
  Sub-line:  [CLOSING QUESTION]     Inter Regular 17px  #6B6B65  max 2 lines
  1px rule:  #E5E5E0  full width

CTA block:
  Background: #E7EC0C  border-radius 4px  full width minus 40px padding each side
  "FOLLOW @VAIBHAV-KUMAR1805"    Barlow Bold 13px ALL CAPS  #0E0E0E  centered

Links:
  vaibhav-kumar-analyst.netlify.app   Inter Regular 14px  #6B6B65  centered
  linkedin.com/in/vaibhav-kumar1805   Inter Regular 14px  #6B6B65  centered
  AI for Analysts Newsletter          Inter Regular 14px  #A8A8A0  centered
```

---

## Export Parameters

```
Format:      PDF (single file, all pages — uploaded natively to LinkedIn)
Dimensions:  1080×1350px per page
Output:      outputs/pdf/pdf-{topic-slug}-{YYYY-MM-DD}.pdf
```

## Page Count Rules

| Count | Status |
|---|---|
| < 8 pages | FAIL — too thin for a PDF; use carousel instead |
| 8–10 pages | TARGET |
| 11–12 pages | ACCEPTABLE — only if content genuinely requires it |
| > 12 pages | FAIL — split into two PDFs; completion rate collapses |
