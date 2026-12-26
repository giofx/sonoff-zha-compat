#!/usr/bin/env python3
"""Rigenera README.md e data/devices.json sullo stato dei quirk SONOFF in ZHA.

Fonti:
  * zha-quirks (release su PyPI + ramo dev su GitHub)
  * definizioni SONOFF di zigbee-herdsman-converters (modelli noti a Z2M)
  * PR aperte su zigpy/zha-device-handlers che citano SONOFF

Uso:  GITHUB_TOKEN=... python3 scripts/build.py
"""

from __future__ import annotations

import io
import json
import os
import re
import sys
import tarfile
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TODAY = datetime.now(timezone.utc)
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

CHANGELOG_HEADER = """# Changelog — disponibilità dei quirk SONOFF in ZHA

Registra quando e cosa è diventato disponibile in ZHA per i dispositivi SONOFF:
quirk entrati in `zha-quirks` (quindi in Home Assistant), nuove PR, PR chiuse.
Generato da `scripts/build.py`; date in UTC.
"""

ZHA_MODELS_RE = re.compile(
    r'\(\s*["\'](?:SONOFF|Sonoff)["\']\s*,\s*["\']([^"\']+)["\']\s*\)'
)
ZHA_KW_RE = re.compile(
    r'manufacturer\s*=\s*["\'](?:SONOFF|Sonoff)["\'][^)]*?model\s*=\s*["\']([^"\']+)["\']',
    re.S,
)
Z2M_MODEL_RE = re.compile(r'zigbeeModel:\s*\[([^\]]*)\]')

# alias usati nei titoli delle PR -> modello
ALIASES = [
    ("ZBMINI L2", "ZBMINIL2"),
    ("MINI ZBDIM", "MINI-ZBDIM"),
    ("DONGLE-PMG24", "Dongle-PMG24_ZBRouter"),
    ("DONGLE-E ROUTER", "DONGLE-E_R"),
    ("DONGLE-E", "DONGLE-E_R"),
    ("SWV-ZF2E", "SWV-ZF2"),
]
FAMILIES = [("ZBM5", "ZBM5 (famiglia)"), ("SWV", "SWV (famiglia)")]
EXTRA_MODELS = ["SNZB-SSZ2N"]


def http(url: str, accept_json: bool = False) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "sonoff-zha-compat/1.0"})
    if accept_json:
        req.add_header("Accept", "application/vnd.github+json")
    if TOKEN and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def models_from_archive(raw: bytes, name: str) -> set[str]:
    found: set[str] = set()
    files: list[tuple[str, bytes]] = []
    if name.endswith(".whl") or raw[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(raw)) as zf:
            files = [(n, zf.read(n)) for n in zf.namelist() if n.endswith(".py")]
    else:
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:*") as tf:
            for m in tf.getmembers():
                if m.isfile() and m.name.endswith(".py"):
                    f = tf.extractfile(m)
                    if f:
                        files = files + [(m.name, f.read())]
    for path, blob in files:
        if "zhaquirks/" not in path.replace("\\", "/"):
            continue
        txt = blob.decode("utf-8", "ignore")
        found.update(ZHA_MODELS_RE.findall(txt))
        found.update(ZHA_KW_RE.findall(txt))
    return found


def zhaquirks_release() -> tuple[str, set[str]]:
    meta = json.loads(http("https://pypi.org/pypi/zha-quirks/json", accept_json=True))
    version = meta["info"]["version"]
    urls = meta["urls"] or meta["releases"][version]
    url = next(
        (u["url"] for u in urls if u["packagetype"] == "bdist_wheel"),
        urls[0]["url"],
    )
    return version, models_from_archive(http(url), url)


def zhaquirks_dev() -> tuple[str, set[str]]:
    raw = http(
        "https://codeload.github.com/zigpy/zha-device-handlers/tar.gz/refs/heads/dev"
    )
    return "dev", models_from_archive(raw, "dev.tar.gz")


def z2m_models() -> set[str]:
    txt = http(
        "https://raw.githubusercontent.com/Koenkk/zigbee-herdsman-converters/master/src/devices/sonoff.ts"
    ).decode("utf-8", "ignore")
    models: set[str] = set()
    for m in Z2M_MODEL_RE.finditer(txt):
        models.update(re.findall(r'"([^"]+)"', m.group(1)))
    return models


def open_sonoff_prs() -> list[dict]:
    out: list[dict] = []
    page = 1
    while True:
        url = (
            "https://api.github.com/search/issues?q="
            "repo:zigpy/zha-device-handlers+is:pr+is:open+SONOFF+in:title"
            f"&per_page=100&page={page}"
        )
        data = json.loads(http(url, accept_json=True))
        items = data.get("items", [])
        out.extend(
            {
                "number": i["number"],
                "title": i["title"],
                "updated_at": i["updated_at"][:10],
                "url": i["html_url"],
            }
            for i in items
        )
        if len(items) < 100:
            break
        page += 1
    return out


def models_in_title(title: str, universe: list[str]) -> list[str]:
    t = " " + title.upper() + " "
    for a, b in ALIASES:
        t = t.replace(a.upper(), b.upper())
    found: list[str] = []
    for m in sorted(universe, key=len, reverse=True):
        mu = m.upper()
        if len(mu) < 5:
            continue
        pat = r"(?<![A-Z0-9])" + re.escape(mu) + r"(?![A-Z0-9])"
        if re.search(pat, t):
            found.append(m)
            t = re.sub(pat, " " * len(mu), t)
    for a, b in FAMILIES:
        if re.search(r"(?<![A-Z0-9])" + a + r"(?![A-Z0-9])", t):
            found.append(b)
    for e in EXTRA_MODELS:
        if e in title.upper():
            found.append(e)
    return found or ["(altro)"]


def update_changelog(prev: dict | None, data: dict, version: str) -> list[str]:
    """Confronta lo stato precedente con quello attuale e aggiunge una voce in testa."""
    path = ROOT / "CHANGELOG.md"
    text = path.read_text() if path.exists() else CHANGELOG_HEADER
    if "\n## " in text:
        header, entries = text.split("\n## ", 1)
        entries = "## " + entries
    else:
        header, entries = text, ""

    prev_map = {d["model"]: d for d in (prev or {}).get("devices", [])}
    cur_map = {d["model"]: d for d in data["devices"]}
    lines: list[str] = []

    if not prev_map:
        s = data["summary"]
        lines.append(
            f"- **Stato iniziale**: {s['merged']} modelli con quirk in ZHA, "
            f"{s['pr_only']} solo PR aperte, {s['no_quirk']} senza nulla."
        )
        fs_path = ROOT / "data" / "first_seen.json"
        if fs_path.exists():
            fs = json.loads(fs_path.read_text())
            lines.append("- Quirk già disponibili, con la versione di zha-quirks in cui sono entrati:")
            for m, info in sorted(fs.items(), key=lambda kv: (kv[1]["date"], kv[0])):
                lines.append(f"  - `{m}` — zha-quirks {info['version']} ({info['date']})")
    else:
        for m in sorted(set(prev_map) | set(cur_map)):
            p, c = prev_map.get(m), cur_map.get(m)
            if c is None:
                lines.append(f"- ❌ `{m}`: non più presente (né in ZHA né fra i modelli Z2M)")
                continue
            if p is None:
                lines.append(f"- ➕ `{m}`: nuovo modello rilevato (stato: {c['status']})")
                continue
            if p["status"] != "merged" and c["status"] == "merged":
                prs = ", ".join(f"#{x['number']}" for x in p.get("prs", []))
                via = f" (PR {prs})" if prs else ""
                lines.append(f"- ✅ `{m}`: **quirk ora incluso in ZHA** con zha-quirks {version}{via}")
            if p["status"] == "merged" and c["status"] != "merged":
                lines.append(f"- ⚠️ `{m}`: non risulta più in zha-quirks {version}")
            if p["status"] != "merged" and c["status"] == "merged":
                continue  # la riga "ora incluso" sopra basta
            old = {x["number"] for x in p.get("prs", [])}
            new = {x["number"] for x in c.get("prs", [])}
            for x in c.get("prs", []):
                if x["number"] not in old:
                    lines.append(f"- 🟡 `{m}`: nuova PR [#{x['number']}]({x['url']}) — {x['title']}")
            for n in sorted(old - new):
                lines.append(f"- ⚪ `{m}`: PR #{n} non più aperta (chiusa o mergiata)")

    if not lines:
        return []

    entry = f"## {TODAY:%Y-%m-%d} — zha-quirks {version}\n\n" + "\n".join(lines) + "\n\n"
    out = header.rstrip("\n") + "\n\n" + entry + entries
    path.write_text(out)
    return lines


def main() -> int:
    prev_path = ROOT / "data" / "devices.json"
    prev = json.loads(prev_path.read_text()) if prev_path.exists() else None
    print("scaricando zha-quirks da PyPI…")
    version, released = zhaquirks_release()
    print(f"  {version}: {len(released)} modelli SONOFF")
    print("scaricando zha-quirks dev…")
    _, dev = zhaquirks_dev()
    print("scaricando definizioni SONOFF di Z2M…")
    z2m = z2m_models()
    print(f"  {len(z2m)} modelli noti a Z2M")
    print("scaricando PR aperte…")
    prs = open_sonoff_prs()
    print(f"  {len(prs)} PR")

    by_pr: dict[str, list[dict]] = {}
    probe = sorted(released | dev | z2m)
    for p in prs:
        for m in models_in_title(p["title"], probe):
            by_pr.setdefault(m, []).append(p)
    # includi anche le "famiglie" (es. ZBM5, SWV) che compaiono solo nei titoli PR
    universe = sorted((released | dev | z2m | set(by_pr)) - {"(altro)"})

    devices = []
    for m in sorted(universe):
        status = "merged" if m in released else ("pr" if m in by_pr else "none")
        devices.append(
            {
                "model": m,
                "status": status,
                "in_dev": m in dev,
                "prs": sorted(by_pr.get(m, []), key=lambda x: x["updated_at"], reverse=True),
            }
        )

    merged = [d for d in devices if d["status"] == "merged"]
    pr_only = [d for d in devices if d["status"] == "pr"]
    none = [d for d in devices if d["status"] == "none"]

    data = {
        "generated_at": TODAY.strftime("%Y-%m-%d"),
        "zha_quirks_version": version,
        "summary": {
            "merged": len(merged),
            "pr_only": len(pr_only),
            "no_quirk": len(none),
            "open_prs": len(prs),
            "z2m_models": len(z2m),
        },
        "devices": devices,
    }
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "devices.json").write_text(json.dumps(data, indent=2) + "\n")

    changes = update_changelog(prev, data, version)
    print(f"changelog: {len(changes)} voci nuove")

    L: list[str] = []
    L.append("# SONOFF × ZHA — stato dei quirk\n")
    L.append(
        f"_Aggiornato: {TODAY:%Y-%m-%d} · zha-quirks `{version}` (incluse in HA) · "
        f"[ramo dev](https://github.com/zigpy/zha-device-handlers/tree/dev) · "
        f"PR aperte: {len(prs)}_\n"
    )
    L.append("## In breve\n")
    L.append(f"- **{len(merged)}** modelli hanno un quirk nativo in ZHA.")
    L.append(f"- **{len(pr_only)}** esistono solo come PR aperte (usabili come custom quirk).")
    L.append(f"- **{len(none)}** non hanno né quirk né PR: molti sono ZCL standard e funzionano senza.")
    L.append("- L'assenza di quirk **non** equivale a incompatibilità.\n")
    L.append("## Quirk già inclusi in ZHA\n")
    L.append("| Modello | In dev | PR aperte |")
    L.append("|---|---|---|")
    for d in merged:
        prs_txt = ", ".join(f"#{p['number']}" for p in d["prs"]) or "—"
        L.append(f"| `{d['model']}` | {'sì' if d['in_dev'] else 'no'} | {prs_txt} |")
    L.append("\n## Solo PR aperte (non ancora in ZHA)\n")
    L.append("| Modello | PR | Ultimo update |")
    L.append("|---|---|---|")
    for d in pr_only:
        links = ", ".join(f"[#{p['number']}]({p['url']})" for p in d["prs"])
        L.append(f"| `{d['model']}` | {links} | {d['prs'][0]['updated_at']} |")
    L.append("\n## Nessun quirk e nessuna PR\n")
    L.append(", ".join(f"`{d['model']}`" for d in none))
    L.append("\n## Fonti\n")
    L.append("- [zhaquirks/sonoff](https://github.com/zigpy/zha-device-handlers/tree/dev/zhaquirks/sonoff)")
    L.append("- [PR aperte SONOFF](https://github.com/zigpy/zha-device-handlers/pulls?q=is%3Apr+is%3Aopen+SONOFF+in%3Atitle)")
    L.append("- [Issue aperte SONOFF](https://github.com/zigpy/zha-device-handlers/issues?q=is%3Aissue+is%3Aopen+SONOFF+in%3Atitle)")
    L.append("- Dati: `data/devices.json` · [CHANGELOG.md](CHANGELOG.md) (quando ogni quirk è diventato disponibile) · rigenerato da `scripts/build.py` (GitHub Actions quotidiana)\n")

    (ROOT / "README.md").write_text("\n".join(L) + "\n")
    print(
        f"OK merged={len(merged)} pr_only={len(pr_only)} none={len(none)} prs={len(prs)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
