# Contributing to data-ai-linkedin-skills

Thanks for considering a contribution. This repo is a Claude Code skill
pack — most "code" you'll write is Markdown for skills, references, or
templates, with the occasional Python or Node helper in [`lib/`](lib/).

If a post coming out of this repo ever sounds like a content creator
instead of a senior practitioner, that's a bug — and the most valuable
PR you can open.

---

## 1. Quick start

```bash
git clone https://github.com/Vaibhav-180500/data-ai-linkedin-skills.git
cd data-ai-linkedin-skills
./scripts/setup.sh        # idempotent — safe to run again later
git checkout -b <type>/<short-slug>
# ...make changes...
git commit -m "<type>(<scope>): <imperative summary>"
git push origin <branch>
gh pr create
```

See §5 for the branch / PR / commit naming convention.

---

## 2. Adding a new skill

A skill is a directory under [`.claude/skills/`](.claude/skills/) with at
least one `SKILL.md` file. Two top-level groups exist:

- [`.claude/skills/post-formats/`](.claude/skills/post-formats/) — produce a
  specific output (image, carousel, PDF, MP4)
- [`.claude/skills/content-ops/`](.claude/skills/content-ops/) — handle
  workflow steps (planning, commenting, auditing, repurposing)

### Folder structure

```
.claude/skills/<group>/<your-skill-name>/
├── SKILL.md          ← required — the skill's prompt + frontmatter
├── prompt.md         ← optional — long-form system prompt if SKILL.md gets large
├── examples/         ← optional — sample outputs the skill should match
│   ├── good-1.md
│   └── good-2.md
└── references/       ← optional — extra context the skill should read
```

### `SKILL.md` template

Copy this verbatim and fill in the placeholders:

```markdown
---
name: <skill-name>
description: One-sentence trigger description — when should Claude invoke this skill? Be specific. Lead with the verb.
group: post-formats | content-ops
pillars: [1, 2, 3, 4]   # which of the 4 content pillars this skill serves
inputs:
  - name: topic
    type: string
    required: true
outputs:
  - name: post_body
    type: string
---

# <Human-readable skill name>

## Purpose
One paragraph. What does this skill produce, and why does the user
reach for it instead of any of the others?

## Inputs
- `topic` — the subject of the post (string, required)
- ... any other inputs

## Process
Step-by-step instructions Claude should follow. Lean on existing
references — never restate what's already in `templates/brand-config.md`
or `references/voice-rules.md`.

## Outputs
What this skill writes to disk and where. Use `outputs/<group>/<skill>/`.

## Quality checklist
Before returning, the skill must verify:
- [ ] Hook ≤ 210 characters and delivers the insight (not a tease)
- [ ] Total post length 900–1300 characters
- [ ] No banned vocabulary (see voice-rules.md §"Vocabulary banned entirely")
- [ ] No em dashes — use `..` for soft pauses
- [ ] Closing line is one open, genuine question
- [ ] Link goes in the first comment, never in the post body
```

### Quality checklist for a new skill

Before opening a PR, confirm:

- [ ] The skill has a clear, single responsibility — it does **one thing**
      well rather than three things badly.
- [ ] It reads from `templates/brand-config.md` and
      `references/voice-rules.md` rather than duplicating their content.
- [ ] It runs end-to-end in **draft mode** (no API keys set) and prints
      a sensible draft to stdout — Tier 0 must keep working.
- [ ] If it produces a visual, it points to a Canva template ID in
      [`templates/canva-templates.md`](templates/canva-templates.md) §1
      rather than a hard-coded ID.
- [ ] Output is written to `outputs/<group>/<skill-name>/` so it stays
      out of the repo (the `outputs/` tree is gitignored).
- [ ] The `description:` frontmatter line is specific enough that Claude
      knows when to fire the skill — no two skills should have descriptions
      that overlap meaningfully.
- [ ] At least one example lives under `examples/` if the output is
      non-trivial — Claude uses these to calibrate its drafts.

---

## 3. Improving reference files

Two reference files are load-bearing — every skill reads them at runtime:

- [`templates/brand-config.md`](templates/brand-config.md) — visual system
  (colours, type, layout, surface specs)
- [`references/voice-rules.md`](references/voice-rules.md) — writing system
  (hooks, banned vocab, tonal register, pillar rules)

When proposing a change to either:

1. **Show the evidence.** Don't add a new banned word because it "feels
   off" — show 2–3 examples of posts that broke when the word was used,
   or research that says it underperforms.
2. **Update both files together when they conflict.** If a brand-config
   change implies a voice change (or vice versa), the PR must touch both
   in the same commit so the two stay in sync.
3. **Don't add hedges.** A reference file rule is either crisp and
   enforceable ("Hook ≤ 210 chars") or it's not a rule. Soft rules don't
   belong here — they belong in the example outputs.

---

## 4. Touching `lib/` helpers

The Python and Node modules in [`lib/`](lib/) are deliberately small
and dependency-light. Two rules:

1. **No new top-level deps without a strong reason.** The current set
   (`requests`, `python-dotenv`, optional `boto3`, `puppeteer`,
   `@ffmpeg-installer/ffmpeg`) is intentionally lean. If you need
   something else, propose it in the PR description first.
2. **Keep the draft-mode contract.** Anything that talks to an external
   service must work without a key — print a draft to stdout and return
   a sensible mock. See [`lib/publora_client.py`](lib/publora_client.py)
   for the pattern.

---

## 5. Branch, commit, and PR convention

### Branch names

`<type>/<short-slug>` where `<type>` is one of:

- `feat` — new skill, new lib helper, new reference section
- `fix`  — corrects a bug in an existing skill or helper
- `docs` — README, CONTRIBUTING, comments-only changes
- `chore` — dependency bumps, formatting, repo housekeeping

Example: `feat/recap-post-writer`, `fix/url-parser-share-suffix`.

### Commit messages

Conventional Commits style: `<type>(<scope>): <imperative summary>`.
The `<scope>` is the directory or skill being touched.

```
feat(post-formats): add recap-post-writer skill
fix(lib): handle missing slug in url_parser activity URLs
docs(readme): clarify Tier 1 setup steps
chore(canva): paste in real template IDs for carousel + PDF
```

Subject ≤ 72 characters. Body only when the *why* isn't obvious.

### PR titles

Same format as commit messages. The PR description must answer:

1. **What changed?** One paragraph.
2. **Why?** One paragraph — link to the Linear ticket, GitHub issue, or
   real-world problem this fixes.
3. **How was it tested?** Even a "ran the skill in draft mode and
   eyeballed the output" line is fine — but say *something*.

---

## 6. Code of conduct

Be the senior peer in the room — direct, specific, and respectful.
Disagree with ideas, not people. Assume good intent. Confidential
information about employers, clients, or anyone identifiable does not
belong in this repo, examples included. If something feels off, open an
issue privately by emailing `vaibhav.ai.pro@gmail.com` and we'll handle
it quickly.
