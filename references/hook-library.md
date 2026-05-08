# Hook Library — Vaibhav Kumar
# data-ai-linkedin-skills
# Written for Claude: use this before writing any LinkedIn post hook.
# The hook = first 210 characters. Must deliver the insight, not tease it.
# Count characters before finalizing. LinkedIn cuts at 210.
---

## How to Use This File

Pick the hook pattern that matches the post type. Fill in the bracketed slots with specifics. Never use a hook as-is — always adapt with real numbers, real tool names, real outcomes. A hook with a placeholder is worse than no hook.

Check character count. 210 is the hard ceiling. Aim for 160–200 so the hook lands completely before the cutoff.

---

## Pillar 1 — AI Tools for Analysts

**P1-A: Unexpected result from a tool test**
`I spent [X hours] testing [Tool A] vs [Tool B] for [specific task]. [Tool B] won. Not even close.`
Use when: you ran a real comparison and have a clear verdict. Never use without the verdict in the hook.
Example: `I spent 3 hours testing Claude vs. ChatGPT for writing BigQuery window functions. Claude won. Not even close.` (117 chars)

**P1-B: Tool does something analysts don't know it can do**
`[Tool] can [specific capability most analysts haven't used]. I've been using it for [X weeks]. Here's exactly how.`
Use when: the capability is genuinely underused, not just new.
Example: `Cursor can read your dbt schema and generate Jinja macros from plain English. I've been using it for 3 weeks. Here's exactly how.` (131 chars)

**P1-C: Tool fails in a specific, named way**
`[Tool] is bad at [specific task]. Not in a vague way — it [specific failure mode]. Here's the workaround.`
Use when: the failure is concrete and the fix exists. Don't post tool criticism without the fix.
Example: `ChatGPT is bad at writing CTEs for recursive hierarchies. Not in a vague way — it drops the anchor clause 60% of the time. Here's the workaround.` (148 chars)

**P1-D: Workflow replacement**
`I replaced [old workflow step] with [tool + specific prompt type]. Saves [X minutes] per [frequency].`
Use when: you have a real time number. Estimate if needed, but round it.
Example: `I replaced my manual data quality checks with a Claude prompt template. Saves 25 minutes per pipeline review.` (111 chars)

**P1-E: Tool comparison with a specific constraint**
`If you're using [Tool] for [task] in [specific stack], switch to [Tool B]. The difference on [specific output] is significant.`
Use when: the recommendation is stack-specific, not general.
Example: `If you're using ChatGPT for dbt model documentation in a Snowflake warehouse, try Claude instead. The column description quality is significantly better.` (152 chars)

---

## Pillar 2 — Prompt Engineering for Data Work

**P2-A: Before/after time savings with exact prompt type**
`[Task] used to take me [X minutes]. Now it takes [Y minutes]. The prompt that changed it:`
Use when: you have the actual prompt to show in the post body. This hook only works if the prompt follows.
Example: `Writing dbt model descriptions used to take me 35 minutes per model. Now it takes 4. The prompt that changed it:` (113 chars)

**P2-B: Prompt pattern named and claimed**
`I call this the [descriptive name] prompt. It works for [specific SQL/Python/dbt task] every time.`
Use when: the pattern is reusable and the name makes it memorable.
Example: `I call this the "explain-then-rewrite" prompt. It works for debugging broken SQL logic in BigQuery every time.` (111 chars)

**P2-C: Prompt failure + fix**
`My first prompt for [task] was wrong. Here's what it produced, why it failed, and what I changed.`
Use when: showing the wrong output is as instructive as the right one. Don't skip the wrong version.
Example: `My first prompt for generating Snowflake stored procedures was wrong. Here's what it produced, why it failed, and what I changed.` (130 chars)

**P2-D: Context injection revelation**
`[Tool] writes better [SQL/Python/dbt code] when you give it [specific context type] first. Most people skip this step.`
Use when: the insight is about prompt setup, not the prompt itself.
Example: `Claude writes better BigQuery SQL when you paste your schema DDL first. Most people skip this step.` (100 chars)

**P2-E: Model-specific prompt behavior**
`[Model] handles [specific data task] differently than [other model]. The output that proves it:`
Use when: you have a side-by-side output to show. Don't claim model differences without evidence.
Example: `Claude Sonnet handles ambiguous JOIN logic differently than GPT-4o. The output that proves it:` (95 chars)

---

## Pillar 3 — Real Project Learnings

**P3-A: I was wrong**
`I was wrong about [specific belief]. Here's what changed my mind.`
Use when: the belief is specific and the change was caused by a concrete experience, not general drift.
Example: `I was wrong about AI being useless for exploratory data analysis. One project changed my mind.` (96 chars)

**P3-B: What failed and why**
`[Project] didn't work. Not because of [common assumption] — because of [actual reason]. Here's what I'd do differently.`
Use when: the actual reason is non-obvious and the lesson is transferable.
Example: `My AI-assisted data pipeline didn't work. Not because the prompts were bad — because I gave Claude no schema context. Here's what I'd do differently.` (152 chars)

**P3-C: Specific build with a specific outcome**
`I built [specific thing] using [tool stack]. It [specific measurable result]. Here's the full breakdown.`
Use when: the outcome is measurable. Estimate if needed. Never omit it.
Example: `I built a dbt documentation generator using Claude API + Python. Cut our docs lag from 3 weeks to 2 days. Here's the full breakdown.` (133 chars)

**P3-D: The thing nobody tells you**
`Nobody told me [specific practical reality of doing X]. I found out the hard way.`
Use when: the reality is genuinely non-obvious to someone who hasn't done the thing.
Example: `Nobody told me Claude hallucinates column names when your schema has 200+ fields. I found out the hard way.` (107 chars)

**P3-E: Decision I made and why**
`I chose [Tool/approach A] over [Tool/approach B] for [project]. Here's the exact reason.`
Use when: the reason is specific and defensible, not taste-based.
Example: `I chose dbt Cloud over a custom Airflow DAG for our transformation layer. Here's the exact reason.` (99 chars)

---

## Pillar 4 — Hot Takes on AI News

**P4-A: Redirect the conversation**
`Everyone is talking about [news event] for the wrong reason. Here's what actually matters for data analysts.`
Use when: the public discourse is missing the niche angle. Post within 48h.
Example: `Everyone is talking about Claude Code's MCP rollout as a developer tool. Here's what actually matters for data analysts.` (121 chars)

**P4-B: Analyst-specific implication nobody named**
`[AI news event] just happened. I haven't seen anyone explain what this means for [specific analyst workflow]. I will.`
Use when: the implication for the data niche is genuinely missing from the discourse.
Example: `Gemini's new context window just doubled. I haven't seen anyone explain what this means for analysts running multi-table SQL generation. I will.` (144 chars)

**P4-C: Tool decision changed by news**
`[News] changes the tool decision for [specific use case]. Here's how I'm updating my stack.`
Use when: you can name the specific workflow or tool decision the news affects.
Example: `OpenAI's o3 pricing change affects the tool decision for automated data quality checks. Here's how I'm updating my stack.` (121 chars)

**P4-D: Prediction with a named condition**
`[News] will matter for data analysts only if [specific condition]. That condition is [met / not met yet].`
Use when: you have a specific take on whether the news is relevant to the niche right now vs. later.
Example: `Claude Code's agent mode will matter for data analysts only if it can read live warehouse schemas. That capability isn't there yet.` (132 chars)

**P4-E: Practitioner reality check**
`[New AI tool/feature] looks impressive. Here's what it can't do yet for actual data work.`
Use when: the hype-to-reality gap for the niche is worth naming. Specific limitations only — no vague skepticism.
Example: `Gemini's SQL generation looks impressive. Here's what it can't do yet for analysts working in multi-schema Snowflake environments.` (131 chars)

---

## Anti-Pattern Reference

Every hook below fails. Do not use these shapes:

| Anti-pattern | Why it fails |
|---|---|
| "Here are 5 things about [topic]..." | Promises content instead of delivering insight |
| "In today's AI landscape..." | Vague opener, no specificity, loses the first 30 chars |
| "As a data analyst, I've noticed..." | Credentialing opener — leads with identity not insight |
| "Have you ever wondered why..." | Question hook — Vaibhav leads with statements |
| "This is a game-changer for data teams." | Banned vocabulary + no specificity |
| "I've been thinking about [topic] a lot lately..." | No insight delivered, pure setup |
| "Thread 🧵" | Not a hook — it's an announcement |
| "[Big number]% of data analysts are doing X wrong." | Fake precision without a named source |
| "The future of data analytics is..." | Macro prediction, no practitioner utility |
| "AI is changing everything." | Zero specificity, maximum scroll-past rate |

---

## Character Count Reference

Target range: 160–200 characters for the hook line(s).

| Length | Assessment |
|---|---|
| Under 100 chars | Too short — likely underdeveloped, missing specificity |
| 100–160 chars | Good — specific, complete, room to breathe |
| 160–200 chars | Ideal — fully developed insight before the cutoff |
| 200–210 chars | Tight — verify it doesn't cut mid-sentence in LinkedIn preview |
| Over 210 chars | Fails — LinkedIn adds "see more" before the insight lands |

---

## Cross-References

- Hook pattern names (P1-A through P4-E) map to Pillar definitions: voice-rules.md §Content Pillar Rules
- 210-character rule source: brand-config.md §9
- Banned vocabulary check before finalizing any hook: voice-rules.md §Sentence-Level Rules
- Post-level structure after the hook: voice-rules.md §Post Structure
