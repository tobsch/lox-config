#!/usr/bin/env python3
"""Match config block types against Loxone's Knowledge Base catalogue.

The KB documents function blocks under *display* names ("Lighting Controller"); the
config file uses internal names ("LightController2"). Nothing publishes the mapping.
This narrows the gap mechanically.

    python3 loxkb.py                       # report matches and candidates
    python3 loxkb.py --apply               # write exact matches into data/types.json

Discipline: **only exact matches (after normalisation) are written.** Fuzzy hits are
printed as candidates for a human to verify — a plausible-looking wrong link is worse
than an empty field.

The catalogue in data/kb-catalogue.json is a list of page titles and URLs — an index,
not a copy of Loxone's content.
"""
import argparse
import difflib
import json
import re
from pathlib import Path

HERE = Path(__file__).parent.parent


def norm(s):
    """Lowercase, drop non-alphanumerics and trailing version markers."""
    s = re.sub(r"[^a-z0-9]", "", s.lower())
    return re.sub(r"(v?\d+)$", "", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--types", default=str(HERE / "data/types.json"))
    ap.add_argument("--catalogue", default=str(HERE / "data/kb-catalogue.json"))
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--threshold", type=float, default=0.82)
    a = ap.parse_args()

    types = json.loads(Path(a.types).read_text())
    cat = json.loads(Path(a.catalogue).read_text())
    by_norm = {}
    for e in cat:
        by_norm.setdefault(norm(e["name"]), e)

    exact, candidates, none = [], [], []
    for t, d in sorted(types.items()):
        if d.get("kb"):
            continue
        n = norm(t)
        if n in by_norm:
            exact.append((t, by_norm[n]))
            continue
        close = difflib.get_close_matches(n, by_norm.keys(), n=2, cutoff=a.threshold)
        if close:
            candidates.append((t, [by_norm[c] for c in close]))
        else:
            none.append(t)

    print(f"  exact matches   {len(exact)}")
    for t, e in exact:
        print(f"    {t:<26} → {e['name']}")
    print(f"\n  candidates (verify before using)  {len(candidates)}")
    for t, es in candidates:
        print(f"    {t:<26} ? {', '.join(e['name'] for e in es)}")
    print(f"\n  no match        {len(none)}")

    if a.apply:
        for t, e in exact:
            types[t]["kb"] = e["url"]
            types[t]["kb_name"] = e["name"]
        Path(a.types).write_text(json.dumps(types, indent=2, sort_keys=True) + "\n")
        print(f"\n  {len(exact)} links written to {a.types}")
        print("  candidates deliberately left blank — verify them by comparing ports")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
