"""Unturned - Dedicated Server (Steam-App 1110390, Headless-Build).

Startzeile aus dem mitgelieferten `ExampleServer.sh` und einem echten Teststart:
  ./Unturned_Headless.x86_64 -batchmode -nographics -nolog
      -Name <Name> -Port 27021 -Players 16 +InternetServer/<ServerId>
Ohne `+InternetServer/<id>` startet der Server nicht. Die ServerId bestimmt den
Datenordner `Servers/<id>/` (Commander-Datei `Server/Commands.dat`); der erste
Port ist der Query-Port, der naechste der Spielport. Kein RCON - Steuerung nur
ueber Prozesssignale, Spielerzahl steht im Log.
"""
from __future__ import annotations

import os
import re

from .base import GameProfile
from .ets2 import _udp_belegt


def _server_id(name: str) -> str:
    """Unturned erwartet einen einfachen Ordnernamen als ServerId."""
    return re.sub(r"[^a-z0-9_]+", "", name.lower().replace(" ", "")) or "server"


class UnturnedProfile(GameProfile):
    key = "unturned"
    label = "Unturned"
    server_app_id = "1110390"
    control_kind = "none"
    has_control = False
    supports_whitelist = False
    use_pty = False
    needs_display = True          # Headless-Build legt trotzdem einen GL-Kontext an
    default_game_port = 27021
    default_query_port = 27021
    default_control_port = 0
    default_max_players = 16
    supports_mods = False
    install_note = ("Headless-Build (1,9 GB). Start braucht ~20 s zum Laden der Assets. "
                    "Query-Port = Port, Spielport = Port+1. Gespeichert wird in "
                    "Servers/<ServerId>/. Kein RCON.")
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste", "text"),
        ("server_password", "Passwort", "leer = offen", "password"),
        ("max_players", "Max. Spieler", "Standard 16", "int"),
    )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "Unturned_Headless.x86_64")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst))

    def servicedir(self, inst) -> str:
        return os.path.join(inst.directory, "Servers", _server_id(inst.name))

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = [self.exe(inst), "-batchmode", "-nographics", "-nolog",
                "-Name", getattr(inst, "session_name", "") or inst.name,
                "-Port", str(int(inst.port)),
                "-Players", str(int(getattr(inst, "max_players", self.default_max_players)))]
        if getattr(inst, "server_password", ""):
            argv.extend(["-Password", inst.server_password])
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        argv.append("+InternetServer/" + _server_id(inst.name))
        return argv

    def write_config(self, inst) -> None:
        """Unturned legt Servers/<id>/Server/ selbst an - nur den Ordner sicherstellen."""
        os.makedirs(os.path.join(self.servicedir(inst), "Server"), exist_ok=True)

    def ready(self, inst) -> bool:
        """Der Query-Port ist der erste der beiden - sobald er hoert, laeuft der Server."""
        return _udp_belegt(int(getattr(inst, "port", self.default_game_port)))
