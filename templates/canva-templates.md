# Canva Templates — data-ai-linkedin-skills

This file is the source of truth for the Canva templates used by every
post-format skill in this repo. The skills read template IDs from the
table below and inject text via the placeholder names defined in §3.

When a template doesn't have an ID yet, the field reads `[fill after creation]`.
After you create the template in Canva, paste its ID here and commit.

> Brand source: see [`templates/brand-config.md`](./brand-config.md).
> Visual specs for every template are defined in §5 of that file.

---

## 1. Template Table

| # | Template name | Dimensions | Output format | Brand-config ref | Canva template ID |
|---|---------------|-----------|---------------|------------------|-------------------|
| 1 | Single image — light  | 1080×1080 px | PNG          | §5.1 (light variant) | `[fill after creation]` |
| 2 | Single image — dark   | 1080×1080 px | PNG          | §5.1 (dark variant)  | `[fill after creation]` |
| 3 | Carousel cover        | 1080×1080 px | PDF page 1   | §5.2 (cover slide)   | `[fill after creation]` |
| 4 | Carousel content      | 1080×1080 px | PDF p.2–5    | §5.2 (content slides)| `[fill after creation]` |
| 5 | Carousel CTA          | 1080×1080 px | PDF last pg  | §5.2 (CTA slide)     | `[fill after creation]` |
| 6 | PDF cover             | 1080×1350 px | PDF page 1   | §5.3 (cover page)    | `[fill after creation]` |
| 7 | PDF content           | 1080×1350 px | PDF p.2+     | §5.3 (content pages) | `[fill after creation]` |

> Animated diagram posts (1080×1080 → MP4) are **not** Canva templates —
> they are generated from `templates/animated-base.html` by
> [`lib/html_to_mp4.js`](../lib/html_to_mp4.js). They live here for context only.

---

## 2. Placeholder naming convention

Every text element on a Canva template must be named with a double-curly
placeholder. The post-writer skills find elements by these names and
replace the text on duplication. **Names are case-sensitive.**

| Placeholder      | Used in                                | Example value |
|------------------|----------------------------------------|---------------|
| `{{HEADLINE}}`   | Single image, carousel cover, PDF cover, content slides | `AI changed how I write SQL.` |
| `{{SUBLINE}}`    | Single image sub-line, carousel cover line 2, PDF subtitle | `Three prompts that replaced my code review.` |
| `{{BODY}}`       | Carousel content slides, PDF content pages | Body paragraph or 2–3 bullets |
| `{{STAT}}`       | Carousel content slides (key number, signal yellow) | `47%`, `4 min`, `3.3x` |
| `{{SLIDE_NUM}}`  | Carousel content slides (top-left)     | `02`, `03`, `04` |
| `{{TOPIC_LABEL}}`| All eyebrow text (top-left or top-right) | `AI FOR ANALYSTS`, `PROMPT ENGINEERING` |
| `{{HANDLE}}`     | All formats (bottom-left)              | `@VAIBHAV-KUMAR1805` |
| `{{CTA_TEXT}}`   | Single image CTA block, carousel CTA   | `SAVE THIS`, `SWIPE →`, `FOLLOW @VAIBHAV-KUMAR1805` |
| `{{PAGE_NUM}}`   | PDF content pages (top-right)          | `02`, `03`, `04` |
| `{{DATE}}`       | PDF cover (bottom)                     | `MAY 2026` |
| `{{TITLE}}`      | PDF cover only (`{{HEADLINE}}` is for slides) | `The 2026 AI for Analysts Playbook` |
| `{{SOURCE}}`     | PDF content pages (caption / footnote) | `Source: dbt Labs State of Analytics 2026` |

**Rules:**
- Use `{{HANDLE}}` not `@VAIBHAV-KUMAR1805` directly — the handle is centralised in
  brand-config so it can be updated in one place.
- Eyebrows and CTAs are always Barlow 600 ALL CAPS (see brand-config §4).
- Don't add new placeholder names without updating this file *and* the
  skills that consume it.

---

## 3. How to create each template in Canva

For every template below: **start a new Canva design at the listed
dimensions, then build it pixel-for-pixel from the brand-config section
referenced.** When you save the template, copy its ID from the URL
(`canva.com/design/<TEMPLATE_ID>/edit`) and paste it into the table in §1.

### 3.1 Single image — light (1080×1080)

1. Create a 1080×1080 design in Canva.
2. Set background `#F7F6F1`. Add a 0.12-opacity diamond grid texture
   (see brand-config §6 for the exact SVG fill).
3. Top-left: text element named `{{TOPIC_LABEL}}` — Barlow 600 12px
   ALL CAPS `#6B6B65`. Add a 1px horizontal rule `#E5E5E0` directly
   beneath it.
4. Center: text element named `{{HEADLINE}}` — Plus Jakarta Sans 800 56px
   `#0E0E0E`. Max 2 lines, line-height 1.05.
5. Below headline: text element named `{{SUBLINE}}` — Inter 400 17px
   `#6B6B65`. One line max.
6. Bottom-left: text element named `{{HANDLE}}` — Barlow 600 12px
   ALL CAPS `#A8A8A0`.
7. Bottom-right: a `#E7EC0C` filled rectangle, 4px corner radius,
   containing text element `{{CTA_TEXT}}` — Barlow 700 12px ALL CAPS
   `#0E0E0E`.
8. Save as a brand template. Copy the design ID into row 1 of §1.

### 3.2 Single image — dark (1080×1080)

Same layout as 3.1 with these swaps (brand-config §5.1 dark variant):
- Background `#111118` + diamond grid at 0.06 opacity
- Eyebrow color `#E7EC0C` (yellow on dark only)
- Headline color `#FFFFFF`
- Sub-line color `#CFCDC8`
- Handle color `#6B6B65`
- CTA block + text colors unchanged

Save and paste the ID into row 2.

### 3.3 Carousel cover (1080×1080)

1. Background `#0A0A10` + diamond grid at 0.05 opacity.
2. Top row (single horizontal layout): `{{SLIDE_NUM}}` (e.g. "01 / 06")
   on the left and `{{TOPIC_LABEL}}` (signal yellow `#E7EC0C`) on the
   right — both Barlow 12px ALL CAPS. Add a 1px `#2A2A2A` rule beneath.
3. Center: **two stacked text elements**, both Plus Jakarta Sans 800 56px:
   - `{{HEADLINE}}` color `#FFFFFF` (primary line)
   - `{{SUBLINE}}` color `#A8A8A0` (secondary tone — same font, same size)
4. Bottom-left: `{{HANDLE}}` Barlow 12px ALL CAPS `#6B6B65`.
5. Bottom-right: `#E7EC0C` block, `{{CTA_TEXT}}` (default `SWIPE →`)
   Barlow 700 12px `#0E0E0E`.
6. Save and paste the ID into row 3.

### 3.4 Carousel content (1080×1080)

1. Background `#111118` + diamond grid at 0.06 opacity.
2. Top-left: `{{SLIDE_NUM}}` Barlow 11px ALL CAPS `#6B6B65`.
3. Top-right: `{{TOPIC_LABEL}}` Barlow 11px ALL CAPS `#6B6B65`.
4. Mid-upper: `{{HEADLINE}}` Plus Jakarta Sans 800 36–44px `#FFFFFF`,
   one line.
5. Below headline: 1px `#2A2A2A` divider, full width minus padding.
6. Body block: `{{BODY}}` Inter 400 16px `#CFCDC8`, line-height 1.65.
   Designed for max 3 bullets or 2 short paragraphs.
7. (Optional) Right-side or below-body: `{{STAT}}` Plus Jakarta Sans 800
   48–64px `#E7EC0C` with a small Inter 400 13px `#6B6B65` label below it.
   Keep this element on the template even if not every slide uses it —
   the skill leaves it empty when not needed.
8. Bottom: `{{HANDLE}}` Barlow 600 12px ALL CAPS `#6B6B65`.
9. Save and paste the ID into row 4.

### 3.5 Carousel CTA (1080×1080)

1. Background `#0A0A10` + diamond grid.
2. Center: text element `{{HEADLINE}}` (default `Follow for more.`)
   Plus Jakarta Sans 800 44px `#FFFFFF`.
3. Below headline: `{{SUBLINE}}` Inter 400 17px `#A8A8A0`.
4. 1px `#2A2A2A` rule beneath sub-line.
5. Below the rule: `#E7EC0C` filled block, 4px radius, full width minus
   40px padding, containing `{{CTA_TEXT}}` (default
   `FOLLOW @VAIBHAV-KUMAR1805`) Barlow 700 13px ALL CAPS `#0E0E0E`.
6. Bottom: text element `{{HANDLE}}` showing the LinkedIn URL —
   Inter 400 12px `#6B6B65`.
7. Save and paste the ID into row 5.

### 3.6 PDF cover (1080×1350)

1. Background `#F7F6F1` + diamond grid at 0.10 opacity.
2. Top: 40px tall `#0E0E0E` strip spanning full width. Inside the strip,
   text element `{{TOPIC_LABEL}}` Barlow 600 12px ALL CAPS `#E7EC0C`.
3. Center: `{{TITLE}}` Plus Jakarta Sans 800 52px `#0E0E0E`, max 3 lines.
4. Below title: `{{SUBLINE}}` Inter 400 18px `#6B6B65`.
5. Bottom block: a 1px `#E5E5E0` rule, then 3 stacked text elements:
   - `{{HANDLE}}` (rendered as `VAIBHAV KUMAR`) Barlow 600 13px ALL CAPS `#0E0E0E`
   - "Data Analyst | Paris" Inter 400 13px `#6B6B65` (static — not a placeholder)
   - `{{DATE}}` Inter 400 12px `#A8A8A0`
6. Save and paste the ID into row 6.

### 3.7 PDF content (1080×1350)

1. Background `#FFFFFF` + diamond grid at 0.08 opacity.
2. Top-left edge: 3px wide `#E7EC0C` vertical accent strip (full page height).
3. Top-right: `{{PAGE_NUM}}` Barlow 600 11px ALL CAPS `#A8A8A0`.
4. Below top: `{{TOPIC_LABEL}}` Barlow 600 12px ALL CAPS `#6B6B65`,
   letter-spacing 0.12em. Add a 1px `#E5E5E0` rule below it.
5. `{{HEADLINE}}` Plus Jakarta Sans 800 32–36px `#0E0E0E`.
6. `{{BODY}}` Inter 400 15px `#2A2A2A`, line-height 1.65.
7. (Optional) Caption row: `{{SOURCE}}` Inter 400 12px `#A8A8A0`.
8. Bottom bar: 3 small Barlow 11px ALL CAPS `#A8A8A0` text elements
   (links from brand-config §5.3) — left, center, and a right-aligned
   `{{PAGE_NUM}}` mirror.
9. Save and paste the ID into row 7.

---

## 4. After creating a template

1. Copy the design ID from the Canva URL.
2. Paste it into the matching row of the table in §1.
3. Commit: `chore(canva): add ID for <template name>`.
4. The next time a post-writer skill runs, it will pick the new ID up
   automatically — no skill changes required.

---

## 5. Open questions / fill later

- [ ] Replace `[fill after creation]` placeholders in §1 with real Canva IDs.
- [ ] Confirm Canva's brand kit fonts match the brand-config (Plus Jakarta
      Sans, Barlow, Inter, JetBrains Mono are all in Canva's free library).
- [ ] Decide whether to add a Pillar 4 (hot take) variant of the single
      image — same layout as §3.2 dark, but with a `{{NEWS_LABEL}}` eyebrow
      like `BREAKING — CLAUDE CODE MCP`.
