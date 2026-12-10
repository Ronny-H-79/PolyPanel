"""Euro Truck Simulator 2 - Dedicated Server (Steam-App 1948160).

Besonderheit: Der Server laesst sich nicht allein aus SteamCMD heraus starten.
Die Spielpakete (Karte, DLCs, Mods) muessen im ETS2-Client exportiert werden
(Konsole: `export_server_packages`) und als `server_packages.sii` +
`server_packages.dat` in den Instanzordner. Fehlen sie, bricht der Server mit
"Server packages file not found" ab - das faengt `launch_argv` vorher ab, damit
im Startlog eine verstaendliche Meldung steht statt eines kryptischen Abbruchs.

Kein RCON/keine API: Status ueber UDP-Port und Prozess, Befehle nicht moeglich.
"""
from __future__ import annotations

import os

from .base import ControlError, GameProfile

PAKETE = ("server_packages.sii", "server_packages.dat")


def _udp_belegt(port: int, timeout: float = 0.0) -> bool:
    """Hoert ein lokaler Prozess auf diesem UDP-Port? (kein Handshake noetig)"""
    ziel = f":{port:04X}"
    for pfad in ("/proc/net/udp", "/proc/net/udp6"):
        try:
            with open(pfad, encoding="ascii", errors="ignore") as fh:
                next(fh, None)
                for zeile in fh:
                    felder = zeile.split()
                    if len(felder) > 1 and felder[1].endswith(ziel):
                        return True
        except OSError:
            continue
    return False


class Ets2Profile(GameProfile):
    key = "ets2"
    label = "Euro Truck Simulator 2"
    server_app_id = "1948160"
    control_kind = "none"
    has_control = False
    default_game_port = 27015
    default_query_port = 27015
    default_control_port = 0
    default_max_players = 8
    supports_mods = False
    supports_whitelist = False
    use_pty = True
    install_note = ("Nach der Installation im ETS2-Client die Konsole oeffnen und "
                    "`export_server_packages` ausfuehren; die entstehenden Dateien "
                    "server_packages.sii und server_packages.dat in den Instanzordner legen. "
                    "Ohne sie startet der Server nicht (Karte/DLCs/Mods fehlen).")
    # Der Server braucht die SCS-Bibliotheken aus ./linux64
    extra_env = {"LD_LIBRARY_PATH": "{dir}/linux64"}
    # Keine Formularfelder: die Einstellungen stehen in der exportierten server_config.sii,
    # die aus dem Spiel kommt - ein Schreiben von hier aus wuerde sie ueberschreiben.
    settings_fields = ()

    def exe(self, inst) -> str:
        return os.path.join(inst.directory, "bin", "linux_x64", "eurotrucks2_server")

    def installed(self, inst) -> bool:
        return os.path.exists(self.exe(inst)) and os.path.exists(
            os.path.join(inst.directory, "base.scs"))

    def launch_argv(self, inst) -> list[str]:
        fehlend = [p for p in PAKETE
                   if not os.path.exists(os.path.join(inst.directory, p))]
        if fehlend:
            raise ControlError(
                "ETS2 braucht die exportierten Spielpakete: %s fehlt im Instanzordner. "
                "Im Spiel die Konsole oeffnen und `export_server_packages` ausfuehren, "
                "dann server_packages.sii und server_packages.dat hochladen."
                % ", ".join(fehlend))
        argv = [self.exe(inst), "-server"]
        if getattr(inst, "extra_args", ""):
            argv.extend(inst.extra_args.split())
        return argv

    def write_config(self, inst) -> None:
        """Nichts schreiben: server_config.sii kommt aus dem Spiel."""
        return None

    def ready(self, inst) -> bool:
        """UDP-Spiel: offener Port = bereit (der Prozess hoert ohne TCP-Handshake)."""
        return _udp_belegt(int(getattr(inst, "port", self.default_game_port)))
