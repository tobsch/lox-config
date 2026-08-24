#!/usr/bin/env python3
"""Show what changed between two .Loxone files — built for ground-truth experiments.

Save a project in Loxone Config, add exactly one block, save again, and this reports
precisely what that block consists of: its internal type, its ports, its attributes and
how the document counters moved. Because you know which block you inserted, the result
is ground truth rather than inference.

    python3 loxdiff.py before.Loxone after.Loxone
    python3 loxdiff.py before.Loxone after.Loxone --json

Naming the files after the block you added (01_Lighting-Controller.Loxone) is enough to
turn a series of saves into a labelled dataset.
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from loxnorm import normalise, documents  # noqa: E402

SKIP_ATTRS = {"U", "Px", "Py", "Px2", "Py2"}


def load(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    objs, counters = {}, {}
    for doc in documents(text):
        clean, _, _ = normalise(doc)
        try:
            root = ET.fromstring(clean)
        except ET.ParseError as e:
            print(f"  ! {Path(path).name}: {e}")
            continue
        m = re.search(r"<ControlList\s([^>]*)>", doc)
        if m:
            counters.update(dict(re.findall(r'(\w+)="([^"]*)"', m.group(1))))
        for el in root.iter("C"):
            u = el.get("U")
            if u:
                objs[u] = el
    return objs, counters


def describe(el):
    ports = [(c.get("K"), c.get("U")) for c in el.findall("Co")]
    wires = [i.get("Input") for i in el.iter("In")]
    return {
        "type": el.get("Type"),
        "title": el.get("Title"),
        "uuid": el.get("U"),
        "position": {k: el.get(k) for k in ("Px", "Py", "Px2", "Py2") if el.get(k)},
        "attrs": {k: v for k, v in el.attrib.items() if k not in SKIP_ATTRS and k != "Type"},
        "ports": [k for k, _ in ports],
        "port_uuids": [u for _, u in ports],
        "wires": [w for w in wires if w],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    b_objs, b_cnt = load(a.before)
    a_objs, a_cnt = load(a.after)

    added = [describe(a_objs[u]) for u in a_objs.keys() - b_objs.keys()]
    removed = [describe(b_objs[u]) for u in b_objs.keys() - a_objs.keys()]
    changed = []
    for u in a_objs.keys() & b_objs.keys():
        x, y = describe(b_objs[u]), describe(a_objs[u])
        d = {k: (x[k], y[k]) for k in ("title", "attrs", "ports", "wires") if x[k] != y[k]}
        if d:
            changed.append({"type": y["type"], "uuid": u, "changes": d})

    counters = {k: (b_cnt.get(k), a_cnt.get(k))
                for k in set(b_cnt) | set(a_cnt) if b_cnt.get(k) != a_cnt.get(k)}

    if a.json:
        print(json.dumps({"added": added, "removed": removed,
                          "changed": changed, "counters": counters},
                         indent=2, ensure_ascii=False))
        return 0

    print(f"  {Path(a.before).name} → {Path(a.after).name}\n")
    if counters:
        print("  Document counters:")
        for k, (x, y) in sorted(counters.items()):
            print(f"    {k}: {x} → {y}")
        print()
    for label, items in (("added", added), ("removed", removed)):
        for o in items:
            print(f"  {label.upper()}  <C Type=\"{o['type']}\">  title={o['title']!r}")
            print(f"    UUID      {o['uuid']}")
            if o["position"]:
                print(f"    position  {o['position']}")
            if o["ports"]:
                print(f"    ports ({len(o['ports'])})  {', '.join(o['ports'])}")
            if o["wires"]:
                print(f"    wires     {len(o['wires'])}")
            if o["attrs"]:
                for k, v in sorted(o["attrs"].items()):
                    print(f"    {k:<14} {v[:70]}")
            print()
    for c in changed:
        print(f"  CHANGED  {c['type']}  {c['uuid'][:8]}…")
        for k, (x, y) in c["changes"].items():
            print(f"    {k}: {x} → {y}")
        print()
    if not (added or removed or changed or counters):
        print("  identical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
