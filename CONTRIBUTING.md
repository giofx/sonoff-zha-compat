# Contributing

Thanks for helping keep the tracker accurate.

## What is generated (do not edit by hand)

`README.md`, `CHANGELOG.md`, `data/*.json` and everything in `dist/` (badges, bundle, manifest)
are regenerated every day by `scripts/build.py` and `scripts/build_bundle.py` (see
`.github/workflows/update.yml`). A manual edit to those files is overwritten by the next run and
conflicts with it.

## Where to open what

- **A model is missing or a row looks wrong** → open an issue using the forms
  "Missing or untracked model" or "Incorrect data".
- **A device needs a quirk, or a PR should be reviewed/merged** → that happens upstream in
  [zigpy/zha-device-handlers](https://github.com/zigpy/zha-device-handlers). This repository only
  reflects the status of those quirks; open the issue or PR there.
- **A bug or improvement in the tracker itself** (`scripts/`, the pipeline, the README layout) →
  pull request against `scripts/` (or open an issue first). Edit the generator, not the generated
  file: for example `scripts/build.py` holds the README text.
- **A new data source or vendor** → see `AGENTS.md` for the architecture and how to extend it.

## Conventions

- Everything in the repository is in English: README, changelog, code, comments, commit messages.
- License is Apache-2.0; by contributing you agree to release your changes under it.
- No secrets, no tokens committed. The scripts read `GITHUB_TOKEN` from the environment
  (`gh auth token` locally).
- Data must stay derived from public sources: zha-quirks (PyPI + dev branch), Zigbee2MQTT
  (zigbee-herdsman-converters and zigbee2mqtt.io docs), the eWeLink CUBE OS capability JSON,
  the OTA firmware indexes ZHA reads (zigpy-ota `stable`, SONOFF `upgrade.json`) and the
  GitHub API.
- Keep the generated framing of the README intact: the "Why this project exists" section and the
  AI-agent authorship note are part of the project, and live in `scripts/build.py`.

## Running it locally

```sh
export GITHUB_TOKEN=$(gh auth token)
python3 scripts/build.py            # regenerates README.md, CHANGELOG.md, data/*.json, badges
python3 scripts/build_bundle.py     # regenerates dist/sonoff_pending_quirks.py + manifest
```

Then check `git diff` before committing. The daily Action commits with the GitHub Actions bot, so
a normal workflow is: change `scripts/`, run both scripts, commit the script change together with
the regenerated files.
