#!/usr/bin/env python3
"""Inventory of a Loxone config: what is in there?

    python3 loxstat.py config.Loxone
    python3 loxstat.py config.Loxone --types      # every type with counts
    python3 loxstat.py config.Loxone --json

Text-based: the raw file is not well-formed XML — see docs/format.md.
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
    ap.add_argument("--types", action="store_true", help="list every type")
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
    for label, key in (("objects", "objects"), ("ports", "ports"),
                       ("wires", "wires"), ("types", None),
                       ("rooms", "rooms"), ("categories", "categories")):
        val = len(s["types"]) if key is None else s[key]
        print(f"  {label:<14} {val:>6}")

    print("\n  port kinds:")
    for k, n in s["port_kinds"].most_common(6):
        print(f"    {k or '(none)':<8} {n:>6}")

    top = s["types"].most_common(None if a.types else 15)
    print(f"\n  object types{' (all)' if a.types else ' (top 15)'}:")
    for t, n in top:
        print(f"    {n:>5}× {t}")
    if not a.types and len(s["types"]) > 15:
        print(f"    … and {len(s['types']) - 15} more (--types shows all)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
