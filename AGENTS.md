# Context for agents

This repo deals with the Loxone Miniserver's **undocumented `.Loxone` configuration
format**. Three things to know before touching anything.

## 1. The raw file is not valid XML — but it normalises cleanly

Some Loxone versions emit the same attribute twice on API Connector elements
(`Attribute Title redefined`). Observed so far the duplicates are **value-identical**, so
`tools/loxnorm.py` removes the redundant copy losslessly and the result parses.

Two rules follow:

- **Never** `ElementTree.parse()` → modify → `write()` on the original. A strict parser
  rejects it, a lenient one drops an attribute on write and corrupts it silently. Every
  tool here works **on the text**. That is deliberate.
- Use the normalised copy for **analysis only**. Upload the original.

## 2. `<Co>` is not a "connection"

The most common misreading of this format:

```xml
<C Type="Switch" U="…-0001-…">      <!-- object -->
    <Co K="Q" U="…-0002-…"/>        <!-- PORT of this object, own UUID -->
    <In Input="…-other-…"/>         <!-- wiring: points at a port -->
</C>
```

`<Co>` describes a **port of the enclosing block**, not a link to another one. Confuse
the two and a normal house yields thousands of apparently dangling references — leaving
you convinced an intact file is broken.

Wiring runs through `<In Input="…">` and points at a **port** UUID.

## 3. Two exceptions in reference checks

Without these, any check produces false positives:

| | |
|---|---|
| `UUID="…"` | hardware identity (Tree/DALI device), deliberately not pointing into the program |
| `00000000-0000-0000-0000000000000000` | null UUID = "unset", not a reference |

## How to work here

**Reading and checking is risk-free. Writing is not.** A bad upload replaces the running
control system of a real house.

Permitted are changes that **replace a single attribute value** — the counts of objects,
ports and references stay exactly the same. Anything that mints or removes UUIDs
(creating blocks, changing wiring) belongs in Loxone Config.

After every change:

```bash
python3 tools/loxcheck.py <config> --baseline baseline.json   # exit 1 = problem
```

`loxcheck.py` answers **only**: is the file structurally intact? Whether a change is
semantically right is visible in Loxone Config alone.

## When testing

`examples/minimal.Loxone` is a synthetic miniature config. **Do not experiment on a real
installation** — and never commit real configs, excerpts or UUIDs into this repo.
`.gitignore` blocks `*.Loxone` outside `examples/`.

Real configs contain plain-text room and occupant names, device labels, serial numbers,
and the building's address and coordinates. UUIDs carry the Miniserver serial in their
last segment.

## Relationship to `lox`

[`lox`](https://github.com/discostu105/lox) fetches, versions and uploads. This repo looks
inside the file. Details in [docs/workflow.md](docs/workflow.md).
