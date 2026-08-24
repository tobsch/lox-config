#!/usr/bin/env python3
"""Integrity check for a Loxone `.Loxone` configuration.

Not an XSD: a schema generated from one instance would describe only that file, flag
every block type you never used as an error, and miss what actually breaks during
editing. This checks the reference model instead.

    python3 loxcheck.py config.Loxone
    python3 loxcheck.py config.Loxone --baseline baseline.json
    python3 loxcheck.py config.Loxone --write-baseline baseline.json

Data model (observed — see docs/format.md):
    <C  Type=… U=…>   object (block, room, category, …)
    <Co K=… U=…>      PORT of that object (K=Q output, I input, AQ analog) — own UUID,
                      NOT a link to another object
    <In Input="…"/>   wiring: points at a port UUID
    Ref/REF/RGR/Cr/Pr/ctrlUuid/… point at objects or ports
    UUID="…"          hardware identity (Tree/DALI device), not defined in the program

Works on file text, never through a DOM: the raw file is not well-formed, and a
round-trip would drop attributes. XML validity is proven on a losslessly normalised
in-memory copy instead.
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from loxnorm import normalise  # noqa: E402

U = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{16}"
OBJ_RE = re.compile(rf'<C\s[^>]*?\bU="({U})"')
PORT_RE = re.compile(rf'<Co\s[^>]*?\bU="({U})"')
TYPE_RE = re.compile(r'<C\s+Type="([^"]+)"')
ROOT_RE = re.compile(r'<ControlList\s([^>]*)>')

REF_ATTRS = ["Input", "Cr", "Pr", "Ref", "REF", "RGR", "ctrlUuid", "Usr",
             "MemberOf", "RefLogger", "source", "RefCaller", "RefTracker",
             "RefAS", "RefL"]
HW_ATTRS = ["UUID"]
NULL_UUID = "00000000-0000-0000-0000000000000000"


def check(path, baseline=None):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    problems, notes = [], []

    # 1 — XML validity, proven on a losslessly normalised copy
    clean, removed, conflicts = normalise(text)
    for name, values in conflicts:
        problems.append(f"attribute {name} duplicated with DIFFERENT values {values} — "
                        "cannot normalise losslessly")
    try:
        ET.fromstring(clean)
        n = sum(c for _, _, c in removed)
        notes.append(f"valid XML after removing {n} redundant duplicate attribute(s)"
                     if n else "valid XML")
    except ET.ParseError as e:
        problems.append(f"not valid XML even after normalising: {e}")

    # 2 — uniqueness
    objs, ports = OBJ_RE.findall(text), PORT_RE.findall(text)
    for label, vals in (("object", objs), ("port", ports)):
        d = [u for u, c in Counter(vals).items() if c > 1]
        if d:
            problems.append(f"{len(d)} duplicate {label} UUIDs, e.g. {d[0]}")
        else:
            notes.append(f"{label} UUIDs unique ({len(set(vals))})")

    # 3 — referential integrity
    known = set(objs) | set(ports)
    dangling, total = {}, 0
    for attr in REF_ATTRS:
        vals = set(re.findall(rf'\b{attr}="({U})"', text)) - {NULL_UUID}
        total += len(vals)
        miss = vals - known
        if miss:
            dangling[attr] = sorted(miss)
            problems.append(f"{attr}: {len(miss)} of {len(vals)} references dangle")
    if not dangling:
        notes.append(f"all {total} program references resolve")
    hw = sum(len(set(re.findall(rf'\b{a}="({U})"', text))) for a in HW_ATTRS)
    notes.append(f"{hw} hardware UUIDs (not defined in the program — expected)")

    # 4 — counters
    root = ROOT_RE.search(text)
    counters = dict(re.findall(r'(\w+)="([^"]*)"', root.group(1))) if root else {}

    res = {
        "version": counters.get("Version"),
        "next_obj": int(counters.get("NextObj", 0)),
        "objects": len(set(objs)),
        "ports": len(set(ports)),
        "controls": len(TYPE_RE.findall(text)),
        "types": len(set(TYPE_RE.findall(text))),
        "dangling_total": sum(len(v) for v in dangling.values()),
        "normalised_attrs": sum(c for _, _, c in removed),
    }

    # 5 — regression
    if baseline and Path(baseline).exists():
        base = json.loads(Path(baseline).read_text())
        for k in ("objects", "ports", "controls", "types"):
            d = res[k] - base.get(k, 0)
            if d:
                notes.append(f"{k}: {base.get(k)} → {res[k]} ({d:+d})")
        if res["dangling_total"] > base.get("dangling_total", 0):
            problems.append(f"NEW dangling references: {res['dangling_total']} "
                            f"(baseline {base.get('dangling_total', 0)})")
        if res["next_obj"] < base.get("next_obj", 0):
            problems.append(f"NextObj decreased ({base.get('next_obj')} → "
                            f"{res['next_obj']}) — suggests a tampered file")

    return res, problems, notes, dangling


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--baseline")
    ap.add_argument("--write-baseline")
    a = ap.parse_args()

    res, problems, notes, dangling = check(a.file, a.baseline)

    print(f"  {Path(a.file).name} — version {res['version']}, NextObj={res['next_obj']}")
    print(f"  {res['objects']} objects · {res['ports']} ports · "
          f"{res['controls']} controls in {res['types']} types\n")
    for n in notes:
        print(f"  ✓ {n}")
    if problems:
        print()
        for p in problems:
            print(f"  ✗ {p}")
        for attr, uuids in dangling.items():
            for u in uuids[:3]:
                print(f"      {attr} → {u}")

    if a.write_baseline:
        Path(a.write_baseline).write_text(json.dumps(res, indent=2))
        print(f"\n  baseline written: {a.write_baseline}")

    print("\n  RESULT:", "FAIL" if problems else "ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
