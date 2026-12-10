"""Conan Exiles - Dedicated Server (Steam-App 443030, Windows und Linux).

Startzeile aus der Installation (`ConanSandboxServer.sh` ruft
`ConanSandbox/Binaries/Linux/ConanSandboxServer-Linux-Shipping ConanSandbox ...`):
  ./ConanSandboxServer.sh -log -Port=7781 -QueryPort=27016
Wichtig: Port 7777 ist auf dem Server schon von Satisfactory belegt - Conan wich im
Test auf 7778 aus, deshalb vergibt das Profil 7781.

RCON ist ein UE-Plugin und muss in Game.ini aktiviert werden:
  [RconPlugin]
  RconEnabled=1
  RconPort=25580
  RconPassword=<Passwort>
Der Server antwortet auf die Anmeldung mit "Authenticated." (bzw. bei falschem
Passwort mit -1 "Authentication failed."). Befehle laufen ueber denselben Kanal;
`help` liefert die Liste (Antwort kann lange dauern).
"""
from __future__ import annotations

import os
import re

from .base import GameProfile, _tcp_open


class ConanProfile(GameProfile):
    key = "conan"
    label = "Conan Exiles"
    server_app_id = "443030"
    control_kind = "source"
    default_game_port = 7781
    default_query_port = 27016
    default_control_port = 25580
    default_max_players = 20
    supports_mods = False
    use_pty = False
    install_note = ("Linux-Server (4,3 GB). Port 7777 ist Standard, hier aber belegt - das Profil "
                    "nutzt 7781. RCON wird in Game.ini [RconPlugin] eingetragen; Antwort ist "
                    "'Authenticated.'. Braucht ~2 GB RAM, Start ~2 Minuten.")
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste", "text"),
        ("admin_password", "Admin-/RCON-Passwort", "beim Anlegen setzen", "password"),
        ("server_password", "Server-Passwort", "leer = offen", "password"),
        ("max_players", "Max. Spieler", "Standard 20", "int"),
    )

    # ---------------------------------------------------------------- Pfade
    def startskript(self, inst) -> str:
        return os.path.join(inst.directory, "ConanSandboxServer.sh")

    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "ConanSandbox", "Binaries", "Linux",
                            "ConanSandboxServer-Linux-Shipping")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst)) and os.path.exists(self.startskript(inst))

    def config_dir(self, inst) -> str:
        return os.path.join(inst.directory, "ConanSandbox", "Saved", "Config", "LinuxServer")

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = ["bash", self.startskript(inst), "-log",
                "-Port=%d" % int(inst.port),
                "-QueryPort=%d" % int(getattr(inst, "query_port", self.default_query_port))]
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    # -------------------------------------------------------------- Config
    def write_config(self, inst) -> None:
        """RCON aktivieren und Grundwerte setzen (Game.ini, Abschnitt [RconPlugin])."""
        ordner = self.config_dir(inst)
        os.makedirs(ordner, exist_ok=True)
        ziel = os.path.join(ordner, "Game.ini")
        werte = {
            "RconEnabled": "1",
            "RconPort": str(int(getattr(inst, "rcon_port", self.default_control_port))),
            "RconPassword": getattr(inst, "admin_password", "") or "conan",
        }
        zeilen = []
        if os.path.exists(ziel):
            with open(ziel, encoding="utf-8", errors="replace") as fh:
                zeilen = fh.read().splitlines()
        # Abschnitt suchen
        start = next((i for i, z in enumerate(zeilen) if z.strip().lower() == "[rconplugin]"), None)
        if start is None:
            zeilen += ["", "[RconPlugin]"]
            start = len(zeilen) - 1
        ende = len(zeilen)
        for i in range(start + 1, len(zeilen)):
            if zeilen[i].strip().startswith("["):
                ende = i
                break
        block = [z for z in zeilen[start + 1:ende] if "=" not in z and z.strip()]
        block += ["%s=%s" % (k, v) for k, v in werte.items()]
        zeilen[start + 1:ende] = block
        with open(ziel, "w", encoding="utf-8") as fh:
            fh.write("\n".join(zeilen) + "\n")

        # ServerSettings.ini: Name, Passwort, Spielerzahl
        ss = os.path.join(ordner, "ServerSettings.ini")
        if os.path.exists(ss):
            with open(ss, encoding="utf-8", errors="replace") as fh:
                inhalt = fh.read()
            ersetzen = {
                "ServerName": getattr(inst, "session_name", "") or inst.name,
                "ServerPassword": getattr(inst, "server_password", ""),
                "AdminPassword": getattr(inst, "admin_password", ""),
                "MaxPlayers": str(int(getattr(inst, "max_players", self.default_max_players))),
            }
            for key, val in ersetzen.items():
                inhalt = re.sub(r"(?m)^%s=.*$" % key, "%s=%s" % (key, val), inhalt)
            with open(ss, "w", encoding="utf-8") as fh:
                fh.write(inhalt)

    # ------------------------------------------------------------- Steuerung
    def control(self, inst, timeout: float = 10.0):
        from ..rcon import RconClient
        return RconClient("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                          getattr(inst, "admin_password", "") or "conan", timeout=timeout)

    def ready(self, inst) -> bool:
        return _tcp_open("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                         timeout=2)
