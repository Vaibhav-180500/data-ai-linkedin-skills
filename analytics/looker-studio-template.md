# Looker Studio Dashboard — LinkedIn Performance

Step-by-step guide to build the performance dashboard for
data-ai-linkedin-skills on top of the BigQuery table defined in
[`analytics/shield-schema.md`](./shield-schema.md).

> **Template URL:** `[fill after creation]`
> Once the dashboard is built and made public, paste the Looker Studio
> share URL here so anyone in the repo can clone it via "Use template".

---

## 1. Prerequisites

Before opening Looker Studio:

1. The BigQuery table `{project}.{dataset}.linkedin_posts` exists and has
   at least one row (run [`analytics/shield-schema.md`](./shield-schema.md) §3 DDL).
2. You've ingested at least 30 days of Shield exports — the dashboard
   needs enough history for the trend lines to be meaningful.
3. Your Google account has the **BigQuery Data Viewer** role on the
   dataset.

---

## 2. Connect BigQuery

1. Open [lookerstudio.google.com](https://lookerstudio.google.com) →
   **Create → Data source**.
2. Pick the **BigQuery** connector.
3. Authorise with the Google account that has read access to the dataset.
4. Choose: My Projects → `{project}` → `{dataset}` → `linkedin_posts`.
5. Hit **Connect** (top-right). Looker Studio reads the schema from BigQuery.
6. On the **Fields** screen, set these field types — Looker Studio
   sometimes guesses wrong:
   - `post_date` → **Date & Time** → `Date Hour Minute`
   - `engagement_rate` → **Number** → `Percent` (multiplied by 100)
   - `ctr` → **Number** → `Percent`
   - `hashtags`, `mentions` → **Text** (Looker doesn't render arrays well —
     handle them with calculated fields if needed)
7. **Add to report**.

### Calculated fields to add at the data-source level

These power the four charts in §3 — define them once at the source so
every chart can reuse them.

| Field name              | Formula                                                                | Type    |
|-------------------------|------------------------------------------------------------------------|---------|
| `hook_bucket`           | `CASE WHEN hook_length < 100 THEN '0–99' WHEN hook_length < 150 THEN '100–149' WHEN hook_length < 180 THEN '150–179' WHEN hook_length < 210 THEN '180–209' ELSE '210+' END` | Text |
| `post_hour`             | `HOUR(post_date)`                                                      | Number  |
| `post_dow`              | `WEEKDAY(post_date)`                                                   | Number  |
| `engagement_per_1k`     | `(reactions_total + comments + reposts) / impressions * 1000`         | Number  |
| `comment_ratio`         | `comments / impressions * 1000`                                        | Number  |

---

## 3. The 4 charts

Build a single page report with these four charts arranged in a 2×2 grid.
Set the **Date range control** on the page to default to "Last 30 days"
filtering on `post_date`.

### Chart 1 — Impressions by format

**Type:** stacked bar chart
**Position:** top-left
**Configuration:**
- Dimension: `post_date` (week)
- Breakdown dimension: `format`
- Metric: `SUM(impressions)`
- Sort: `post_date` ascending
- Style: bars stacked, `format` colour map:
  - `single-image` → `#0E0E0E`
  - `carousel` → `#E7EC0C`
  - `pdf` → `#6B6B65`
  - `animated` → `#1E1E2A`
  - `text-only` → `#A8A8A0`

**What it answers:** "Which format is driving reach week over week?"

### Chart 2 — Hook performance

**Type:** column chart with secondary axis
**Position:** top-right
**Configuration:**
- Dimension: `hook_bucket` (in this order: `0–99`, `100–149`, `150–179`, `180–209`, `210+`)
- Metric (left axis): `AVG(impressions)` — bars
- Metric (right axis): `AVG(comment_ratio)` — line overlay
- Style: bars in `#0E0E0E`, line in `#E7EC0C`

**What it answers:** "Does using more of the 210-char hook window
correlate with higher reach and comments?" The brand rule (hook ≤ 210
chars) gets validated or invalidated here. If `180–209` consistently
outperforms shorter buckets, the rule earns its keep.

### Chart 3 — Best posting times

**Type:** pivot heatmap
**Position:** bottom-left
**Configuration:**
- Row dimension: `post_dow` (rename labels: 1=Mon … 7=Sun)
- Column dimension: `post_hour` (group into 2-hour buckets: 6–8, 8–10, …, 20–22)
- Metric: `AVG(engagement_per_1k)`
- Style: colour scale from `#F2F1EE` (low) to `#E7EC0C` (high) — surface
  the brand signal yellow at the strongest cells

**What it answers:** "Which day-of-week × hour cells produce the best
engagement per 1k impressions?" — empirical confirmation (or rejection)
of LinkedIn's commonly-cited 7–9am window.

### Chart 4 — Pillar comparison

**Type:** scorecard grid (2×2)
**Position:** bottom-right
**Configuration:**
- 4 scorecards filtered to one pillar each:
  - `tools` — Pillar 1
  - `prompts` — Pillar 2
  - `project-learnings` — Pillar 3
  - `hot-takes` — Pillar 4
- Per scorecard, three stacked metrics:
  - `SUM(impressions)` — primary
  - `AVG(engagement_rate)` — secondary, formatted as percent
  - `AVG(comment_ratio)` — tertiary
- Comparison: previous period (so each scorecard shows an arrow)

**What it answers:** "Is the 4-pillar mix balanced, and which pillar is
generating outsized engagement?" Pillar 4 (hot takes) is expected to
produce the highest `comment_ratio` per the 3.3x figure in
[`references/voice-rules.md`](../references/voice-rules.md) — this chart
is the test of that claim.

---

## 4. Page-level controls

Add these to the top of the page so the dashboard stays explorable:

1. **Date range** — defaults to "Last 30 days", control field `post_date`.
2. **Filter — format** — multi-select drop-down filtering `format`.
3. **Filter — pillar** — multi-select drop-down filtering `pillar`.

Both filters should be set to "All" by default.

---

## 5. Style + theme

Apply once via **Theme & layout → Customise**:

- Background: `#F7F6F1` (brand off-white)
- Title font: Plus Jakarta Sans 800
- Body font: Inter 400
- Accent colour: `#E7EC0C` (signal yellow)
- Borders: 1px `#E5E5E0`
- Grid: 12-column, 16px gutter
- Chart corner radius: 4px (matches CTA blocks across other formats)

This keeps the dashboard visually aligned with the brand surfaces in
[`templates/brand-config.md`](../templates/brand-config.md) §3 — same
palette, same fonts.

---

## 6. After publishing

1. **Share → Manage access → Anyone with the link can view.**
2. Copy the share URL, paste it into the **Template URL** placeholder at
   the top of this file, and commit:
   `chore(analytics): add Looker Studio template URL`.
3. From now on anyone can clone with one click — no rebuild needed.

---

## 7. Open questions

- [ ] Decide whether to add a 5th chart for follower growth attributed to
      individual posts (needs the `follower_change` column from
      [`analytics/shield-schema.md`](./shield-schema.md) §1 and a
      day-vs-baseline calculation that's hard to express in Looker
      Studio's built-in formula language — may need a BQ view).
- [ ] Set up an email schedule (Looker Studio → File → Schedule email
      delivery) for a weekly snapshot every Monday 9am Paris time.
- [ ] Add a "drill-through to Notion" link so a row in the underlying
      table can deep-link back to the Notion content page (requires
      ingesting `notionPageUrl` from the n8n workflow into the BQ table —
      not in scope for v1).
