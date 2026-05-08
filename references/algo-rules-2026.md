# LinkedIn Algorithm Rules — 2026
# data-ai-linkedin-skills
# Written for Claude: use this when deciding post format, structure, timing, and engagement strategy.
# Source: Q2 2026 LinkedIn Intelligence Report + observed niche performance data.
---

## How the 2026 Algorithm Ranks Posts

LinkedIn's feed ranking runs three sequential filters. A post must clear each one to reach wider distribution.

**Filter 1 — Spam check (automated, instant):**
Flags posts with outbound links in body, excessive hashtags (>3), low-quality signals from account history. Posts flagged here get near-zero distribution.

**Filter 2 — Initial engagement window (first 60–90 minutes):**
The post is shown to a small sample (~1–3% of connections + followers). The algorithm measures: comments, dwell time, reactions, reshares — in that priority order. If engagement rate clears the threshold, distribution expands to a larger sample.

**Filter 3 — Sustained engagement (hours 2–48):**
Posts that cleared Filter 2 continue to be evaluated. Comments from people outside your immediate network are the strongest signal at this stage. A comment from a 2nd-degree connection outperforms 10 reactions from 1st-degree.

**Implication for drafting:** Every post must be optimized to generate comments in the first 90 minutes. The closing question (voice-rules.md §Closing Question Rules) is not optional — it is the primary mechanism for clearing Filter 2.

---

## Engagement Signal Hierarchy (2026)

Ranked by algorithmic weight, highest to lowest:

1. **Comments (substantive, 5+ words)** — highest weight; especially from outside your network
2. **Comment replies** — thread depth signals high-value content; reply to every comment within 2 hours
3. **Dwell time** — LinkedIn measures time spent on post before scrolling; longer posts with scannable structure outperform short posts
4. **Reshares with commentary** — reshares without text have low weight since late 2025
5. **Reactions** — lowest weight of the five; "Like" and "Insightful" weighted equally

**What this means for post structure:**
- Posts must be long enough to generate dwell time: 900–1300 characters (brand-config.md §9) is the correct range
- Carousels and documents generate the highest dwell time of any format
- A post that gets 40 reactions and 2 comments underperforms one that gets 10 reactions and 12 comments

---

## Format Performance by Type (Q2 2026)

| Format | Reach Multiplier | Best Use Case |
|---|---|---|
| Document / PDF carousel | 1.8–2.2x | Pillar 2 (prompt walkthroughs), Pillar 3 (project breakdowns) |
| Native video (uploaded, not linked) | 1.6–2.0x | Tool demos, animated diagrams |
| Text-only post (no media) | 1.3–1.6x | Pillar 4 hot takes, strong opinion posts |
| Single image | 1.0–1.3x | Pillar 1 tool comparisons, stat callouts |
| External link in body | 0.3–0.5x | Suppressed — always move to first comment |
| Poll | 0.8–1.1x | Low comment depth; avoid for primary content |

**Key rule:** Carousels (uploaded as PDF) outperform image-by-image posts. LinkedIn treats a multi-page PDF as a single high-dwell-time asset. Always export carousel content as a single PDF, not individual images.

---

## Topic Multipliers for Vaibhav's Niche (Q2 2026)

From the Q2 2026 LinkedIn Intelligence Report — topics with above-average comment ratios in the data/AI space:

| Topic | Comment Ratio Multiplier |
|---|---|
| AI Sales / Marketing Automation (reactions to news) | 3.3x |
| Prompt engineering (specific techniques) | 2.4x |
| Tool comparisons with a verdict | 2.1x |
| Career / role impact of AI on analysts | 2.8x |
| Workflow automation with real numbers | 2.0x |
| General AI news without a niche angle | 0.9x |

**Implication:** Pillar 4 (hot takes with analyst angle) has the highest comment ceiling of all four pillars, but only when the niche connection is explicit. A generic AI news reaction performs below average. The analyst-specific angle is the multiplier.

---

## Posting Cadence Rules

**Frequency:** 3–4 posts per week maximum. Posting daily suppresses per-post reach — LinkedIn limits total weekly impressions per account, so more posts = smaller per-post audience.

**Spacing:** Minimum 20 hours between posts. Posting within 20 hours of a previous post cannibalizes the prior post's engagement window.

**Optimal posting windows (CET — Paris timezone):**

| Day | Best Window | Why |
|---|---|---|
| Tuesday | 07:30–09:00 | Highest feed activity for European data professionals |
| Wednesday | 07:30–09:00 | Peak mid-week engagement across EU + US East overlap |
| Thursday | 07:30–09:00 | Second-highest engagement day |
| Friday | 07:00–08:30 | Drops off sharply after 10:00 — post early or skip |
| Monday | 08:00–09:30 | Weaker than Tue–Thu; use for evergreen content only |
| Weekend | Avoid | 40–60% lower reach; reserve for community replies only |

**Pillar 4 exception:** Hot take posts (Pillar 4) override the cadence window. If a major AI announcement drops on a Saturday, post within 48 hours regardless of day. Timing advantage outweighs day-of-week penalty for news-reactive content.

---

## Hashtag Rules

**Count:** 2–3 hashtags maximum. More than 3 triggers the spam filter.

**Placement:** End of post, after the closing question. Never inline within sentences.

**Selection logic:**
- 1 broad hashtag (100k+ followers): `#DataAnalytics`, `#AITools`, `#SQL`
- 1 niche hashtag (10k–100k followers): `#dbt`, `#DataEngineering`, `#AnalyticsEngineering`
- 1 topic-specific hashtag (1k–10k followers): `#PromptEngineering`, `#BigQuery`, `#Snowflake`

**Never use:** `#AI` (oversaturated, no niche signal), `#Data` (too broad), `#LinkedIn` (marks content as self-referential)

---

## First Comment Strategy

Post the first comment within 5 minutes of publishing. This is where the outbound link goes (never in the post body — see brand-config.md §9).

First comment structure:
```
[Resource link or tool link]

[One sentence describing what it is — plain text, no marketing language]
```

Example:
```
Full prompt template used in this post:
vaibhav-kumar-analyst.netlify.app/prompts/dbt-docs

Works with Claude Sonnet 3.5+ and GPT-4o.
```

Replying to every incoming comment within 2 hours doubles the thread depth signal. Set a reminder for the first 2 hours after posting.

---

## What Kills Reach

| Action | Consequence |
|---|---|
| Link in post body | Filter 1 flag — suppresses to ~30% of normal reach |
| Editing a post after >10 minutes | Resets engagement window — treated as a new post with zero history |
| Tagging people who don't respond | Negative signal if tagged accounts don't engage within 24h |
| Reposting own content verbatim | Duplicate detection — severely suppressed |
| Deleting and reposting | Account-level spam flag risk |
| >3 hashtags | Filter 1 flag |
| Posting twice within 20 hours | Second post cannibalizes first post's active window |

**Critical:** Never edit a post after it has received comments. If there's a factual error, acknowledge it in the comments instead.

---

## Dwell Time Optimization

LinkedIn measures how long a user spends on a post before scrolling. Structure that increases dwell time:

- **Carousels** — each swipe is a dwell signal; aim for 5–7 slides, not 10+
- **Scannable formatting** — short paragraphs (1–3 lines), blank lines between every paragraph
- **Bold lead-ins** on key lines — draws the eye back up, increases re-reads
- **Numbered breakdowns** — readers slow down to track their position
- **A question mid-post** — not just at the end; a question at slide 3 of a carousel increases completion rate

**What reduces dwell time:**
- Walls of text with no line breaks
- Burying the insight — if the payoff is at the end, readers who skim miss it and scroll
- Carousels longer than 8 slides — completion rate drops sharply after slide 6

---

## Algorithm Behavior for New vs. Established Accounts

Vaibhav's account is in a growth phase. LinkedIn gives reduced initial distribution to accounts with under 5,000 followers — the initial sample in Filter 2 is smaller, so the comment threshold to expand is harder to clear.

**Compensating strategies:**
- Post at peak engagement windows without exception — timing matters more for smaller accounts
- Reply to every comment within 2 hours — thread depth compensates for smaller initial sample
- Engage with 3–5 posts in your niche 30–60 minutes before publishing your own post — this warms the algorithm to your account activity before the post drops
- Prioritize document/PDF carousels over single images — dwell time advantage is larger for smaller accounts where reaction volume is lower

---

## Cross-References

- Post length constraint (900–1300 chars): brand-config.md §9
- Link-in-first-comment rule: brand-config.md §9, voice-rules.md §Post Structure
- Pillar 4 hot take timing (48h): brand-config.md §1, voice-rules.md §Pillar 4
- Carousel slide structure: brand-config.md §5.2
- Closing question rules: voice-rules.md §Closing Question Rules
