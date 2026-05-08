---
name: ai-tool-explainer
description: Explain this AI tool, tool breakdown, compare tools, write a post about [tool], what is [tool] for data analysts, review this tool, how I use [tool]. Produces a post draft (900–1300 chars) and a visual brief for the single-image-post-writer skill.
allowed-tools: Read, mcp__exa__web_search_exa
---

## Instructions

Read before drafting:
- `templates/brand-config.md` — visual rules for the accompanying image brief
- `references/voice-rules.md` — Pillar 1 rules: compare on a specific task, give a verdict, no hedging
- `references/hook-library.md` — hook patterns P1-A through P1-E and HF-01, HF-04, HF-08, HF-09
- `references/algo-rules-2026.md` — format selection (single image for tool verdict, carousel for walkthrough)

Use Exa to find 2–3 real practitioner write-ups of the tool before drafting. Practitioner sources only — no vendor marketing, no press releases. The post follows a fixed 4-part structure. The output includes a post draft and a visual brief.

## Steps

1. **Search Exa.** Run `mcp__exa__web_search_exa` for `"[tool name] data analyst" OR "[tool name] SQL" OR "[tool name] dbt"`. Extract 2–3 practitioner observations (blog posts, GitHub discussions, Reddit threads). Note what real users found surprising or limiting.

2. **Classify the post.** Determine which Pillar 1 hook pattern fits:
   - Tool comparison with a verdict → P1-A or HF-01
   - Hidden capability → P1-B or HF-04
   - Failure mode + workaround → P1-C or HF-03
   - Stack-specific recommendation → P1-E or HF-08

3. **Draft the hook.** 160–200 characters. Deliver the verdict or finding — don't tease it.

4. **Draft the post body** using the 4-part structure (in this exact order):
   - **What it does** — one short paragraph, specific to a data analyst use case (not the vendor pitch)
   - **How I used it** — one concrete example with a named task (SQL generation, dbt docs, schema review)
   - **What surprised me** — the non-obvious finding from real use; must be specific, not generic praise or dismissal
   - **Who it's for** — named audience with named conditions (e.g. "analysts in Snowflake environments running 50+ models")

5. **Write the closing question.** One genuine open question targeting practitioners, not general professionals.

6. **Count characters.** Report hook chars and total post chars.

7. **Write the visual brief** for single-image-post-writer:
   - Headline: the verdict or surprising finding in ≤ 8 words
   - Sub-line: the specific use case or condition in ≤ 12 words
   - Variant: light (default) or dark (use dark for myth-busting or failure posts)
   - Stat or key number to highlight in signal yellow (#E7EC0C), if one exists

8. **Run quality gate.**

## Output format

```
PILLAR: 1 — [hook pattern e.g. P1-A / HF-01]
FORMAT: [single image / carousel]
HOOK CHARS: [n]
TOTAL CHARS: [n]

---POST DRAFT---

[hook]

What it does
[paragraph]

How I used it
[paragraph]

What surprised me
[paragraph]

Who it's for
[paragraph]

[closing question]

---FIRST COMMENT---
[link to tool or relevant resource]

---VISUAL BRIEF (for single-image-post-writer)---
Headline:  [≤8 words]
Sub-line:  [≤12 words]
Variant:   [light / dark]
Stat:      [number to highlight in #E7EC0C, or none]
```

## Quality gate

After drafting, run:
1. `domain-humanizer` — strip any vendor-adjacent language, hollow superlatives, or AI-sounding phrasing
2. `post-auditor` — score all 11 checks before showing final output
