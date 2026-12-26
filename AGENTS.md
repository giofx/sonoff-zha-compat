# AGENTS.md — SONOFF × ZHA quirk tracker

Read this first if you are an agent picking this repo up. It explains what the
project is for, how the data is produced, what state it was left in, and how to
extend it.

## Purpose

Track, in one place, the status of **SONOFF Zigbee devices in ZHA** (Home
Assistant's Zigbee integration):

- which models have a native quirk shipped in `zha-quirks` (and since which release)
- which models are only covered by open pull requests in `zigpy/zha-device-handlers`
  (and why those PRs are still open)
- which supported models still have missing features/fixes (open PRs on them)
- which models have open issues / feature requests
- which models known to Zigbee2MQTT have neither quirk nor PR, split into
  "standard ZCL — works without a quirk", "manufacturer-specific — would need a
  quirk", and "dongles/routers"

Everything is generated: no manual edits to `README.md`, `CHANGELOG.md` or `data/*.json`.

## Current state (handoff)

As of the last run (see `data/last_check.json`): 31 models ship a quirk, 27 are
PR-only, 37 have neither (4 manufacturer-specific, 27 standard ZCL, 6 bridges),
53 open PRs, 25 open issues, 12 supported models with feature-gap PRs.

Done in the last pass:

- all output in English
- `data/last_check.json` + `last_checked_at` in `data/devices.json` (freshness)
- "why still open" + age per PR, from GitHub REST (`mergeable_state` + reviews)
- open issues tracked and mapped to models
- section "Feature gaps in already-supported devices" (open PRs on merged models)
- "no quirk, no PR" split into 5a/5b/5c using a Z2M-definition heuristic
- parser fix: SONOFF quirks are registered under manufacturers `SONOFF` **and**
  `eWeLink` (e.g. SNZB-01P/03P/04P, WB01, CK-TLSR8656…(7000)) and via
  `.applies_to()` / `.also_applies_to()`; before the fix 6 models were misclassified

Not done yet / ideas: see "How to extend".

## Repo layout

| Path | Role |
|---|---|
| `README.md` | generated status page (the public face) |
| `CHANGELOG.md` | generated history: diffs between runs + baseline |
| `data/devices.json` | current snapshot: per-model status, PRs (with why/age), issues, classification |
| `data/last_check.json` | last successful check: UTC timestamp, zha-quirks version, dev commit |
| `data/first_seen.json` | first zha-quirks release that shipped each model (backfill) |
| `scripts/build.py` | the generator (fetch → classify → render) |
| `scripts/backfill_first_seen.py` | one-off binary search over PyPI releases for `first_seen.json` |
| `.github/workflows/update.yml` | daily cron 06:00 UTC + `workflow_dispatch`, commits the result |

## Data model (`data/devices.json`)

```
{
  "generated_at": "YYYY-MM-DD",
  "last_checked_at": "YYYY-MM-DDTHH:MM:SSZ",
  "zha_quirks_version": "2.5.1",
  "zha_quirks_dev_commit": "e8729f67bce1",
  "summary": { merged, pr_only, no_quirk, needs_quirk, standard_zcl, bridges,
               open_prs, open_issues, feature_gap_models },
  "devices": [
    { "model": "BASIC-ZB1GSP",
      "status": "merged" | "pr" | "none",
      "in_dev": bool,                    # present on zha-device-handlers dev branch
      "description": "...",              # from zigbee-herdsman-converters
      "category": "device" | "bridge",   # bridge = dongle/router/coordinator
      "needs_quirk": true | false | null,# heuristic, null for bridges
      "first_seen": {"version": "...", "date": "YYYY-MM-DD"} | null,
      "prs": [{"number", "title", "url", "updated_at", "created_at",
               "days_open", "why_open", "mergeable_state", "draft"}],
      "issues": [{"number", "title", "url", "updated_at", "created_at"}]
    }
  ]
}
```

## Pipeline (scripts/build.py)

1. `zhaquirks_release()` — PyPI JSON → wheel → regex over `zhaquirks/**.py`.
   Extraction covers three syntaxes and two manufacturer spellings:
   `QuirkBuilder|applies_to|also_applies_to("SONOFF|Sonoff|eWeLink", "MODEL")`,
   `MODELS_INFO` tuples `("SONOFF", "MODEL")`, and `manufacturer=… model=…` kwargs.
2. `zhaquirks_dev()` — same on the `dev` tarball; `zhaquirks_dev_commit()` gives the SHA.
3. `z2m_catalog()` — `sonoff.ts` from zigbee-herdsman-converters. Blocks start at
   `zigbeeModel: [...]`; `description` is extracted, `custom` is true when the block
   uses `deviceAddCustomCluster|customCluster|sonoffExtend.` (→ likely needs a quirk).
4. `search_issues()` — GitHub search API for open PRs / issues with `SONOFF in:title`.
5. `enrich_pr()` — REST `pulls/{n}` + `pulls/{n}/reviews` → `why_open`, `days_open`.
   Reason mapping: draft → "Draft"; mergeable_state dirty → "Merge conflicts";
   CHANGES_REQUESTED → "Changes requested"; unstable → "CI not green";
   behind → "Behind base branch"; blocked → "Approved — awaiting merge" if a review
   is APPROVED else "Awaiting maintainer review"; clean → "Ready to merge…".
6. `models_in_title()` — maps free-text PR titles to models: longest model first with
   word boundaries, blanking matched text to avoid prefix hits (SNZB-01 vs SNZB-01M);
   `ALIASES` / `FAMILIES` / `EXTRA_MODELS` cover titles that don't contain a model string.
7. Render: README sections, CHANGELOG diff vs previous `devices.json`, JSON files.

## Run / verify

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/build.py   # full run (~30-60 s, ~110 API calls)
python3 scripts/backfill_first_seen.py                   # only when new models appear
```

- A second run on the same day must produce `changelog: 0 new lines` and no diff
  except `last_checked_at` in the JSON files. If CHANGELOG grows on a no-op run,
  the diff logic in `update_changelog()` regressed.
- The Action needs `permissions: contents: write` and uses `secrets.GITHUB_TOKEN`.
- Sanity numbers to eyeball after a run: `OK merged=… pr_only=… none=…` and the
  `summary` block in `data/devices.json`.

## Conventions / constraints

- **English only** in README, CHANGELOG, code comments, commit messages.
- Never edit generated files by hand; change `scripts/build.py` and rerun.
- No secrets in the repo; `GITHUB_TOKEN` comes from the environment.
- Keep the README scannable: tables first, long lists at the bottom.
- GitHub search API limits: requests with `GITHUB_TOKEN` are fine, but keep
  pagination at 100/page and sleep ~0.5 s between pages.

## Known limitations

- `needs_quirk` is a text heuristic on the Z2M definition, not a ZHA capability check.
- PR→model mapping is title-based; PRs that fix something without naming a model land
  in `(unmatched)`.
- Duplicate PRs for the same model are not deduplicated (the README shows all).
- `why_open` reflects GitHub's mergeable state at check time; it can be `unknown`
  right after a push.
- Feature gaps only show what has an open PR; a missing feature nobody wrote a PR for
  shows up only if there is an open issue.
- `first_seen` backfill assumes a model, once added, is never removed.
- API budget: ~2 calls per open PR. With 53 PRs that's ~110 calls/run, safe for the
  1000/h repo-scoped `GITHUB_TOKEN`; if PR count grows past ~400, batch or cache.

## How to extend

1. **Other vendors** — make vendor a config (`name`, manufacturer strings, Z2M device
   file, README title) and loop over it; add one README section per vendor.
2. **More sources** — SONOFF Help Center per-device pages (some list "ZHA script merged
   or not"), zigbee.blakadder.com ZHA database, Home Assistant release notes / core PRs
   that bump `zha-quirks` (to map zha-quirks versions → HA versions).
3. **Feature gaps without PRs** — compare Z2M `exposes` per model with the quirk's
   entity metadata (e.g. inching, turbo, external trigger) to flag capabilities ZHA
   doesn't expose yet.
4. **History** — keep dated snapshots (`data/history/YYYY-MM.json`) to chart adoption.
5. **Presentation** — GitHub Pages (static HTML built in the Action) or a per-device page.
6. **Robustness** — handle GitHub secondary rate limits (403 + Retry-After) in `http()`;
   add pytest for `models_in_title()` / `pr_reason()` / `update_changelog()`.
7. **Notifications** — push CHANGELOG changes to Telegram/webhook.
