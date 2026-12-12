"""Palworld - Dedicated Server (Steam-App 2394010).

Startzeile aus der echten Installation abgelesen:
  Pal/Binaries/Linux/PalServer-Linux-Shipping Pal -port=8211 -players=4
  -useperfthreads -NoAsyncLoadingThread -UseMultithreadForDS
`PalServer.sh` ist nur ein Wrapper um dieses Binary.

Konfiguration: Pal/Saved/Config/LinuxServer/PalWorldSettings.ini. Die Datei ist
eine einzige `OptionSettings=(...)`-Zeile; PolyPanel erzeugt sie aus der
mitgelieferten DefaultPalWorldSettings.ini und tauscht nur die bekannten Werte -
so bleiben alle uebrigen Standardwerte des Spiels erhalten. Steuerung ueber
Source-RCON (RCONEnabled=True), Port 25575.
"""
from __future__ import annotations

import os
import re

from .base import GameProfile, _tcp_open

VORLAGE = "DefaultPalWorldSettings.ini"
CONFIG = os.path.join("Pal", "Saved", "Config", "LinuxServer", "PalWorldSettings.ini")


def _optionen(text: str) -> list[tuple[str, str]]:
    """Zerlegt `OptionSettings=(A=1,B="x,y",C=(D=2))` in Schluessel/Wert-Paare."""
    m = re.search(r"OptionSettings=\((.*)\)\s*$", text, re.S | re.M)
    if not m:
        return []
    roh, teile, puffer, tiefe, in_quote = m.group(1), [], [], 0, False
    for zeichen in roh:
        if zeichen == '"':
            in_quote = not in_quote
        elif not in_quote and zeichen in "([":
            tiefe += 1
        elif not in_quote and zeichen in ")]":
            tiefe -= 1
        if zeichen == "," and not in_quote and tiefe == 0:
            teile.append("".join(puffer))
            puffer = []
            continue
        puffer.append(zeichen)
    teile.append("".join(puffer))
    paar = []
    for teil in teile:
        if "=" not in teil:
            continue
        k, v = teil.split("=", 1)
        paar.append((k.strip(), v.strip()))
    return paar


class PalworldProfile(GameProfile):
    key = "palworld"
    label = "Palworld"
    server_app_id = "2394010"
    control_kind = "source"
    default_game_port = 8211
    default_query_port = 27015
    default_control_port = 25575
    default_max_players = 16
    supports_mods = False
    use_pty = False          # UE-Server beendet sich mit PTY nicht sauber
    install_note = ("Natives Linux-Binary (UE5). Erster Start dauert 30-60 s, danach "
                    "Pal/Saved/Config/LinuxServer/PalWorldSettings.ini mit den Panel-Werten. "
                    "RCON laeuft auf 25575 (Source-RCON).")
    players_command = "ShowPlayers"
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste", "text"),
        ("admin_password", "Admin-Passwort", "auch fuer RCON - beim Anlegen setzen", "password"),
        ("server_password", "Server-Passwort", "leer = jeder darf joinen", "password"),
        ("max_players", "Max. Spieler", "1-32", "int"),
    )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "Pal", "Binaries", "Linux",
                            "PalServer-Linux-Shipping")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst))

    def config_file(self, inst) -> str:
        return os.path.join(inst.directory, CONFIG)

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = [self.exe(inst), "Pal",
                "-port=%d" % int(inst.port),
                "-players=%d" % int(getattr(inst, "max_players", self.default_max_players)),
                "-useperfthreads", "-NoAsyncLoadingThread", "-UseMultithreadForDS"]
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    # -------------------------------------------------------------- Config
    def write_config(self, inst) -> None:
        vorlage = os.path.join(inst.directory, VORLAGE)
        if not os.path.exists(vorlage):
            return
        with open(vorlage, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        werte = {
            "ServerName": getattr(inst, "session_name", "") or inst.name,
            "ServerDescription": getattr(inst, "session_description", "") or "Drachenbande",
            "AdminPassword": getattr(inst, "admin_password", ""),
            "ServerPassword": getattr(inst, "server_password", ""),
            "PublicPort": str(int(inst.port)),
            "ServerPlayerMaxNum": str(int(getattr(inst, "max_players", self.default_max_players))),
            "RCONEnabled": "True",
            "RCONPort": str(int(getattr(inst, "rcon_port", self.default_control_port))),
        }
        paar = _optionen(text)
        if not paar:
            return
        neu = [(k, werte.get(k, v)) for k, v in paar]
        # Werte mit Komma/Leerzeichen brauchen Anfuehrungszeichen
        fertig = ",".join(
            '%s="%s"' % (k, v.replace('"', "")) if re.search(r"[,()\"]", v) and not v.startswith('"')
            else "%s=%s" % (k, v)
            for k, v in neu)
        text = re.sub(r"OptionSettings=\(.*\)", "OptionSettings=(" + fertig + ")", text,
                      flags=re.S)
        ziel = self.config_file(inst)
        os.makedirs(os.path.dirname(ziel), exist_ok=True)
        with open(ziel, "w", encoding="utf-8") as fh:
            fh.write(text)

    # ------------------------------------------------------------- Steuerung
    def control(self, inst, timeout: float = 10.0):
        from ..rcon import RconClient
        return RconClient("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                          getattr(inst, "admin_password", ""), timeout=timeout)

    def ready(self, inst) -> bool:
        """RCON nimmt Verbindungen an, sobald die Welt geladen ist."""
        return _tcp_open("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                         timeout=2)
