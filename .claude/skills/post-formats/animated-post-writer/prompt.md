# HTML Template — animated-post-writer
# Self-contained HTML/CSS swim lane animation template.
# Fill all [BRACKETED] slots with values from the diagram map in SKILL.md step 2.
# Do not change any color, font size, animation timing, or layout values.
# Full spec: animation-spec.md
---

## How to Use

1. Copy this template exactly.
2. Replace every [BRACKETED] placeholder with values from the diagram map.
3. Adjust the number of `.lane` blocks (1–3) and `.node` blocks (max 4 per lane) to match the diagram.
4. Save to `outputs/animated/raw/animated-{topic-slug}-{YYYY-MM-DD}.html`.
5. Run `html_to_mp4.js` to render.

Do not add extra lanes, nodes, or CSS beyond what the diagram map requires.

---

## Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080, height=1080">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@800&family=Barlow:wght@600&family=Inter:wght@400;600&display=swap');

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    width: 1080px;
    height: 1080px;
    overflow: hidden;
    background-color: #111118;
    background-image: url("data:image/svg+xml,%3Csvg width='20' height='20' viewBox='0 0 20 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M10 2l4 8-4 8-4-8z' fill='%23FFFFFF' fill-opacity='0.05'/%3E%3C/svg%3E");
    background-size: 20px 20px;
    font-family: 'Inter', sans-serif;
    display: flex;
    flex-direction: column;
    padding: 48px 48px 96px 48px;
    gap: 20px;
  }

  /* ── Swim lane ── */
  .lane {
    flex: 1;
    background: #1E1E2A;
    border: 1px solid #2A2A2A;
    border-radius: 8px;
    padding: 16px 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .lane-label {
    font-family: 'Barlow', sans-serif;
    font-weight: 600;
    font-size: 12px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #E7EC0C;
    margin-bottom: 4px;
  }

  .nodes {
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 0;
    flex: 1;
  }

  /* ── Node box ── */
  .node {
    background: #0E0E0E;
    border: 1px solid #2A2A2A;
    border-radius: 4px;
    padding: 10px 14px;
    font-family: 'Inter', sans-serif;
    font-weight: 600;
    font-size: 13px;
    color: #CFCDC8;
    white-space: nowrap;
    transition: border-color 0.3s ease;
  }

  .node.highlight {
    border-color: #E7EC0C;
  }

  /* ── Connector (SVG arrow between nodes) ── */
  .connector {
    flex: 1;
    height: 2px;
    position: relative;
    display: flex;
    align-items: center;
    min-width: 24px;
  }

  .connector svg {
    width: 100%;
    height: 20px;
    overflow: visible;
  }

  .connector line {
    stroke: #E7EC0C;
    stroke-width: 1.5;
    stroke-dasharray: 5 5;
    animation: dash 1.4s linear infinite;
  }

  .connector polygon {
    fill: #E7EC0C;
  }

  @keyframes dash {
    to { stroke-dashoffset: -20; }
  }

  /* ── Icon circle ── */
  .icon {
    width: 36px;
    height: 36px;
    border-radius: 9999px;
    background: #E7EC0C;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    font-size: 16px;
    color: #0E0E0E;
  }

  /* ── Title bar ── */
  .title-bar {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 88px;
    background: rgba(10, 10, 16, 0.85);
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 48px;
    gap: 4px;
  }

  .title-bar .title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    font-size: 20px;
    color: #FFFFFF;
    line-height: 1.2;
  }

  .title-bar .subtitle {
    font-family: 'Inter', sans-serif;
    font-weight: 400;
    font-size: 13px;
    color: #6B6B65;
  }

  .title-bar .handle {
    position: absolute;
    right: 48px;
    bottom: 20px;
    font-family: 'Barlow', sans-serif;
    font-weight: 600;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #6B6B65;
  }
</style>
</head>
<body>

  <!-- Lane 1 -->
  <div class="lane">
    <div class="lane-label">[LANE 1 LABEL]</div>
    <div class="nodes">
      <div class="node">[NODE 1A]</div>
      <div class="connector">
        <svg><line x1="0" y1="10" x2="100%" y2="10"/><polygon points="100%,6 100%,14 calc(100% + 6px),10"/></svg>
      </div>
      <div class="node highlight">[NODE 1B — highlight]</div>
      <div class="connector">
        <svg><line x1="0" y1="10" x2="100%" y2="10"/><polygon points="100%,6 100%,14 calc(100% + 6px),10"/></svg>
      </div>
      <div class="node">[NODE 1C]</div>
    </div>
  </div>

  <!-- Lane 2 -->
  <div class="lane">
    <div class="lane-label">[LANE 2 LABEL]</div>
    <div class="nodes">
      <div class="icon">[ICON]</div>
      <div class="connector">
        <svg><line x1="0" y1="10" x2="100%" y2="10"/><polygon points="100%,6 100%,14 calc(100% + 6px),10"/></svg>
      </div>
      <div class="node">[NODE 2A]</div>
      <div class="connector">
        <svg><line x1="0" y1="10" x2="100%" y2="10"/><polygon points="100%,6 100%,14 calc(100% + 6px),10"/></svg>
      </div>
      <div class="node">[NODE 2B]</div>
    </div>
  </div>

  <!-- Lane 3 (remove if only 2 lanes needed) -->
  <div class="lane">
    <div class="lane-label">[LANE 3 LABEL]</div>
    <div class="nodes">
      <div class="node">[NODE 3A]</div>
      <div class="connector">
        <svg><line x1="0" y1="10" x2="100%" y2="10"/><polygon points="100%,6 100%,14 calc(100% + 6px),10"/></svg>
      </div>
      <div class="node">[NODE 3B]</div>
    </div>
  </div>

  <!-- Title bar (always present) -->
  <div class="title-bar">
    <div class="title">[CONDENSED HOOK — ≤8 WORDS]</div>
    <div class="subtitle">[TOPIC DESCRIPTOR — e.g. "dbt + Claude API pipeline"]</div>
    <div class="handle">@VAIBHAV-KUMAR1805</div>
  </div>

</body>
</html>
```

---

## Slot Reference

| Slot | Rule |
|---|---|
| `[LANE N LABEL]` | Barlow ALL CAPS, ≤ 4 words, describes the layer (e.g. "SOURCE", "TRANSFORM", "OUTPUT") |
| `[NODE]` | ≤ 4 words, Inter 600, describes one step or component |
| `[NODE — highlight]` | The key step — gets `class="node highlight"` for #E7EC0C border |
| `[ICON]` | Single emoji or Unicode symbol (⚙, ✓, →) rendered in #E7EC0C circle |
| `[CONDENSED HOOK]` | Post hook trimmed to ≤ 8 words — must read at 20px |
| `[TOPIC DESCRIPTOR]` | Tool stack or context, e.g. "BigQuery → dbt → Looker" |

## Lane and Node Limits

- 1–3 lanes maximum — remove unused lane blocks entirely
- 1–4 nodes per lane — remove unused node + connector pairs entirely
- 8 nodes total maximum across all lanes
- Every node pair must have a connector between them — no orphan nodes
