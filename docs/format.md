# Das `.Loxone`-Format

Durch Beobachtung ermittelt an Loxone Config 17.1. **Loxone dokumentiert dieses Format
nicht** — was hier steht, ist nachvollzogen, nicht autoritativ.

## Wo die Datei herkommt

Der Miniserver hält mehrere Versionsstände als ZIP im FTP-Verzeichnis. `lox config download`
holt das neueste, `lox config extract` entpackt es zu `config.Loxone` — einer XML-Datei.
Ein typisches Einfamilienhaus liegt bei rund 1,4 MB und 18.000 Zeilen.

## Wurzelelement

```xml
<ControlList Version="273" LxAV="86" NextObj="109928" NextConst="1" NextNote="1" NextMem="49">
```

| Attribut | Bedeutung |
|---|---|
| `Version` | Fortlaufende Versionsnummer der Konfiguration; steigt bei jedem Speichern |
| `NextObj` | **Zähler für die nächste Objekt-ID.** Wer Objekte anlegt, muss ihn hochziehen |
| `NextConst`, `NextNote`, `NextMem` | Zähler für Konstanten, Notizen, Merker |

Ein *gesunkener* `NextObj` ist ein starkes Indiz für eine manipulierte Datei.

## Das Datenmodell

Drei Element-Arten tragen die Struktur. Der Punkt, an dem man beim ersten Hinsehen
falsch abbiegt, ist `<Co>`:

```xml
<C Type="Day2009" V="175" U="a1b2c3d4-0051-39d8-0000000000000001" Title="Tage seit 2009" Nio="1">
    <Co K="Q" U="a1b2c3d4-0051-39d7-0000000000000001"/>
    <IoData></IoData>
</C>
```

| Element | Bedeutung |
|---|---|
| `<C Type=… U=…>` | **Objekt** — Baustein, Raum, Kategorie, Seite, Benutzer |
| `<Co K=… U=…>` | **Anschluss dieses Objekts**, mit eigener UUID |
| `<In Input="…"/>` | **Verdrahtung** — zeigt auf die UUID eines Anschlusses |

> ### `<Co>` ist kein „Connection"
>
> Naheliegend, aber falsch. `<Co>` steht *innerhalb* eines `<C>` und beschreibt einen
> **Anschluss (Port) dieses Bausteins** — nicht eine Verbindung zu einem anderen.
> Jeder Anschluss hat eine eigene UUID, die sich meist nur in einem Segment von der
> UUID seines Objekts unterscheidet.
>
> Wer `<Co U=…>` für eine Objektreferenz hält, bekommt in einem normalen Haus
> **tausende scheinbar verwaister Referenzen** — und hält eine völlig intakte Datei
> für kaputt.

Die tatsächliche Verdrahtung läuft über `<In Input="…">`, das auf eine
**Anschluss-UUID** zeigt. Ein Signalfluss sieht also so aus:

```
Baustein A ──<Co K="Q" U="port-a">          (Ausgang von A)
                       ▲
Baustein B ──<In Input="port-a"/>           (Eingang von B liest Ausgang von A)
```

### `K` — Anschlusstypen

| Wert | Bedeutung |
|---|---|
| `Q` | Digitaler Ausgang |
| `I` | Digitaler Eingang |
| `AQ` | Analoger Ausgang |

Weitere Werte kommen bausteinspezifisch vor (z. B. benannte Ein- und Ausgänge).

## Referenzen

Neben `Input` zeigen weitere Attribute auf Objekte oder Anschlüsse:

`Ref` · `REF` · `RGR` · `Cr` · `Pr` · `ctrlUuid` · `Usr` · `MemberOf` · `RefLogger` ·
`source` · `RefCaller` · `RefTracker` · `RefAS` · `RefL`

Zwei Sonderfälle, die man kennen muss, sonst produziert jede Prüfung Fehlalarme:

| Fall | Bedeutung |
|---|---|
| `UUID="…"` | **Hardware-Identität** eines Tree-/DALI-Geräts. Zeigt bewusst *nicht* auf ein Programmobjekt |
| `00000000-0000-0000-0000000000000000` | **Null-UUID** = „nicht gesetzt". Keine Referenz |

## UUID-Aufbau

```
a1b2c3d4-0051-39d8-0000000000000001
└──────┘ └──┘ └──┘ └──────────────┘
    1      2    3          4
```

Segment 4 ist über weite Teile einer Anlage konstant und enthält u. a. die
Miniserver-Seriennummer — **beim Veröffentlichen von Ausschnitten also unbedingt
anonymisieren.**

## Die Datei ist kein gültiges XML

In mindestens einer Loxone-Version enthalten die *API-Connector*-Blöcke dasselbe
Attribut zweimal:

```
parser error : Attribute Title redefined
```

`xmllint` bricht deshalb ab, und das hat praktische Folgen:

- **Parsen → Baum ändern → zurückschreiben ist unsicher.** Ein strenger Parser lehnt
  die Datei ab; ein toleranter verschluckt beim Serialisieren eines der doppelten
  Attribute und beschädigt sie still.
- Werkzeuge sollten deshalb **textbasiert** arbeiten, nicht über einen DOM.

Genau so sind die Werkzeuge in diesem Repo gebaut.

## Größenordnungen

Als Gefühl dafür, was „normal" ist, aus einer mittelgroßen Anlage:

| | |
|---|---:|
| Objekte `<C U=>` | ~2.100 |
| Anschlüsse `<Co U=>` | ~8.100 |
| Verdrahtungen `<In Input=>` | ~1.300 |
| verschiedene `Type`-Werte | ~170 |

## Verhältnis zur Structure File

Der Miniserver liefert unter `/data/LoxAPP3.json` eine **Structure File** — die ist von
Loxone dokumentiert. Sie beschreibt aber eine *andere Ebene*:

| | Structure File | `.Loxone` |
|---|---|---|
| Zweck | Laufzeit- und Visualisierungssicht | vollständiges Programm |
| Inhalt | sichtbare Bedienelemente | zusätzlich interne Logik, I/O, Verdrahtung |
| dokumentiert | ja | nein |

In einer Beispielanlage standen 134 Controls in 25 Typen der Structure File gegen 2.148
Objekte in 168 Typen der Config — bei einer Schnittmenge von **neun Typnamen**. Die
offizielle Doku hilft also beim Fernsteuern, nicht beim Verstehen der Datei.
