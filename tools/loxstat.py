#!/usr/bin/env python3
"""Inventar einer Loxone-Config: was steckt drin?

    python3 loxstat.py config.Loxone
    python3 loxstat.py config.Loxone --types      # alle Typen mit Anzahl
    python3 loxstat.py config.Loxone --json

Textbasiert, weil die Datei kein gültiges XML ist — siehe docs/format.md.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

U = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{16}"


def stat(text):
    types = Counter(re.findall(r'<C\s+Type="([^"]+)"', text))
    root = re.search(r'<ControlList\s([^>]*)>', text)
    counters = dict(re.findall(r'(\w+)="([^"]*)"', root.group(1))) if root else {}
    ports = Counter(re.findall(r'<Co\s+K="([^"]*)"', text))
    return {
        "version": counters.get("Version"),
        "next_obj": counters.get("NextObj"),
        "objects": len(set(re.findall(rf'<C\s[^>]*?\bU="({U})"', text))),
        "ports": len(set(re.findall(rf'<Co\s[^>]*?\bU="({U})"', text))),
        "wires": len(re.findall(rf'<In\s+Input="{U}"', text)),
        "types": types,
        "port_kinds": ports,
        "rooms": types.get("Place", 0),
        "categories": types.get("Category", 0),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--types", action="store_true", help="alle Typen auflisten")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    s = stat(Path(a.file).read_text(encoding="utf-8", errors="replace"))

    if a.json:
        s["types"] = dict(s["types"])
        s["port_kinds"] = dict(s["port_kinds"])
        print(json.dumps(s, indent=2, ensure_ascii=False))
        return 0

    print(f"  {Path(a.file).name}")
    print(f"  Version {s['version']}   NextObj={s['next_obj']}\n")
    print(f"  Objekte        {s['objects']:>6}")
    print(f"  Anschlüsse     {s['ports']:>6}")
    print(f"  Verdrahtungen  {s['wires']:>6}")
    print(f"  Typen          {len(s['types']):>6}")
    print(f"  Räume          {s['rooms']:>6}")
    print(f"  Kategorien     {s['categories']:>6}")

    print("\n  Anschlussarten:")
    for k, n in s["port_kinds"].most_common(6):
        print(f"    {k or '(ohne)':<8} {n:>6}")

    top = s["types"].most_common(None if a.types else 15)
    print(f"\n  Objekttypen{' (alle)' if a.types else ' (Top 15)'}:")
    for t, n in top:
        print(f"    {n:>5}× {t}")
    if not a.types and len(s["types"]) > 15:
        print(f"    … und {len(s['types']) - 15} weitere (--types zeigt alle)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
