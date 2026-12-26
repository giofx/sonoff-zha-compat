#!/usr/bin/env python3
"""Backfill: trova la prima versione di zha-quirks che contiene ogni modello SONOFF.

Scarica i wheel da PyPI e fa una ricerca binaria sulla linea temporale delle release
(una volta aggiunto un modello, resta). Salva data/first_seen.json.
"""

from __future__ import annotations

import io
import json
import re
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS_RE = re.compile(r'\(\s*["\'](?:SONOFF|Sonoff)["\']\s*,\s*["\']([^"\']+)["\']\s*\)')
KW_RE = re.compile(
    r'manufacturer\s*=\s*["\'](?:SONOFF|Sonoff)["\'][^)]*?model\s*=\s*["\']([^"\']+)["\']', re.S
)

cache: dict[str, set[str]] = {}


def release_list() -> list[tuple[str, str]]:
    meta = json.loads(urllib.request.urlopen("https://pypi.org/pypi/zha-quirks/json", timeout=60).read())
    rel = [(v, r[0]["upload_time"][:10]) for v, r in meta["releases"].items() if r]
    rel.sort(key=lambda x: x[1])
    return rel


def models(version: str) -> set[str]:
    if version in cache:
        return cache[version]
    meta = json.loads(
        urllib.request.urlopen(f"https://pypi.org/pypi/zha-quirks/{version}/json", timeout=60).read()
    )
    urls = meta["urls"]
    url = next((u["url"] for u in urls if u["packagetype"] == "bdist_wheel"), urls[0]["url"])
    raw = urllib.request.urlopen(url, timeout=120).read()
    found: set[str] = set()
    if raw[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(raw)) as zf:
            for n in zf.namelist():
                if n.endswith(".py") and "zhaquirks/" in n.replace("\\", "/"):
                    t = zf.read(n).decode("utf-8", "ignore")
                    found.update(MODELS_RE.findall(t))
                    found.update(KW_RE.findall(t))
    cache[version] = found
    return found


def main() -> None:
    rel = release_list()
    latest = rel[-1]
    all_models = sorted(models(latest[0]))
    print(f"{len(rel)} release, {len(all_models)} modelli SONOFF nella più recente")

    out: dict[str, dict] = {}
    for m in all_models:
        lo, hi = 0, len(rel) - 1          # hi = indice con presenza accertata
        assert m in models(rel[hi][0])
        while lo < hi:
            mid = (lo + hi) // 2
            if m in models(rel[mid][0]):
                hi = mid
            else:
                lo = mid + 1
        out[m] = {"version": rel[lo][0], "date": rel[lo][1]}
        print(f"  {m:22s} -> {rel[lo][0]} ({rel[lo][1]})")

    (ROOT / "data" / "first_seen.json").write_text(json.dumps(out, indent=2) + "\n")
    print("scritto data/first_seen.json, wheel scaricati:", len(cache))


if __name__ == "__main__":
    main()
