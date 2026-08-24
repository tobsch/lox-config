#!/usr/bin/env python3
"""Integritätsprüfung für eine Loxone-Config (.Loxone).

Kein XSD: Ein aus einer Instanz generiertes Schema beschriebe nur diese eine Datei,
meldete jeden nie benutzten Bausteintyp als Fehler und ließe genau die Fehler durch,
die beim Editieren entstehen. Geprüft wird stattdessen das Referenzmodell.

Bewusst ohne XML-Parser — die Datei ist nicht wohlgeformt (doppelte Title-Attribute in
den API-Connector-Blöcken); ein Parser lehnt sie ab oder verschluckt beim Serialisieren
Attribute.

Datenmodell (empirisch ermittelt 2026-08-24):
  <C  Type=… U=…>   Objekt (Baustein, Raum, Kategorie, …)
  <Co K=… U=…>      Anschluss DIESES Objekts (K=Q Ausgang, K=I Eingang, AQ analog)
                    — eigene UUID, keine Verbindung zu einem anderen Objekt
  <In Input="…"/>   Verdrahtung: zeigt auf die UUID eines Anschlusses
  Ref/REF/RGR/Cr/Pr/ctrlUuid/… zeigen auf Objekte oder Anschlüsse
  UUID="…"          Hardware-Identität (Tree/DALI-Gerät), NICHT im Programm definiert

Aufruf:
    python3 lox-config-check.py config.Loxone
    python3 lox-config-check.py config.Loxone --baseline baseline.json
    python3 lox-config-check.py config.Loxone --write-baseline baseline.json
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

U = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{16}"
OBJ_RE = re.compile(rf'<C\s[^>]*?\bU="({U})"')
PORT_RE = re.compile(rf'<Co\s[^>]*?\bU="({U})"')
TYPE_RE = re.compile(r'<C\s+Type="([^"]+)"')
ROOT_RE = re.compile(r'<ControlList\s([^>]*)>')

# Attribute, die auf Objekte oder Anschlüsse zeigen müssen
REF_ATTRS = ["Input", "Cr", "Pr", "Ref", "REF", "RGR", "ctrlUuid",
             "Usr", "MemberOf", "RefLogger", "source", "RefCaller",
             "RefTracker", "RefAS", "RefL"]
# Hardware-Identitäten — zeigen bewusst nicht ins Programm
HW_ATTRS = ["UUID"]
# Null-UUID = "nicht gesetzt", keine Referenz
NULL_UUID = "00000000-0000-0000-0000000000000000"


def check(path, baseline=None):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    objs = OBJ_RE.findall(text)
    ports = PORT_RE.findall(text)
    known = set(objs) | set(ports)

    problems, notes = [], []

    # 1 — Wohlgeformtheit, bekannte Ausnahme toleriert
    r = subprocess.run(["xmllint", "--noout", str(path)], capture_output=True, text=True)
    known_err = unknown_err = 0
    for line in r.stderr.splitlines():
        if "parser error" not in line:
            continue
        if "Attribute Title redefined" in line:
            known_err += 1
        else:
            unknown_err += 1
            problems.append(f"unerwarteter XML-Fehler: {line.strip()}")
    notes.append(f"XML: {known_err} bekannte Verstöße (doppeltes Title), {unknown_err} unerwartete")

    # 2 — Eindeutigkeit
    for label, vals in (("Objekt", objs), ("Anschluss", ports)):
        d = [u for u, n in Counter(vals).items() if n > 1]
        if d:
            problems.append(f"{len(d)} doppelt vergebene {label}-UUIDs, z.B. {d[0]}")
        else:
            notes.append(f"{label}-UUIDs eindeutig ({len(set(vals))})")

    # 3 — Referentielle Integrität
    dangling = {}
    for attr in REF_ATTRS:
        vals = set(re.findall(rf'\b{attr}="({U})"', text)) - {NULL_UUID}
        miss = vals - known
        if miss:
            dangling[attr] = sorted(miss)
            problems.append(f"{attr}: {len(miss)} von {len(vals)} Referenzen zeigen ins Leere")
    if not dangling:
        total = sum(len(set(re.findall(rf'\b{a}="({U})"', text)) - {NULL_UUID})
                    for a in REF_ATTRS)
        notes.append(f"alle {total} Programm-Referenzen aufgelöst")

    hw = sum(len(set(re.findall(rf'\b{a}="({U})"', text))) for a in HW_ATTRS)
    notes.append(f"{hw} Hardware-UUIDs (nicht im Programm definiert — erwartet)")

    # 4 — Zähler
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
    }

    # 5 — Regressionsvergleich
    if baseline and Path(baseline).exists():
        base = json.loads(Path(baseline).read_text())
        for k in ("objects", "ports", "controls", "types"):
            d = res[k] - base.get(k, 0)
            if d:
                notes.append(f"{k}: {base.get(k)} → {res[k]} ({d:+d})")
        if res["dangling_total"] > base.get("dangling_total", 0):
            problems.append(
                f"NEUE unaufgelöste Referenzen: {res['dangling_total']} "
                f"(Baseline {base.get('dangling_total', 0)})")
        if res["next_obj"] < base.get("next_obj", 0):
            problems.append(f"NextObj ist gesunken ({base.get('next_obj')} → {res['next_obj']}) "
                            "— deutet auf eine manipulierte Datei hin")

    return res, problems, notes, dangling


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--baseline")
    ap.add_argument("--write-baseline")
    a = ap.parse_args()

    res, problems, notes, dangling = check(a.file, a.baseline)

    print(f"  {Path(a.file).name} — Version {res['version']}, NextObj={res['next_obj']}")
    print(f"  {res['objects']} Objekte · {res['ports']} Anschlüsse · "
          f"{res['controls']} Controls in {res['types']} Typen\n")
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
        print(f"\n  Baseline geschrieben: {a.write_baseline}")

    print("\n  ERGEBNIS:", "FEHLER" if problems else "unauffällig")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
