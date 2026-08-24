#!/usr/bin/env python3
"""Normalise a .Loxone config into valid XML — losslessly.

Some Loxone versions emit the same attribute twice on API Connector elements, which
makes the file invalid XML and locks you out of the entire XML toolchain. Observed so
far, the duplicates are **value-identical**, so dropping the redundant copy loses
nothing.

    python3 loxnorm.py config.Loxone                 # report only
    python3 loxnorm.py config.Loxone -o clean.xml    # write normalised copy

Refuses to touch duplicates whose values DIFFER — that would be a lossy guess, and a
human has to decide.

⚠️  The normalised file is for ANALYSIS. Upload the original to the Miniserver, not
    this copy: there is no upside, and it is not byte-identical to what Loxone Config
    produced.
"""
import argparse
import re
import sys
from pathlib import Path

ATTR_RE = re.compile(r'\s([A-Za-z_][\w.-]*)="([^"]*)"')
TAG_RE = re.compile(r'<[A-Za-z_][\w.-]*(?:\s[^<>]*)?/?>')


def documents(text):
    """Split a .Loxone file into its <ControlList> documents.

    A file usually holds one, but not always: Loxone's own "Communication between
    Miniservers" sample concatenates two complete documents, one per Miniserver. A
    plain XML parser rejects the file with "junk after document element".
    """
    starts = [m.start() for m in re.finditer(r"<ControlList\b", text)]
    if len(starts) <= 1:
        return [text]
    head = text[:starts[0]]
    out = []
    for i, s0 in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(text)
        out.append(head + text[s0:end])
    return out


def normalise(text):
    """Returns (new_text, removed, conflicts)."""
    removed, conflicts = [], []
    out, pos = [], 0

    for m in TAG_RE.finditer(text):
        tag = m.group(0)
        attrs = ATTR_RE.findall(tag)
        names = [n for n, _ in attrs]
        dupes = {n for n in names if names.count(n) > 1}
        if not dupes:
            continue

        new_tag, seen = tag, {}
        for name in dupes:
            values = [v for n, v in attrs if n == name]
            if len(set(values)) > 1:
                conflicts.append((name, values))
                continue
            # keep the first occurrence, drop the rest
            count = 0

            def repl(mm, _name=name):
                nonlocal count
                if mm.group(1) != _name:
                    return mm.group(0)
                count += 1
                return mm.group(0) if count == 1 else ""

            new_tag = ATTR_RE.sub(repl, new_tag)
            removed.append((name, values[0], len(values) - 1))

        if new_tag != tag:
            out.append(text[pos:m.start()])
            out.append(new_tag)
            pos = m.end()

    out.append(text[pos:])
    return "".join(out), removed, conflicts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("-o", "--out", help="write normalised copy here")
    a = ap.parse_args()

    text = Path(a.file).read_text(encoding="utf-8", errors="replace")
    new, removed, conflicts = normalise(text)

    if not removed and not conflicts:
        print("  Already valid — no duplicate attributes found.")
    for name, value, n in removed:
        print(f"  removed {n}× redundant {name}=\"{value}\" (value-identical)")
    for name, values in conflicts:
        print(f"  ✗ {name} appears with DIFFERENT values: {values} — not touched")

    # prove the result parses
    try:
        import xml.etree.ElementTree as ET
        ET.fromstring(new)
        print("\n  ✓ result parses as valid XML")
    except Exception as e:
        print(f"\n  ✗ still not valid XML: {e}")
        return 1

    if a.out:
        Path(a.out).write_text(new, encoding="utf-8")
        print(f"  written: {a.out}")
        print("  NOTE: for analysis only — upload the original, not this copy.")
    return 1 if conflicts else 0


if __name__ == "__main__":
    sys.exit(main())
