#!/usr/bin/env python3
"""Surgical edits to a Loxone config.

Changes **attribute values only**, on an object addressed by UUID. Structure and the
counts of objects, ports and references stay untouched — which is exactly what
loxcheck.py then verifies against the baseline.

    python3 loxedit.py config.Loxone --show <uuid>
    python3 loxedit.py config.Loxone --set <uuid> Title "New name"
    python3 loxedit.py config.Loxone --set <uuid> Title "New name" --dry-run
    python3 loxedit.py config.Loxone --find "kitchen"

Text-based. An XML round-trip would corrupt the file, which is not well-formed — see
docs/format.md.

Deliberately NOT supported: creating or deleting objects, changing wiring, adding ports.
That is Loxone Config's job.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

U = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{16}"


def find_element(text, uuid):
    """Find the opening <C …> tag with this UUID. Returns (start, end, tag)."""
    m = re.search(rf'<C\s[^>]*?\bU="{re.escape(uuid)}"[^>]*>', text)
    return (m.start(), m.end(), m.group(0)) if m else (None, None, None)


def attrs(tag):
    return dict(re.findall(r'(\w+)="([^"]*)"', tag))


def esc(v):
    """Escape an XML attribute value — an & or \" would otherwise break the file."""
    return (v.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def cmd_show(text, uuid):
    _, _, tag = find_element(text, uuid)
    if not tag:
        print(f"  no object with UUID {uuid}")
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
        print(f"  nothing found for {needle!r}")
    else:
        print(f"\n  {hits} match(es)")
    return 0


def cmd_set(path, text, uuid, attr, value, dry):
    s, e, tag = find_element(text, uuid)
    if not tag:
        print(f"  no object with UUID {uuid}")
        return 1
    a = attrs(tag)
    if attr not in a:
        print(f"  object has no attribute {attr!r}. Available: {', '.join(sorted(a))}")
        return 1
    if attr in ("U", "Type"):
        print(f"  refusing to change {attr} — that breaks references or semantics.")
        return 1

    alt = a[attr]
    neu_tag = re.sub(rf'(\b{attr}=")[^"]*(")', lambda m: m.group(1) + esc(value) + m.group(2),
                     tag, count=1)

    print(f"  object   {a.get('Type')}  {uuid}")
    print(f"  {attr}:")
    print(f"    before   {alt}")
    print(f"    after    {value}")

    if dry:
        print("\n  --dry-run: nothing written.")
        return 0

    backup = Path(str(path) + ".bak")
    shutil.copy2(path, backup)
    Path(path).write_text(text[:s] + neu_tag + text[e:], encoding="utf-8")
    print(f"\n  written. backup: {backup.name}")
    print("  now verify:  python3 loxcheck.py <config> --baseline baseline.json")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--show", metavar="UUID")
    ap.add_argument("--find", metavar="TEXT")
    ap.add_argument("--set", nargs=3, metavar=("UUID", "ATTR", "VALUE"))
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
