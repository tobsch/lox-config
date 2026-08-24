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


def render_reference(blocks, out):
    """Render the harvested abbreviation codes as a reference table.

    Codes only — no descriptions. Short factual identifiers plus a link to the source
    page, i.e. an index into Loxone's documentation rather than a copy of it.
    """
    L = ["# KB abbreviation reference", "",
         "Input, output and parameter **codes** for every documented Loxone function block,",
         "harvested from the Knowledge Base with [`tools/loxkb.py`](../tools/loxkb.py).",
         "",
         "Codes **and names**, no descriptions. Both are functional identifiers needed to",
         "read a config; what each one *means* is on the linked page, which is Loxone's to",
         "publish. This is the index you need when holding a config next to the",
         "documentation — see [blocks.md](blocks.md).",
         "",
         "**The names matter more than the codes.** Config port names are spelled-out words",
         "(`FadingTime`, `MasterBr`, `Remanence`) that line up with this column, not with the",
         "abbreviations shown in the Loxone Config UI.",
         "",
         "Ranges are printed as they appear (`Lc1-8`), not expanded.",
         ""]
    ok = [b for b in blocks if b.get("fetched")]
    withab = [b for b in ok if (b.get("inputs") or b.get("outputs") or b.get("parameters"))]
    L += [f"| | |", "|---|---:|",
          f"| documented blocks | {len(ok)} |",
          f"| with abbreviation tables | {len(withab)} |",
          f"| codes captured | {sum(len(b.get('inputs') or []) + len(b.get('outputs') or []) + len(b.get('parameters') or []) for b in ok)} |",
          ""]
    for b in sorted(ok, key=lambda x: x["name"].lower()):
        L.append(f"### [{b['name']}]({b['url']})")
        L.append("")
        if not (b.get("inputs") or b.get("outputs") or b.get("parameters")):
            L += [f"*{b.get('note') or 'No abbreviation tables on this page.'}*", ""]
            continue
        for label, key, nkey in (("Inputs", "inputs", "input_names"),
                                 ("Outputs", "outputs", "output_names"),
                                 ("Parameters", "parameters", "parameter_names")):
            codes, names = b.get(key) or [], b.get(nkey) or []
            if not codes and not names:
                continue
            L.append(f"**{label}**")
            L.append("")
            if codes and names and len(codes) == len(names):
                L.append("| code | name |")
                L.append("|---|---|")
                for c, n in zip(codes, names):
                    L.append(f"| `{c}` | {n} |")
            else:
                if codes:
                    L.append(f"codes · `{'` `'.join(codes)}`")
                    L.append("")
                if names:
                    L.append(f"names · {' · '.join(names)}")
            L.append("")
        if b.get("note"):
            L += [f"> {b['note']}", ""]
    Path(out).write_text("\n".join(L) + "\n")
    return len(ok)
