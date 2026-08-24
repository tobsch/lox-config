# Checking, not schema validation

## Why not an XSD

The obvious idea is to generate an XML schema from an existing config and validate
against it from then on. That misleads:

**It describes one instance, not the format.** A generated schema only knows the block
types that happen to appear in *this* installation. Add a new block and it reports an
error although everything is correct.

**It checks the wrong layer.** A schema constrains element names and attribute types.
What breaks during editing is references, UUID uniqueness and counters — none of which
a schema can express.

**It won't even run — at least not directly.** The raw file is not well-formed (see
[format.md](format.md)), so `xmllint` aborts before any schema check. That part is
fixable: the duplicate attributes are value-identical, so `loxnorm.py` removes them
losslessly and the result parses. But the first two objections stand regardless.

## What to check instead

`tools/loxcheck.py` verifies five things:

**1 — XML validity, proven not assumed.** The file is normalised in memory
(value-identical duplicate attributes removed — lossless) and then parsed with a real XML
parser. Anything that still fails to parse is a genuine problem, reported with line and
column. Duplicates whose values *differ* are refused rather than guessed at.

This is stricter than tolerating a list of known errors: nothing is waved through.

**2 — Uniqueness.** No UUID may be defined twice, as an object or as a port.

**3 — Referential integrity.** Every program reference must resolve to an existing
object or port. Hardware UUIDs and the null UUID are excluded — without those exceptions
the check produces false positives.

**4 — Counters.** `NextObj` must not decrease relative to the baseline.

**5 — Regression.** Object, port, control and type counts against an earlier state. An
unexpected change surfaces even when the file is formally fine.

## Baseline

The checker only becomes useful once it knows what normal looks like:

```bash
python3 tools/loxcheck.py config.Loxone --write-baseline baseline.json
```

Do this on a **known-good state** — ideally right after `lox config pull` and before
touching anything.

On a healthy installation you should see:

```
✓ valid XML after removing N redundant duplicate attribute(s)
✓ object UUIDs unique
✓ port UUIDs unique
✓ all NNNN program references resolve
✓ NN hardware UUIDs (not defined in the program — expected)
```

**Zero unresolved references is the expected state.** If your very first run reports
some, either your understanding of the format is off (see the `<Co>` note in
[format.md](format.md)) or the file has a real problem.

## Limits

The checker answers exactly one question: **is the file structurally intact?**

It does not answer:

- Does a parameter hold a sensible value?
- Does the logic do what it should?
- Is a block wired into the right place?
- Is the configuration compatible with the installed hardware?

Only Loxone Config sees that — and ultimately, the behaviour of the house.
