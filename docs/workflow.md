# Zusammenspiel mit `lox`

[`lox`](https://github.com/discostu105/lox) redet mit dem Miniserver; dieses Repo
schaut in die Datei hinein. Die Arbeitsteilung:

| Aufgabe | Werkzeug |
|---|---|
| Config herunterladen | `lox config download` / `pull` |
| Versionieren, Historie, Diff | `lox config init` / `pull` / `log` / `diff` |
| Zurückspielen | `lox config restore` |
| Hochladen | `lox config upload --force` |
| **Inhalt verstehen** | `tools/loxstat.py` |
| **Integrität prüfen** | `tools/loxcheck.py` |
| **Gezielt ändern** | `tools/loxedit.py` |
| Zustände lesen, schalten | `lox ls` / `get` / `on` / `off` / … |

## Einrichten

```bash
brew tap discostu105/lox https://github.com/discostu105/lox
brew install discostu105/lox/lox

# Zugangsdaten NICHT im Klartext ablegen — lox liest Umgebungsvariablen:
export LOX_HOST=http://<miniserver-ip>
export LOX_USER=<user>
export LOX_PASS=<pass>        # z.B. aus einem Passwortmanager

lox config init ~/loxone-config
lox config pull
```

`lox config download` und `upload` laufen über **FTP**. Der Port muss am Miniserver
offen sein — das ist bei Sicherheitsüberlegungen zu bedenken, denn FTP überträgt im
Klartext. Der Miniserver sollte ohnehin nicht aus dem Internet erreichbar sein.

## Regelmäßig

```bash
lox config pull && python3 tools/loxcheck.py <config> --baseline baseline.json
```

Ein Cron- oder Timer-Eintrag hält damit die Historie aktuell und meldet, wenn eine
Änderung die Struktur beschädigt hat — auch eine, die über Loxone Config gemacht wurde.

## Was `lox config diff` nicht zeigt

`diff` vergleicht Dateien. Was sich *fachlich* geändert hat — welcher Baustein, welcher
Raum, welche Verdrahtung — geht daraus nur mühsam hervor. `loxstat.py` auf beide Stände
angewandt und die Ausgaben verglichen ist oft aufschlussreicher.
