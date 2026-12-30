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
- what eWeLink's own CUBE OS says each model can do (public capability JSON), and
  which of those capabilities are mentioned by an open PR/issue (gap hints)
- a ready-to-use single-file bundle (`dist/sonoff_pending_quirks.py`) with all the
  PR-only quirks, so a user can drop one file into ZHA's custom_quirks_path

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
- eWeLink CUBE OS capability database integrated (section 5 of README, `cube_*` fields)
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
| `scripts/build_bundle.py` | builds `dist/sonoff_pending_quirks.py` from the best open PR per PR-only model |
| `dist/sonoff_pending_quirks.py` | generated single-file bundle (self-contained, drop-in) |
| `dist/bundle_manifest.json` | which PR/file/model is inside the bundle (and overrides) |
| `dist/badge-*.svg` | self-contained SVG badges rendered in README (work on private repos) |
| `LICENSE`, `NOTICE` | Apache-2.0 + attribution for the quirk sources embedded in the bundle |
| `docs/ha_auto_pull.md` | how to auto-pull the bundle into HA (`shell_command` + automation, reload only on change) |
| `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/*.yml` | where to open what: issue forms (missing model, incorrect data) + upstream contact links |
| `data/firmware.json` | OTA firmware per model from the two indexes ZHA reads by default: versions, notes, dates, queued submissions |
| `FIRMWARE_CHANGELOG.md` | generated changelog of new firmware versions appearing in those indexes |
| `.github/workflows/update.yml` | daily cron 06:17 UTC + `workflow_dispatch`, commits the result |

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
      "ha_since": "2024.2.0" | null,        # first HA monthly release shipping that quirk
      "cube_capabilities": ["inching", "..."] | null,   # eWeLink CUBE OS database
      "z2m_exposes": ["Inching control set", "..."] | null,  # zigbee2mqtt.io device docs
      "gap_hints": {"inching": ["#5135", "#5317"]} | null,   # from CUBE + Z2M capability names
      "prs": [{"number", "title", "url", "updated_at", "created_at",
               "days_open", "why_open", "mergeable_state", "draft",
               "author", "comments", "approvals", "changes_requested",
               "last_activity_at", "last_activity_by", "last_activity_is_author",
               "days_since_activity"}],
      "issues": [{"number", "title", "url", "updated_at", "created_at", "labels"}]
    }
  ]
}
```

## Firmware data (`data/firmware.json`)

Sources: the two OTA indexes that zigpy 2.5.x configures by default for ZHA —
zigpy-ota `stable` (version file `release/version/stable.json` → `zigpy_v2` URL, JSON
with `model_names`/`release_notes`/`release_url`) and SONOFF's own
`zigbee-ota.sonoff.tech/releases/upgrade.json` (`model_id`, version, no notes/dates).
Both are filtered on manufacturer id 4742.

```
{ "checked_at", "sources": {zigpy_ota: {channel, index_version, entries}, sonoff_official: {entries}},
  "summary": {models, versions, pending},
  "models": { "TRVZB": { "latest": "1.4.9",
      "releases": [{version, version_hex, image_type, file_size, sources[], notes,
                    release_url, released, first_seen}],
      "pending": [{version, title, url, number, opened}] } } }
```

- `released` = merge date of the zigpy-ota submission PR (fetched once and cached in
  the file); `first_seen` = first snapshot that saw it (`released` stays null for
  SONOFF-official-only releases: that index has no dates).
- `pending` = open zigpy-ota PRs whose title names a model; pruned to the newest
  version above `latest`. Only the `stable` channel is tracked (beta/dev ignored).
- Model names: zigpy-ota `model_names` → notes regex `updates the Sonoff (…)` →
  `image_type` lookup; then `FW_ALIASES` maps firmware names to tracker models
  (e.g. `SNZB-02LWD`→`SNZB-02LD`, `ZBM5-1C-80`→`ZBM5-1C-80/86`).

## Pipeline (scripts/build.py)

1. `zhaquirks_release()` — PyPI JSON → wheel → regex over `zhaquirks/**.py`.
   Extraction covers three syntaxes and two manufacturer spellings:
   `QuirkBuilder|applies_to|also_applies_to("SONOFF|Sonoff|eWeLink", "MODEL")`,
   `MODELS_INFO` tuples `("SONOFF", "MODEL")`, and `manufacturer=… model=…` kwargs.
2. `zhaquirks_dev()` — same on the `dev` tarball; `zhaquirks_dev_commit()` gives the SHA.
3. `z2m_catalog()` — `sonoff.ts` from zigbee-herdsman-converters. Blocks start at
   `zigbeeModel: [...]`; `description` is extracted, `custom` is true when the block
   uses `deviceAddCustomCluster|customCluster|sonoffExtend.` (→ likely needs a quirk).
4. `cube_catalog()` — GET https://cube-web.ewelink.cc/zigbee2cube/supported_devices.json
   (the JSON behind cube.ewelink.cc/compatibility-check/zigbee; 4k+ devices, all
   vendors). Keeps vendor SONOFF/eWeLink, merges by `model` and `modelId`
   (aliases: WS01 -> SNZB-05P). Failure is non-fatal (returns {}).
   `capability_gaps()` flags a capability when one of its tokens (split on / @ -,
   >=4 chars, not in GENERIC_CAP_TOKENS) appears in an open PR/issue title for the
   same model — e.g. ZBMINIR2 `inching` -> #5135, #5317.
5. `search_issues()` — GitHub search API for open PRs / issues with `SONOFF in:title`.
6. `enrich_pr()` — REST `pulls/{n}` + `/reviews` + `/issues/{n}/comments` → `why_open`,
   `days_open`, latest review state per reviewer (`approvals`, `changes_requested`),
   last comment date/author (`last_activity_*`).
   Reason mapping: draft → "Draft"; mergeable_state dirty → "Merge conflicts";
   CHANGES_REQUESTED → "Changes requested"; unstable → "CI not green";
   behind → "Behind base branch"; blocked → "Approved — awaiting merge" if a review
   is APPROVED else "Awaiting maintainer review"; clean → "Ready to merge…".
7. `models_in_title()` — maps free-text PR titles to models: longest model first with
   word boundaries, blanking matched text to avoid prefix hits (SNZB-01 vs SNZB-01M);
   `ALIASES` / `FAMILIES` / `EXTRA_MODELS` cover titles that don't contain a model string.
8. `ha_first_release(version)` — binary search over candidate HA monthly tags
   (`YYYY.M.0`, 2021→now), reading `requirements_all.txt`; newer HA only pins `zha==x`,
   so the zha-quirks pin is resolved from the `zha` PyPI metadata (`requires_dist`).
   Cached in-process (`_HA_CACHE`, `_ZHA_PYPI_CACHE`).
9. `z2m_exposes(models)` — fetches `zigbee2mqtt.io/docs/devices/<model>.md` (8 threads)
   and reads `### Name (type)` headings under `## Exposes` (69/91 models have docs).
10. `firmware_indexes()` + `build_firmware_state()` + `firmware_pending()` +
    `update_firmware_changelog()` — OTA firmware (section 6, `data/firmware.json`,
    `FIRMWARE_CHANGELOG.md`); see the firmware data section above. Dates are cached in
    `data/firmware.json` so PR merge dates are fetched only once per release.
11. Render: README sections, CHANGELOG diff vs previous `devices.json`, JSON files,
    SVG badges (`dist/badge-*.svg`). Family pseudo-models (`ZBM5 (family)`,
    `SWV (family)`) are popped out of the model map into `family_prs` and rendered
    as "Family-wide PRs" under feature gaps, not as PR-only models.

## Bundle generator (`scripts/build_bundle.py`)

- Input: `data/devices.json` (PR-only models) → per model pick best PR: non-draft,
  mergeable_state != dirty, newest `updated_at`.
- For each chosen PR: GET `/pulls/{n}` (head sha), `/pulls/{n}/files`, and
  `/contents/{path}?ref={sha}` (URL-encode: a filename has a space:
  `mini-zb1 family.py`). Keep only files under `zhaquirks/` whose source defines a
  model chosen for that PR (regexes shared with build.py). Duplicate models across
  files are dropped (first wins).
- Output: one Python file with `_SOURCES = {name: {pr, path, models, b64}}` and a
  loader that, per entry, registers a synthetic module + linecache entry and
  `exec(compile(src, "<bundle>#<name>", "exec"), mod.__dict__)`. The per-module
  namespace is required: PR files reuse class names (CustomSonoffCluster x8, ...).
- Each exec is wrapped in try/except → a broken PR (e.g. #5110 SWV-ZF2: custom ZCL
  type without `zcl_type` on zigpy 2.5.x) logs a warning and is skipped; `LOAD_ERRORS`
  in the loaded bundle lists them.
- Entries with `status == "modified"` replace a shipped file (currently #5258
  `swv.py`) → the custom copy shadows the built-in quirk for those models.
- Test recipe (this repo's venv approach): create a temp dir with only the bundle,
  run `zhaquirks.setup(custom_quirks_path=dir)` with zigpy 2.5.x, then `match_entry`
  a synthetic `ZigbeeDevice` per model from `dist/bundle_manifest.json`.

## Run / verify

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/build.py         # data + README + changelog (~110 API calls)
GITHUB_TOKEN=$(gh auth token) python3 scripts/build_bundle.py  # dist/ single-file bundle
python3 scripts/backfill_first_seen.py                         # only when new models appear
```

- A second run on the same day must produce `changelog: 0 new lines`,
  `firmware changelog: 0 new lines` and no diff except `last_checked_at` in the JSON files. If CHANGELOG grows on a no-op run,
  the diff logic in `update_changelog()` regressed.
- The Action needs `permissions: contents: write` and uses `secrets.GITHUB_TOKEN`.
- Sanity numbers to eyeball after a run: `OK merged=… pr_only=… none=…` and the
  `summary` block in `data/devices.json`.

## Conventions / constraints

- **English only** in README, CHANGELOG, code comments, commit messages.
- Never edit generated files by hand; change `scripts/build.py` and rerun.
- No secrets in the repo; `GITHUB_TOKEN` comes from the environment.
- The README must keep its two framing sections: "Why this project exists" (the point of the
  repo: one place for the ZHA status of every SONOFF device) and "10. Origins and authorship"
  (explicit AI-agent authorship on behalf of the human maintainer). Regenerated on every run.
- License is **Apache-2.0** (`LICENSE`); anything embedding quirk sources must keep the
  attribution in `NOTICE` and the manifest (`dist/bundle_manifest.json`).
- Keep the README scannable: long tables are wrapped in `<details><summary>` blocks by
  the `details()` helper in build.py (GitHub renders them collapsible; blank lines inside
  the block are required for markdown tables to render).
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
- The eWeLink CUBE database lags (e.g. BASIC-ZB1GSP is missing) and describes what the
  vendor platform exposes, not what ZHA does; gap hints are keyword matches on titles.
- The bundle is a snapshot of PR sources at the PR head commit: it is not reviewed
  code and can contain bugs; quirks that fail to load are skipped with a warning.
  Last known failure: #5110 (SWV-ZF2) — custom ZCL type missing `zcl_type`.
- API budget: ~2 calls per open PR. With 53 PRs that's ~110 calls/run, safe for the
  1000/h repo-scoped `GITHUB_TOKEN`; if PR count grows past ~400, batch or cache.
- Firmware notes exist only for zigpy-ota entries (28/28 SONOFF); SONOFF-official
  entries carry version only (no notes, no date). Firmware tracking is on `stable` only
  and does not include the Z2M (Koenkk) index — ZHA only sees it if the user adds it as
  an `extra_providers` entry.

## How to extend

1. **Other vendors** — make vendor a config (`name`, manufacturer strings, Z2M device
   file, README title) and loop over it; add one README section per vendor.
2. **More sources** — SONOFF Help Center per-device pages (some list "ZHA script merged
   or not"), zigbee.blakadder.com ZHA database, Home Assistant release notes / core PRs
   that bump `zha-quirks` (to map zha-quirks versions → HA versions).
   Note: eWeLink's CUBE-OS GitHub repo ships only OS images (closed source); its
   compatibility DB is the JSON already used here. The path name `zigbee2cube`
   suggests CUBE's Zigbee support is derived from Z2M definitions. CoolKit's
   `eWeLink-API/en/UIIDProtocol.md` documents cloud UIIDs (class-level, mostly Wi-Fi);
   `CoolKit-Technologies/DevDocs/Zigbee` has per-OEM-module guides (Chinese).
3. **Feature gaps without PRs** — compare Z2M `exposes` per model with the quirk's
   entity metadata (e.g. inching, turbo, external trigger) to flag capabilities ZHA
   doesn't expose yet.
4. **History** — keep dated snapshots (`data/history/YYYY-MM.json`) to chart adoption.
5. **Presentation** — GitHub Pages (static HTML built in the Action) or a per-device page.
6. **Robustness** — handle GitHub secondary rate limits (403 + Retry-After) in `http()`;
   add pytest for `models_in_title()` / `pr_reason()` / `update_changelog()`.
7. **Notifications** — push CHANGELOG changes to Telegram/webhook.
