"""Steam-Anmeldung fuer SteamCMD (wie in AMP: einmal anmelden, dann installieren).

Warum: Manche Dedicated Server (z. B. Enshrouded) liegen in Depots, die anonym nicht
abrufbar sind - SteamCMD verlangt einen Account, dem das Spiel gehoert.

Ablauf:
1. `steam_login(benutzer, passwort, guard)` startet SteamCMD in einem PTY und
   beantwortet die Abfragen (Passwort, Steam-Guard-Code) im Klartext-Dialog.
2. SteamCMD legt danach einen Sitzungs-Token in `~/Steam/config/config.vdf` ab.
3. Installationen laufen mit `+login <benutzer>` statt `+login anonymous`, solange
   dieser Token gueltig ist.

Das Passwort wird **nicht** gespeichert - nur der Benutzername (settings.json) und der
Token von SteamCMD selbst.
"""
from __future__ import annotations

import json
import os
import pty
import re
import select
import subprocess
import time

from .paths import SETTINGS_PATH

STEAM_CONFIG = os.path.expanduser("~/Steam/config/config.vdf")
MAX_WARTEZEIT = 180.0


# ------------------------------------------------------------------ Einstellungen
def einstellungen() -> dict:
    try:
        with open(SETTINGS_PATH, encoding="utf-8") as fh:
            daten = json.load(fh)
        return daten if isinstance(daten, dict) else {}
    except (OSError, ValueError):
        return {}


def benutzer() -> str:
    """Eingetragener Steam-Benutzername ('' = anonymous)."""
    return str(einstellungen().get("steam_user", "") or "").strip()


def setze_benutzer(name: str) -> None:
    daten = einstellungen()
    name = (name or "").strip()
    if name:
        daten["steam_user"] = name
    else:
        daten.pop("steam_user", None)
    os.makedirs(os.path.dirname(SETTINGS_PATH), exist_ok=True)
    tmp = SETTINGS_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(daten, fh, ensure_ascii=False, indent=2)
    os.chmod(tmp, 0o600)
    os.replace(tmp, SETTINGS_PATH)


def angemeldet() -> str:
    """Welcher Account hat einen gueltigen SteamCMD-Token? ('' = keiner)"""
    try:
        with open(STEAM_CONFIG, encoding="utf-8", errors="ignore") as fh:
            text = fh.read()
    except OSError:
        return ""
    block = re.search(r'"Accounts"\s*\{(.*?)\n\s*\}', text, re.S)
    if not block:
        return ""
    treffer = re.search(r'"([^"]+)"\s*\{\s*\n\s*"SteamID"', block.group(1))
    return treffer.group(1) if treffer else ""


def login_argumente() -> list[str]:
    """`+login <benutzer>` wenn ein Token existiert, sonst `+login anonymous`."""
    konto = angemeldet()
    return ["+login", konto or "anonymous"]


# ---------------------------------------------------------------------- Anmeldung
def _lies(fd: int, sammler: list[str], bis: float) -> str:
    """Vom PTY lesen, bis eine Zeile kommt (oder Zeit abgelaufen)."""
    puffer = ""
    while time.time() < bis:
        bereit, _, _ = select.select([fd], [], [], 0.5)
        if not bereit:
            continue
        try:
            roh = os.read(fd, 4096)
        except OSError:
            break
        if not roh:
            break
        puffer += roh.decode("utf-8", "replace")
        sammler.append(roh.decode("utf-8", "replace"))
    return puffer


def steam_login(benutzer_name: str, passwort: str, guard: str = "", log=None) -> dict:
    """Einmalige Anmeldung bei SteamCMD; gibt {"ok": bool, "ausgabe": str} zurueck."""
    from .installer import ensure_steamcmd

    melden = log or (lambda _t: None)
    if not benutzer_name or not passwort:
        return {"ok": False, "ausgabe": "Benutzername und Passwort sind erforderlich"}
    cmd = ensure_steamcmd(log=melden)
    argv = [cmd, "+login", benutzer_name, passwort]
    if guard:
        argv.append(guard)
    argv.append("+quit")

    haupt, neben = pty.openpty()
    sammler: list[str] = []
    prozess = subprocess.Popen(argv, stdin=neben, stdout=neben, stderr=neben,
                               close_fds=True, text=False)
    os.close(neben)
    ende = time.time() + MAX_WARTEZEIT
    gesendet_guard = bool(guard)
    try:
        while prozess.poll() is None and time.time() < ende:
            stueck = _lies(haupt, sammler, min(ende, time.time() + 3))
            if not stueck:
                continue
            text = stueck.lower()
            melden(stueck.strip()[-200:])
            if "steam guard" in text and not gesendet_guard:
                if not guard:
                    prozess.terminate()
                    return {"ok": False, "ausgabe": "\n".join(sammler)[-1500:],
                            "grund": "Steam-Guard-Code erforderlich"}
                os.write(haupt, (guard + "\n").encode())
                gesendet_guard = True
            elif "two-factor" in text or "two factor" in text:
                if not guard:
                    prozess.terminate()
                    return {"ok": False, "ausgabe": "\n".join(sammler)[-1500:],
                            "grund": "Zwei-Faktor-Code erforderlich"}
    finally:
        try:
            prozess.wait(timeout=20)
        except subprocess.TimeoutExpired:
            prozess.kill()
        os.close(haupt)

    ausgabe = "".join(sammler)
    erfolg = ("logged in ok" in ausgabe.lower()
              or "waiting for user info...ok" in ausgabe.lower()) and angemeldet() != ""
    if erfolg:
        setze_benutzer(benutzer_name)
        return {"ok": True, "ausgabe": ausgabe[-1500:], "konto": angemeldet()}
    grund = "Anmeldung fehlgeschlagen"
    if "invalid password" in ausgabe.lower():
        grund = "Passwort falsch"
    elif "rate limit" in ausgabe.lower():
        grund = "Steam drosselt - spaeter erneut versuchen"
    return {"ok": False, "ausgabe": ausgabe[-1500:], "grund": grund}
