---
name: post-auditor
description: Audit, score, review, check, or grade a LinkedIn post draft. Use when you want to verify a post meets all publishing rules before it goes live — hook length, character count, banned words, passive voice, format match, algo compliance, closing question, first comment structure.
allowed-tools: Read
---

## Instructions

Read before auditing:
- `references/voice-rules.md` — all writing rules and pillar definitions
- `references/algo-rules-2026.md` — format, timing, and engagement rules
- `references/hook-library.md` — hook pattern reference for pillar match check
- `references/data-community-benchmarks.md` — engagement calibration

Run every check below in sequence. Score each dimension. Never skip a check because the draft "looks clean."

## Checks

### CHECK 1 — Hook (BLOCKER if fail)
- Count hook characters (everything before the first line break or natural pause)
- PASS: 160–210 chars and delivers the insight directly
- WARN: 100–159 chars (likely underdeveloped)
- FAIL: >210 chars (LinkedIn truncates before insight lands) or <100 chars (too sparse)
- FAIL: Hook teases instead of delivers ("I'll show you why…", "Here's the thing about…")
- FAIL: Hook matches an anti-pattern from hook-library.md §Anti-Pattern Reference

### CHECK 2 — Post length (BLOCKER if fail)
- Count total post characters (hook + body, excluding first comment)
- PASS: 900–1,300 chars
- WARN: 800–899 or 1,301–1,500 chars (borderline)
- FAIL: <800 or >1,500 chars

### CHECK 3 — Banned vocabulary (BLOCKER if any found)
Scan for every word in this list. Flag every match with the line it appears on.
`leverage, streamline, harness, delve, unlock, foster, actionable, robust, seamless, cutting-edge, transformative, innovative, synergy, game-changer, dive deep, it's worth noting, in today's landscape, at the end of the day`
- PASS: zero matches
- FAIL: one or more matches — list each one

### CHECK 4 — Em dashes (BLOCKER if found)
- Scan for `—`
- PASS: none found
- FAIL: any found — must be replaced with `..`

### CHECK 5 — Passive voice
- Scan for passive constructions (was/were/been/being + past participle where the actor is missing or placed after "by")
- PASS: none found
- WARN: 1 instance
- FAIL: 2+ instances

### CHECK 6 — Link in post body (BLOCKER if found)
- Scan for any URL (http/https) or LinkedIn shortlink in the post body
- PASS: no links in body
- FAIL: link found in body — must move to first comment

### CHECK 7 — Hashtag count
- Count hashtags in the post body
- PASS: 2–3 hashtags
- WARN: 0–1 (misses discoverability signal)
- FAIL: >3 (algo-rules-2026.md §Filter 1 — spam flag risk)

### CHECK 8 — Closing question
- Confirm the post ends with a genuine open question
- PASS: specific, answerable question that invites a real response
- WARN: question is present but vague ("What do you think?", "Agree?")
- FAIL: no question, or a CTA masquerading as a question ("Ready to try this?")

### CHECK 9 — First comment
- Confirm a first-comment line exists with the relevant link
- PASS: link is in the first comment, not the body
- FAIL: no first comment line provided
- N/A: post has no external link to share

### CHECK 10 — Format match (algo-rules-2026.md §Format Performance)
- Check declared format against content type:
  - Opinion / hot take → must be text-only (not carousel)
  - Prompt walkthrough → must be carousel (prompt must be visible)
  - Tool comparison with verdict → single image or carousel
  - Project breakdown → carousel or text-only
- PASS: format matches content type
- WARN: format is suboptimal but not wrong
- FAIL: format actively mismatches (e.g. hot take as carousel)

### CHECK 11 — Pillar alignment
- Confirm declared pillar matches the post content
- PASS: content matches pillar definition from voice-rules.md
- FAIL: mismatch between declared pillar and actual content angle

## Output format

```
POST AUDIT REPORT
-----------------
CHECK 1  Hook chars:        [n] — [PASS / WARN / FAIL]
CHECK 2  Post length:       [n] chars — [PASS / WARN / FAIL]
CHECK 3  Banned vocab:      [PASS / FAIL — list matches]
CHECK 4  Em dashes:         [PASS / FAIL]
CHECK 5  Passive voice:     [PASS / WARN / FAIL]
CHECK 6  Link in body:      [PASS / FAIL]
CHECK 7  Hashtag count:     [n] — [PASS / WARN / FAIL]
CHECK 8  Closing question:  [PASS / WARN / FAIL]
CHECK 9  First comment:     [PASS / FAIL / N/A]
CHECK 10 Format match:      [PASS / WARN / FAIL]
CHECK 11 Pillar alignment:  [PASS / FAIL]

BLOCKERS (must fix before posting):
- [list each FAIL with the exact fix required]

WARNINGS (should fix, won't suppress reach):
- [list each WARN]

VERDICT: [READY TO POST / FIX BLOCKERS FIRST / NEEDS REVISION]
```

## Quality gate

This skill is the final gate — do not invoke post-auditor on itself.
Do not invoke domain-humanizer after this skill. If CHECK 3, 4, or 5 fail, instruct the calling skill to re-run domain-humanizer first, then re-audit.
