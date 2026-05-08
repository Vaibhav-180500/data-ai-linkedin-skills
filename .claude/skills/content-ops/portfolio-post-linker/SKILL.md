---
name: portfolio-post-linker
description: Post about my portfolio, link my work, share my GitHub, Netlify, Tableau, showcase a project, write a post with my portfolio link, drive traffic to my site. Takes a portfolio URL and produces two post versions — one without the link (full reach) and one first-comment text (with the link).
allowed-tools: Read, mcp__exa__web_fetch_exa
---

## Instructions

Read before drafting:
- `templates/brand-config.md` — brand identity, portfolio URL, Pillar 3 positioning
- `references/voice-rules.md` — Pillar 3 rules, link placement rule (first comment only)
- `references/algo-rules-2026.md` — §What Kills Reach: external link in body = ~30% reach suppression

The 2026 rule is non-negotiable: the portfolio URL never goes in the post body. Always produce two outputs:
1. **Post version** — no link anywhere in the body
2. **First-comment text** — the link goes here, posted within 5 minutes of publishing

This is not a portfolio page description. The post leads with the problem and the finding — the link is incidental, not the point.

## Steps

1. **Fetch the portfolio page.** Use `mcp__exa__web_fetch_exa` on the provided URL to extract: project title, tech stack, problem context, key outputs or metrics. If the page is sparse, ask for the missing details before drafting.

2. **Extract the 4 story elements:**
   - **Problem context** — what real situation prompted this work (not "I built this to learn X")
   - **What was built** — the specific artifact with named tools (dashboard, pipeline, model, app)
   - **Surprising finding** — one non-obvious result or decision from the build
   - **Invitation to connect** — what the reader can do next (see the live dashboard, fork the repo, reach out)

3. **Select the hook pattern.** Portfolio posts are Pillar 3. Match the dominant angle:
   - Specific build + outcome → P3-C or HF-01
   - Surprising finding as lead → P3-D or HF-10
   - Decision + reason → P3-E

4. **Draft the hook.** 160–200 characters. Lead with the problem or the finding — not "I built a portfolio project."

5. **Draft the post body** (no link):
   - Problem context (1–2 sentences)
   - What was built (1–2 sentences — specific, named tools)
   - Surprising finding (2–3 sentences — the core value; what wasn't obvious)
   - Invitation to connect (1 sentence — what they'll find if they look; no URL)
   - Closing question (1 genuine open question)

6. **Draft the first-comment text:**
   ```
   [Portfolio URL]

   [One sentence: what they'll find there — plain language, no marketing]
   ```

7. **Count characters.** Report hook chars and total post chars (body only, no first comment).

8. **Run quality gate.**

## Output format

```
PILLAR: 3 — [hook pattern e.g. P3-C / HF-01]
FORMAT: [text-only / carousel]
HOOK CHARS: [n]
TOTAL CHARS: [n]

---POST VERSION (no link — full reach)---

[hook]

[problem context]

[what was built]

[surprising finding]

[invitation to connect — no URL]

[closing question]

---FIRST COMMENT (post within 5 min of publishing)---

[portfolio URL]

[one sentence description]
```

## Quality gate

After drafting, run:
1. `domain-humanizer` — strip any portfolio-speak ("check out my work", "excited to share", "proud to present")
2. `post-auditor` — CHECK 6 (no link in body) is the critical check here; run all 11 checks
