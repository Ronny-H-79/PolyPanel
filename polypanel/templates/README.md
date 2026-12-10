# Spielvorlagen (JSON)

Ein Spiel ohne Python-Code hinzufuegen: Datei hier ablegen (oder unter
`~/.config/polypanel/templates/`, das gewinnt) und das Panel neu starten.

```json
{
  "label": "Mein Server",
  "app_id": "123456",
  "verified": false,
  "exe": "server.x86_64",
  "args": ["-port", "{port}", "-name", "{session_name}"],
  "ports": {"game": 27015, "query": 27016, "control": 0},
  "control": "none",
  "ready": {"kind": "port", "proto": "udp"},
  "config": [{"path": "cfg/server.ini", "type": "ini", "section": "Server",
              "values": {"Name": "{session_name}", "Port": "{port}"}}],
  "notes": "Kurzer Hinweis fuer die Einstellungen"
}
```

## Felder

- `label` – Anzeigename. Ohne `"verified": true` haengt das Panel " (ungeprueft)" an.
- `app_id` – Steam-App-ID des Dedicated Servers (wird per SteamCMD installiert).
- `wine` – `true` fuer Windows-Server (startet ueber Wine).
- `exe` – Pfad relativ zum Instanzordner.
- `args` – Argumente, Platzhalter siehe unten.
- `ports` – `game` (Standard/UDP), `query`, `control` (RCON, 0 = keins).
- `control` – `"none"` oder `"source"` (RCON ueber `control`-Port).
- `ready` – `{"kind":"port","proto":"udp|tcp"}`, `{"kind":"log","file":"…","text":"…"}`
  oder `{"kind":"rcon"}`.
- `config` – Liste von Dateien: `type` `"ini"` (Abschnitt + Werte), `"json"` (Schluessel
  oberster Ebene) oder `"text"` (Vorlage mit Platzhaltern).
- `max_players`, `players_command`, `settings_fields`, `notes` – optional.

## Platzhalter

`{dir}` `{name}` `{session_name}` `{port}` `{query_port}` `{rcon_port}`
`{max_players}` `{password}` `{admin_password}`

## Wichtig

`verified` nur auf `true` setzen, wenn der Server auf dieser Kiste wirklich gestartet
wurde. Alles andere ist ein Katalogeintrag, kein getestetes Profil.
