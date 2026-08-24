#!/usr/bin/env python3
"""Chirurgische Änderungen an einer Loxone-Config.

Ändert **nur Attributwerte** an einem per UUID adressierten Objekt. Struktur, Anzahl
der Objekte, Anschlüsse und Referenzen bleiben unangetastet — genau das prüft
loxcheck.py anschließend gegen die Baseline.

    python3 loxedit.py config.Loxone --show <uuid>
    python3 loxedit.py config.Loxone --set <uuid> Title "Neuer Name"
    python3 loxedit.py config.Loxone --set <uuid> Title "Neuer Name" --dry-run
    python3 loxedit.py config.Loxone --find "Küche"

Arbeitet textbasiert. Ein XML-Round-Trip würde die Datei beschädigen, weil sie nicht
wohlgeformt ist — siehe docs/format.md.

Was hier NICHT geht (bewusst): Objekte anlegen oder löschen, Verdrahtung ändern,
Anschlüsse hinzufügen. Dafür ist Loxone Config zuständig.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

U = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{16}"


def find_element(text, uuid):
    """Findet das öffnende <C …>-Tag mit dieser UUID. Gibt (start, end, tag) zurück."""
    m = re.search(rf'<C\s[^>]*?\bU="{re.escape(uuid)}"[^>]*>', text)
    return (m.start(), m.end(), m.group(0)) if m else (None, None, None)


def attrs(tag):
    return dict(re.findall(r'(\w+)="([^"]*)"', tag))


def esc(v):
    """XML-Attributwert maskieren — sonst zerlegt ein & oder \" die Datei."""
    return (v.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def cmd_show(text, uuid):
    _, _, tag = find_element(text, uuid)
    if not tag:
        print(f"  Kein Objekt mit UUID {uuid}")
        return 1
    a = attrs(tag)
    print(f"  <C Type=\"{a.get('Type')}\">")
    for k, v in sorted(a.items()):
        print(f"    {k:<16} {v}")
    return 0


def cmd_find(text, needle):
    hits = 0
    for m in re.finditer(r'<C\s[^>]*>', text):
        a = attrs(m.group(0))
        if needle.lower() in a.get("Title", "").lower():
            print(f"  {a.get('U')}  {a.get('Type'):<24} {a.get('Title')}")
            hits += 1
    if not hits:
        print(f"  Nichts gefunden für {needle!r}")
    else:
        print(f"\n  {hits} Treffer")
    return 0


def cmd_set(path, text, uuid, attr, value, dry):
    s, e, tag = find_element(text, uuid)
    if not tag:
        print(f"  Kein Objekt mit UUID {uuid}")
        return 1
    a = attrs(tag)
    if attr not in a:
        print(f"  Objekt hat kein Attribut {attr!r}. Vorhanden: {', '.join(sorted(a))}")
        return 1
    if attr in ("U", "Type"):
        print(f"  {attr} wird nicht geändert — das bricht Referenzen bzw. die Semantik.")
        return 1

    alt = a[attr]
    neu_tag = re.sub(rf'(\b{attr}=")[^"]*(")', lambda m: m.group(1) + esc(value) + m.group(2),
                     tag, count=1)

    print(f"  Objekt   {a.get('Type')}  {uuid}")
    print(f"  {attr}:")
    print(f"    vorher   {alt}")
    print(f"    nachher  {value}")

    if dry:
        print("\n  --dry-run: nichts geschrieben.")
        return 0

    backup = Path(str(path) + ".bak")
    shutil.copy2(path, backup)
    Path(path).write_text(text[:s] + neu_tag + text[e:], encoding="utf-8")
    print(f"\n  Geschrieben. Sicherung: {backup.name}")
    print("  Jetzt prüfen:  python3 loxcheck.py <config> --baseline baseline.json")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--show", metavar="UUID")
    ap.add_argument("--find", metavar="TEXT")
    ap.add_argument("--set", nargs=3, metavar=("UUID", "ATTR", "WERT"))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    text = Path(a.file).read_text(encoding="utf-8", errors="replace")
    if a.show:
        return cmd_show(text, a.show)
    if a.find:
        return cmd_find(text, a.find)
    if a.set:
        return cmd_set(a.file, text, a.set[0], a.set[1], a.set[2], a.dry_run)
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
