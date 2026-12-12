"""Spielprofile: Registrierung und Auswahl."""
from __future__ import annotations

from .ark import ArkProfile
from .arkse import ArkSeProfile
from .avorion import AvorionProfile
from .base import GameProfile
from .conan import ConanProfile
from .corekeeper import CoreKeeperProfile
from .empyrion import EmpyrionProfile
from .ets2 import Ets2Profile
from .palworld import PalworldProfile
from .pz import ProjectZomboidProfile
from .rust import RustProfile
from .satisfactory import SatisfactoryProfile
from .spaceengineers import SpaceEngineersProfile
from .starrupture import StarRuptureProfile
from .sv7dtd import SevenDaysProfile
from .template import lade_vorlagen
from .unturned import UnturnedProfile
from .valheim import ValheimProfile

PROFILES: dict[str, GameProfile] = {
    p.key: p for p in (ArkProfile(), ArkSeProfile(), SatisfactoryProfile(),
                       SpaceEngineersProfile(), SevenDaysProfile(),
                       StarRuptureProfile(), EmpyrionProfile(), Ets2Profile(), PalworldProfile(), ProjectZomboidProfile(), ValheimProfile(), CoreKeeperProfile(), UnturnedProfile(), AvorionProfile(), RustProfile(), ConanProfile())
}

# Spielvorlagen aus JSON (siehe games/template.py) - ohne Python-Code erweiterbar
PROFILES.update(lade_vorlagen())

DEFAULT_GAME = "ark"


def get(key: str | None) -> GameProfile:
    """Profil zu einem Schluessel; unbekannt/leer faellt auf ARK zurueck."""
    return PROFILES.get((key or DEFAULT_GAME).strip().lower(), PROFILES[DEFAULT_GAME])


def keys() -> list[str]:
    return list(PROFILES)


def labels() -> dict[str, str]:
    return {k: p.label for k, p in PROFILES.items()}
