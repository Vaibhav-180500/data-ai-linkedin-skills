# data-ai-linkedin-skills

> A complete Claude Code skill pack for shipping high-quality LinkedIn
> content as a data analyst. **Works out of the box. Zero setup.**

Built by a data analyst, for data analysts. Drafts, designs, and
optionally schedules four-pillar LinkedIn content that sounds like
a senior practitioner — not a content creator who read about it.

---

## What it does

Drop the `.claude/` folder into any Claude Code project and you get
ready-made skills for every part of a LinkedIn workflow:

- Plan a week of posts across four content pillars
- Draft single images, carousels, PDFs, and animated diagrams
- Convert GitHub repos and portfolio projects into posts
- Audit drafts against the brand voice rules
- Comment on community posts in your voice
- Build trend reports, lead magnets, and newsletters
- Track post performance via Shield → BigQuery → Looker Studio

Every skill respects [`templates/brand-config.md`](templates/brand-config.md)
and [`references/voice-rules.md`](references/voice-rules.md) — one
source of truth for visual + verbal style. Change either, and every
skill picks up the change immediately.

---

## Post types you can generate

| Format             | Output            | Tools needed (beyond Claude Code) | Example topic                                                |
|--------------------|-------------------|------------------------------------|--------------------------------------------------------------|
| Text-only post     | Markdown          | None                               | "I replaced my SQL review process with one Claude prompt."   |
| Single image       | PNG (1080×1080)   | Canva MCP **or** Recraft           | "AI changed how I write SQL." with brand-styled visual       |
| Carousel           | PDF (1080×1080×N) | Canva MCP                          | "5 prompts that replaced my dbt docs workflow"               |
| PDF post           | PDF (1080×1350×N) | Canva MCP                          | "The 2026 AI for Analysts Playbook"                          |
| Animated diagram   | MP4 (1080×1080)   | Puppeteer + FFmpeg                 | "How a modern dbt pipeline works — with AI in the loop"      |
| Hot take (Pillar 4)| Any of the above  | Exa (for breaking news context)    | "Claude Code MCP just dropped. Here's what changes for analysts." |
| First-comment link | Markdown          | None                               | Auto-generated for every post that has an external URL       |
| Community comment  | Markdown          | None                               | "Drafted 200–350 char reply to a peer's data-eng post"       |

---

## Tiered install

You don't need to set up everything to start. Pick the tier you actually
need today and add more later — every tier is a strict superset of the
one below.

### Tier 0 — Copy-paste mode (zero setup)

What you get: text-only posts, comment drafting, content planning,
post auditing, draft-mode output for every format (printed to stdout
instead of posted).

```bash
git clone https://github.com/Vaibhav-180500/data-ai-linkedin-skills.git
cd data-ai-linkedin-skills
claude            # opens Claude Code in this dir; skills auto-load
```

That's it. Try `/post-formats:single-image-post-writer` and paste the
generated draft into LinkedIn.

### Tier 1 — Designed visuals (Canva + Recraft)

What you add: branded single images, carousels, PDFs — auto-generated
in your brand colours, fonts, and layout.

```bash
./scripts/setup.sh        # installs Python + Node deps, creates .env
```

Then fill in `.env`:

```
RECRAFT_API_TOKEN=...     # https://www.recraft.ai/
EXA_API_KEY=...           # https://exa.ai/        (only needed for hot takes)
```

And connect the OAuth-based MCPs once via Claude Code:

```
/mcp connect canva
/mcp connect notion       # optional — for the Notion content calendar
```

### Tier 2 — Full pipeline (animated posts + scheduling + analytics)

What you add: animated diagram MP4s, automated publishing via Publora,
asset hosting via Cloudflare R2 or Vercel Blob, performance tracking
via Shield → BigQuery.

```bash
brew install ffmpeg       # required for animated MP4 generation
./scripts/setup.sh
```

Add to `.env`:

```
PUBLORA_API_KEY=...
CLOUDFLARE_R2_ACCESS_KEY=...
CLOUDFLARE_R2_SECRET_KEY=...
CLOUDFLARE_R2_BUCKET=...
CLOUDFLARE_R2_ENDPOINT=...
CLOUDFLARE_R2_PUBLIC_URL=...
GITHUB_TOKEN=...          # optional — raises rate limit for project-to-post
```

Then optionally import [`scripts/n8n-workflow.json`](scripts/n8n-workflow.json)
into n8n for fully automated Notion → Claude → Publora → Calendar
publishing.

---

## One-click install (Claude Code)

```bash
claude code install Vaibhav-180500/data-ai-linkedin-skills
```

This clones the repo into `~/.claude/installed/data-ai-linkedin-skills`
and registers every skill under `.claude/skills/` in your global
skill catalogue. From any Claude Code session you can then run:

```
/post-formats:carousel-post-writer
/content-ops:content-planner
/content-ops:community-commenter
```

---

## Repo layout

```
.claude/skills/
  content-ops/        ← planning, drafting, commenting, auditing
  post-formats/       ← single-image, carousel, pdf, animated
templates/
  brand-config.md     ← THE brand source of truth (colours, type, layout)
  canva-templates.md  ← Canva template IDs + placeholder convention
references/
  voice-rules.md      ← THE writing source of truth (hooks, vocab, structure)
lib/
  url_parser.py       ← LinkedIn URL → URN
  publora_client.py   ← Publora REST wrapper (draft mode if no key)
  github_client.py    ← Repo metadata + README fetcher
  upload_asset.py     ← R2 / Vercel Blob uploader
  html_to_mp4.js      ← Puppeteer + FFmpeg HTML→MP4 renderer
analytics/
  shield-schema.md    ← Shield CSV → BigQuery field map + DDL
  looker-studio-template.md  ← 4-chart dashboard build guide
scripts/
  setup.sh            ← One-command setup (idempotent)
  n8n-workflow.json   ← Notion → Claude → Publora → Calendar
outputs/              ← Skill outputs land here (gitignored by default)
```

---

## The four content pillars

Every skill in this repo is wired to one or more of these pillars
(see [`references/voice-rules.md`](references/voice-rules.md) §"Content Pillar Rules"
for the full rubric):

1. **AI tools for analysts** — comparisons, copilots, workflows
2. **Prompt engineering for data work** — SQL, Python, dbt, BigQuery, Snowflake
3. **Real project learnings** — what I built, what failed, what I'd change
4. **Hot takes on AI news** — react within 48h of a major release;
   always tie back to a data/analyst use case

Pillar 4 posts target a 3.3x comment-ratio multiplier per the Q2 2026
LinkedIn Intelligence Report — see [`analytics/looker-studio-template.md`](analytics/looker-studio-template.md)
Chart 4 for the running test of that claim.

---

## Built by a data analyst, for data analysts

I'm Vaibhav. I'm a data analyst in Paris. I built this because every
LinkedIn content tool I've tried writes like a marketing intern.
This one writes like the senior analyst sitting next to you who just
shipped the dashboard and is now telling you what they learned.

If a post coming out of this repo sounds like a content creator, please
[open an issue](https://github.com/Vaibhav-180500/data-ai-linkedin-skills/issues) —
that's the bug bar.

- LinkedIn: [@vaibhav-kumar1805](https://www.linkedin.com/in/vaibhav-kumar1805)
- Portfolio: [vaibhav-kumar-analyst.netlify.app](https://vaibhav-kumar-analyst.netlify.app)
- GitHub: [@Vaibhav-180500](https://github.com/Vaibhav-180500)

---

## GitHub topics

When you publish your fork, add these topics so the right people find it:

```
claude-code  linkedin  data-analytics  ai-tools  claude-skills
content-creation  data-engineering
```

---

## Contributing

PRs welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md) for skill template,
quality checklist, and PR naming convention.

## License

MIT — see [`LICENSE`](LICENSE).
