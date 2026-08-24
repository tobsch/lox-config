# Ground truth from Loxone Config

Everything else in this repo is inference — from one installation, from sample projects,
from documentation. This is the one method that produces **facts**: create a project in
Loxone Config, insert a block you can name, save, and compare.

**No Miniserver needed.** Loxone Config creates and saves project files offline.

## Why it beats everything else here

Inserting a block from the menu means you know its **display name** — the name the
Knowledge Base documents it under. The diff shows its **internal type name**, its ports,
its attributes and how the counters moved. That closes the mapping problem by
observation, and it also answers what block creation actually requires: the UUID scheme,
the counter bookkeeping, the canvas coordinates.

## Procedure

1. **New project**, add nothing, save as `00_empty.Loxone`.
2. Insert **one** block. Save as `NN_<display name>.Loxone` — the file name is the label.
3. Repeat. One block per save; the name is what makes it a labelled dataset.

Nothing else needs to be done in the UI: no wiring, no parameters, no hardware.

```
00_empty.Loxone
01_Lighting-Controller.Loxone
02_Intelligent-Room-Controller.Loxone
03_Automatic-Shading.Loxone
```

Then:

```bash
python3 tools/loxdiff.py 00_empty.Loxone 01_Lighting-Controller.Loxone
python3 tools/loxdiff.py 01_Lighting-Controller.Loxone 02_Intelligent-Room-Controller.Loxone
```

Each run reports exactly what the inserted block consists of.

## What a diff answers

| question | what the diff shows |
|---|---|
| Which internal type is this block? | `<C Type="…">` of the added object |
| Which ports does it have, unwired? | its `<Co K="…">` list |
| How are UUIDs minted? | the new UUID against the previous `NextObj` |
| Which counters move, and by how much? | `NextObj`, `NextConst`, `NextNote`, `NextMem` |
| Where does a block land on the canvas? | `Px`, `Py`, `Px2`, `Py2` |
| What does an untouched block default to? | its attributes |

The first two settle the mapping. The rest is what programmatic block creation would
need, and the reason [editing.md](editing.md) currently rules it out.

## Which blocks are worth doing first

The types this repo has **not** been able to map — they are listed as still open in
[blocks.md](blocks.md). Blocks already mapped with evidence add little.

Two dozen saves would likely settle more than every inference method in this repo
combined.

## Contributing the result

Run `loxdiff.py --json` and contribute the output, or the type-and-port data via
`loxtypes.py`. **Do not contribute the project files themselves** if they contain
anything from a real installation.
