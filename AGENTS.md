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

This repo's own tools stay **read-only / single-attribute** by design: they may replace a
single attribute value (object, port and reference counts stay identical), but anything
that mints or removes UUIDs — creating blocks, changing wiring — they leave alone. For
*that* there is a capable external writer, `lox-cli`: see **[Building logic
blocks](#building-logic-blocks-via-lox-cli)** below (with its own safety rules).

After every change:

```bash
python3 tools/loxcheck.py <config> --baseline baseline.json   # exit 1 = problem
```

`loxcheck.py` answers **only**: is the file structurally intact? Whether a change is
semantically right is visible in Loxone Config alone.

## Building logic blocks (via `lox-cli`)

For **creating and wiring** blocks the capable writer is
[`eisber/lox-cli`](https://github.com/eisber/lox-cli) (Rust; reads *and* writes `.Loxone`,
knows ~200 block types with connector maps).

**Do not trust its `config add --help` alone.** The help lists only a handful of friendly
control types (`memory, timer, light, presence, alarm-clock, …`), so an agent concludes
"logic gates can't be added" — **wrong**. `--type` accepts **any** type from
`lox-cli blocks list`, including the whole `logic` category (`And`, `Or`, `Not`, `Xor`, …).
`blocks list` is the source of truth, not `--help`.

Verified recipe — always on a **copy**, never the live file:

```bash
lox-cli config add --type Or --title "Kind schläft" copy.Loxone   # → block with ports I1/I2/Q
lox-cli config wire-connector copy.Loxone "Kind schläft.I1" <source-port-uuid>
lox-cli config layout   copy.Loxone <page>     # new blocks have no Px/Py → auto-arrange (ELK)
lox-cli config validate copy.Loxone            # expect 0 errors
```

Gotchas — each one will trip an agent that hasn't been told:

- **A raw `diff` on `.Loxone` is useless.** `lox-cli` re-serialises the whole file: adding
  *one* block reports ~11 000 changed lines (identical content, re-emitted). Review inside
  Loxone Config, or use `lox-cli config diff`.
- **`config diff` has false positives** when control titles are duplicated. A real house has
  many `I2` / `T5` / `<room>` duplicates; the diff mis-pairs them and reports a change that
  is not in the data. Verify against `config controls` before believing it.
- **New blocks carry no `Px/Py`** — they pile at 0,0 in the editor until `config layout`.
- **Non-native IDs.** `lox-cli` mints random UUIDs and does **not** bump `NextObj/NextMem`.
  Functionally fine (UUIDs only need to be unique) but not how Loxone Config numbers them,
  so let the editor be the final authority on placement and IDs.
- **Missing `IName` is usually fine** — many block types (e.g. `Memory` in real configs)
  don't carry one; don't "fix" it.

The safe loop is always: **copy → build/wire → `config layout` → `config validate` → open in
Loxone Config to review & position → only then push to the Miniserver.** The editor, not a
text diff, is your review instance.

## When testing

`examples/minimal.Loxone` is a synthetic miniature config. **Do not experiment on a real
installation** — and never commit real configs, excerpts or UUIDs into this repo.
`.gitignore` blocks `*.Loxone` outside `examples/`.

Real configs contain plain-text room and occupant names, device labels, serial numbers,
and the building's address and coordinates. UUIDs carry the Miniserver serial in their
last segment.

## Relationship to the `lox` CLIs

Two different external CLIs share the name — don't confuse them:

- [`discostu105/lox`](https://github.com/discostu105/lox) — fetches, versions and uploads
  the config (sync/backup). Read-only w.r.t. the file's contents.
- [`eisber/lox-cli`](https://github.com/eisber/lox-cli) — reads **and writes** the
  `.Loxone` (decodes LoxCC, adds/wires blocks, simulates, validates). The writer used in
  [Building logic blocks](#building-logic-blocks-via-lox-cli).

This repo looks **inside** the file (normalise, check, understand the format) and is the
place to record hard-won format knowledge so the next agent doesn't relearn it. Details in
[docs/workflow.md](docs/workflow.md) and [docs/building-logic.md](docs/building-logic.md).
