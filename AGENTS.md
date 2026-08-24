# Kontext für Agenten

Dieses Repo hilft beim Umgang mit dem **undokumentierten `.Loxone`-Konfigurationsformat**
des Loxone Miniservers. Wer hier arbeitet, sollte drei Dinge wissen, bevor er etwas anfasst.

## 1. Die Datei ist kein gültiges XML

In mindestens einer Loxone-Version tragen die API-Connector-Blöcke dasselbe Attribut
zweimal (`Attribute Title redefined`). Folgen:

- **Niemals** `ElementTree.parse()` → ändern → `write()`. Ein strenger Parser lehnt die
  Datei ab, ein toleranter verschluckt beim Serialisieren ein Attribut und beschädigt
  sie still.
- Alle Werkzeuge hier arbeiten **textbasiert** (Regex auf dem Dateiinhalt). Das ist
  Absicht, kein Pfusch.

## 2. `<Co>` ist kein „Connection"

Der häufigste Irrtum beim Lesen dieses Formats:

```xml
<C Type="Switch" U="…-0001-…">      <!-- Objekt -->
    <Co K="Q" U="…-0002-…"/>        <!-- ANSCHLUSS dieses Objekts, eigene UUID -->
    <In Input="…-andere-…"/>        <!-- Verdrahtung: zeigt auf einen Anschluss -->
</C>
```

`<Co>` beschreibt einen **Port des umgebenden Bausteins**, keine Verbindung zu einem
anderen. Wer das verwechselt, findet in einem normalen Haus tausende scheinbar verwaister
Referenzen und hält eine intakte Datei für kaputt.

Die Verdrahtung läuft über `<In Input="…">` und zeigt auf eine **Anschluss**-UUID.

## 3. Zwei Ausnahmen bei Referenzprüfungen

Ohne diese produziert jede Prüfung Fehlalarme:

| | |
|---|---|
| `UUID="…"` | Hardware-Identität (Tree-/DALI-Gerät), zeigt bewusst nicht ins Programm |
| `00000000-0000-0000-0000000000000000` | Null-UUID = „nicht gesetzt", keine Referenz |

## Arbeitsweise

**Lesen und prüfen ist risikofrei. Schreiben nicht.** Ein fehlerhafter Upload ersetzt die
laufende Steuerung eines echten Hauses.

Erlaubt sind Änderungen, die **nur einen Attributwert ersetzen** — die Anzahl von
Objekten, Anschlüssen und Referenzen bleibt exakt gleich. Alles, was UUIDs erzeugt oder
entfernt (Bausteine anlegen, Verdrahtung ändern), gehört in Loxone Config.

Nach jeder Änderung:

```bash
python3 tools/loxcheck.py <config> --baseline baseline.json   # Exit 1 = Problem
```

`loxcheck.py` beantwortet **nur**: ist die Datei strukturell intakt? Ob eine Änderung
inhaltlich richtig ist, sieht ausschließlich Loxone Config.

## Beim Testen

`examples/minimal.Loxone` ist eine synthetische Mini-Config. **Keine echte Anlage zum
Ausprobieren benutzen** — und keine echten Configs, Ausschnitte oder UUIDs in dieses
Repo einchecken. `.gitignore` blockt `*.Loxone` außerhalb von `examples/`.

Echte Configs enthalten Klarnamen von Räumen und Bewohnern, Gerätebezeichnungen,
Seriennummern sowie Adresse und Koordinaten des Gebäudes. UUIDs tragen in ihrem letzten
Segment die Miniserver-Seriennummer.

## Verhältnis zu `lox`

[`lox`](https://github.com/discostu105/lox) holt, versioniert und lädt hoch. Dieses Repo
schaut in die Datei hinein. Details in [docs/workflow.md](docs/workflow.md).
