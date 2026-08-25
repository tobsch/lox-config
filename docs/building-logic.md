# Building logic blocks with `lox-cli`

How to **create and wire** logic (`And`, `Or`, `Not`, `Xor`, `EdgeDetection`, timers, …)
programmatically, what to trust, and where the editor stays the authority.

Writer: [`eisber/lox-cli`](https://github.com/eisber/lox-cli). This repo's own tools are
read-only by design (see [AGENTS.md](../AGENTS.md)).

## The discovery trap: `--help` under-documents `--type`

`lox-cli config add --help` lists only a few friendly control types:

```
--type <CONTROL_TYPE>  Control type: light, switch, presence, alarm-clock, memory, timer, …
```

An agent that reads only this concludes **"logic gates can't be added"**. That is wrong.
`--type` accepts **any** type from the block catalogue:

```bash
lox-cli blocks list | grep -i logic     # And, Or, Not, Xor, Nand, Nor, …  (category "logic")
lox-cli blocks search "und oder"        # ranked matches
```

`blocks list` is the source of truth for valid `--type` values — not `--help`.

## Verified end-to-end recipe

Always on a **copy**, never the live file.

```bash
cp config.Loxone copy.Loxone

# 1) add a gate → it comes with the correct ports (Or/And → I1, I2, Q)
lox-cli config add --type Or --title "Kind schläft" copy.Loxone
lox-cli config control describe copy.Loxone "Kind schläft"   # shows I1 / I2 / Q

# 2) wire a source port into an input (target is "Title.ConnectorKey", source is a port UUID)
lox-cli config wire-connector copy.Loxone "Kind schläft.I1" <AQ-uuid-of-source-block>
lox-cli config wire-connector copy.Loxone "Kind schläft.I2" <AQ-uuid-of-other-source>

# 3) new blocks have no canvas position → auto-arrange
lox-cli config layout copy.Loxone <page>

# 4) net always
lox-cli config validate copy.Loxone      # expect: 0 errors
lox-cli config check    copy.Loxone      # dead-end wiring / unset params
```

Getting a source port UUID: `lox-cli config control describe <file> "<Title>"` (or
`uuid:<block-uuid>`) lists each connector with its UUID; wire *from* the output port's UUID.

## Gotchas (each will trip an unbriefed agent)

| Symptom | Reality | Do this |
|---|---|---|
| Raw `diff` shows ~11 000 changed lines for one added block | `lox-cli` **re-serialises the whole file**; the "changes" are identical content re-emitted | Never review by text diff; use `lox-cli config diff` or the editor |
| `config diff` reports a change you never made | **False positive** when control titles are duplicated (real houses have many `I2`/`T5`/`<room>`) | Cross-check with `config controls` before believing it |
| Added block sits at 0,0 in the editor | New blocks carry no `Px/Py` | `lox-cli config layout <file> <page>` (ELK auto-arrange) |
| UUIDs look foreign, `NextObj/NextMem` unchanged | `lox-cli` mints random UUIDs, doesn't bump counters | Functionally fine (UUIDs only need uniqueness); let the editor be final authority |
| New `Memory` has no `IName` | Real `Memory` blocks here don't either | Leave it; don't "fix" |

## Trust boundary

- **Reading / analysing** (`describe`, `controls`, `trace`, `validate`, `check`) — trustworthy,
  verifiable by the user.
- **Writing** — works and validates, but is **not cleanly reviewable by diff**. The editor is
  the review instance.

Safe loop: **copy → build/wire → `layout` → `validate` → open in Loxone Config to review &
position → only then push.**

## Upstream note (for `eisber/lox-cli`)

The root cause of the discovery trap is the `config add --help` text. A one-line docs fix
would save every agent the wrong conclusion:

> **Title:** `config add --help` implies `--type` is limited to a few control types
>
> `config add --help` lists `--type` as `light, switch, presence, alarm-clock, memory,
> timer, …`, which reads as an exhaustive set. In fact `--type` accepts any type from
> `blocks list` (e.g. the whole `logic` category: `And`, `Or`, `Not`, `Xor`). Agents and
> users reading only `--help` wrongly conclude logic blocks can't be added.
>
> **Suggestion:** in the `--type` help, add "accepts any type from `lox-cli blocks list`;
> the names above are common examples," or point to `blocks list`.
