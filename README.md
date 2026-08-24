# lox-config

Tools and documentation for the Loxone Miniserver's **`.Loxone` configuration format** —
a companion to [`lox`](https://github.com/discostu105/lox), which downloads and versions
configs but doesn't look inside them.

> **Not an official Loxone project.** Everything here was reverse-engineered by
> observation. Loxone does not document the file format.

## Why

`lox` solves fetching and versioning. What's missing is everything after that:

- **What's actually in the file?** The format is undocumented.
- **Is it still intact after an edit?** There is no schema.
- **How do you change something without breaking it?**

This repo answers those three questions: a described data model, an integrity checker,
and tools for narrowly scoped edits.

## Read this first

**Edit your home configuration in Loxone Config, not with these tools.**

Loxone Config is the only software that truly understands the format. What's here is for
analysis, verification, and mechanical edits — not a replacement. A bad upload replaces
the running control system of a real house.

## Quick start

```bash
# Fetch and version the config with lox
lox config init ~/loxone-config
lox config pull

# See what's in it
python3 tools/loxstat.py ~/loxone-config/<host>/config.Loxone

# Record a known-good reference point
python3 tools/loxcheck.py <config> --write-baseline baseline.json

# Verify after every change (exit code 1 on problems)
python3 tools/loxcheck.py <config> --baseline baseline.json
```

## Tools

| | |
|---|---|
| [`tools/loxcheck.py`](tools/loxcheck.py) | Integrity check: references, UUID uniqueness, counters, regression against a baseline |
| [`tools/loxstat.py`](tools/loxstat.py) | Inventory: objects, types, rooms, categories, ports |
| [`tools/loxedit.py`](tools/loxedit.py) | Surgical attribute edits with backup and verification |
| [`tools/loxnorm.py`](tools/loxnorm.py) | Losslessly normalise into valid XML, unlocking the XML toolchain for analysis |
| [`tools/loxtypes.py`](tools/loxtypes.py) | Build the block type index from real configs — mergeable, so others can contribute |
| [`tools/loxverify.py`](tools/loxverify.py) | Structurally refute a proposed mapping via documented I/O counts |
| [`tools/loxblockdoc.py`](tools/loxblockdoc.py) | Render the mapped-block reference from the data |
| [`tools/loxdiff.py`](tools/loxdiff.py) | Diff two configs — what a block adds, which counters move, how UUIDs are minted |

## Documentation

| | |
|---|---|
| [docs/format.md](docs/format.md) | The data model — objects, ports, wiring, references |
| [docs/blocks.md](docs/blocks.md) | Function blocks: mapping KB names to config names, and how to work one out |
| [docs/mapped-blocks.md](docs/mapped-blocks.md) | **Reference for every mapped block** — observed ports beside the documented codes and names |
| [docs/types.md](docs/types.md) | **Index of 168 block types and their 547 ports** — the thing that exists nowhere else |
| [docs/kb-reference.md](docs/kb-reference.md) | **87 documented blocks with their 1135 abbreviation codes**, harvested and linked |
| [docs/validation.md](docs/validation.md) | Why not an XSD, and what to check instead |
| [docs/editing.md](docs/editing.md) | What's safe, what isn't, and the workflow around it |
| [docs/workflow.md](docs/workflow.md) | Working together with `lox` |
| [docs/experiments.md](docs/experiments.md) | **Ground truth**: insert a block in Loxone Config, diff, and read the answer off |
| [AGENTS.md](AGENTS.md) | Context for AI agents |

## Example

[`examples/minimal.Loxone`](examples/minimal.Loxone) is a **synthetic** miniature config
for testing the tools — handwritten, not derived from any real installation.

## Where the data comes from

The index is built from real configurations:

- one production installation (a family home)
- **24 official Loxone sample projects** from the Knowledge Base — gate control, alarm
  zoning, blinds, heating, lighting scenes, KNX, water harvesting and more

The samples matter beyond volume: Loxone authored each one to demonstrate a specific
documented feature, and the file name names the feature. That makes them a *labelled*
dataset for mapping internal type names onto documented blocks.

Sample configurations are not redistributed here — only type and port names are extracted.

## What this repo does not do

It does **not** mirror Loxone's Knowledge Base. That content is Loxone's, a copy would go
stale, and the volume would drown the useful parts. What was missing is the *index* — the
correspondence between the names Loxone publishes and the names in the file. That is
derived from the file format, and it lives in [docs/types.md](docs/types.md) and
[docs/blocks.md](docs/blocks.md), linking out to the KB where a mapping has been verified.

## Scope

Observed on Loxone Config **17.1** (`ConfigVersion="17010727"`). Older and newer versions
may differ; the format carries no stability guarantee.

## License

MIT
