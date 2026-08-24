# lox-config

Werkzeuge und Doku für das **`.Loxone`-Konfigurationsformat** des Loxone Miniservers —
gedacht als Ergänzung zu [`lox`](https://github.com/discostu105/lox), das Configs
herunterlädt und versioniert, aber nicht hineinschaut.

> **Kein offizielles Loxone-Projekt.** Alles hier ist durch Beobachtung entstanden.
> Loxone dokumentiert das Dateiformat nicht.

## Wofür

`lox` löst das Holen und Versionieren. Was fehlt, ist alles danach:

- **Was steht eigentlich drin?** Das Format ist undokumentiert.
- **Ist die Datei nach einer Änderung noch heil?** Es gibt kein Schema.
- **Wie ändert man etwas, ohne alles zu zerlegen?**

Dieses Repo beantwortet diese drei Fragen — mit einem beschriebenen Datenmodell, einem
Integritätsprüfer und Werkzeugen für eng begrenzte Änderungen.

## Der wichtigste Satz zuerst

**Bearbeite deine Hausprogrammierung mit Loxone Config, nicht mit diesen Werkzeugen.**

Loxone Config ist die einzige Software, die das Format wirklich kennt. Was hier liegt,
ist für Analyse, Prüfung und eng umrissene mechanische Änderungen gedacht — nicht als
Ersatz. Ein fehlerhafter Upload ersetzt die laufende Steuerung deines Hauses.

## Schnellstart

```bash
# Config mit lox holen und versionieren
lox config init ~/loxone-config
lox config pull

# Ansehen
python3 tools/loxstat.py ~/loxone-config/<host>/config.Loxone

# Ausgangszustand als Referenz festhalten
python3 tools/loxcheck.py <config> --write-baseline baseline.json

# Nach jeder Änderung prüfen (Exit-Code 1 bei Problemen)
python3 tools/loxcheck.py <config> --baseline baseline.json
```

## Werkzeuge

| | |
|---|---|
| [`tools/loxcheck.py`](tools/loxcheck.py) | Integritätsprüfung: Referenzen, UUID-Eindeutigkeit, Zähler, Regression gegen Baseline |
| [`tools/loxstat.py`](tools/loxstat.py) | Inventar: Objekte, Typen, Räume, Kategorien, Anschlüsse |
| [`tools/loxedit.py`](tools/loxedit.py) | Chirurgische Attributänderungen mit Vorher/Nachher-Prüfung |

## Doku

| | |
|---|---|
| [docs/format.md](docs/format.md) | Das Datenmodell — Objekte, Anschlüsse, Verdrahtung, Referenzen |
| [docs/validation.md](docs/validation.md) | Warum kein XSD, und was stattdessen zu prüfen ist |
| [docs/editing.md](docs/editing.md) | Was sicher ist, was nicht, und der Ablauf drumherum |
| [docs/workflow.md](docs/workflow.md) | Zusammenspiel mit `lox` |
| [AGENTS.md](AGENTS.md) | Kontext für KI-Agenten |

## Beispiel

[`examples/minimal.Loxone`](examples/minimal.Loxone) ist eine **synthetische** Mini-Config
zum Testen der Werkzeuge — von Hand gebaut, aus keiner echten Anlage abgeleitet.

## Stand

Beobachtet an Loxone Config **17.1** (`ConfigVersion="17010727"`). Ältere und neuere
Versionen können abweichen; das Format ist nicht garantiert stabil.

## Lizenz

MIT
