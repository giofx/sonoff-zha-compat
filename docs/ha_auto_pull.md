# Auto-pull the pending-quirks bundle into Home Assistant

Home Assistant has no built-in way to fetch ZHA custom quirks: `custom_quirks_path`
is a local folder and ZHA reads it only at startup/reload. The practical trick is a
`shell_command` that downloads `dist/sonoff_pending_quirks.py` into that folder,
called by an automation; reload ZHA only when the file actually changed.

The snippet is atomic (download to `.tmp`, compare, move only if different) and
prints `updated` or `same`, so the automation can skip the ZHA reload (and the
few-seconds entity blip) when there is nothing new.

## 1. shell_command (configuration.yaml)

Replace the URL with the raw URL of `dist/sonoff_pending_quirks.py` on your branch
(`main` here). Adjust the folder if your `custom_quirks_path` differs.

```yaml
shell_command:
  update_sonoff_quirks: >-
    bash -c 'f=/config/custom_zha_quirks/sonoff_pending_quirks.py; t=$f.tmp;
    curl -fsSL -o "$t" "https://raw.githubusercontent.com/giofx/sonoff-zha-compat/main/dist/sonoff_pending_quirks.py"
    && if cmp -s "$t" "$f"; then rm -f "$t"; echo same; else mv "$t" "$f"; echo updated; fi'
```

If `curl` is not available in your HA container, swap it for
`wget -qO "$t" "<url>"`.

### Private repo

If the repo stays private, GitHub needs a token. Create a fine-grained PAT limited
to this repository with **Contents: Read**, store it in `secrets.yaml`:

```yaml
# secrets.yaml
sonoff_quirks_token: github_pat_xxx
```

and use it in the download line (via a small file so the token is not in the
command line/ps output is a nice extra step):

```yaml
shell_command:
  update_sonoff_quirks: >-
    bash -c 'f=/config/custom_zha_quirks/sonoff_pending_quirks.py; t=$f.tmp;
    curl -fsSL -H "Authorization: Bearer $(cat /config/.sonoff_quirks_token)" -o "$t"
    "https://raw.githubusercontent.com/giofx/sonoff-zha-compat/main/dist/sonoff_pending_quirks.py"
    && if cmp -s "$t" "$f"; then rm -f "$t"; echo same; else mv "$t" "$f"; echo updated; fi'
```

with `secrets.yaml`:

```yaml
sonoff_quirks_token: github_pat_xxx
```

(`secrets.yaml` is not encrypted; keep the token minimal: single repo, Contents: Read.)

## 2. Automation (reload only on change)

Create it from the UI (Settings → Automations → Create). In the action picker
"Home Assistant Core Integration: Reload config entry", choose
**Zigbee Home Automation** (the UI passes the `entry_id` for you). YAML version:

```yaml
alias: Update SONOFF pending quirks
description: Pull the single-file SONOFF ZHA quirk bundle and reload ZHA only if it changed
triggers:
  - trigger: time
    at: "07:30:00"
actions:
  - action: shell_command.update_sonoff_quirks
    response_variable: result
  - if:
      - condition: template
        value_template: "{{ 'updated' in result.stdout }}"
    then:
      - action: homeassistant.reload_config_entry
        data:
          entry_id: <ZHA_CONFIG_ENTRY_ID>
mode: single
```

`entry_id` is the ZHA config entry id (32 hex chars). You can copy it from the
Zigbee Home Automation entry in Settings → Devices & services → ZHA; with the UI
editor you do not need it at all.

## Notes

- The ZHA reload unloads and re-setups the integration: entities are unavailable
  for a few seconds. That is why the reload is gated on `updated`.
- A daily time trigger is fine; chaining it to a GitHub webhook (webhook trigger
  in HA) makes it immediate after the tracker's Action commits.
- The bundle replaces the previous copy of the same filename; to remove the
  pending quirks (all models shipped in zha-quirks), delete the file and reload ZHA.
- Check by hand any time: run `shell_command.update_sonoff_quirks` in Developer
  Tools → Actions and look at the response (`same` / `updated`).
