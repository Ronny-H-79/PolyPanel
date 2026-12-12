"""Rust - Dedicated Server (Steam-App 258550).

Startzeile aus der echten Installation (`runds.sh` setzt nur LD_LIBRARY_PATH):
  ./RustDedicated -batchmode -logfile <Log> +server.hostname <Name>
      +server.port 28015 +server.queryport 28017 +rcon.port 28016
      +rcon.password <PW> +rcon.web 0 +server.identity <Identitaet>
`rcon.web 0` laesst den klassischen TCP-RCON-Kanal offen (der Server warnt, dass er
irgendwann verschwindet); damit funktioniert der RCON-Client des Panels. Achtung:
Rust antwortet auf AUTH mit Pakettyp 0 - der Client wertet seit 0.89 die ID aus.
Spielstand/Config landen in `server/<Identitaet>/`.
"""
from __future__ import annotations

import os
import re

from .base import GameProfile, _tcp_open


def _identitaet(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "_", name).strip("_") or "rust"


class RustProfile(GameProfile):
    key = "rust"
    label = "Rust"
    server_app_id = "258550"
    control_kind = "source"
    use_pty = False
    default_game_port = 28015
    default_query_port = 28017
    default_control_port = 28016
    default_max_players = 50
    supports_mods = False
    players_command = "playerlist"
    install_note = ("Natives Rust-Server-Bundle (5,3 GB). RCON laeuft im klassischen "
                    "TCP-Modus (`+rcon.web 0`), Welt und Config in server/<Identitaet>/. "
                    "Erster Start generiert die Karte (worldsize), das dauert einige Minuten.")
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste", "text"),
        ("admin_password", "RCON-Passwort", "auch fuer In-Game-Admin", "password"),
        ("max_players", "Max. Spieler", "Standard 50", "int"),
        ("world_size", "Weltgroesse", "1000-6000, Standard 3000", "int"),
    )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "RustDedicated")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst))

    def workdir(self, inst) -> str:
        return inst.directory

    def log_path(self, inst) -> str:
        return os.path.join(inst.directory, "rust.log")

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = [self.exe(inst), "-batchmode", "-logfile", self.log_path(inst),
                "+server.hostname", getattr(inst, "session_name", "") or inst.name,
                "+server.port", str(int(inst.port)),
                "+server.queryport", str(int(getattr(inst, "query_port", self.default_query_port))),
                "+rcon.port", str(int(getattr(inst, "rcon_port", self.default_control_port))),
                "+rcon.password", getattr(inst, "admin_password", "") or "rcon",
                "+rcon.web", "0",
                "+server.identity", _identitaet(inst.name),
                "+server.maxplayers", str(int(getattr(inst, "max_players", self.default_max_players))),
                "+server.worldsize", str(int(getattr(inst, "world_size", 3000)))]
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    def write_config(self, inst) -> None:
        """Rust legt server/<Identitaet>/cfg selbst an."""
        os.makedirs(os.path.join(inst.directory, "server", _identitaet(inst.name)), exist_ok=True)

    # ------------------------------------------------------------- Steuerung
    def control(self, inst, timeout: float = 10.0):
        from ..rcon import RconClient
        return RconClient("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                          getattr(inst, "admin_password", "") or "rcon", timeout=timeout)

    def ready(self, inst) -> bool:
        return _tcp_open("127.0.0.1", int(getattr(inst, "rcon_port", self.default_control_port)),
                         timeout=2)

    def graceful_stop(self, inst) -> list[str]:
        schritte: list[str] = []
        try:
            with self.control(inst, timeout=15) as rc:
                rc.command("server.save", timeout=25)
                schritte.append("server.save ok")
                rc.command("quit", timeout=10)
                schritte.append("quit gesendet")
        except Exception as exc:      # noqa: BLE001 - Signal beendet danach ohnehin
            schritte.append("RCON nicht erreichbar: %s" % exc)
        return schritte
