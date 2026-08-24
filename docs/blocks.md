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
