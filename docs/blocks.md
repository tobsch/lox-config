# Function blocks: mapping the three vocabularies

The same function block goes by **three different names** depending on where you look.
This is the single biggest obstacle to reading a config, and nothing documents the
correspondence.

| Layer | Where you see it | Lighting controller | Its light-circuit inputs |
|---|---|---|---|
| **UI / Knowledge Base** | Loxone Config, [KB pages](https://www.loxone.com/enen/kb/) | *Lighting Controller* | `Lc1`…`Lc8` |
| **Structure File** | `LoxAPP3.json`, `lox ls`, [PyLoxone](https://github.com/JoDehli/PyLoxone) | `LightControllerV2` | — (not exposed) |
| **Config file** | `config.Loxone` | `LightController2` | `I1`…`I8` |

The good news: **the KB documents the semantics**. Every input, output and parameter has
a description, a value range and a default. What it does not give you is the mapping onto
the wire format — that has to be established per block type.

## How the index actually gets built

Three tiers, in decreasing order of automation and increasing order of effort. The
numbers are from one real installation of 168 config types.

### Tier 1 — lexical matching (automatic, weak)

`tools/loxkb.py` normalises both sides and matches. Yield: **5 types**.

```
AlarmChain → Alarm Chain · EdgeDetection → Edge Detection
Intercom → Intercom · PushButton → Push Button · Tablet → Tablet
```

Weak because config names are internal abbreviations while KB names are display names.
`LightController2` → *Lighting Controller*, `HeatIRoomController2` → *Intelligent Room
Controller*, `AutoJalousie` → *Automatic Shading*: semantically obvious, lexically far
apart. Fuzzy matching just produces confident-looking mistakes, so the tool prints those
as candidates and refuses to write them.

### Tier 2 — evidence from ports (semi-automatic, strong)

The reliable signal is the **ports**. A KB page lists inputs, outputs and parameters with
their abbreviations; the config gives the observed `K=` values. Comparing counts and
looking for shared abbreviations turns a guess into evidence.

Worked example below: for the lighting controller, `On`, `Alarm` and `RtD` appear on both
sides verbatim — three independent confirmations that the mapping is right.

This needs one KB page fetch per block, so it is a one-off crawl rather than something
that runs on every config.

### Tier 3 — reading (manual)

What is left after tiers 1 and 2. Realistically only worth doing for the block types you
actually use.

### Why the totals do not line up

Of 168 config types, roughly **52 are not function blocks at all** — `InputRef`,
`OutputRef`, `Place`, `Category`, `Page`, `Display`, `TreeSensor`, `TreeDevice` and
friends are structure, and the KB has nothing to link them to. That leaves about **116
block candidates**, 89 of them with observed ports, against **87 documented function
blocks**.

So the realistic ceiling for this index is somewhere near 87 — not 168.

## The method

For each block type you actually use:

1. Open the KB page and note inputs, outputs and parameters **in order**.
2. Pull a real instance out of a config:
   ```bash
   python3 tools/loxstat.py <config> --types        # find the internal type name
   ```
   then extract one `<C Type="…">` block and list its `<Co K="…">` values in order.
3. Line them up. Counts and ordering usually make the correspondence obvious.
4. Record confirmed pairs; mark inferred ones as inferred.

The type names are often *nearly* identical between layers — `LightControllerV2` vs
`LightController2` — so a fuzzy match on the type name is a good starting point.

## A structural finding

The KB separates **inputs** from **parameters**. The config file does not: parameters
appear as ordinary `<Co>` ports, indistinguishable from inputs. `Step`, `Steptime`,
`Min`, `Max`, `Wrap`, `FadingTime` are all ports.

In this format, parameters are wireable. The distinction exists only in the UI.

---

## `LightController2` — Lighting Controller

Structure File name: `LightControllerV2` · KB: [Lighting Controller](https://www.loxone.com/enen/kb/lighting-controller/)

Observed on a real instance with 55 ports (`Nio="75"`).

### Confirmed

| KB | Config `K=` | Meaning |
|---|---|---|
| `On` | `On` | Switch on |
| `Alarm` | `Alarm` | Alarm |
| `Rtd` | `RtD` | Return to default |

### Inferred from position and semantics

| KB | Config `K=` | Confidence |
|---|---|---|
| `Lc1`…`Lc8` | `I1`…`I8` | high — count and role match |
| `T5/1-8` | `Sel1`…`Sel8` | high — mood selection |
| `Br` | `Brightness` | high |
| `MBr` | `MasterBr` | high |
| `P` | `Presence` | high |
| `DisP` | `InputDisable` | medium |
| `Rem` | `Remanence` | high |
| `Ft` | `FadingTime` | medium |

### Config-only ports

Not mentioned in the KB, present on the instance:

`InputTriggerUp` · `InputTriggerDown` · `Select` · `Reset` · `EnMove` · `Move` ·
`AlarmClock` · `BrightnessLimit` · `MoveOn` · `MoveIgnore` · `Step` · `Steptime` ·
`Min` · `Max` · `Wrap` · `NoLast` · `MoveScene` · `MaxP` · `MoveTimeout` · `RGBalt` ·
`SceneMixTime` · `AlarmClockPeriod` · `DayMinTemp` · `DayMaxTemp` · `AlarmPeriod` ·
`AlarmBrightness`

Outputs on this instance: `AQ1`…`AQ4`. The KB lists `Lc1-18`, `M`, `2C`, `3C`, `API` —
the instance clearly exposes only the circuits it uses, so **output count is
instance-specific, not type-specific.**

### Instance attributes

Per light circuit, on the `<C>` element itself:

| Attribute | Example | Meaning |
|---|---|---|
| `NameAI0`, `NameAI1`, … | `Spots` | Name of the light circuit |
| `CapAI0`, `CapAI1`, … | `16` | Capability bitmask |
| `PresM0`, `PresM1`, … | `65535` | Presence mask |
| `Nio` | `75` | Number of I/O |
| `Px`, `Py`, `Px2`, `Py2` | `4992`, `576`, … | Position on the sheet |
| `Cl` | `255,230,71` | Block colour |

---

## Contributing a block

Same structure as above: confirmed pairs, inferred pairs with a confidence note,
config-only ports, instance attributes. **Anonymise before submitting** — instance
`Title` values are room names, and UUIDs carry the Miniserver serial.
