"""Valheim - Dedicated Server (Steam-App 896660).

Startzeile aus der Installation (`start_server.sh`) abgelesen:
  SteamAppId=892970, LD_LIBRARY_PATH=./linux64,
  ./valheim_server.x86_64 -nographics -batchmode -name <Name> -port 2456
      -world <Welt> -password <min. 5 Zeichen> -public 0|1
Kein RCON/keine API: Status ueber den UDP-Port 2457 und die Logzeile
"Game server connected" (im Test nach rund 60 s). Wichtig: `~/.steam/sdk64/steamclient.so`
muss vorhanden sein, sonst scheitert die Steam-Initialisierung und der Server beendet
sich sofort ohne Meldung im Log.
"""
from __future__ import annotations

import os

from .base import GameProfile
from .ets2 import _udp_belegt

LOG = os.path.join("logs", "valheim.log")

def _steam_sdk(inst, log=print) -> None:
    """steamclient.so nach ~/.steam/sdk64 legen - ohne sie scheitert SteamAPI_Init."""
    ziel = os.path.expanduser(os.path.join("~", ".steam", "sdk64"))
    quelle = os.path.join(inst.directory, "linux64", "steamclient.so")
    if not os.path.exists(quelle):
        return
    try:
        os.makedirs(ziel, exist_ok=True)
        ziel_datei = os.path.join(ziel, "steamclient.so")
        if not os.path.exists(ziel_datei):
            import shutil
            shutil.copy2(quelle, ziel_datei)
            log("steamclient.so nach ~/.steam/sdk64 kopiert")
    except OSError as exc:
        log("Hinweis: steamclient.so konnte nicht kopiert werden (%s)" % exc)


class ValheimProfile(GameProfile):
    key = "valheim"
    label = "Valheim"
    server_app_id = "896660"
    control_kind = "none"
    has_control = False
    supports_whitelist = False
    use_pty = False
    default_game_port = 2456
    default_query_port = 2457
    default_control_port = 0
    default_max_players = 10
    supports_mods = False
    extra_env = {"SteamAppId": "892970", "LD_LIBRARY_PATH": "{dir}/linux64"}
    install_note = ("Natives Unity-Binary. Start braucht ~60 s bis 'Game server connected'. "
                    "Passwort mindestens 5 Zeichen; Port 2456 (+1 fuer den Query). "
                    "Kein RCON - Status ueber Port und Log.")
    settings_fields = (
        ("session_name", "Servername", "Name in der Serverliste", "text"),
        ("server_password", "Passwort", "mindestens 5 Zeichen, Pflicht", "password"),
        ("world_name", "Welt", "Weltname, wird beim ersten Start erzeugt", "text"),
        ("max_players", "Max. Spieler", "Vanilla-Grenze 10", "int"),
    )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "valheim_server.x86_64")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst))

    def log_path(self, inst) -> str:
        return os.path.join(inst.directory, LOG)

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        pw = getattr(inst, "server_password", "") or "valheim"
        argv = [self.exe(inst), "-nographics", "-batchmode",
                "-name", getattr(inst, "session_name", "") or inst.name,
                "-port", str(int(inst.port)),
                "-world", getattr(inst, "world_name", "") or "Dedicated",
                "-password", pw]
        argv.extend(["-public", "1" if getattr(inst, "public", "true") in ("1", "true", True) else "0"])
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    def post_install(self, inst, log=print) -> None:
        """Steam-SDK bereitstellen, sonst bricht der Server beim Start ab."""
        _steam_sdk(inst, log=log)

    def write_config(self, inst) -> None:
        """Keine Konfigurationsdatei - alles kommt aus der Startzeile."""
        return None

    def ready(self, inst) -> bool:
        """Logmarker des Spiels, sonst der Nachbarport (2456+1)."""
        pfad = self.log_path(inst)
        try:
            with open(pfad, encoding="utf-8", errors="ignore") as fh:
                fh.seek(max(0, os.path.getsize(pfad) - 32768))
                if "Game server connected" in fh.read():
                    return True
        except OSError:
            pass
        return _udp_belegt(int(getattr(inst, "port", self.default_game_port)) + 1)

    def graceful_stop(self, inst) -> list[str]:
        """Valheim speichert beim SIGTERM - das erledigt der Kern."""
        return []
