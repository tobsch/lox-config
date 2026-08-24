# The `.Loxone` format

Reverse-engineered by observation on Loxone Config 17.1. **Loxone does not document this
format** — what follows is inferred, not authoritative.

## Where the file comes from

The Miniserver keeps several versions as ZIP archives in its FTP directory.
`lox config download` fetches the newest one, `lox config extract` unpacks it into
`config.Loxone`, an XML file. A typical single-family home lands around 1.4 MB and
18,000 lines.

## Root element

```xml
<ControlList Version="273" LxAV="86" NextObj="109928" NextConst="1" NextNote="1" NextMem="49">
```

| Attribute | Meaning |
|---|---|
| `Version` | Sequential configuration version; increments on every save |
| `NextObj` | **Counter for the next object ID.** Creating objects means advancing it |
| `NextConst`, `NextNote`, `NextMem` | Counters for constants, notes, memory flags |

A *decreased* `NextObj` is strong evidence of a tampered file.

## The data model

Three element kinds carry the structure. The one that trips people up on first reading
is `<Co>`:

```xml
<C Type="Day2009" V="175" U="a1b2c3d4-0051-39d8-0000000000000001" Title="Days since 2009" Nio="1">
    <Co K="Q" U="a1b2c3d4-0051-39d7-0000000000000001"/>
    <IoData></IoData>
</C>
```

| Element | Meaning |
|---|---|
| `<C Type=… U=…>` | **Object** — function block, room, category, page, user |
| `<Co K=… U=…>` | **Port of that object**, with its own UUID |
| `<In Input="…"/>` | **Wiring** — points at a port's UUID |

> ### `<Co>` is not a "connection"
>
> Tempting, but wrong. `<Co>` sits *inside* a `<C>` and describes a **port of that
> block** — not a link to another one. Every port carries its own UUID, usually
> differing from its object's UUID in a single segment.
>
> Mistake `<Co U=…>` for an object reference and a normal house yields **thousands of
> apparently dangling references** — leaving you convinced a perfectly intact file is
> broken.

Actual wiring runs through `<In Input="…">`, which points at a **port** UUID. So a signal
path looks like this:

```
Block A ──<Co K="Q" U="port-a">          (output of A)
                    ▲
Block B ──<In Input="port-a"/>           (input of B reads output of A)
```

### `K` — port kinds

| Value | Meaning |
|---|---|
| `Q` | Digital output |
| `I` | Digital input |
| `AQ` | Analog output |

Block-specific values occur as well (named inputs and outputs).

## References

Besides `Input`, these attributes point at objects or ports:

`Ref` · `REF` · `RGR` · `Cr` · `Pr` · `ctrlUuid` · `Usr` · `MemberOf` · `RefLogger` ·
`source` · `RefCaller` · `RefTracker` · `RefAS` · `RefL`

Two special cases you must know, or every check produces false positives:

| Case | Meaning |
|---|---|
| `UUID="…"` | **Hardware identity** of a Tree/DALI device. Deliberately does *not* point into the program |
| `00000000-0000-0000-0000000000000000` | **Null UUID** = "unset". Not a reference |

## UUID anatomy

```
a1b2c3d4-0051-39d8-0000000000000001
└──────┘ └──┘ └──┘ └──────────────┘
    1      2    3          4
```

Segment 4 is constant across large parts of an installation and encodes, among other
things, the Miniserver serial number — **anonymise it before publishing excerpts.**

## The file is not valid XML — but trivially fixable

In at least one Loxone version, the *API Connector* blocks carry the same attribute
twice:

```
parser error : Attribute Title redefined
```

`xmllint` therefore aborts. The good news: **the duplicates are value-identical.**

```xml
<C Type="ApiActor" … Title="API Connector Grid" … Title="API Connector Grid" …>
```

Dropping the redundant copy is **lossless** — no information, no decision, no guesswork.
[`tools/loxnorm.py`](../tools/loxnorm.py) does exactly that and refuses to touch
duplicates whose values *differ*, since that would be a lossy guess.

That unlocks the whole XML toolchain for analysis: XPath, real parsing, structural
comparison. `loxcheck.py` uses it to *prove* validity rather than tolerate known errors.

Two rules still stand:

- **Never round-trip the original through a DOM.** A strict parser rejects it; a lenient
  one drops an attribute on write and corrupts it silently. Every tool here works on the
  text.
- **Upload the original, not the normalised copy.** There is no upside, and it is no
  longer byte-identical to what Loxone Config produced.

## A file can hold more than one project

Usually there is a single `<ControlList>`. Not always: Loxone's own *Communication
between Miniservers* sample concatenates **two complete documents**, one per Miniserver.
A plain XML parser rejects the whole file with `junk after document element`.

`loxnorm.documents()` splits on `<ControlList` boundaries and the tools iterate over the
result. Worth handling before assuming a parse failure means a corrupt file.

## Orders of magnitude

To calibrate what "normal" looks like, from a mid-sized installation:

| | |
|---|---:|
| Objects `<C U=>` | ~2,100 |
| Ports `<Co U=>` | ~8,100 |
| Wires `<In Input=>` | ~1,300 |
| distinct `Type` values | ~170 |

## Relationship to the Structure File

The Miniserver serves a **Structure File** at `/data/LoxAPP3.json`, and that one *is*
documented by Loxone. It describes a different layer:

| | Structure File | `.Loxone` |
|---|---|---|
| Purpose | runtime and visualisation view | complete program |
| Contents | visible controls | plus internal logic, I/O, wiring |
| Documented | yes | no |

In one sample installation, the Structure File exposed 134 controls across 25 types,
against 2,148 objects across 168 types in the config — overlapping in **nine type
names**. The official documentation helps you drive the system remotely; it does not
help you read the file.
