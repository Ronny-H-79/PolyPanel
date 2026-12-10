"""Core Keeper - Dedicated Server (Steam-App 1963720).

Unity-Server, der ohne Display nicht startet: Die mitgelieferte `_launch.sh` startet
ihn ueber `xvfb-run`, genau so macht es dieses Profil. Argumente stammen aus der
mitgelieferten `ARGUMENTS.txt` (kein Raten):

  -worldname <Name> -world <Index 0-29> -datapath <Instanz>/data -port <Port>
  -maxplayers <n> -password <max 28 Zeichen> -batchmode -logfile <Log>

Mit `-port` akzeptiert der Server direkte Verbindungen (Crossplay); ohne Port laeuft
er nur ueber das Steam-Relay. Getestet: "Listening on ip:0.0.0.0:<Port>", GameID
landet in `GameID.txt` im Installationsordner. Kein RCON - Steuerung nur ueber den
Prozess, Spielerzahl ueber die Logzeilen.
"""
from __future__ import annotations

import os

from .base import GameProfile, _tcp_open

DATEN = "data"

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


class CoreKeeperProfile(GameProfile):
    key = "corekeeper"
    label = "Core Keeper"
    server_app_id = "1963720"
    control_kind = "none"
    has_control = False
    supports_whitelist = False
    use_pty = False
    needs_display = True          # startet via xvfb-run
    default_game_port = 27019
    default_query_port = 0
    default_control_port = 0
    default_max_players = 8
    supports_mods = False
    install_note = ("Unity-Server, laeuft ueber xvfb-run (kein echter Bildschirm noetig). "
                    "Mit Port wird eine direkte Verbindung freigeschaltet, die Game-ID steht "
                    "in GameID.txt im Instanzordner. Kein RCON.")
    settings_fields = (
        ("session_name", "Weltname", "Name, den Spieler in den Netzwerkeinstellungen sehen", "text"),
        ("server_password", "Passwort", "max. 28 Zeichen, leer = zufaellig", "password"),
        ("max_players", "Max. Spieler", "Standard 8", "int"),
    )

    # ---------------------------------------------------------------- Pfade
    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "CoreKeeperServer")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst))

    def log_path(self, inst) -> str:
        return os.path.join(inst.directory, "corekeeper.log")

    def datapath(self, inst) -> str:
        return os.path.join(inst.directory, DATEN)

    def workdir(self, inst) -> str:
        return inst.directory

    # ----------------------------------------------------------------- Start
    def launch_argv(self, inst) -> list[str]:
        argv = ["xvfb-run", "-a", self.exe(inst), "-batchmode",
                "-logfile", self.log_path(inst),
                "-worldname", getattr(inst, "session_name", "") or inst.name,
                "-world", "0",
                "-datapath", self.datapath(inst),
                "-port", str(int(inst.port)),
                "-maxplayers", str(int(getattr(inst, "max_players", self.default_max_players)))]
        if getattr(inst, "server_password", ""):
            argv.extend(["-password", inst.server_password])
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    def runtime_ready(self, inst) -> bool:
        """xvfb-run muss vorhanden sein, sonst startet der Unity-Server nicht."""
        import shutil
        return shutil.which("xvfb-run") is not None

    def post_install(self, inst, log=print) -> None:
        """Steam-SDK bereitstellen (gleiche Ursache wie bei Valheim)."""
        _steam_sdk(inst, log=log)

    def write_config(self, inst) -> None:
        """Der Server legt seine ServerConfig.json selbst im Datenpfad an."""
        os.makedirs(self.datapath(inst), exist_ok=True)
        return None

    def ready(self, inst) -> bool:
        return _tcp_open("127.0.0.1", int(getattr(inst, "port", self.default_game_port)),
                         timeout=2)
