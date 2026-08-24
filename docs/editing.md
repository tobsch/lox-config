# Editieren — was geht und was nicht

## Die Regel

**Bearbeite deine Hausprogrammierung mit Loxone Config.** Die Werkzeuge hier sind für
Analyse und eng umrissene mechanische Änderungen gedacht.

Der Grund ist nicht Vorsicht um ihrer selbst willen, sondern die Struktur der Datei:

| | Beispielanlage |
|---|---:|
| Anschlüsse, die konsistent bleiben müssen | ~8.100 |
| UUIDs im Umlauf | ~10.200 |
| Zähler im Wurzelelement | `NextObj`, `NextConst`, `NextNote`, `NextMem` |

Einen Baustein anzulegen heißt: UUID vergeben, die im ganzen System eindeutig ist,
Anschlüsse mit eigenen UUIDs erzeugen, Zähler hochziehen und die Verdrahtung konsistent
halten — ohne Schema, ohne Referenz, ohne Werkzeugunterstützung.

## Was vertretbar ist

Änderungen, die **einen Attributwert ersetzen**, ohne Struktur anzufassen:

- Bezeichnungen (`Title`)
- Zuordnung zu Raum oder Kategorie (Referenz auf ein existierendes Objekt)
- numerische Parameter eines Bausteins
- Notizen und Beschreibungen

Merkmal: Die Menge der Objekte, Anschlüsse und Referenzen bleibt **exakt gleich**. Genau
das prüft `loxcheck.py` gegen die Baseline.

## Was nicht

- Bausteine anlegen oder löschen
- Verdrahtung ändern
- Anschlüsse hinzufügen
- alles, was UUIDs erzeugt oder entfernt

Nicht weil es unmöglich wäre, sondern weil es ohne Werkzeug nicht verlässlich konsistent
zu halten ist — und der Fehler erst nach dem Upload auffällt.

## Ablauf

```bash
# 1 — definierter Ausgangspunkt
lox config pull
python3 tools/loxcheck.py <config> --write-baseline baseline.json

# 2 — Änderung
python3 tools/loxedit.py <config> --set-title <uuid> "Neuer Name"

# 3 — strukturell prüfen
python3 tools/loxcheck.py <config> --baseline baseline.json   # Exit 1 = Problem

# 4 — inhaltlich prüfen: in Loxone Config öffnen

# 5 — hochladen und beobachten
lox config upload <config> --force
lox status                      # PLC läuft?

# 6 — falls nötig zurück
lox config restore <version>
```

Schritt 4 ist der wichtigste und lässt sich nicht ersetzen. `loxcheck.py` sagt dir, dass
die Datei *intakt* ist — nicht, dass sie *richtig* ist.

## Warum textbasiert

Alle Werkzeuge hier arbeiten auf dem Dateitext, nicht über einen XML-Baum. Das ist kein
Pfusch, sondern Notwendigkeit: Die Datei ist nicht wohlgeformt, ein DOM-Round-Trip würde
Attribute verlieren (siehe [format.md](format.md)).

Konsequenz für eigene Skripte: **niemals** `ElementTree.parse()` → ändern → `write()`.

## Vor dem Veröffentlichen von Ausschnitten

Configs enthalten Klarnamen von Räumen und Benutzern, Gerätebezeichnungen, Seriennummern,
Adresse und Koordinaten des Gebäudes. UUIDs enthalten in Segment 4 die
Miniserver-Seriennummer. Wer Ausschnitte in ein Issue oder Forum stellt, sollte das
anonymisieren.
