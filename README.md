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

## Documentation

| | |
|---|---|
| [docs/format.md](docs/format.md) | The data model — objects, ports, wiring, references |
| [docs/blocks.md](docs/blocks.md) | Function blocks: mapping KB names to config names, and how to work one out |
| [docs/validation.md](docs/validation.md) | Why not an XSD, and what to check instead |
| [docs/editing.md](docs/editing.md) | What's safe, what isn't, and the workflow around it |
| [docs/workflow.md](docs/workflow.md) | Working together with `lox` |
| [AGENTS.md](AGENTS.md) | Context for AI agents |

## Example

[`examples/minimal.Loxone`](examples/minimal.Loxone) is a **synthetic** miniature config
for testing the tools — handwritten, not derived from any real installation.

## Scope

Observed on Loxone Config **17.1** (`ConfigVersion="17010727"`). Older and newer versions
may differ; the format carries no stability guarantee.

## License

MIT
