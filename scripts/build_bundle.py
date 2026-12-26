#!/usr/bin/env python3
"""Build a single-file bundle of SONOFF quirks that are still PR-only.

Reads data/devices.json (produced by scripts/build.py), picks the best open PR for
each model that has no shipped quirk yet, downloads the quirk source files from that
PR's head commit and packs them into one self-contained file:

    dist/sonoff_pending_quirks.py

The bundle runs each quirk in its own module namespace (exec + linecache), because
the PR sources reuse the same class names (SonoffCluster, CustomSonoffCluster, ...).
Drop the file into ZHA's custom_quirks_path and reload ZHA: nothing else needed.

Run after build.py:  GITHUB_TOKEN=... python3 scripts/build_bundle.py
"""

from __future__ import annotations

import base64
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import build as core  # same directory: reuse http() and the model regexes

ROOT = Path(__file__).resolve().parent.parent
NOW = datetime.now(timezone.utc)
OUT = ROOT / "dist" / "sonoff_pending_quirks.py"


def pick_best_pr(prs: list[dict]) -> dict:
    """Prefer non-draft, non-conflicting, most recently updated."""
    def score(p: dict) -> tuple:
        return (
            1 if p.get("draft") else 0,
            1 if (p.get("mergeable_state") or "") == "dirty" else 0,
        )

    # stable sorts: first newest, then best score (keeps date order within a score)
    out = sorted(prs, key=lambda p: p.get("updated_at") or "", reverse=True)
    return sorted(out, key=score)[0]


def models_in_source(src: str) -> set[str]:
    out: set[str] = set()
    for rx in (core.QUIRK_POS_RE, core.QUIRK_TUPLE_RE, core.QUIRK_KW_RE):
        out.update(rx.findall(src))
    return out


def pr_files(number: int) -> tuple[str, list[dict]]:
    detail = json.loads(
        core.http(f"https://api.github.com/repos/{core.REPO}/pulls/{number}", accept_json=True)
    )
    head = detail["head"]["sha"]
    files = json.loads(
        core.http(
            f"https://api.github.com/repos/{core.REPO}/pulls/{number}/files?per_page=100",
            accept_json=True,
        )
    )
    return head, files


def file_content(path: str, ref: str) -> str:
    data = json.loads(
        core.http(
            f"https://api.github.com/repos/{core.REPO}/contents/{quote(path)}?ref={ref}",
            accept_json=True,
        )
    )
    return base64.b64decode(data["content"]).decode("utf-8")


def main() -> int:
    devices = json.loads((ROOT / "data" / "devices.json").read_text())
    pr_only = [d for d in devices["devices"] if d["status"] == "pr"]
    version = devices.get("zha_quirks_version", "?")

    # best PR per model
    chosen: dict[str, dict] = {}
    for d in pr_only:
        if d["prs"]:
            chosen[d["model"]] = pick_best_pr(d["prs"])
    prs_needed = sorted({p["number"] for p in chosen.values()})

    # collect sources per PR; include a file only if it serves a chosen model
    entries: list[dict] = []
    covered: dict[str, int] = {}
    for n in prs_needed:
        head, files = pr_files(n)
        wanted = {m for m, p in chosen.items() if p["number"] == n}
        for f in files:
            path = f["filename"]
            if not path.startswith("zhaquirks/") or f.get("status") == "removed":
                continue
            src = file_content(path, head)
            models = models_in_source(src)
            if not (models & wanted):
                continue
            stem = re.sub(r"[^a-z0-9]+", "_", Path(path).stem.lower()).strip("_")
            name = f"pr{n}_{stem}"
            entries.append(
                {
                    "name": name,
                    "pr": n,
                    "path": path,
                    "models": sorted(models & wanted),
                    "status": f.get("status"),
                    "src": src,
                }
            )
            for m in models & wanted:
                covered[m] = n
        # be gentle with the API
        import time
        time.sleep(0.2)

    missing = sorted(set(chosen) - set(covered))
    if missing:
        print("WARNING: no quirk source found for:", ", ".join(missing))

    # duplicate model across files would register twice: keep first occurrence
    seen_models: dict[str, str] = {}
    final: list[dict] = []
    for e in sorted(entries, key=lambda x: x["name"]):
        clash = set(e["models"]) & set(seen_models)
        if clash:
            e["models"] = sorted(set(e["models"]) - clash)
            if not e["models"]:
                print(f"skip duplicate {e['name']} (already covered: {sorted(clash)})")
                continue
        for m in e["models"]:
            seen_models[m] = e["name"]
        final.append(e)

    # clean sources: strip trailing whitespace, no tabs
    for e in final:
        e["src"] = e["src"].replace("\r\n", "\n")

    lines: list[str] = []
    lines.append('"""SONOFF pending quirks bundle — AUTO-GENERATED, do not edit.')
    lines.append("")
    lines.append(f"Generated: {NOW:%Y-%m-%d %H:%M} UTC · zha-quirks {version}")
    lines.append(f"PRs: {', '.join('#' + str(n) for n in prs_needed)}")
    lines.append(f"Models: {', '.join(sorted(covered))}")
    lines.append("")
    lines.append("Copy this single file into ZHA's custom_quirks_path and reload ZHA.")
    lines.append("Each quirk runs in its own module namespace (the PR sources reuse class names).")
    lines.append("Regenerate with scripts/build_bundle.py (daily GitHub Action).")
    overrides = [e for e in final if e.get("status") == "modified"]
    if overrides:
        lines.append("")
        lines.append("NOTE: " + ", ".join(f"PR #{e['pr']} replaces shipped {e['path']}" for e in overrides))
        lines.append("(a custom quirk takes precedence over the built-in one for those models).")
    lines.append('"""')
    lines.append("")
    lines.append("import base64")
    lines.append("import linecache")
    lines.append("import sys")
    lines.append("import types")
    lines.append("")
    lines.append("_SOURCES = {")
    for e in final:
        b64 = base64.b64encode(e["src"].encode("utf-8")).decode("ascii")
        lines.append(f'    "{e["name"]}": {{')
        lines.append(f'        "pr": {e["pr"]},')
        lines.append(f'        "path": "{e["path"]}",')
        lines.append(f'        "models": {json.dumps(e["models"])},')
        lines.append('        "b64": (')
        for i in range(0, len(b64), 110):
            lines.append(f'            "{b64[i:i+110]}"')
        lines.append("        ),")
        lines.append("    },")
    lines.append("}")
    lines.append("")
    lines.append("import logging")
    lines.append("_LOGGER = logging.getLogger(__name__)")
    lines.append("LOAD_ERRORS = {}")
    lines.append("")
    lines.append("for _name, _entry in _SOURCES.items():")
    lines.append('    _src = base64.b64decode(_entry["b64"]).decode("utf-8")')
    lines.append('    _fn = f"{__file__}#{_name}"')
    lines.append("    linecache.cache[_fn] = (len(_src), None, _src.splitlines(True), _fn)")
    lines.append("    _mod = types.ModuleType(_name)")
    lines.append("    _mod.__file__ = _fn")
    lines.append("    sys.modules[_name] = _mod")
    lines.append("    try:")
    lines.append('        exec(compile(_src, _fn, "exec"), _mod.__dict__)')
    lines.append("    except Exception as _exc:  # one bad PR must not kill the bundle")
    lines.append("        LOAD_ERRORS[_name] = f\"{type(_exc).__name__}: {_exc}\"")
    lines.append("        _LOGGER.warning(")
    lines.append('            "SONOFF bundle: quirk %s (PR %s) failed to load: %s",')
    lines.append('            _name, _entry["pr"], LOAD_ERRORS[_name],')
    lines.append("        )")
    lines.append("")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines))

    manifest = {
        "generated_at": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "zha_quirks_version": version,
        "file": str(OUT.relative_to(ROOT)),
        "models": {m: {"pr": covered.get(m)} for m in sorted(covered)},
        "entries": [
            {"name": e["name"], "pr": e["pr"], "path": e["path"], "models": e["models"], "status": e["status"]}
            for e in final
        ],
        "missing": missing,
    }
    (ROOT / "dist" / "bundle_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

    print(
        f"OK bundle: {len(final)} quirks, {len(covered)} models, "
        f"{len(prs_needed)} PRs, {OUT.stat().st_size // 1024} KB -> {OUT.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
