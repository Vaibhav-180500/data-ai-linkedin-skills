---
name: newsletter-writer
description: Write a newsletter, draft an email, subscriber update, AI for Analysts newsletter, weekly email, draft this week's issue. Pulls 3–5 current sources via Exa, drafts a 400–600 word issue in a fixed 5-part structure, and saves it as a Gmail draft ready to send.
allowed-tools: Read, mcp__exa__web_search_exa, mcp__gmail__create_draft
---

## Instructions

Read before drafting:
- `templates/brand-config.md` — brand identity, newsletter name ("AI for Analysts"), voice personality
- `references/voice-rules.md` — sentence-level rules, banned vocabulary, tonal register

The newsletter is "AI for Analysts." Audience: data analysts and analytics engineers who want practitioner-grade takes on AI tools and workflows — not news summaries, not hype. Every issue must contain one actionable prompt the reader can use immediately.

Use Exa to pull 3–5 current sources before drafting. Sources must be practitioner-written or data-adjacent — no vendor blogs, no press releases. Pull URLs; they go in the source list, not inline in the body.

## Steps

1. **Clarify the topic** if not provided. Ask: what is this issue about? (e.g. "Claude for dbt docs", "new Snowflake Cortex features", "prompt patterns for window functions")

2. **Pull sources.** Search Exa for `"[topic] data analyst" OR "[topic] SQL" OR "[topic] analytics"`. Collect 3–5 URLs with a one-line description of each. Use these to ground the issue — not to summarize them.

3. **Draft the issue** in this exact 5-part structure:

   **Hook** (40–60 words)
   One paragraph. Deliver the main finding or take immediately — no "welcome back" opener, no "this week in AI." Start with the thing that made this issue worth writing.

   **Main insight** (100–150 words)
   The core idea with enough depth to be useful. Specific to data analyst workflows. Ground it in at least one source from the Exa pull.

   **Tool or technique highlight** (80–120 words)
   One specific tool or technique. What it does for analysts. One concrete use case with a named task (SQL generation, dbt docs, schema review). Not a product review — one practitioner observation.

   **One actionable prompt** (60–100 words)
   A prompt the reader can copy and run today. Format it as a code block. Include the model it was tested on and the data task it solves.

   **Closing question** (20–30 words)
   One genuine open question. Invites a reply — not rhetorical, not a CTA. Answerable in 2–3 sentences by a practitioner.

4. **Count words.** Target 400–600 words total. Report the count.

5. **Write the subject line.** One line, under 60 characters, no clickbait. Deliver the topic plainly.

6. **Create the Gmail draft.** Use `mcp__gmail__create_draft` with:
   - To: [ask user for recipient list or leave blank]
   - Subject: [drafted subject line]
   - Body: [full issue text, plain text format]

7. **Run quality gate.**

## Output format

```
WORD COUNT: [n]
SUBJECT LINE: [line]
SOURCES USED:
- [URL] — [one-line description]
- ...

---NEWSLETTER DRAFT---

[Hook]

[Main insight]

[Tool or technique highlight]

[Actionable prompt — code block]

[Closing question]

---GMAIL DRAFT STATUS---
[CREATED / FAILED — reason]
```

## Quality gate

After drafting, run:
1. `domain-humanizer` — strip any newsletter-genre filler ("this week's edition", "let's dive in", "hope you enjoy")
2. `post-auditor` — skip CHECK 7 (hashtags) and CHECK 10 (format match); run all other checks for voice and banned vocab compliance
