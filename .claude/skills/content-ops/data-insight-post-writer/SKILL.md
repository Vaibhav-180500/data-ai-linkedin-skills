---
name: data-insight-post-writer
description: Draft, write, create, or generate a LinkedIn post from a data insight, stat, finding, tool result, project outcome, or AI news event. Use when the user gives raw material and wants a finished post ready to publish.
allowed-tools: Read, WebSearch, mcp__exa__web_search_exa
---

## Instructions

Read these files before drafting anything:
- `templates/brand-config.md` — visual rules, signal color, typography
- `references/voice-rules.md` — writing rules, banned words, pillar definitions
- `references/hook-library.md` — hook patterns P1-A through P4-E
- `references/algo-rules-2026.md` — format selection and timing rules
- `.claude/skills/content-ops/data-insight-post-writer/hook-formulas.md` — 10 data-specific formulas

Classify the input into one of 4 pillars:
- **Pillar 1** — AI tools for analysts (tool test, comparison, workflow replacement)
- **Pillar 2** — Prompt engineering for data work (SQL, Python, dbt, BigQuery, Snowflake)
- **Pillar 3** — Real project learnings (what I built, what failed, what I'd change)
- **Pillar 4** — Hot take on AI news (react within 48h; analyst angle; opinion not summary)

## Steps

1. **Classify** the input into Pillar 1–4. State the pillar before drafting.
2. **Select hook pattern** from hook-library.md (P1-A through P4-E). Name it.
3. **Draft the hook** — 160–200 characters. Deliver the insight, don't tease it.
4. **Draft the post body** — 900–1,300 characters total including hook. Use `..` not em dashes. Active voice. Specific numbers. No banned vocabulary (check voice-rules.md §Banned Words).
5. **Select post format** based on algo-rules-2026.md §Format Performance:
   - Opinion / hot take → text-only
   - Prompt walkthrough → carousel (prompt must be visible)
   - Tool comparison → single image or carousel
   - Project breakdown → carousel or text-only
6. **Write the first-comment line** — always include the relevant link here, never in the post body.
7. **Write the closing question** — one genuine question, not rhetorical.
8. **Count characters** — report hook character count and total post character count.
9. **Run quality gate** — invoke `domain-humanizer` then `post-auditor` on the draft.

## Output format

```
PILLAR: [1 / 2 / 3 / 4] — [pattern name e.g. P2-A]
FORMAT: [text-only / single image / carousel / PDF]
HOOK CHARS: [n]
TOTAL CHARS: [n]

---POST DRAFT---

[hook line]

[post body]

[closing question]

---FIRST COMMENT---
[link line]
```

## Quality gate

After drafting, run:
1. `domain-humanizer` — strip any surviving corporate language or AI-sounding phrasing
2. `post-auditor` — score the post and surface any rule violations before showing the final output

Do not show the draft to the user until both gates pass or flag the violations explicitly.
