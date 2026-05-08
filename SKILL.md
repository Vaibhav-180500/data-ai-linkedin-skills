---
name: data-ai-linkedin-skills
description: Root router for Vaibhav Kumar's LinkedIn content system. Routes to the correct skill based on user intent. Covers 4 post formats (single image, carousel, PDF, animated) and 9 content-ops skills for data analysts and AI practitioners.
---

## Routing

Match user intent to the correct skill and invoke it immediately.

| If the user says…                                              | Invoke skill                                          |
|----------------------------------------------------------------|-------------------------------------------------------|
| single image, one-slide, stat post, visual post               | post-formats/single-image-post-writer                 |
| carousel, slides, swipe, multi-slide                          | post-formats/carousel-post-writer                     |
| PDF post, long-form guide, downloadable                       | post-formats/pdf-post-writer                          |
| animated, video, motion, MP4, diagram animation               | post-formats/animated-post-writer                     |
| write a post, data insight, LinkedIn post, draft a post       | content-ops/data-insight-post-writer                  |
| humanize, too corporate, sounds like AI, strip jargon         | content-ops/domain-humanizer                          |
| audit, review this post, score this, check this post         | content-ops/post-auditor                              |
| plan content, content calendar, what to post, schedule        | content-ops/content-planner                           |
| explain this AI tool, tool breakdown, compare tools           | content-ops/ai-tool-explainer                         |
| I built, project post, turn this project, what I made         | content-ops/project-to-post                           |
| newsletter, email draft, subscriber update                    | content-ops/newsletter-writer                         |
| comment on, reply to, engage with this post                   | content-ops/community-commenter                       |
| portfolio, link my work, netlify, showcase project            | content-ops/portfolio-post-linker                     |

## Always read before writing any post

- `templates/brand-config.md` — visual rules, colors, typography
- `references/voice-rules.md` — writing rules, banned words, structure
- `references/hook-library.md` — hook patterns by pillar
- `references/algo-rules-2026.md` — format and timing decisions
- `references/data-community-benchmarks.md` — engagement calibration
