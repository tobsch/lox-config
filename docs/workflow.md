# Working with `lox`

[`lox`](https://github.com/discostu105/lox) talks to the Miniserver; this repo looks
inside the file. The division of labour:

| Task | Tool |
|---|---|
| Download a config | `lox config download` / `pull` |
| Version, history, diff | `lox config init` / `pull` / `log` / `diff` |
| Roll back | `lox config restore` |
| Upload | `lox config upload --force` |
| **Understand the contents** | `tools/loxstat.py` |
| **Verify integrity** | `tools/loxcheck.py` |
| **Make a targeted change** | `tools/loxedit.py` |
| Read states, switch things | `lox ls` / `get` / `on` / `off` / … |

## Setup

```bash
brew tap discostu105/lox https://github.com/discostu105/lox
brew install discostu105/lox/lox

# Don't store the password in plain text — lox reads environment variables:
export LOX_HOST=http://<miniserver-ip>
export LOX_USER=<user>
export LOX_PASS=<pass>        # e.g. from a password manager

lox config init ~/loxone-config
lox config pull
```

`lox config download` and `upload` run over **FTP**, so that port must be open on the
Miniserver. Worth weighing against security policy — FTP transmits in the clear. The
Miniserver should not be reachable from the internet regardless.

## On a schedule

```bash
lox config pull && python3 tools/loxcheck.py <config> --baseline baseline.json
```

A cron job or timer keeps the history current and tells you when a change damaged the
structure — including one made through Loxone Config.

## What `lox config diff` won't show you

`diff` compares files. What changed *functionally* — which block, which room, which wire
— is hard to read out of it. Running `loxstat.py` against both states and comparing the
output is often more revealing.
