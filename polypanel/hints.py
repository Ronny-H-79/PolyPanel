"""Kurzinfos fuer den Hinweis-Kasten (Groesse, Ports, RAM) je Spiel.

Die Ports kommen aus dem jeweiligen Profil, damit sie nicht auseinanderlaufen; Groesse
und RAM stehen hier als gemessene bzw. geschaetzte Werte. Gemessene Groessen stammen aus
echten SteamCMD-Installationen auf vps62 (Dezember 2026).
"""
from __future__ import annotations

from . import games

# (Groesse, RAM) - Groesse "gemessen" wo wir sie wirklich installiert haben
DATEN: dict[str, tuple[str, str]] = {
    "ark": ("~50 GB ueber SteamCMD (Windows-Binary, Wine)", "8-16 GB (ohne Mods)"),
    "arkse": ("~20 GB ueber SteamCMD (Linux)", "6-10 GB (ohne Mods)"),
    "satisfactory": ("~12 GB ueber SteamCMD (Linux)", "6-12 GB (ohne Mods)"),
    "7d2d": ("~18 GB ueber SteamCMD (Linux)", "4-8 GB (ohne Mods)"),
    "spaceengineers": ("~8 GB ueber SteamCMD (Windows-Binary, Wine)", "4-8 GB (ohne Mods)"),
    "starrupture": ("~20 GB ueber SteamCMD (Windows-Binary, Wine)", "8-16 GB (ohne Mods)"),
    "empyrion": ("~8 GB ueber SteamCMD (Windows-Binary, Wine)", "8-16 GB (je Playfield mehr)"),
    "ets2": ("1,3 GB gemessen (Linux)", "2-4 GB"),
    "palworld": ("4,6 GB gemessen (Linux)", "8-16 GB"),
    "pz": ("6,8 GB gemessen (Linux, Java)", "4-8 GB"),
    "valheim": ("~2 GB gemessen (Linux)", "2-4 GB"),
    "corekeeper": ("570 MB gemessen (Linux, xvfb)", "1-2 GB"),
    "unturned": ("1,9 GB gemessen (Linux, headless)", "2-4 GB"),
    "avorion": ("185 MB gemessen (Linux)", "2-4 GB"),
    "rust": ("5,3 GB gemessen (Linux)", "8-16 GB (je Weltgroesse mehr)"),
    "conan": ("4,3 GB gemessen (Linux)", "6-10 GB"),
    "vrising": ("2,0 GB gemessen (Windows-Binary, Wine - Start haengt bisher)", "4-8 GB"),
    "garrysmod": ("6,5 GB gemessen (Windows-Binary, Wine)", "2-4 GB"),
    "alienswarm": ("unbekannt (Steam-Anmeldung noetig; anonym blockiert)", "1-2 GB (Kampagne fuer 4)"),
    "sotf": ("3,3 GB gemessen (Windows-Binary, Wine)", "8-16 GB"),
    "soulmask": ("5,4 GB gemessen (Windows-Binary, Wine)", "8-16 GB"),
    "nightingale": ("11 GB gemessen (Windows-Binary, Wine)", "8-16 GB"),
    "aska": ("1,2 GB gemessen (Windows-Binary, Wine)", "4-8 GB"),
    "enshrouded": ("nur mit Steam-Konto (anonym kommen 107 MB Redistributables)", "8-16 GB"),
    "dayz": ("nur mit Steam-Konto (anonym kein Inhalt)", "4-8 GB"),
    "scum": ("nur mit Steam-Konto (anonym 107 MB Redistributables)", "8-16 GB"),
    "theforest": ("nur mit Steam-Konto (anonym 107 MB Redistributables)", "4-8 GB"),
    "abioticfactor": ("nur mit Steam-Konto (anonym kein Inhalt)", "8-16 GB"),
    "bellwright": ("nur mit Steam-Konto (anonym 107 MB Redistributables)", "8-16 GB"),
    "foundry": ("nur mit Steam-Konto (anonym 107 MB Redistributables)", "4-8 GB"),
}


def _ports(profil) -> str:
    teile = ["Spiel %d" % profil.default_game_port]
    query = getattr(profil, "default_query_port", 0)
    if query and query != profil.default_game_port:
        teile.append("Query %d" % query)
    control = getattr(profil, "default_control_port", 0)
    if control and profil.control_kind != "none":
        art = {"source": "RCON", "telnet": "Telnet", "https": "HTTPS"}.get(profil.control_kind, "Steuerung")
        teile.append("%s %d" % (art, control))
    return " · ".join(teile)


def alle() -> dict[str, dict[str, str]]:
    """Hinweis-Daten fuer jedes vorhandene Spiel (Ports aus dem Profil)."""
    aus: dict[str, dict[str, str]] = {}
    for key, profil in games.PROFILES.items():
        groesse, ram = DATEN.get(key, ("ueber SteamCMD (Groesse unbekannt)", "unbekannt"))
        aus[key] = {"install": groesse, "ports": _ports(profil), "ram": ram}
    return aus
