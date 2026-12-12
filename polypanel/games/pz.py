"""Project Zomboid - Dedicated Server (Steam-App 380870).

Startzeile aus der Installation abgelesen (`start-server.sh` -> `ProjectZomboid64`):
  bash start-server.sh -servername <Name> -cachedir <Instanz>/zomboid -port 16261
Der `-cachedir` ist wichtig: sonst landen Konfiguration und Spielstand in
`~/.local/share/Zomboid` des Panel-Benutzers und zwei Instanzen wuerden sich
gegenseitig ueberschreiben. Mit cachedir liegt alles im Instanzordner:

  <Instanz>/zomboid/Server/<Name>.ini   Server-Einstellungen (vom Server erzeugt)
  <Instanz>/zomboid/Saves/...           Spielstand

Getestet: Start dauert ~105 s (Karte laden), danach hoert Source-RCON auf dem
RCONPort; `players` und `help` antworten mit dem RCON-Client des Panels.
"""
from __future__ import annotations

import os
import re

from .base import GameProfile, _tcp_open

INI = os.path.join("zomboid", "Server")


class ProjectZomboidProfile(GameProfile):
    key = "pz"
    label = "Project Zomboid"
    server_app_id = "380870"
    control_kind = "source"
    default_game_port = 16261
    default_query_port = 16262
    default_control_port = 27015
    default_max_players = 16
    supports_mods = False
    use_pty = True
    install_note = ("Natives Java-Server-Paket (6,8 GB). Der erste Start dauert rund zwei "
                    "Minuten, bis die Karte geladen ist - erst dann oeffnet sich der RCON-Port. "
                    "Konfiguration und Spielstand liegen in <Instanz>/zomboid/.")
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste (PublicName)", "text"),
        ("admin_password", "Admin-Passwort", "auch fuer RCON - beim Anlegen setzen", "password"),
        ("server_password", "Server-Passwort", "leer = jeder darf joinen", "password"),
        ("max_players", "Max. Spieler", "1-32", "int"),
    )
    players_command = "players"

    # ---------------------------------------------------------------- Pfade
    def startskript(self, inst) -> str:
        return os.path.join(inst.directory, "start-server.sh")

    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "ProjectZomboid64")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst)) and os.path.exists(self.startskript(inst))

    def config_file(self, inst) -> str:
        return os.path.join(inst.directory, INI, "%s.ini" % inst.name)

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = ["bash", self.startskript(inst),
                "-servername", inst.name,
                "-cachedir", os.path.join(inst.directory, "zomboid"),
                "-port", str(int(inst.port)),
                "-udpport", str(int(getattr(inst, "query_port", self.default_query_port)))]
        if getattr(inst, "admin_password", ""):
            argv.extend(["-adminpassword", inst.admin_password])
        if getattr(inst, "server_password", ""):
            argv.extend(["-password", inst.server_password])
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    # -------------------------------------------------------------- Config
    def write_config(self, inst) -> None:
        """Bestehende ini ergaenzen. Sie entsteht beim ersten Start - fehlt sie, passiert nichts."""
        ziel = self.config_file(inst)
        if not os.path.exists(ziel):
            return
        werte = {
            "PublicName": getattr(inst, "session_name", "") or inst.name,
            "MaxPlayers": str(int(getattr(inst, "max_players", self.default_max_players))),
            "DefaultPort": str(int(inst.port)),
            "RCONPort": str(int(getattr(inst, "rcon_port", self.default_control_port))),
            "RCONPassword": getattr(inst, "admin_password", ""),
            "Password": getattr(inst, "server_password", ""),
        }
        with open(ziel, encoding="utf-8", errors="replace") as fh:
            zeilen = fh.read().splitlines()
        gesehen = set()
        neu = []
        for zeile in zeilen:
            m = re.match(r"^([A-Za-z0-9_]+)=", zeile)
            if m and m.group(1) in werte:
                key = m.group(1)
                neu.append("%s=%s" % (key, werte[key]))
                gesehen.add(key)
            else:
                neu.append(zeile)
        for key, val in werte.items():
            if key not in gesehen:
                neu.append("%s=%s" % (key, val))
        with open(ziel, "w", encoding="utf-8") as fh:
            fh.write("\n".join(neu) + "\n")

    # ------------------------------------------------------------- Steuerung
    def control(self, inst, timeout: float = 10.0):
        from ..rcon import RconClient
        return RconClient("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                          getattr(inst, "admin_password", ""), timeout=timeout)

    def ready(self, inst) -> bool:
        """RCON nimmt Verbindungen an, sobald die Karte geladen ist."""
        return _tcp_open("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                         timeout=2)

    def graceful_stop(self, inst) -> list[str]:
        schritte: list[str] = []
        try:
            with self.control(inst, timeout=15) as rc:
                rc.command("save", timeout=30)
                schritte.append("save ok")
                rc.command("quit", timeout=15)
                schritte.append("quit gesendet")
        except Exception as exc:            # noqa: BLE001 - Signal beendet danach ohnehin
            schritte.append("RCON nicht erreichbar: %s" % exc)
        return schritte
