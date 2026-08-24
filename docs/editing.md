# Editing — what works and what doesn't

## The rule

**Edit your home configuration in Loxone Config.** The tools here are for analysis and
narrowly scoped mechanical changes.

Not out of caution for its own sake, but because of how the file is built:

| | Sample installation |
|---|---:|
| Ports that must stay consistent | ~8,100 |
| UUIDs in circulation | ~10,200 |
| Counters in the root element | `NextObj`, `NextConst`, `NextNote`, `NextMem` |

Creating a block means: minting a UUID unique across the whole system, generating ports
with their own UUIDs, advancing counters, and keeping the wiring consistent — with no
schema, no reference, and no tool support.

## What's defensible

Changes that **replace one attribute value** without touching structure:

- Labels (`Title`)
- Room or category assignment (a reference to an existing object)
- Numeric block parameters
- Notes and descriptions

The tell: the number of objects, ports and references stays **exactly the same**. That
is precisely what `loxcheck.py` verifies against the baseline.

## What isn't

- Creating or deleting blocks
- Changing wiring
- Adding ports
- Anything that mints or removes UUIDs

Not because it's impossible, but because it can't be kept consistent without tooling —
and the mistake only surfaces after the upload.

## Workflow

```bash
# 1 — defined starting point
lox config pull
python3 tools/loxcheck.py <config> --write-baseline baseline.json

# 2 — the change
python3 tools/loxedit.py <config> --set <uuid> Title "New name"

# 3 — structural check
python3 tools/loxcheck.py <config> --baseline baseline.json   # exit 1 = problem

# 4 — semantic check: open it in Loxone Config

# 5 — upload and watch
lox config upload <config> --force
lox status                      # is the PLC running?

# 6 — roll back if needed
lox config restore <version>
```

Step 4 matters most and cannot be substituted. `loxcheck.py` tells you the file is
*intact* — not that it is *correct*.

## Why text-based

Every tool here operates on file text rather than an XML tree. That is necessity, not
sloppiness: the file isn't well-formed, and a DOM round-trip would lose attributes (see
[format.md](format.md)).

Consequence for your own scripts: **never** `ElementTree.parse()` → modify → `write()`.

## Before publishing excerpts

Configs contain plain-text room and occupant names, device labels, serial numbers, and
the building's address and coordinates. UUIDs carry the Miniserver serial in their last
segment. Anonymise before pasting into an issue or forum post.
