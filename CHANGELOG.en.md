## [1.0] - 2026-12-12

### Added
- **PolyPanel 1.0** — first stable milestone of the multigame server manager: plain Python
  (standard library only), web UI in German/English (switchable at any time, phone-friendly),
  multiple instances in one process, MIT license.
- **31 games** (list below): from ARK: Survival Ascended/Evolved, Satisfactory, 7 Days to Die and
  Space Engineers to Palworld, Valheim, Rust, Conan Exiles and 22 more. The core (start/stop,
  updates, backups, schedules, web UI) is game-agnostic; game profiles and templates provide the
  game-specific parts (launch line, config files, control channel).
- **SteamCMD integration**: automatic install and update, client self-repair on "Missing
  configuration", Steam login for locked depots — the password is not stored, only the session
  token. Windows servers start via Wine + Xvfb; Wine, Xvfb and a C compiler are installed
  automatically when missing.
- **Instance management**: start, stop, restart and delete run as background jobs with progress;
  live log, RCON/server console, config editor (INI values as form or raw, with validation and
  backup), mod management with Workshop/CurseForge search, SFTP access per instance.
- **Player management**: player list with kick, ban, whitelist and item distribution; separate
  window for banned players with an honest note about ARK's RCON limits.
- **Schedules and monitoring**: start/stop/restart/update/backup times; supervisor with lock file
  (exactly one process); crash detection with automatic restart; Discord notifications.
- **Backups and snapshots**: scheduled backups, `.trash` protection against accidental deletion,
  restore from the panel.
- **Self-update**: update from GitHub with rollback via `git archive`; error report button in the
  panel (webhook, with version/instance/log excerpt, passwords removed).

### Games (31)
ARK: Survival Ascended · ARK: Survival Evolved · Satisfactory · Space Engineers · 7 Days to Die ·
StarRupture · Empyrion: Galactic Survival · Euro Truck Simulator 2 · Palworld · Project Zomboid ·
Valheim · Core Keeper · Unturned · Avorion · Rust · Conan Exiles · Abiotic Factor · Alien Swarm ·
ASKA · Bellwright · DayZ · Enshrouded · FOUNDRY · Garry's Mod · Motor Town: Behind The Wheel ·
Nightingale · SCUM · Sons of the Forest · Soulmask · The Forest · V Rising