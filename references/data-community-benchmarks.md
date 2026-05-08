# Data Community Benchmarks — LinkedIn 2026
# data-ai-linkedin-skills
# Written for Claude: use this to calibrate content decisions, set realistic targets, and avoid optimizing for the wrong metric.
# Source: Q2 2026 LinkedIn Intelligence Report + data/analytics creator niche observations.
# These are niche-specific benchmarks — general LinkedIn averages do not apply here.
---

## Why This File Exists

General LinkedIn benchmarks (1–3% engagement rate, 1k impressions per post) are meaningless for niche technical content. The data/analytics community is smaller, more engaged, and more comment-active than the average LinkedIn audience. Calibrate against these numbers, not platform-wide averages.

---

## Engagement Rate Benchmarks — Data/Analytics Niche

Engagement rate = (reactions + comments + reshares) / impressions × 100

| Performance Level | Engagement Rate | What It Means |
|---|---|---|
| Below average | < 2.5% | Hook failed or format mismatch for content type |
| Average | 2.5–4.0% | Decent reach, weak comment pull |
| Good | 4.0–6.5% | Hook worked, content delivered, closing question landed |
| Strong | 6.5–10% | High comment depth, likely shared by 2nd-degree accounts |
| Viral for niche | > 10% | Algorithm pushed to outside-network; topic had strong timing |

**For Vaibhav's current growth phase (sub-5k followers):** Target 4–6.5% per post. Under 2.5% means the hook or format needs diagnosis, not just iteration.

---

## Comment Rate Benchmarks (Separate from Engagement Rate)

Comment rate = comments / impressions × 100. This is the metric that drives distribution (algo-rules-2026.md §Engagement Signal Hierarchy).

| Performance Level | Comment Rate | Threshold |
|---|---|---|
| Poor | < 0.3% | Closing question missing or too vague |
| Average | 0.3–0.6% | Some traction, audience wasn't activated |
| Good | 0.6–1.2% | Closing question hit a real nerve |
| Strong | 1.2–2.5% | Topic resonated deeply with niche |
| Exceptional | > 2.5% | Pillar 4 territory — hot take + timing + niche angle all landed |

**Pillar 4 benchmark:** Per Q2 2026 data, AI news posts with an analyst-specific angle achieve 3.3x the comment rate of average posts in this niche. That puts the ceiling at ~2.0–3.3% comment rate for well-timed hot takes.

---

## Impression Benchmarks by Account Size

Impressions vary by follower count. Use these to distinguish between algorithm suppression and normal variance.

| Followers | Expected Impressions (Text/Image) | Expected Impressions (Carousel/PDF) | Flag if Below |
|---|---|---|---|
| < 1,000 | 300–800 | 500–1,200 | 200 |
| 1,000–3,000 | 800–2,500 | 1,500–4,000 | 500 |
| 3,000–5,000 | 2,000–5,000 | 3,500–8,000 | 1,200 |
| 5,000–10,000 | 4,000–9,000 | 7,000–15,000 | 2,500 |
| 10,000–25,000 | 8,000–20,000 | 15,000–35,000 | 5,000 |

If a post lands below the "Flag if Below" threshold, check: link in body, edited after posting, posted within 20 hours of previous post, >3 hashtags. These are the four most common suppression causes.

---

## Format Performance Benchmarks — Data Niche

### Carousel / PDF Document
- Average impressions: 1.6–2.2x a same-topic text post
- Average completion rate (all slides viewed): 35–55% for 5–7 slides; drops to 20–30% for 8+ slides
- Average comment rate: 0.7–1.4% (higher than text posts due to dwell time)
- Best performing slide count: 5–7
- Slides 1–3 carry 70% of the dwell signal — front-load the value

### Single Image
- Average impressions: roughly equal to text posts in this niche
- Engagement rate skews toward reactions over comments — weaker algorithm signal
- Best use: stat callouts, tool comparison verdicts, single-insight posts
- Under-performs carousels by 30–40% on comment rate

### Text-Only Post
- Impressions: 10–20% lower than carousel on average
- Comment rate: highest per-impression of all formats when hook is strong — no visual friction
- Best use: Pillar 3 (personal learnings), Pillar 4 (hot takes) — formats where the words are the content
- Avoid for Pillar 2 (prompts need to be shown, not described)

### Native Video
- Highest raw impression ceiling (1.8–2.5x text)
- Comment rate is lower than carousels — viewers watch but don't comment as often
- Best use: tool demos, animated diagram walkthroughs (brand-config.md §5.4)
- Requires subtitles — 80% of LinkedIn video is watched without sound

---

## Content Type Performance — Data/Analytics Niche (Q2 2026)

Ranked by average comment rate in the data practitioner niche:

| Content Type | Avg Comment Rate | Notes |
|---|---|---|
| Hot take on AI news with analyst angle | 1.8–2.5% | Pillar 4 ceiling when timing is right |
| "I was wrong about X" post | 1.4–2.0% | Pillar 3 — disagreement invites correction |
| Tool comparison with a verdict | 1.2–1.8% | Pillar 1 — verdict invites debate |
| Prompt walkthrough with actual prompt | 0.9–1.4% | Pillar 2 — high saves, moderate comments |
| Before/after workflow post with numbers | 0.8–1.3% | Pillar 2/3 — good engagement, lower debate |
| Project breakdown (what I built) | 0.7–1.2% | Pillar 3 — good dwell, moderate comments |
| Tool tutorial (step-by-step) | 0.5–0.9% | High saves, lower comment rate |
| General AI news summary (no angle) | 0.3–0.6% | Below average — no niche pull |
| List post ("X things about Y") | 0.4–0.8% | Saves well, rarely drives comments |

**Strategic implication:** When choosing between two post ideas, favor the one with a verdict, a disagreement, or a named frustration. These three content shapes consistently outperform tutorials and lists on comment rate.

---

## Follower Growth Benchmarks — Data Niche

| Growth Phase | Weekly Follower Growth | What Drives It |
|---|---|---|
| Cold start (0–500) | 5–20/week | Consistency + commenting in the niche |
| Early traction (500–2k) | 15–50/week | First viral post or strong carousel series |
| Active growth (2k–5k) | 30–100/week | Regular strong posts + algorithm amplification |
| Accelerated (5k–10k) | 80–250/week | Niche authority established; inbound follows |
| Established (10k+) | 150–500+/week | Each post reaches new-network accounts |

**Current phase target for Vaibhav:** 15–50 followers/week is the realistic target at the sub-5k stage with 3–4 posts/week. A single strong Pillar 4 post can add 80–200 followers in a week if it clears the algorithm's third filter.

---

## Save Rate Benchmarks

Saves (bookmarks) are a lagging indicator of content quality — they do not drive immediate distribution but signal evergreen value. LinkedIn is reportedly increasing save weight in 2026 ranking signals.

| Content Type | Expected Save Rate (saves/impressions) |
|---|---|
| Prompt walkthrough with reusable template | 1.5–3.0% |
| Tool comparison with verdict | 0.8–1.5% |
| Project breakdown with specific method | 0.7–1.2% |
| Hot take / opinion post | 0.3–0.7% |
| General news reaction | 0.1–0.4% |

Pillar 2 content (prompt engineering) has the highest save rate of all four pillars. Prioritize Pillar 2 posts for building a "reference library" reputation — people save and return to specific prompt posts.

---

## Peer Creator Benchmarks — Data/Analytics Space

These are observable public norms for data/analytics creators in the 5k–25k follower range. Use to calibrate expectations, not to copy format.

| Metric | Typical Range (5k–25k followers) |
|---|---|
| Impressions per post | 4,000–20,000 |
| Engagement rate | 3.5–7% |
| Comments per post | 15–60 |
| Carousel completion rate | 35–55% |
| Follower growth per strong post | 40–150 |
| Time to 10k followers (consistent posting) | 8–18 months |

**For Vaibhav now:** These are the targets to work toward, not current state. A post performing at 2,500 impressions and 3.8% engagement rate is on-track for the growth phase — not underperforming.

---

## Diagnosis Framework

Use this when a post underperforms.

**Step 1 — Check suppression causes first:**
- Link in post body? → Move to first comment, republish if early enough (within 5 min of posting, before any comments)
- Edited after 10 minutes? → Cannot recover this post; note for next time
- Posted within 20h of previous post? → Overlap cannibalization; check cadence
- >3 hashtags? → Filter 1 flag

**Step 2 — If no suppression, check hook:**
- Did the hook deliver the insight or tease it?
- Is it under 210 characters?
- Does it match one of the named patterns in hook-library.md?

**Step 3 — Check format match:**
- Prompt content posted as text-only? → Should be carousel with the prompt visible
- Hot take posted as a carousel? → Text-only performs better for opinion posts
- Tool comparison posted without a verdict in the hook? → Readers had no reason to engage

**Step 4 — Check timing:**
- Posted outside the Tuesday–Thursday 07:30–09:00 CET window?
- Pillar 4 post posted more than 48h after the news event?

---

## Cross-References

- Engagement window (60–90 min): algo-rules-2026.md §Filter 2
- Format reach multipliers: algo-rules-2026.md §Format Performance
- Pillar 4 comment ratio source (3.3x): algo-rules-2026.md §Topic Multipliers
- Posting windows: algo-rules-2026.md §Posting Cadence Rules
- Hook patterns by pillar: hook-library.md
- Post length target (900–1300 chars): brand-config.md §9
