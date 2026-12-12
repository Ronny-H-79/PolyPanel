"""Avorion - Dedicated Server (Steam-App 565060).

Startzeile aus `server.sh` plus `--help` des Binaries (nicht geraten):
  bin/AvorionServer --galaxy-name <Galaxie> --server-name <Name> --port 27030
      --query-port 27031 --datapath <Instanz>/galaxies --max-players 10
Braucht `LD_LIBRARY_PATH=./linux64`. Der Spielstand liegt in
`galaxies/<Galaxie>/` (admin.xml, factions, ...). Teststart: "Server startup
complete", Query-Port offen. Kein RCON - Adminrechte laufen ueber Steam-IDs.
"""
from __future__ import annotations

import os
import re

from .base import GameProfile
from .ets2 import _udp_belegt


def _galaxie(name: str) -> str:
    """Galaxiename wird ein Ordnername - Leerzeichen und Sonderzeichen ersetzen."""
    return re.sub(r"[^A-Za-z0-9_-]+", "_", name).strip("_") or "galaxy"


class AvorionProfile(GameProfile):
    key = "avorion"
    label = "Avorion"
    server_app_id = "565060"
    control_kind = "none"
    has_control = False
    use_pty = True
    default_game_port = 27030
    default_query_port = 27031
    default_control_port = 0
    default_max_players = 10
    supports_mods = False
    extra_env = {"LD_LIBRARY_PATH": "{dir}/linux64"}
    install_note = ("Natives Linux-Binary (185 MB). Galaxie und Spielstand liegen in "
                    "galaxies/<Galaxie>/. Adminrechte ueber Steam-ID in den Einstellungen. "
                    "Kein RCON.")
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste", "text"),
        ("max_players", "Max. Spieler", "Standard 10", "int"),
        ("admin_steamid", "Admin-Steam-ID", "optional, 64-bit Steam-ID", "text"),
    )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "bin", "AvorionServer")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst))

    def galaxien(self, inst) -> str:
        return os.path.join(inst.directory, "galaxies")

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = [self.exe(inst),
                "--galaxy-name", getattr(inst, "galaxy_name", "") or _galaxie(inst.name),
                "--server-name", getattr(inst, "session_name", "") or inst.name,
                "--port", str(int(inst.port)),
                "--query-port", str(int(getattr(inst, "query_port", self.default_query_port))),
                "--datapath", self.galaxien(inst),
                "--max-players", str(int(getattr(inst, "max_players", self.default_max_players)))]
        if getattr(inst, "admin_steamid", ""):
            argv.extend(["--admin", inst.admin_steamid])
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    def write_config(self, inst) -> None:
        """Avorion erzeugt Galaxie und admin.xml beim ersten Start selbst."""
        os.makedirs(self.galaxien(inst), exist_ok=True)

    def ready(self, inst) -> bool:
        return _udp_belegt(int(getattr(inst, "query_port", self.default_query_port)))
