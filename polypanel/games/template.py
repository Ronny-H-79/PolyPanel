"""Spielvorlagen aus JSON - ein weiteres Spiel ohne Python-Code.

Idee von AMP uebernommen: Ein Spiel ist eine Beschreibung, kein Programm. Die
Vorlage sagt, welche Steam-App installiert wird, wie das Startprogramm heisst,
welche Argumente und Ports gelten, welche Config-Werte geschrieben werden und
woran man erkennt, dass der Server laeuft.

Beispiel (`~/.config/polypanel/templates/meinserver.json`):

    {
      "label": "Mein Server",
      "app_id": "123456",
      "verified": false,
      "exe": "server.x86_64",
      "args": ["-port", "{port}", "-name", "{session_name}"],
      "ports": {"game": 27015, "query": 27016, "control": 0},
      "ready": {"kind": "port", "proto": "udp"},
      "config": [{"path": "cfg/server.ini", "type": "ini", "section": "Server",
                  "values": {"Name": "{session_name}", "Port": "{port}"}}]
    }

Platzhalter: {dir} {name} {session_name} {port} {query_port} {rcon_port}
{max_players} {password} {admin_password}

`"verified": true` setzt das Profil nur dann, wenn der Server wirklich gestartet
wurde - sonst steht im Namen "(ungeprueft)".
"""
from __future__ import annotations

import json
import os
import re

from .base import ControlError, GameProfile, _tcp_open
from .ets2 import _udp_belegt

VORLAGEN_ORDNER = (
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "templates"),
    os.path.expanduser("~/.config/polypanel/templates"),
)


def _werte(inst) -> dict:
    return {
        "dir": inst.directory,
        "name": inst.name,
        "session_name": getattr(inst, "session_name", "") or inst.name,
        "port": str(int(getattr(inst, "port", 0))),
        "query_port": str(int(getattr(inst, "query_port", 0))),
        "rcon_port": str(int(getattr(inst, "rcon_port", 0))),
        "max_players": str(int(getattr(inst, "max_players", 0))),
        "password": getattr(inst, "server_password", ""),
        "admin_password": getattr(inst, "admin_password", ""),
    }


def _ersetze(text: str, inst) -> str:
    if not isinstance(text, str):
        return text
    try:
        return text.format(**_werte(inst))
    except (KeyError, IndexError, ValueError) as exc:
        raise ControlError("Vorlage: unbekannter Platzhalter (%s)" % exc) from exc


class TemplateGame(GameProfile):
    """Profil, das seine Daten aus einer JSON-Vorlage liest."""

    def __init__(self, spec: dict, quelle: str = ""):
        self.spec = spec
        self.quelle = quelle
        self.key = spec.get("key") or os.path.splitext(os.path.basename(quelle))[0]
        titel = spec.get("label") or self.key
        self.verified = bool(spec.get("verified", False))
        self.needs_login = bool(spec.get("login", False))
        self.label = titel
        if self.needs_login:
            self.label += " · Steam-Anmeldung"
        if not self.verified:
            self.label += " (ungeprueft)"
        self.server_app_id = str(spec.get("app_id", ""))
        self.needs_wine = bool(spec.get("wine", False))
        self.control_kind = spec.get("control", "none")
        self.has_control = self.control_kind != "none"
        self.use_pty = bool(spec.get("use_pty", True))
        self.needs_display = bool(spec.get("needs_display", self.needs_wine))
        self.supports_whitelist = bool(spec.get("supports_whitelist", False))
        ports = spec.get("ports", {})
        self.default_game_port = int(ports.get("game", 7777))
        self.default_query_port = int(ports.get("query", self.default_game_port + 1))
        self.default_control_port = int(ports.get("control", 0))
        self.default_max_players = int(spec.get("max_players", 16))
        self.players_command = spec.get("players_command", "ListPlayers")
        self.install_note = spec.get("notes", "")
        self.settings_fields = tuple(
            tuple(f) for f in spec.get("settings_fields", [])
        )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, self.spec.get("exe", ""))

    def installed(self, inst) -> bool:
        return bool(self.spec.get("exe")) and os.path.exists(self.exe(inst))

    def workdir(self, inst) -> str:
        return inst.directory

    def log_path(self, inst) -> str:
        datei = self.spec.get("log_file") or "server.log"
        return os.path.join(inst.directory, datei)

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = [self.exe(inst)] + [_ersetze(a, inst) for a in self.spec.get("args", [])]
        if self.needs_wine:
            argv = ["wine"] + argv
        extra = getattr(inst, "extra_args", "")
        if extra:
            argv.extend(extra.split())
        return argv

    # -------------------------------------------------------------- Config
    def write_config(self, inst) -> None:
        for eintrag in self.spec.get("config", []):
            ziel = os.path.join(inst.directory, _ersetze(eintrag.get("path", ""), inst))
            os.makedirs(os.path.dirname(ziel) or inst.directory, exist_ok=True)
            art = eintrag.get("type", "ini")
            if art == "ini":
                self._schreibe_ini(ziel, eintrag, inst)
            elif art == "text":
                with open(ziel, "w", encoding="utf-8") as fh:
                    fh.write(_ersetze(eintrag.get("text", ""), inst))
            elif art == "json":
                self._schreibe_json(ziel, eintrag, inst)

    def _schreibe_ini(self, ziel: str, eintrag: dict, inst) -> None:
        abschnitt = eintrag.get("section", "")
        werte = {k: _ersetze(str(v), inst) for k, v in (eintrag.get("values") or {}).items()}
        zeilen: list[str] = []
        if os.path.exists(ziel):
            with open(ziel, encoding="utf-8", errors="replace") as fh:
                zeilen = fh.read().splitlines()
        kopf = "[%s]" % abschnitt
        start = next((i for i, z in enumerate(zeilen) if z.strip() == kopf), None)
        if start is None:
            if zeilen and zeilen[-1].strip():
                zeilen.append("")
            zeilen.append(kopf)
            start = len(zeilen) - 1
        ende = len(zeilen)
        for i in range(start + 1, len(zeilen)):
            if zeilen[i].strip().startswith("["):
                ende = i
                break
        block = zeilen[start + 1:ende]
        for key, val in werte.items():
            muster = re.compile(r"^\s*%s\s*=" % re.escape(key), re.I)
            ersetzt = False
            for i, z in enumerate(block):
                if muster.match(z):
                    block[i] = "%s=%s" % (key, val)
                    ersetzt = True
                    break
            if not ersetzt:
                block.append("%s=%s" % (key, val))
        zeilen[start + 1:ende] = block
        with open(ziel, "w", encoding="utf-8") as fh:
            fh.write("\n".join(zeilen) + "\n")

    def _schreibe_json(self, ziel: str, eintrag: dict, inst) -> None:
        """JSON-Config (z. B. Enshrouded, Valheim-Mods): Schluessel auf oberster Ebene setzen."""
        daten: dict = {}
        if os.path.exists(ziel):
            try:
                with open(ziel, encoding="utf-8") as fh:
                    daten = json.load(fh)
            except (OSError, ValueError):
                daten = {}
        if not isinstance(daten, dict):
            daten = {}
        for key, val in (eintrag.get("values") or {}).items():
            text = _ersetze(str(val), inst)
            alt = daten.get(key)
            if isinstance(alt, bool):
                daten[key] = text.strip().lower() in ("1", "true", "yes", "ja")
            elif isinstance(alt, int):
                try:
                    daten[key] = int(text)
                except ValueError:
                    daten[key] = alt
            elif text.strip().isdigit():
                daten[key] = int(text)
            elif text.strip().lower() in ("true", "false"):
                daten[key] = text.strip().lower() == "true"
            else:
                daten[key] = text
        with open(ziel, "w", encoding="utf-8") as fh:
            json.dump(daten, fh, indent=2, ensure_ascii=False)
            fh.write("\n")

    # ------------------------------------------------------------- Steuerung
    def control(self, inst, timeout: float = 10.0):
        if not self.has_control:
            from .base import NullControl
            return NullControl()
        from ..rcon import RconClient
        return RconClient("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                          getattr(inst, "admin_password", "") or getattr(inst, "rcon_password", ""),
                          timeout=timeout)

    def ready(self, inst) -> bool:
        regel = self.spec.get("ready") or {"kind": "port", "proto": "udp"}
        art = regel.get("kind", "port")
        if art == "rcon":
            return _tcp_open("127.0.0.1", int(getattr(inst, "rcon_port", 0)), timeout=2)
        if art == "log":
            ziel = os.path.join(inst.directory, regel.get("file", "server.log"))
            marker = regel.get("text", "")
            try:
                with open(ziel, encoding="utf-8", errors="ignore") as fh:
                    fh.seek(max(0, os.path.getsize(ziel) - 65536))
                    return bool(marker) and marker in fh.read()
            except OSError:
                return False
        port = int(regel.get("port") or getattr(inst, "port", self.default_game_port))
        if regel.get("proto", "udp") == "tcp":
            return _tcp_open("127.0.0.1", port, timeout=2)
        return _udp_belegt(port)


def lade_vorlagen() -> dict[str, TemplateGame]:
    """Alle Vorlagen aus den Ordnern lesen; der Benutzerordner gewinnt."""
    gefunden: dict[str, TemplateGame] = {}
    for ordner in VORLAGEN_ORDNER:
        try:
            dateien = sorted(os.listdir(ordner))
        except OSError:
            continue
        for datei in dateien:
            if not datei.endswith(".json"):
                continue
            pfad = os.path.join(ordner, datei)
            try:
                with open(pfad, encoding="utf-8") as fh:
                    spec = json.load(fh)
            except (OSError, ValueError):
                continue
            if not isinstance(spec, dict) or "app_id" not in spec:
                continue
            spiel = TemplateGame(spec, pfad)
            if spiel.key in gefunden and ordner == VORLAGEN_ORDNER[0]:
                continue          # eingebaute Vorlage nicht ueberschreiben
            gefunden[spiel.key] = spiel
    return gefunden
