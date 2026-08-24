#!/usr/bin/env python3
"""Structurally verify a proposed mapping between a config type and a KB block.

Independent of names. A KB page documents N inputs, M outputs and P parameters; a config
type exposes K ports. After expanding ranges (Lc1-8 → eight entries) those totals should
be close, because they describe the same block.

    python3 loxverify.py --pairs mapping.json
    python3 loxverify.py LightController2 "Lighting Controller"

Measured behaviour (see docs/blocks.md):

  As a SEARCH it is weak — for a 5-port block, 19 of 87 KB blocks fall within tolerance.
  Discrimination grows with size: a 75-port block leaves 2 candidates.

  As a VERIFIER it is strong — it rejected three of four known-bad proposals decisively
  (ratios 0.07, 0.10, 0.43), and all ten known-correct pairs score 0.73–1.00.

So: never use it to pick a match. Use it to refute one.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from loxmatch import expand  # noqa: E402

HERE = Path(__file__).parent.parent
PASS, DOUBT = 0.70, 0.50


def kb_count(b):
    return len(expand(b.get("inputs")) | expand(b.get("outputs")) | expand(b.get("parameters")))


def verify(config_type, kb_name, types, kb_by_name):
    if config_type not in types:
        return None, f"unknown config type {config_type!r}"
    b = kb_by_name.get(kb_name)
    if not b:
        return None, f"unknown KB block {kb_name!r}"
    p, k = len(types[config_type]["ports"]), kb_count(b)
    if not p or not k:
        return None, "no ports on one side — nothing to compare"
    r = min(p, k) / max(p, k)
    verdict = "pass" if r >= PASS else ("doubt" if r >= DOUBT else "reject")
    return r, f"{verdict}: {p} ports vs {k} documented ({r:.2f})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pair", nargs="*", metavar="CONFIG_TYPE KB_NAME")
    ap.add_argument("--pairs", help="JSON list of {config_type, kb_name}")
    ap.add_argument("--types", default=str(HERE / "data/types.json"))
    ap.add_argument("--kb", default=str(HERE / "data/kb-blocks.json"))
    a = ap.parse_args()

    types = json.loads(Path(a.types).read_text())
    kb_by_name = {b["name"]: b for b in json.loads(Path(a.kb).read_text())}

    pairs = []
    if a.pairs:
        pairs = [(x["config_type"], x["kb_name"]) for x in json.loads(Path(a.pairs).read_text())]
    elif len(a.pair) == 2:
        pairs = [(a.pair[0], a.pair[1])]
    else:
        ap.error("give a pair or --pairs")

    ok = 0
    for ct, kn in pairs:
        r, msg = verify(ct, kn, types, kb_by_name)
        mark = "?" if r is None else ("✓" if r >= PASS else ("~" if r >= DOUBT else "✗"))
        print(f"  {mark} {ct:<24} → {kn:<30} {msg}")
        if r is not None and r >= PASS:
            ok += 1
    print(f"\n  {ok}/{len(pairs)} pass the structural check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
