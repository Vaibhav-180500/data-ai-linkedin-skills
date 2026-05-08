# Pillars — content-planner
# Vaibhav Kumar's 4 content pillars with sub-topics, cadence, and rotation logic.
# Read by content-planner/SKILL.md before building any content plan.
---

## Pillar 1 — AI Tools for Analysts

Tools, copilots, comparisons, workflow replacements. Compare on a specific task — never in general.

**Sub-topics (rotate in order, track last used):**
1. Claude vs. [tool] for a specific data task (SQL generation, dbt docs, schema understanding)
2. Cursor for data analysts — specific use cases beyond Python/JS coding
3. AI copilot workflow replacement — one manual step replaced, with time saved
4. Tool failure modes — what breaks and the specific workaround
5. Hidden capabilities — what analysts haven't found in a tool they already use

**Best formats:** Single image (tool verdict), carousel (side-by-side or walkthrough)
**Hook patterns:** P1-A, P1-B, P1-C, P1-D, P1-E / HF-01, HF-04, HF-05, HF-08, HF-09
**Comment ceiling:** 1.2–1.8% (data-community-benchmarks.md §Content Type Performance)

---

## Pillar 2 — Prompt Engineering for Data Work

SQL, Python, dbt, BigQuery, Snowflake. Always include the actual prompt — never describe without showing it.

**Sub-topics (rotate in order, track last used):**
1. Schema-context injection — how and why it changes output quality
2. Named prompt patterns for recurring data tasks (CTEs, window functions, stored procs)
3. Prompt debugging — wrong output, root cause, the fix
4. Model-specific behavior differences on data tasks (Claude vs. GPT-4o on specific SQL types)
5. dbt documentation prompts — model descriptions, column definitions, data contracts

**Best formats:** Carousel (prompt must be visible in slides), PDF for full templates
**Hook patterns:** P2-A, P2-B, P2-C, P2-D, P2-E / HF-02, HF-03, HF-07, HF-08
**Comment ceiling:** 0.9–1.4% — highest save rate of all 4 pillars (data-community-benchmarks.md)

---

## Pillar 3 — Real Project Learnings

What I built, what failed, what I'd change. Name the specific thing. First-person throughout. Numbers where they exist.

**Sub-topics (rotate in order, track last used):**
1. AI-assisted pipeline build — what I built, what worked, what I'd change
2. "I was wrong about X" — specific belief changed by a concrete project
3. Tool decision retrospective — why I chose A over B and whether it held up
4. Failure post-mortem — what failed, the non-obvious reason, the actual fix
5. Measurable win — specific project outcome with a real number

**Best formats:** Carousel or text-only (text-only has highest comment rate per impression when hook is strong)
**Hook patterns:** P3-A, P3-B, P3-C, P3-D, P3-E / HF-03, HF-05, HF-10
**Comment ceiling:** 1.4–2.0% for "I was wrong" posts — second highest of all content types

---

## Pillar 4 — Hot Takes on AI News

React within 48 hours of a major AI release or announcement. Always connect back to a data/analyst use case. Opinion, not summary.

**Sub-topics (rotate in order, track last used):**
1. Model release implications — what changes for analysts in specific stacks (Snowflake, BigQuery, dbt)
2. Tool pricing or policy moves — how they affect the data team's tool decision
3. Platform announcements affecting data tooling (Databricks, dbt Cloud, Snowflake ecosystem)
4. Hype vs. reality — what the new thing can't do yet for actual data work, with named limitations
5. Consensus rebuttal — what everyone is saying vs. the analyst-specific angle no one named

**Best formats:** Text-only (algo-rules-2026.md §Format Performance — opinion posts)
**Hook patterns:** P4-A, P4-B, P4-C, P4-D, P4-E / HF-06, HF-09
**Comment ceiling:** 1.8–2.5% — highest of all 4 pillars when timing and niche angle land (3.3x multiplier)
**Timing override:** Post within 48h regardless of day or cadence — timing advantage outweighs day-of-week penalty.

---

## Posting Cadence

| Slot | Day | Window (CET) | Notes |
|---|---|---|---|
| Slot 1 | Tuesday | 07:30–09:00 | Primary — highest EU engagement |
| Slot 2 | Wednesday | 07:30–09:00 | Primary — peak mid-week |
| Slot 3 | Thursday | 07:30–09:00 | Primary |
| Slot 4 | Friday | 07:00–08:30 | Optional — use only if 4th post needed |

- Maximum 4 posts per week
- Minimum 20 hours between any two posts
- Weekend: avoid — 40–60% lower reach; community replies only

---

## Rotation Logic

**Rule:** No pillar on consecutive days. Pillar 4 overrides rotation when a timely topic (< 48h) exists.

**Default 3-post weekly rotation:**

| Week | Slot 1 (Tue) | Slot 2 (Wed) | Slot 3 (Thu) |
|---|---|---|---|
| Week A | Pillar 1 | Pillar 3 | Pillar 2 |
| Week B | Pillar 2 | Pillar 1 | Pillar 3 |
| Week C | Pillar 3 | Pillar 2 | Pillar 1 |
| Week D | Pillar 1 | Pillar 2 | Pillar 3 |

**Pillar 4 insertion:**
- Replace the nearest upcoming slot with the Pillar 4 post
- Never place Pillar 4 in two consecutive slots
- The slot after a Pillar 4 post must be Pillar 1, 2, or 3

**Sub-topic rotation:** Do not repeat a sub-topic until all 5 in that pillar have been used.

---

## Cross-References

- Pillar writing rules: references/voice-rules.md §Content Pillar Rules
- Posting windows: references/algo-rules-2026.md §Posting Cadence Rules
- Format selection: references/algo-rules-2026.md §Format Performance
- Hook patterns by pillar: references/hook-library.md
- Comment rate benchmarks: references/data-community-benchmarks.md §Content Type Performance
