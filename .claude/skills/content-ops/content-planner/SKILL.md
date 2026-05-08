---
name: content-planner
description: Plan content, build a content calendar, what to post this week, schedule posts, rotate pillars, plan posts for the month, create a posting schedule. Generates a 1–2 week LinkedIn plan with format suggestions per post and schedules each slot to Google Calendar.
allowed-tools: Read, mcp__exa__web_search_exa, mcp__google_calendar__create_event
---

## Instructions

Read before planning:
- `templates/brand-config.md` — 4 content pillars, brand positioning
- `references/voice-rules.md` — pillar definitions, post structure rules
- `references/algo-rules-2026.md` — cadence (3–4/week), posting windows (Tue–Thu 07:30–09:00 CET), 20h minimum spacing
- `references/hook-library.md` — hook patterns P1-A through P4-E for slot assignment
- `.claude/skills/content-ops/content-planner/pillars.md` — sub-topics per pillar, rotation logic, no-repeat rule

Use Exa to surface trending data/AI topics before assigning Pillar 4 slots. Suggest the optimal format per slot based on algo-rules-2026.md §Format Performance. Schedule each approved slot to Google Calendar.

## Steps

1. **Pull trending topics.** Search Exa for `"AI tools data analysts [current week]"` and `"data engineering news [current week]"`. Extract 2–3 topics with Pillar 4 potential (timely, < 48h old preferred).

2. **Build the week skeleton.** Assign 3–4 posting slots:
   - Use Tuesday, Wednesday, Thursday at 07:30–09:00 CET as primary windows
   - Add Friday 07:00–08:30 only if a fourth slot is needed
   - Minimum 20 hours between any two posts
   - Apply no-consecutive-pillar rule from pillars.md §Rotation Logic

3. **Assign pillars and sub-topics.** Fill each slot:
   - If a Pillar 4 trending topic is < 48h old, slot it first — timing overrides rotation
   - Fill remaining slots from pillars.md sub-topic list, respecting rotation order
   - Pull the matching hook pattern code from hook-library.md

4. **Assign formats.** Pick optimal format per algo-rules-2026.md §Format Performance:
   - Pillar 4 hot take → text-only
   - Pillar 2 prompt walkthrough → carousel (prompt must be visible)
   - Pillar 1 tool comparison → single image or carousel
   - Pillar 3 project breakdown → carousel or text-only

5. **Write working titles.** One planning label per slot — not the final hook, just a clear description of the angle. Include the hook pattern code.

6. **Schedule to Google Calendar.** Create one event per slot:
   - Title: `[FORMAT] [Pillar X] — [working title]`
   - Description: hook pattern + sub-topic + format + Exa source if Pillar 4
   - Time: assigned posting window (CET)

7. **Run quality gate** on any post draft generated during this session.

## Output format

```
CONTENT PLAN — Week of [DATE]
──────────────────────────────
[Day, Date] [Time CET]
  Pillar:        [1 / 2 / 3 / 4] — [sub-topic from pillars.md]
  Format:        [text-only / single image / carousel / PDF]
  Hook pattern:  [e.g. P2-A / HF-03]
  Working title: [angle in plain language]
  Calendar:      [SCHEDULED / PENDING APPROVAL]

[repeat for each slot]

──────────────────────────────
TRENDING TOPICS (Pillar 4 candidates)
- [topic] — [source URL] — [hours since published] — [analyst angle]
```

## Quality gate

After generating any post draft during this session, run:
1. `domain-humanizer` — strip corporate language and AI-sounding phrasing
2. `post-auditor` — score and verify all checks before scheduling
