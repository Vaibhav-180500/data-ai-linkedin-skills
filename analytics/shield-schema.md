# Shield Analytics → BigQuery Schema

Maps every column in a Shield Analytics CSV export to its BigQuery
counterpart. Use this file as the single source of truth when:

- Building the BigQuery `CREATE TABLE` statement (§3)
- Writing the n8n / Python loader that ingests fresh exports
- Wiring up a Looker Studio dashboard
  (see [`analytics/looker-studio-template.md`](./looker-studio-template.md))

> Shield = [shieldapp.ai](https://shieldapp.ai). Export from
> Dashboard → Analytics → Posts → "Export CSV". Re-export weekly.

---

## 1. Field Map

Naming convention for BigQuery columns: `lower_snake_case`.
Source column names below match Shield's CSV header exactly (Shield
preserves Title Case with spaces).

| # | Shield CSV column            | BigQuery column         | BQ type     | Nullable | Notes |
|---|------------------------------|-------------------------|-------------|----------|-------|
| 1 | Post URL                     | `post_url`              | STRING      | NO       | Canonical LinkedIn URL. Treat as the natural key for upserts. |
| 2 | Post URN                     | `post_urn`              | STRING      | NO       | `urn:li:activity:...` — derived if missing via `lib/url_parser.py`. |
| 3 | Post Date                    | `post_date`             | TIMESTAMP   | NO       | Shield exports as `YYYY-MM-DD HH:MM:SS UTC`. Cast on load. |
| 4 | Post Text                    | `post_text`             | STRING      | YES      | Full LinkedIn body. Used to derive `hook_length`. |
| 5 | Post Type                    | `post_type`             | STRING      | NO       | Shield labels: `Text`, `Image`, `Video`, `Document`, `Article`, `Poll`. Map to repo labels in §2. |
| 6 | Impressions                  | `impressions`           | INT64       | YES      | Total views. Primary KPI for hook performance. |
| 7 | Unique Impressions           | `unique_impressions`    | INT64       | YES      | Distinct viewers — proxy for reach. |
| 8 | Reactions                    | `reactions_total`       | INT64       | YES      | Sum of all reaction types. |
| 9 | Likes                        | `reactions_like`        | INT64       | YES      | LIKE reactions only. |
| 10| Celebrate                    | `reactions_praise`      | INT64       | YES      | LinkedIn renamed PRAISE → Celebrate in the UI. |
| 11| Support                      | `reactions_empathy`     | INT64       | YES      | EMPATHY reaction. |
| 12| Insightful                   | `reactions_interest`    | INT64       | YES      | INTEREST internally. See `REACTION_ALIASES` in `lib/publora_client.py`. |
| 13| Funny                        | `reactions_entertainment`| INT64      | YES      | ENTERTAINMENT reaction. |
| 14| Love                         | `reactions_appreciation`| INT64       | YES      | APPRECIATION reaction. |
| 15| Comments                     | `comments`              | INT64       | YES      | Total comments — Pillar 4 (hot takes) targets a 3.3x ratio vs. baseline. |
| 16| Reposts                      | `reposts`               | INT64       | YES      | Renamed from "Shares" in 2023. |
| 17| Engagement Rate              | `engagement_rate`       | FLOAT64     | YES      | Shield's formula: (reactions + comments + reposts) / impressions. |
| 18| Click-through                | `clicks`                | INT64       | YES      | Sponsored posts only — null for organic. |
| 19| Click-through Rate           | `ctr`                   | FLOAT64     | YES      | clicks / impressions, sponsored only. |
| 20| Profile Views (post day)     | `profile_views`         | INT64       | YES      | Profile views attributed to the post day. |
| 21| Followers Gained             | `followers_gained`      | INT64       | YES      | Net new followers on the post day. |
| 22| Follower Change              | `follower_change`       | INT64       | YES      | Δ followers (gained − lost). Can be negative. |
| 23| Total Followers              | `total_followers`       | INT64       | YES      | Snapshot at end of post day. |
| 24| Hashtags                     | `hashtags`              | ARRAY<STRING> | YES   | Shield delivers as semicolon-separated; loader splits on `;`. |
| 25| Mentions                     | `mentions`              | ARRAY<STRING> | YES   | Same delimiter handling as hashtags. |
| 26| Word Count                   | `word_count`            | INT64       | YES      | Shield's count. Repo computes its own from `post_text` and stores both. |
| 27| Reading Time (minutes)       | `reading_time_minutes`  | FLOAT64     | YES      | Shield estimate. |
| 28| First Comment Has Link       | `first_comment_has_link`| BOOL        | YES      | Brand rule: links go in first comment, not body. Useful for compliance check. |

### Repo-derived columns (computed by the loader, not in CSV)

| BigQuery column      | BQ type | Source                                                                 |
|----------------------|---------|------------------------------------------------------------------------|
| `hook_length`        | INT64   | `LENGTH(SUBSTR(post_text, 1, 210))` — characters before LinkedIn's "see more" cutoff. |
| `hook_text`          | STRING  | `SUBSTR(post_text, 1, 210)` — the actual hook for qualitative review. |
| `pillar`             | STRING  | One of `tools`, `prompts`, `project-learnings`, `hot-takes` (brand pillars 1–4). Joined from the Notion content DB on `post_url`. |
| `format`             | STRING  | One of `single-image`, `carousel`, `pdf`, `animated`, `text-only`, `hot-take`. See §2 mapping. |
| `loaded_at`          | TIMESTAMP | `CURRENT_TIMESTAMP()` at load time. |
| `source_export_file` | STRING  | Filename of the Shield CSV the row came from. Lets us replay loads. |

---

## 2. Post Type Mapping

Shield's `Post Type` is coarser than the repo's `format`. The loader
applies this transform when writing `format`:

| Shield value | Repo `format` value | Notes |
|--------------|---------------------|-------|
| `Text`       | `text-only`         | No image / doc / video. |
| `Image`      | `single-image`      | Cover-flag is upgraded to `carousel` if `Document` is present in the same row (LinkedIn weirdness). |
| `Video`      | `animated`          | Includes our 1080×1080 MP4 posts. |
| `Document`   | `carousel` or `pdf` | Distinguish by aspect ratio in the asset URL: 1080×1080 = `carousel`, 1080×1350 = `pdf`. |
| `Article`    | `article`           | Not currently produced by any skill — leave for completeness. |
| `Poll`       | `poll`              | Not currently produced by any skill. |

Hot takes (Pillar 4) are tagged via `pillar`, not `format` — a hot take can
be any of the formats above.

---

## 3. BigQuery DDL

```sql
CREATE TABLE IF NOT EXISTS `{project}.{dataset}.linkedin_posts` (
  post_url                 STRING       NOT NULL,
  post_urn                 STRING       NOT NULL,
  post_date                TIMESTAMP    NOT NULL,
  post_text                STRING,
  post_type                STRING       NOT NULL,
  format                   STRING,
  pillar                   STRING,

  impressions              INT64,
  unique_impressions       INT64,

  reactions_total          INT64,
  reactions_like           INT64,
  reactions_praise         INT64,
  reactions_empathy        INT64,
  reactions_interest       INT64,
  reactions_entertainment  INT64,
  reactions_appreciation   INT64,

  comments                 INT64,
  reposts                  INT64,
  engagement_rate          FLOAT64,
  clicks                   INT64,
  ctr                      FLOAT64,

  profile_views            INT64,
  followers_gained         INT64,
  follower_change          INT64,
  total_followers          INT64,

  hashtags                 ARRAY<STRING>,
  mentions                 ARRAY<STRING>,
  word_count               INT64,
  reading_time_minutes     FLOAT64,
  first_comment_has_link   BOOL,

  hook_length              INT64,
  hook_text                STRING,
  loaded_at                TIMESTAMP    NOT NULL,
  source_export_file       STRING       NOT NULL
)
PARTITION BY DATE(post_date)
CLUSTER BY format, pillar;
```

**Why this partition + cluster choice:**
- Partition by `DATE(post_date)` so common filters ("last 30 days") scan
  one partition's worth of bytes, not the full table.
- Cluster by `format` then `pillar` because every dashboard chart in
  [`looker-studio-template.md`](./looker-studio-template.md) splits on
  one of those two dimensions.

---

## 4. Upsert Strategy

Shield exports are full snapshots (every post, every time), so the loader
does a `MERGE` on `post_url` to keep one row per post and let metrics
drift forward as engagement accumulates over the post's lifespan:

```sql
MERGE `{project}.{dataset}.linkedin_posts` T
USING `{project}.{dataset}._stage_linkedin_posts` S
ON T.post_url = S.post_url
WHEN MATCHED THEN UPDATE SET
  impressions             = S.impressions,
  reactions_total         = S.reactions_total,
  comments                = S.comments,
  reposts                 = S.reposts,
  engagement_rate         = S.engagement_rate,
  follower_change         = S.follower_change,
  loaded_at               = CURRENT_TIMESTAMP(),
  source_export_file      = S.source_export_file
WHEN NOT MATCHED THEN INSERT ROW;
```

Stage table = same schema as `linkedin_posts`. Loader truncates and
reloads it on every run.

---

## 5. Open questions

- [ ] Confirm the exact column header strings on the next Shield export
      (Shield occasionally renames headers — check before assuming).
- [ ] Decide whether to backfill `hook_length` for older posts or only
      compute it forward from a chosen date.
- [ ] Whether to also ingest Shield's "Best Time to Post" CSV — would
      give us empirical confirmation of LinkedIn's posting window.
