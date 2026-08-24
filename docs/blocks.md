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

### Tier 2 — evidence from the documented I/O

The first attempt compared KB **abbreviations** (`Br`, `MBr`, `DisP`) against config port
names and concluded the documentation does not help: for `LightController2` ↔ *Lighting
Controller*, they share **three** names out of 39 and 42.

**That conclusion was wrong, and the mistake was in the comparison.** Config ports are
spelled-out words — `Brightness`, `MasterBr`, `Presence`, `FadingTime`, `Remanence` —
which belong to the KB's **name** column, not its abbreviation column. The abbreviations
are what Loxone Config shows a user; the names sit closer to the implementation.

Both columns are now harvested (`data/kb-blocks.json`: 1135 codes, 1171 names). Three
independent signals fall out of them, and none suffices alone:

#### a) Shared words in the names — a confirmer

Correct pairs share 13, 10, 9, 7, 5, 4, 1 and 0 words; known-wrong pairs share 1. From
**four shared words upward it separates cleanly** — but two correct pairs stay silent:
`MeterAbsUni` ↔ *Meter* shares zero, because that config type exposes abbreviations
(`Mr`, `MrO`, `Pf`) that appear in no name column.

So: many shared words prove something, few prove nothing. Use it to confirm, never to
reject.

#### b) Counts after expanding ranges — a refuter

Independent of naming. Expand `Lc1-8` into eight entries, total the documented I/O, and
compare with the number of observed ports:

| | ports | documented | ratio |
|---|---:|---:|---:|
| LightController2 ↔ Lighting Controller | 75 | 58 | 0.77 |
| HeatIRoomController2 ↔ Intelligent Room Controller | 57 | 54 | 0.95 |
| EdgeDetection ↔ Edge Detection | 5 | 5 | 1.00 |
| AlarmChain ↔ Alarm Chain | 26 | 25 | 0.96 |

All ten known-correct pairs land between **0.73 and 1.00**. Known-wrong proposals are
rejected decisively — `OutputRef` ↔ *Sequence Controller* scores 0.07, `SysVar` 0.10.

As a *search* it is weak: a 5-port block leaves 19 candidates within tolerance. As a
*refuter* it is strong, and discrimination grows with block size — a 75-port block leaves
two. [`tools/loxverify.py`](../tools/loxverify.py) implements it.

#### c) What does not work: statistical matching on abbreviations

Kept as a documented dead end. Raw overlap ranked `Code16` ↔ *Sequence Controller* first
on `ai1`…`ai16`; weighting rare abbreviations promoted different nonsense, because
expanding `AI1-16` mints sixteen individually rare tokens; collapsing numbered families
produced `OutputRef`, `SysVar` and `DayTimer` all matching *Sequence Controller*. The
known-correct pair never surfaced. [`tools/loxmatch.py`](../tools/loxmatch.py) is kept
with its write path removed.

Two rounds of fixing the scoring did not help, and the failure mode is instructive:

- Raw overlap ranked `Code16` → *Sequence Controller* first, on `ai1`…`ai16`.
- Weighting rare abbreviations higher (inverse document frequency) just promoted
  different nonsense, because expanding a range like `AI1-16` mints sixteen
  individually rare tokens.
- Collapsing numbered families fixed that and produced `OutputRef`, `SysVar`, `DayTimer`
  → *Sequence Controller*, all on `ai`/`aq`.

At no point did the known-correct pair surface. [`tools/loxmatch.py`](../tools/loxmatch.py)
is kept as a documented negative result — it reports candidates and deliberately cannot
write anything.

**The lesson generalises:** the two name spaces are genuinely different vocabularies, not
transformations of one another. Statistical matching over them produces confident
nonsense.

### Tier 2b — what to use instead

The harvested KB data is still the point. With `data/kb-blocks.json` local, a block can be
identified by putting the two descriptions side by side — the semantic step a person (or a
language model) does easily and a string metric cannot:

```bash
python3 -c "import json;d=json.load(open('data/kb-blocks.json'));\
print([b for b in d if b['name']=='Lighting Controller'])"
python3 tools/loxstat.py <config> --types | grep -i light
```

`LightController2` ↔ *Lighting Controller* is obvious to a reader in a second. Automating
that step means asking a model, then **verifying** its answer against the port overlap —
using the evidence as a check, never as the search.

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

## Current state of the index

| | |
|---|---:|
| block types in the index | 254 |
| **mapped to a KB block** | **32** |
| documented as *not* a function block | 107 |
| still open | 115 |

Built from one production installation plus 24 official Loxone sample projects. The
107 non-blocks are hardware wrappers, references, system sources and elementary
operators — each carries the reasoning for why nothing links.

Every mapping survived a semantic proposal, an adversarial refutation attempt and a
structural check on port counts. Where a type appears only in a feature-named sample
project, that provenance is recorded as further evidence.

Full reference — observed ports beside documented codes and names — in
[mapped-blocks.md](mapped-blocks.md).

| config type | KB block |
|---|---|
| `2Point` | 2 Position Controller |
| `Add4` | Add (4-way) |
| `Alarm` | Burglar Alarm |
| `AlarmChain` | Alarm Chain |
| `AnalogMultiplexer` | Analogue Multiplexer (4-Way) |
| `AnalogMultiplexer2` | Analogue Multiplexer (2-Way) |
| `AutoJalousie` | Automatic Shading |
| `ClimateControllerUS` | HVAC Controller |
| `EFM` | Energy Flow Monitor |
| `EIBJalousie` | EIB Shading |
| `EIBPush` | EIB push-button |
| `EdgeDetection` | Edge Detection |
| `EibDimmer` | EIB Dimmer |
| `HeatIRoomController2` | Intelligent Room Controller |
| `Heatmixer` | Mixing Valve Controller |
| `IRoomcontrol` | Intelligent Room Controller |
| `Intercom` | Intercom |
| `LightController2` | Lighting Controller |
| `MeterAbsBi` | Meter Bidirectional |
| `MeterAbsSt` | Meter & Storage |
| `MeterAbsUni` | Meter |
| `Minmax` | MinMax |
| `Mult` | Multiply |
| `MusicPlayer` | Audio Player |
| `PButtonT` | Push Button |
| `PulseGen` | Pulse Generator |
| `PushButton` | Push Button |
| `PushButton2Sel` | Selection Switch +/- |
| `Radio2` | Radio Buttons (16x) |
| `RoofWindow` | Window |
| `ShadeRoof` | Roof Window Shading |
| `Tablet` | Tablet |

## What is available now

| | |
|---|---|
| [types.md](types.md) | 168 config type names with their 547 observed ports |
| [kb-reference.md](kb-reference.md) | 87 documented blocks with their 1135 abbreviation codes |
| [data/types.json](../data/types.json) · [data/kb-blocks.json](../data/kb-blocks.json) | both, machine-readable |

Both halves of the puzzle are now local and comparable. What is *not* solved is joining
them automatically — see the negative result above. Identifying a block means putting the
two side by side:

```bash
python3 tools/loxstat.py <config> --types | grep -i light   # what the config calls it
grep -A6 'Lighting Controller' docs/kb-reference.md          # what the KB calls it
```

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
