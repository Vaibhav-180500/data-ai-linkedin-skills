---
name: community-commenter
description: Comment on a LinkedIn post, reply to this post, write a comment, engage with this post, draft a response to this post. Takes a post URL and Vaibhav's perspective, runs a signal check first, then drafts a 200–350 character comment that adds real value.
allowed-tools: Read, mcp__exa__web_fetch_exa
---

## Instructions

Read before drafting:
- `references/voice-rules.md` — comment voice rules (§Comment Voice): same register as posts, no hollow agreement
- `templates/brand-config.md` — brand personality: senior analyst explaining to a peer

Two required inputs:
1. **The post** — URL or pasted text
2. **Vaibhav's perspective** — what he actually thinks about it

If either is missing, ask before running the signal check.

**The signal check runs before any draft.** A comment that doesn't add signal does not get drafted — not even a weak version. Ask for a different angle instead.

## Steps

1. **Fetch the post.** If a URL is provided, use `mcp__exa__web_fetch_exa` to retrieve the post text. If pasted directly, use as-is.

2. **Run the signal check.** Score the proposed comment against these three criteria:

   | Signal type | What it looks like |
   |---|---|
   | Adds a finding | Names a specific data point, result, or personal observation that the post didn't include |
   | Disagrees with data | Pushes back on a claim using a specific counter-example or named experience — not opinion |
   | Extends the insight | Takes the post's point one step further with a named use case, condition, or implication |

   **PASS:** At least one criterion is clearly met.
   **FAIL:** The comment would primarily affirm, summarize, or react without adding new information.

   If FAIL: state why it fails, then ask for a different angle. Do not draft.

3. **Draft the comment.** 200–350 characters. Rules:
   - No "great post", "this resonates", "so true", "love this", "well said"
   - No hollow agreement — even subtle forms ("totally agree, and also...")
   - Start with the substance, not with a reference to the post or its author
   - Active voice, specific, no banned vocabulary (voice-rules.md §Sentence-Level Rules)
   - `..` not `—`

4. **Count characters.** Report exact count.

5. **Run quality gate.**

## Output format

```
---SIGNAL CHECK---
Perspective received: [one-line summary of Vaibhav's angle]
Signal type:         [Adds finding / Disagrees with data / Extends insight / FAIL]
Check result:        [PASS — reason] OR [FAIL — reason + ask for different angle]

---COMMENT DRAFT--- (only if PASS)

[comment text]

CHARS: [n]
```

## Quality gate

After drafting (if signal check passed), run:
1. `domain-humanizer` — strip any hollow openers, corporate phrasing, or em dashes
2. `post-auditor` — run CHECK 3 (banned vocab), CHECK 4 (em dashes), CHECK 5 (passive voice) only; skip all other checks (they are post-specific, not comment-specific)
