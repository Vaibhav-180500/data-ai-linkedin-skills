# Hook Formulas — data-ai-linkedin-skills
# 10 formulas for data/AI practitioner content. Each: name + pattern + 2 worked examples.
# Use alongside hook-library.md. These go deeper on structure; hook-library.md covers pillar matching.
# Hard ceiling: 210 characters. Target: 160–200. Count before finalizing.
---

## HF-01 — The Verdict

**When to use:** You ran a real comparison and have a clear winner. Name the loser, name the winner, name the task.

**Pattern:**
`I tested [Tool A] vs [Tool B] for [specific data task]. [Tool B] won. Here's the output that decided it.`

**Example 1 (Pillar 1 — tool comparison):**
`I tested Gemini vs Claude for generating dbt model descriptions from raw schema DDL. Claude won on column-level accuracy. Here's the side-by-side output.`
(152 chars)

**Example 2 (Pillar 2 — prompt engineering):**
`I tested two prompt structures for BigQuery window function generation. The one with schema context first won by 3 fewer corrections per query. Here's both prompts.`
(165 chars)

---

## HF-02 — The Time Swap

**When to use:** You have a before and after time number. Both must be real or rounded estimates. Never vague ("much faster").

**Pattern:**
`[Task] used to take [X minutes/hours]. Now it takes [Y]. The [prompt/tool/workflow] that changed it:`

**Example 1 (Pillar 2 — prompt engineering):**
`Writing Snowflake stored procedure docs used to take me 40 minutes per proc. Now it takes 6. The prompt that changed it:`
(120 chars)

**Example 2 (Pillar 1 — AI tools):**
`My weekly data quality check report used to take 3 hours to write. Now it takes 20 minutes. Claude does the first draft from my SQL output.`
(140 chars)

---

## HF-03 — The Failure Reveal

**When to use:** Something didn't work. The actual reason must be non-obvious. The fix must exist and appear in the post body.

**Pattern:**
`[Project/tool/prompt] didn't work. Not because of [common assumption] — because of [actual, specific reason]. Here's the fix.`

**Example 1 (Pillar 3 — project learnings):**
`My Claude-assisted dbt pipeline didn't work. Not because the prompts were bad — because I never gave it the upstream model dependencies. Here's the fix.`
(153 chars)

**Example 2 (Pillar 2 — prompt engineering):**
`My SQL generation prompt kept hallucinating column names. Not because Claude was wrong — because my schema had 180+ fields and I pasted all of them. Here's the fix.`
(165 chars)

---

## HF-04 — The Hidden Capability

**When to use:** A tool does something useful that most data analysts haven't found yet. Genuinely underused — not just new.

**Pattern:**
`[Tool] can [specific capability]. Most analysts using it for [common use] haven't found this yet. Here's exactly how.`

**Example 1 (Pillar 1 — AI tools):**
`Cursor can read your dbt project's schema.yml and generate column-level descriptions for every model in one pass. Most analysts use it just for Python. Here's how.`
(163 chars)

**Example 2 (Pillar 1 — AI tools):**
`Claude can diff two SQL queries and explain the logical difference in plain English. Useful for reviewing migration scripts. Most skip this entirely. Here's the prompt.`
(168 chars)

---

## HF-05 — The Wrong Assumption

**When to use:** You held a belief, a real project changed it. The belief must be specific and the cause of the change must be named.

**Pattern:**
`I was wrong about [specific belief about data work or AI tools]. [What changed my mind — one concrete sentence].`

**Example 1 (Pillar 3 — project learnings):**
`I was wrong about AI being useless for exploratory data analysis. One dbt project with 60 tables and no documentation changed my mind in a week.`
(144 chars)

**Example 2 (Pillar 1 — AI tools):**
`I was wrong about Cursor being just a code editor for developers. It cut my BigQuery query review time by 35% in the first month. Here's how I use it.`
(151 chars)

---

## HF-06 — The Analyst Angle

**When to use:** Major AI news dropped. You have a specific opinion on what it means for data analysts — not a summary, an angle. Must post within 48h.

**Pattern:**
`Everyone is talking about [AI news event] as a [common framing]. Here's what it actually changes for data analysts working in [specific stack/workflow].`

**Example 1 (Pillar 4 — hot take):**
`Everyone is talking about Claude Code as a developer tool. Here's what it actually changes for analysts who write dbt models and BigQuery SQL every day.`
(152 chars)

**Example 2 (Pillar 4 — hot take):**
`Everyone is calling Gemini's new context window a research tool upgrade. Here's what it actually means for analysts running multi-table SQL generation prompts.`
(160 chars)

---

## HF-07 — The Named Pattern

**When to use:** You have a reusable prompt structure. Give it a name. The name makes it memorable and saveable.

**Pattern:**
`I call this the "[descriptive name]" prompt. It works for [specific data task] every time. Here's the full template.`

**Example 1 (Pillar 2 — prompt engineering):**
`I call this the "schema-first" prompt. It works for generating accurate BigQuery CTEs every time — without hallucinated column names. Here's the full template.`
(161 chars)

**Example 2 (Pillar 2 — prompt engineering):**
`I call this the "explain-then-rewrite" prompt. It works for debugging broken SQL window functions in Snowflake every time. Here's the full template.`
(149 chars)

---

## HF-08 — The Stack Specific

**When to use:** Your recommendation applies only in a specific tool stack. Narrowing it makes the hook more credible, not less.

**Pattern:**
`If you're using [Tool A] for [task] in [specific stack], try [Tool B or approach] instead. The difference on [specific output metric] is worth it.`

**Example 1 (Pillar 1 — AI tools):**
`If you're using ChatGPT for dbt model documentation in a Snowflake warehouse, try Claude instead. Column description accuracy is noticeably better on multi-join models.`
(168 chars)

**Example 2 (Pillar 2 — prompt engineering):**
`If you're prompting Claude for recursive CTE logic without pasting your table DDL first, you're getting wrong results. The fix is one extra step. Here's the prompt.`
(165 chars)

---

## HF-09 — The Reality Check

**When to use:** New AI capability has hype. You've tested it. There's a specific gap between what's claimed and what it does for data work. Be precise — no vague skepticism.

**Pattern:**
`[AI tool/feature] looks impressive on [claimed capability]. Here's what it can't do yet for analysts working in [specific environment].`

**Example 1 (Pillar 4 — hot take):**
`Gemini's SQL generation looks impressive in demos. Here's what it can't do yet for analysts working in multi-schema Snowflake environments with custom data types.`
(162 chars)

**Example 2 (Pillar 4 — hot take):**
`Claude Code's agent mode looks impressive for developers. Here's what it can't do yet for analysts who need it to read live BigQuery schemas and generate tested SQL.`
(165 chars)

---

## HF-10 — The Practitioner Tax

**When to use:** You learned something the hard way that no tutorial, doc, or course covered. The lesson must be transferable to other data practitioners.

**Pattern:**
`Nobody told me [specific non-obvious reality of using AI for data work]. I found out [how — one sentence].`

**Example 1 (Pillar 3 — project learnings):**
`Nobody told me Claude hallucinates join keys when your schema has tables with identical column names. I found out three hours into a production migration.`
(153 chars)

**Example 2 (Pillar 3 — project learnings):**
`Nobody told me that pasting your entire dbt project into a prompt context doesn't help — it makes the output worse. I found out after two weeks of bad model docs.`
(163 chars)

---

## Anti-patterns — Never use these shapes

| Shape | Why it fails |
|---|---|
| "Here's what [tool] can do for data teams" | No insight in hook — reader has no reason to stop |
| "As a data analyst, I've been testing…" | Credentials opener — leads with identity not finding |
| "5 things about [tool] every analyst should know" | List promise with no delivered value in the hook |
| "[Tool] is a game-changer for data work" | Banned vocabulary + zero specificity |
| "Have you ever wondered why [data task] is so hard?" | Question hook — always less effective than a statement |

---

## Cross-references

- Pillar assignment before picking a formula: voice-rules.md §Content Pillar Rules
- Pattern codes P1-A through P4-E: hook-library.md
- 210-character ceiling: algo-rules-2026.md §Filter 1
- Banned vocabulary check: voice-rules.md §Banned Words
