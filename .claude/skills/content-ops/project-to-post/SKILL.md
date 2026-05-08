---
name: project-to-post
description: Turn a project into a post, I built this, write a post about my project, here's my GitHub, convert this README, post about what I made, project breakdown, portfolio post. Takes a GitHub URL or README and produces a Pillar 3 LinkedIn post that positions the project as evidence of thinking, not just output.
allowed-tools: Read, Bash
---

## Instructions

Read before drafting:
- `templates/brand-config.md` — Pillar 3 positioning, visual rules
- `references/voice-rules.md` — Pillar 3 rules: name the specific thing, first-person, numbers where they exist
- `references/hook-library.md` — hook patterns P3-A through P3-E / HF-03, HF-05, HF-10
- `references/algo-rules-2026.md` — format selection (carousel or text-only for Pillar 3)

Accept either a GitHub URL or a pasted README as input. Use `lib/github_client.py` to fetch repo metadata from a GitHub URL. Extract the 4 required story elements before drafting. The post positions the project as evidence of thinking — not a feature list, not a capability showcase.

**The post is never a portfolio piece. It is a learning post that happens to have a project in it.**

## Steps

1. **Fetch repo metadata.** If input is a GitHub URL, run:
   ```
   python lib/github_client.py --url [github_url]
   ```
   Extract: repo description, README content, primary language, key files (e.g. requirements.txt, dbt_project.yml). If input is a pasted README, use it directly.

2. **Extract the 4 story elements.** Pull these from the README or metadata — do not invent them:
   - **Business problem** — what real-world problem prompted this build (not "I wanted to learn X")
   - **What was built** — the specific artifact: pipeline, model, dashboard, API, prompt template
   - **Surprising finding** — what did not go as expected during the build; must be non-obvious
   - **Tool decision** — one specific tool or architectural choice and the reason behind it

   If any element is missing or vague, ask for clarification before drafting.

3. **Select the hook pattern.** Match the dominant angle:
   - Surprising finding is the lead → P3-D or HF-10
   - "I was wrong" is the lead → P3-A or HF-05
   - Specific build + outcome is the lead → P3-C or HF-01
   - Failure + fix is the lead → P3-B or HF-03

4. **Draft the hook.** 160–200 characters. Lead with the finding or the verdict — not the project name.

5. **Draft the post body** in this structure:
   - Business problem (1–2 sentences — why this existed at all)
   - What was built (1–2 sentences — specific, named, with tool stack)
   - Surprising finding (2–3 sentences — the non-obvious thing; this is the post's core value)
   - Tool decision (1–2 sentences — the one choice worth explaining and why)
   - Closing question (1 genuine question for practitioners)

6. **Write the first-comment line.** The GitHub URL goes here — never in the post body.

7. **Count characters.** Report hook chars and total post chars.

8. **Run quality gate.**

## Output format

```
PILLAR: 3 — [hook pattern e.g. P3-C / HF-10]
FORMAT: [carousel / text-only]
HOOK CHARS: [n]
TOTAL CHARS: [n]

---POST DRAFT---

[hook]

[business problem]

[what was built]

[surprising finding]

[tool decision]

[closing question]

---FIRST COMMENT---
Full repo: [github URL]
[One sentence describing what it contains — plain text, no marketing language]
```

## Quality gate

After drafting, run:
1. `domain-humanizer` — strip any portfolio-speak, capability-listing, or credential-leading language
2. `post-auditor` — score all 11 checks; verify no link appears in post body
