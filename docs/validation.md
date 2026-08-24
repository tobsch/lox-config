# Prüfen statt Schema

## Warum kein XSD

Der naheliegende Gedanke ist, aus einer vorhandenen Config ein XML-Schema zu generieren
und künftig dagegen zu validieren. Das führt in die Irre:

**Es beschreibt eine Instanz, nicht das Format.** Ein generiertes Schema kennt nur die
Bausteintypen, die zufällig in *dieser* Anlage vorkommen. Baust du einen neuen Baustein
ein, meldet es einen Fehler, obwohl alles richtig ist.

**Es prüft die falsche Ebene.** Ein Schema sichert Elementnamen und Attributtypen.
Kaputt gehen beim Editieren aber Referenzen, UUID-Eindeutigkeit und Zähler — alles
Dinge, die ein XSD nicht ausdrücken kann.

**Es läuft gar nicht erst.** Die Datei ist nicht wohlgeformt (siehe
[format.md](format.md)), `xmllint` bricht vor jeder Schemaprüfung ab.

## Was stattdessen zu prüfen ist

`tools/loxcheck.py` prüft fünf Dinge:

**1 — Wohlgeformtheit mit bekannter Ausnahme.** Die doppelten `Title`-Attribute der
API-Connector-Blöcke werden gezählt und toleriert. *Jeder andere* XML-Fehler ist ein
Problem — insbesondere ein nach einer Änderung neu entstandener.

**2 — Eindeutigkeit.** Keine UUID darf zweimal als Objekt oder als Anschluss definiert
sein.

**3 — Referentielle Integrität.** Jede Programm-Referenz muss auf ein existierendes
Objekt oder einen existierenden Anschluss zeigen. Hardware-UUIDs und die Null-UUID sind
ausgenommen — ohne diese Ausnahmen produziert die Prüfung Fehlalarme.

**4 — Zähler.** `NextObj` darf gegenüber der Baseline nicht sinken.

**5 — Regression.** Anzahl Objekte, Anschlüsse, Controls und Typen gegen einen früheren
Stand. Eine unerwartete Änderung fällt so auf, auch wenn die Datei formal in Ordnung ist.

## Baseline

Der Prüfer ist erst nützlich, wenn er weiß, was normal ist:

```bash
python3 tools/loxcheck.py config.Loxone --write-baseline baseline.json
```

Das an einem **bekannt guten Stand** machen — am besten direkt nach einem `lox config pull`
und bevor irgendetwas geändert wird.

An einer intakten Anlage sollte herauskommen:

```
✓ XML: N bekannte Verstöße (doppeltes Title), 0 unerwartete
✓ Objekt-UUIDs eindeutig
✓ Anschluss-UUIDs eindeutig
✓ alle NNNN Programm-Referenzen aufgelöst
✓ NN Hardware-UUIDs (nicht im Programm definiert — erwartet)
```

**Null unaufgelöste Referenzen ist der erwartete Zustand.** Zeigt die erste Prüfung
schon welche an, stimmt entweder das Verständnis des Formats nicht (siehe den `<Co>`-
Hinweis in [format.md](format.md)) oder die Datei hat ein echtes Problem.

## Grenzen

Der Prüfer beantwortet genau eine Frage: **Ist die Datei strukturell noch intakt?**

Nicht beantwortet werden:

- Hat ein Parameter einen sinnvollen Wert?
- Tut die Logik, was sie soll?
- Hängt ein Baustein an der richtigen Stelle?
- Ist die Konfiguration mit der vorhandenen Hardware kompatibel?

Das sieht nur Loxone Config — und letztlich das Verhalten der Anlage.
