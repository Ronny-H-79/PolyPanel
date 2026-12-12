## [0.114] - 2026-12-12

### Added
- **Single supervisor**: `supervise` takes a lock (`~/.config/polypanel/supervisor.lock`). A second process
  exits with "Supervisor laeuft bereits" instead of supervising the same instances twice and running
  schedule tasks twice.

## [0.113] - 2026-12-12

### Changed
- **The schedule honours "wanted off"**: `start` tasks no longer bring up an instance that was stopped
  from the panel (marker `<instance>.stopped`) - log line "uebersprungen: manuell gestoppt".
  Scheduled `restart` tasks are not even armed for such instances.

## [0.112] - 2026-12-11

### Changed
- **Scheduled updates keep stopped instances stopped**: if an instance was not running before its
  update, it is updated but not started, and that day's fallback start tasks are skipped for it.
  Previously the schedule started every due instance, even ones that were intentionally offline.
  The supervisor log now reports "aktualisiert, bleibt aus (war vorher aus)" or
  "uebersprungen: war beim Update aus".

## [0.111] - 2026-12-10

### Fixed
- **Backup folder grew without bound**: `prune()` moves old backups to `.trash/` and nothing ever
  deleted them (132 GB on the ARK host on 2026-12-11). `_trash_purge()` now keeps the two newest
  entries and deletes anything older than three days, on every prune run.

## [0.110] - 2026-12-10

### Fixed
- "UPDATING" remained after an aborted update (process gone, lock file left behind). Now
  `runner.update_laeuft()` checks the PID stored in the lock; if the process is gone the file is
  removed and a "ABBRUCH ... war nicht mehr da" line is added to the history.

## [0.109] - 2026-12-10

### Changed
- The "follow" checkbox now sits left next to its label instead of in the middle of the row.

## [0.108] - 2026-12-10

### Added
- The SteamCMD output **follows along**: a new "follow" checkbox jumps to the end automatically
  as long as you do not scroll up yourself (then it switches off so you can read).

## [0.107] - 2026-12-10

### Added
- The update history is now **live**: every 3 s (only while the tab is visible), status line
  "Update laeuft" while it runs, SteamCMD output streamed along, "Update beendet" stays 30 s.

### Fixed
- "UPDATING" stuck although nothing ran. The source is now the file `<instance>/.update.lock`
  (created by `runner.update()`, removed in its finally) instead of a process flag - correct for
  scheduled and command-line updates too.

## [0.106] - 2026-12-10

### Fixed
- The update history stayed empty because the two JS lines contained a real line break instead of
  the escape sequence (`join('` + break + `')`) - a syntax error that killed the whole script
  block. Now `join(String.fromCharCode(10))`, no escapes. Verified in the browser: history and
  SteamCMD output are filled.

## [0.105] - 2026-12-10

### Fixed
- The update history stayed empty ("…") in the overview because filling it depended on the page's
  script block. A small self-contained script directly at the section now fills both fields
  (history + last SteamCMD output), independent of the rest of the page.

## [0.104] - 2026-12-10

### Changed
- The **update history** now lives in the instance **overview** (above the server log) instead of
  under Management: history lines on top, the last SteamCMD output collapsible below. Loads when
  the instance page opens.

## [0.103] - 2026-12-10

### Added
- **Update history** in the Management tab: one line per update with timestamp, build before,
  result (rc) and build after - marked "(neu)" when the build changed. Below it the full output of
  the last SteamCMD run.
- The history lives in `<instance>/.update-history.log` (last 400 lines), written by
  `runner.update()`; scheduled updates use the same code and show up too.
- New endpoint `/api/update/history`.

### Why
- Before, the update text was only visible during the run (`/api/update/progress`); the next run
  overwrote it. Now it stays traceable when what was installed.

## [0.102] - 2026-12-10

### Fixed
- "Stop all" ended up as a branch inside `_post_server` but belongs as its own method
  `_post_stop_all` referenced by the route table - found by `test_jede_route_hat_eine_methode`.
  Now a separate method, tests green again (30/30).

## [0.101] - 2026-12-10

### Added
- Bar **centred between panels and instance cards** with a counter ("2 running of 3") and a
  **"Stop all"** button - same as in AscendedPanel. Stops one after another including saving,
  asks for confirmation, reloads afterwards.
- New endpoint `/api/stop-all`.

## [0.100] - 2026-12-10

### Fixed
- The note pointed to the wrong place for the Steam login. It lives in the **Management** tab
  (Instance → Management → Steam login), not under Settings.

## [0.99] - 2026-12-10

### Changed
- The note panel is now correct for **every** game: size, ports and RAM come from a table
  (`hints.py`) instead of seven hard-coded games. Before, the ARK values stayed when switching
  the selection for newer games.
- Sizes are **measured** where possible (ETS2 1.3 GB, Palworld 4.6 GB, Zomboid 6.8 GB,
  Valheim 2 GB, Core Keeper 570 MB, Unturned 1.9 GB, Avorion 185 MB, Rust 5.3 GB, Conan 4.3 GB,
  V Rising 2.0 GB, Garry's Mod 6.5 GB, Sons of the Forest 3.3 GB, Soulmask 5.4 GB,
  Nightingale 11 GB, ASKA 1.2 GB). The seven games that need a Steam login say so.
- Ports are derived from the game profile (control channel only if the game really has one).
- The "new instance" selection now refreshes the note when switched.

## [0.98] - 2026-12-10

### Added
- The **note** panel (top right) now explains the Steam login: games marked
  "· Steam-Anmeldung" live in depots that SteamCMD only delivers to an account; sign in under
  Instance → Settings → Steam login, the password is not stored. Below it shows the current
  status ("not signed in" or "signed in as <account>").

## [0.97] - 2026-12-10

### Changed
- In narrow cards (six instances side by side) the action bar now shows icons only - labels were
  cut off to "ENTFE…" and "RESTA…" before. From 430 px card width the labels come back. Tooltips
  stay in both cases.

## [0.96] - 2026-12-10

### Fixed
- Action bar at the bottom of the instance cards: the three colour groups (red/blue/green) were
  allowed to wrap, so the green group (START/RESTART) slipped below the bar and the card looked
  crooked. Now a grid with three equally wide groups in one row; labels are truncated instead of
  breaking the row.

## [0.95] - 2026-12-10

### Added
- **13 Windows games as templates**, taken from the AMP catalogue (real dedicated-server IDs,
  executable, ports, arguments): V Rising, Enshrouded, DayZ, Garry's Mod, Sons of the Forest,
  SCUM, The Forest, Soulmask, Nightingale, ASKA, Abiotic Factor, Bellwright, FOUNDRY.
  All marked `(ungeprueft)` - none of them has been started on this host yet.
- Templates may carry `"login": true`; the game list then shows **"· Steam-Anmeldung"**.

### Measured (anonymous SteamCMD download, 90 s per app)
- Content arrives: V Rising 2.0 GB · Garry's Mod 6.5 GB · Sons of the Forest 3.3 GB ·
  Soulmask 5.4 GB · Nightingale 11 GB · ASKA 1.2 GB
- Only Steamworks redistributables (login required): Enshrouded, DayZ, SCUM, The Forest,
  Abiotic Factor, Bellwright, FOUNDRY - those seven are marked "Steam-Anmeldung".

## [0.94] - 2026-12-10

### Added
- **Steam login** in the panel (Settings → "Steam login"): enter username, password and optional
  Steam Guard code, press "Sign in". SteamCMD receives the input through a PTY and stores a
  session token in `~/Steam/config/config.vdf`.
- As long as a token is valid, PolyPanel installs with `+login <user>` instead of
  `+login anonymous` - that opens dedicated servers whose depots are blocked anonymously
  (Enshrouded and friends).
- New endpoints `/api/steam` (status) and `/api/steam-login` (sign in).

### Security
- The password is **not** stored; `settings.json` only keeps the username (mode 600). The login
  output is not returned to the UI, only success/reason and the account name.

## [0.93] - 2026-12-10

### Changed
- Removed the **Enshrouded** example template after the test was conclusive: anonymous SteamCMD
  downloads only 107 MB (Steamworks redistributables); the actual server content sits in a depot
  that requires a Steam account owning the game. So it cannot be installed on this host, and a
  dead catalogue entry in the game list would be misleading.

### Note
- The template mechanism itself stays (see `templates/README.md`); Enshrouded was a good test
  case but not a deliverable.

## [0.92] - 2026-12-10

### Added
- **Game templates from JSON**: a game can now be added without Python code. The template
  describes app ID, executable (native or Wine), arguments with placeholders, ports, readiness
  (port/log/RCON) and config files (`ini`, `json`, `text`). Locations: `polypanel/templates/`
  (shipped) and `~/.config/polypanel/templates/` (your own, wins).
- Entry **Enshrouded** as first example - deliberately `"verified": false`, so the panel shows
  **"Enshrouded (ungeprueft)"**. That keeps tested profiles and catalogue entries apart.
- `templates/README.md` documents every field and placeholder.

### Changed
- JSON configs are written with proper types (numbers as numbers, `true`/`false` as booleans).

## [0.91] - 2026-12-10

### Fixed
- RCON responses are now accepted even if the server returns a different packet ID (Conan uses
  0/1 instead of the request ID). Before, commands came back empty although the login had
  succeeded. The echo of the command itself is filtered out.

## [0.90] - 2026-12-10

### Added
- Game profile **Conan Exiles** (Steam app 443030): `ConanSandboxServer.sh -log -Port
  -QueryPort`, default port 7781 because 7777 is taken. The profile writes RCON into `Game.ini`
  (`[RconPlugin] RconEnabled/RconPort/RconPassword`) and name/passwords/player count into
  `ServerSettings.ini`.

### Fixed
- RCON login now also recognises Conan's variant: the server replies `"Authenticated."` (type 2)
  instead of an empty confirmation, and `-1 "Authentication failed."` for a wrong password. The
  client checks ID **and** text, so Rust, Project Zomboid and Conan all work with the same code.

## [0.89] - 2026-12-10

### Added
- Game profile **Rust** (Steam app 258550): `RustDedicated` with `+server.hostname`,
  `+server.port`, `+server.queryport`, `+rcon.port`, `+rcon.password`, `+server.identity`,
  `+server.maxplayers` and `+server.worldsize`; RCON in classic TCP mode (`+rcon.web 0`).
  World and config live in `server/<identity>/`. Verified: login works, `playerlist` answers `[]`.

### Fixed
- The RCON client now accepts the login even when the server replies with packet type 0 instead
  of 2 (Rust does this, Project Zomboid as well). The packet ID decides: `-1` = wrong password,
  own ID = accepted. Before, the panel reported "keine Auth-Antwort" for Rust.

## [0.88] - 2026-12-10

### Added
- Game profile **Unturned** (headless, Steam app 1110390): starts with `-Name`, `-Port`,
  `-Players` and `+InternetServer/<serverId>` (without that switch the server does not start at
  all). Data in `Servers/<serverId>/`, query port = port, game port = port+1. No RCON.
- Game profile **Avorion** (Steam app 565060): `bin/AvorionServer` with `--galaxy-name`,
  `--server-name`, `--port`, `--query-port`, `--datapath` and `--max-players`, plus
  `LD_LIBRARY_PATH=./linux64`. Galaxy/save in `galaxies/<galaxy>/`. No RCON, admin rights via
  Steam ID.

## [0.87] - 2026-12-10

### Changed
- Tighter card grid: 280 px minimum width, gap and inner padding of the card list reduced to
  12 px. Six instances fit side by side on 1920 px (~300 px each), four from 1366 px, one on
  phones.

## [0.86] - 2026-12-10

### Changed
- Instance cards are all the same width again: running servers no longer span a second grid
  column. On 1920 px six cards fit side by side (~300 px each), the notice stays top right.

## [0.85] - 2026-12-10

### Changed
- Dashboard view restored to the state from three weeks ago: panels sit side by side as grid cells
  again (`auto-fit`, min. 340 px), so the notice is back in the top-right corner instead of
  spanning the full width below. Cards use `auto-fill` with a 300 px minimum again, running
  servers span two columns from 900 px, stopped ones a single column. Font sizes are fixed again
  (title 14 px, meta 11.5 px) instead of `clamp`.

## [0.84] - 2026-12-10

### Changed
- Card grid uses `auto-fit` instead of `auto-fill`: empty tracks collapse, so with few instances
  the cards get wider and fill the row (three instances on 1920 px: about 600 px instead of
  363 px), while many instances keep the 360 px minimum. Capped at 760 px so a single instance
  does not span the whole page.

## [0.83] - 2026-12-10

### Changed
- The card grid now follows content and window width: cards are at least 360 px wide and grow
  with the available space (`minmax(360px,1fr)`) instead of being pinned to two 180 px columns.
  Name, game and player count stay on one line and no longer wrap on long server names.
- Card font sizes scale with width (`clamp`): title 13-17 px, meta line 11-13 px, keeping the
  ratio stable on narrow and wide windows.

## [0.82] - 2026-12-10

### Added
- Game profile **Valheim** (dedicated server, Steam app 896660): native Unity binary with
  `-nographics -batchmode`, name, port, world and password (min. 5 chars). No RCON - the server
  counts as ready when the log says "Game server connected" or the neighbouring port 2457 is
  bound. Reached after ~60 s in testing.
- Game profile **Core Keeper** (Steam app 1963720): Unity server, started through `xvfb-run`
  (as the shipped `_launch.sh` does), arguments taken from the included `ARGUMENTS.txt`
  (`-worldname`, `-world`, `-datapath`, `-port`, `-maxplayers`). With `-port` it accepts direct
  connections instead of Steam relay only; the game ID is written to `GameID.txt`.

### Fixed
- Both servers needed `~/.steam/sdk64/steamclient.so`; without it the Steam init failed silently
  (Valheim exited, Core Keeper reported "InitGameServer returned false"). The profile now copies
  the file there after installation - verified by "Game server connected" and
  "Listening on ip:0.0.0.0:<port>" afterwards.

## [0.81] - 2026-12-10

### Added
- Game profile **Project Zomboid** (dedicated server, Steam app 380870). Starts via
  `bash start-server.sh` with `-servername`, its own `-cachedir` (otherwise instances share
  `~/.local/share/Zomboid`) plus port and UDP port, so settings and saves stay inside
  `<instance>/zomboid/`. Control via Source RCON (port 27015): `save`, `quit` and `players`
  verified. First start takes ~105 s until the map is loaded - until then the card shows
  "starting", only afterwards RCON is reachable.

## [0.80] - 2026-12-10

### Added
- Game profile **Palworld** (dedicated server, Steam app 2394010), native Linux binary
  `Pal/Binaries/Linux/PalServer-Linux-Shipping`. Launch line with port, player count and the
  performance switches (`-useperfthreads -NoAsyncLoadingThread -UseMultithreadForDS`).
  Settings are written to `Pal/Saved/Config/LinuxServer/PalWorldSettings.ini`, generated from the
  shipped template so all other game defaults stay untouched. Control via Source RCON on port
  25575 (verified: `Info` answers, `ShowPlayers` available).

## [0.79] - 2026-12-10

### Added
- Game profile **Euro Truck Simulator 2** (dedicated server, Steam app 1948160). The panel installs
  the server via SteamCMD; start command is `bin/linux_x64/eurotrucks2_server -server` with
  `LD_LIBRARY_PATH=./linux64`. No RCON - status comes from the UDP port (27015), no commands.
  Map, DLCs and mods come from the game: run `export_server_packages` in the ETS2 client and put
  `server_packages.sii`/`.dat` into the instance folder; if they are missing the panel says so in
  the start log instead of the server's cryptic abort.

## [0.78] - 2026-12-09

### Fixed
- File list: the action icons (download, full view, rename, delete) were stacked in a narrow column
  instead of sitting in one row. The cell was both a table cell and a wrapping flex container; the
  icons now live in their own group (`.fakt-icons`, `inline-flex`, no wrapping) and the cell stays
  right-aligned.

## [0.77] - 2026-12-08

### Fixed
- Cards showed "Starting" although the server had been up for hours: readiness was re-read from the
  last 64 KB of the log on every status call, and the "has successfully started" marker had long
  scrolled out of that window. The panel now remembers the detected readiness together with the PID
  (a new PID means a restart, so it checks again); a process running for more than five minutes also
  counts as ready. The marker is removed on stop.

## [0.76] - 2026-12-08

### Changed
- Dashboard: the column grid is 180 px instead of 240 px, so instance cards and the panels above
  them are about 374 px wide (previously 494 px). Five cards fit side by side at 1920 px, cards and
  top panels keep the same width.

## [0.75] - 2026-12-07

- Action buttons now carry text labels: STOP, DELETE, MENU, UPDATE, API, START, RESTART (and
  INSTALL for new instances). They used to be icons only, so their meaning had to be guessed; the
  colour grouping (red/blue/green) is unchanged.
- Mobile: the three colour groups stack as full-width rows, buttons are 52 px high and the label is
  11 px instead of 8.5 px. On narrow cards the bar wraps instead of overflowing.

## [0.74] - 2026-11-26

- Line numbers now form a column to the left of the text. The first attempt rendered them as a row of
  digits above the file because the CSS block was not loaded on the instance page; the dimensions are
  now set inline on the elements, so they apply on every page.

## [0.73] - 2026-11-26

- Line numbers in the file view: on the left margin, following scroll and typing. Applies to the
  editor in the instance tab and to the full-screen view. Line wrapping is off there so numbers and
  lines stay exactly aligned.

## [0.72] - 2026-11-25

- The AsaApi state endpoint now reports the fallback switch for non-ARK games too; otherwise the
  new checkbox stayed empty.

## [0.71] - 2026-11-25

- New switch under Mods: start the server without AsaApi when the loader does not match after an
  ARK update. The server stays reachable; quests, starter kit and kill counting are missing in game.
  Switch it back once the loader works again.

## [0.70] - 2026-11-25

- Every delete now asks first: file, mod, mod files, snapshot, backup and whitelist entry. The texts
  exist in both languages; they used to be hard-coded German.

## [0.69] - 2026-11-24

- File editor: long lines are no longer wrapped but scroll sideways.

## [0.68] - 2026-11-24

- Footer on the dashboard too. Version, licence link, PayPal and Discord only appeared on the
  instance page, the template did not know the placeholder.

## [0.67] - 2026-11-24

- Tests instead of "works on my machine". 27 checks using the standard library (`tests/`): ini
  handling (duplicate keys, comments, CRLF, idempotence), mod order and pinning, update decision
  (never offer a downgrade), route-table completeness, and a smoke test that starts the web server
  in a temporary directory and exercises login, core routes and instance management.
- **GitHub Actions** (`.github/workflows/ci.yml`): on every push and pull request, Python 3.10, 3.12
  and 3.13 - style check, text check, tests.
- **`ruff` clean** with configuration in `pyproject.toml`; real bugs it found are fixed: duplicated
  translation keys (the second entry silently overrode the first), unused assignments, missing
  `raise … from`, ambiguous variable names.
- The POST handler is split up. Instead of one 559-line chain there are now 22 methods per topic
  (mods, files, backups, schedule …) and a `_POST_ROUTES` table. Behaviour unchanged: 31 requests
  were compared against the previous version, no difference.
- `CONTRIBUTING.md` covers the test run, change rules and bug reports.

## [0.66] - 2026-11-24

- Free licence: MIT. The project was "all rights reserved" until now. From here on anyone may
  use, modify, redistribute and also sell it - the only condition is that the copyright notice and
  the warranty disclaimer stay. `LICENSE` holds the full text, README and docs are updated, the
  footer shows "MIT licence".

## [0.65] - 2026-11-24

- The mobile rules were missing on the instance page. The instance template had its own
  `<style>` element without the mobile block, so the file list stayed wide and the boxes small
  there. The rules are now appended there too.

## [0.64] - 2026-11-24

- File list on phones without sideways scrolling. Each row is a small block now: filename top
  left, size top right, date bottom left, the four action boxes bottom right. Instead of panning a
  520 px table, everything fits the screen width.

## [0.63] - 2026-11-24

- Action boxes are 36 × 36 px on phones. The mobile enlargement got lost while tidying up; the
  fields are large enough for a thumb again.

## [0.62] - 2026-11-24

- Stray brace in the stylesheet. Reworking the mobile rules left an extra `}` in the base
  styles; the file list lost its `overflow-x` and pushed the page to 543 px. The rule now sits in
  the mobile block and the page stays at 375 px.

## [0.61] - 2026-11-24

- The file list pushed the page wider. The 520 px minimum table width forced the whole page to
  556 px on a 390 px screen, so you had to pan sideways. Sections and cards may shrink now
  (`min-width:0`); the table scrolls inside its own box only.

## [0.60] - 2026-11-24

- Readable server log on phones. Font raised to 12 px with more line height and a taller log
  box (58 vh) so you don't have to zoom. The status badges in the header are slightly larger and
  easier to hit.

## [0.59] - 2026-11-24

- The header is a single row on phones. CPU, RAM, version, changelog, panel restart and the
  language switch sit side by side and scroll horizontally instead of stacking into four rows.
  That shrinks the header from 227 to roughly 90 pixels.

## [0.58] - 2026-11-24

- The mobile rules did not apply. The mobile block sat in the middle of the stylesheet and was
  overridden by later base rules - inputs stayed at 14 px (which makes iOS zoom in on tap) and the
  header stayed 248 px tall. The rules are now a separate block at the end of the stylesheet and
  apply reliably.

## [0.57] - 2026-11-24

- Mobile layout tidied up. Below 720 px: single column, cards and sections full width, stats in
  a 2×2 grid instead of four across, settings with the label above the field, tabs scroll
  horizontally, buttons at least 40 px tall and inputs at 16 px (so iOS does not zoom in). The
  header wraps instead of running over the edge.

## [0.56] - 2026-11-24

- The action icons in the file list are boxes now. Instead of bare little glyphs each action
  sits in its own field (30×30 px, 34×34 on phones): download outlined in green, delete in red.
  That makes them easy to hit with a finger.
- The file list scrolls horizontally on narrow screens instead of squeezing columns.

## [0.55] - 2026-11-24

- The full view sat in the wrong section. The overlay lived inside the overview tab (hidden on
  open) instead of outside the tabs, so it stayed invisible although the content loaded. It now
  sits right after `<main>` and covers the page regardless of the active tab.

## [0.54] - 2026-11-24

- Download files. Each file in the list gets its own download arrow (⬇) - a real link, so the
  browser saves it straight away instead of routing it through the editor. Name and extension are
  preserved (`Content-Disposition`).
- Direct full view. The ⤢ icon opens the file full-screen: a large editor with save, download
  and close. `Esc` closes it again. The small preview box below stays for a quick look.

- Action column in the file list. Download, full view, rename and delete now sit as their own
  icons at the right of each row instead of between filename and size.

## [0.53] - 2026-11-24

- The update badge offered a downgrade. When the local build was already newer than GitHub
  (own deploy before the push), the panel reported “update 0.52 → 0.51” - a downgrade as an
  update. Only a **higher** GitHub version counts as an update now; if the local build is ahead,
  the badge stays on “up to date”.
- A stale cache pinned the old reading. The 10-minute cache was served even when the “newer”
  version it recorded was older than the installed one. Such entries are dropped and re-checked.
- The build file is no longer shipped. `.build` was tracked in the repo and overwritten with a
  stale version  on every deploy, so the panel kept reporting “new build available” even
  though version and commit already matched. The file is now only written on update or deploy.

## [0.52] - 2026-11-24

- Action bar on the instance cards. Instead of six grey text buttons each card now carries a
  coloured pill with three groups - like a file manager: **red** stop and delete, **blue** menu,
  update, AsaApi, **green** start and restart. The icons keep the text as a tooltip, disabled
  actions stay visible (faded) instead of disappearing, and a small dot on the AsaApi icon marks a
  pending update.

## [0.51] - 2026-11-24

- Sort and pin mods. In the mods tab, active mods can be reordered with ▲/▼ or by drag & drop;
  a pin (📍) keeps a mod at the top for good (📌) - stacking mods, for instance, which have to load
  early. The order is the **load order**: it goes into `-mods=` on the command line and into
  `ActiveMods` in Game.ini. A pure reorder rewrites that single line only - the rest of Game.ini
  stays untouched byte for byte.

- Game.ini is no longer rewritten. `ark_write_ini()` used to regenerate the file through
  `configparser`, which keeps only one value per key and section and drops duplicates. In a real
  ARK file this removed 795 `EngramEntryAutoUnlocks`, 156 `ConfigOverrideItemMaxQuantity` and 99
  `OverridePlayerLevelEngramPoints` entries (1,182 lines and 121 KB became 128 lines and 18 KB), and
  values were normalised (`true` → `True`, `DifficultyOffset=4` → `1.0`). Now only individual lines
  are touched; everything else is preserved.
- The server password survives. `ark_write_ini()` forced `ServerPassword` to empty on every
  start, so a configured join password was gone after the next restart.
- Admin values in GameUserSettings.ini survive. `ServerPVE`, `DifficultyOffset`,
  `ServerCrosshair` and `ShowMapPlayerLocation` are only written when the key is missing.
- INI backups go into the `backup/` subfolder next to the INIs instead of a `.bak` file beside
  them (last 20 versions per file). The server folder no longer collects backup files.
- Line endings are preserved. Saved INIs were written with LF instead of CRLF, shrinking them by
  one byte per line.
- “Before update” backups are labelled as such instead of showing up as “older”.
## [0.50] - 2026-11-21

- Satisfactory: player section was hidden in the panel. An old CSS rule
  (`body[data-game="satisfactory"] #secPlayers{display:none}`) hid the player list entirely - the
  data arrived but was never visible. The rule is gone.
- Player list: no more dead buttons. For players without an ID (Satisfactory reports names
  only) the kick/ban/whitelist/item buttons were rendered with an empty value; they now appear
  only when an ID exists.

## [0.49] - 2026-11-21

- Satisfactory: player names now come from the server log. Since game version 1.2,
  `QueryServerState` no longer returns `playerStates` - the API only reports
  `numConnectedPlayers`. The panel therefore reads names from the running server's log
  (`LogNet: Join succeeded: <Name>`, on leaving `UNetConnection::Close ... Name: <Name>`) and
  starts at the boot marker of the latest run so old sessions are not counted. Older server
  versions exposing `playerStates` still use the API directly.

## [0.48] - 2026-11-21

- Satisfactory: player list stayed empty even with an API token. The panel always asked for
  players via `ListPlayers`, a command Satisfactory does not have (the call ended in the API's
  `insufficient_scope` error and the list stayed empty). The game-specific path now takes
  precedence: Satisfactory reads players from `QueryServerState`, every other game still uses
  RCON/Telnet.

## [0.47] - 2026-11-21

- Satisfactory: API token can be entered in the panel. Without a token the server answers
  `QueryServerState` and `RunCommand` with `insufficient_scope`, which left the player list empty
  and commands without effect. The field did not exist. Create the token in game (Server Manager
  -> Console -> `server.GenerateAPIToken`) and paste it into "API-Token"; it is stored in the
  instance.

## [0.46] - 2026-11-21

- Satisfactory: the server password can now really be changed and removed. The profile only
  wrote `ServerPassword` when a value was set - clearing it left the old value in
  `GameUserSettings.ini` and the server kept asking for it. The entry is now always written
  (empty = no password).
- Settings: cleared fields are submitted. The form only sent non-empty values, so a password
  could never be removed (message "no changes"). Empty values are now sent when the field had a
  value before; untouched empty fields are still skipped.
- Settings: password fields render as password inputs (previously a plain text field showing
  the password).

## [0.45] - 2026-11-21

- Panel UI: syntax error from 0.44 fixed. The file caption for the new live rules added an
  extra parenthesis to the panel JavaScript; the panel rendered empty because no function was
  defined. Now chained correctly and checked with `node --check`.
- Panel source: no more Python syntax warnings. Two JavaScript regexes (`\/` and `\d`)
  sat in plain strings; they are masked correctly now, the emitted code is unchanged.

## [0.44] - 2026-11-21

- 7 Days to Die: blood moon and game rules in the panel. Since game version 2.0, blood moon,
  difficulty, loot, XP, zombie speed and similar rules are no longer individual properties in
  `serverconfig.xml` - FFP packed them into `SandboxCode`. The panel therefore shows two extra
  groups, "Blood Moon" (frequency, enemy count, range, warning) and "Game rules (live)"
  (difficulty, XP, loot, airdrop, day/night length, death penalty, zombie speed, block damage,
  quest limit). Values are pushed to the running server with `setgamepref`; current values are read
  with a single `getgamepref` (cached for 15 seconds).

- 7 Days to Die: live rules survive a restart. The panel stores the values in the instance and
  re-applies them after every server start - once per server PID, so frequent status polls do not
  trigger a second run.

## [0.43] - 2026-11-21

- Files: upload progress bar. A bar above the file list tracks the percentage; the status line
  also names the file, index and percent ("uploading 12/53 (42%): Mods/…/ModInfo.xml"). Uploads now
  use XMLHttpRequest, since only that exposes real transfer progress (`fetch` cannot). The
  percentage covers the total size of the whole batch; on success the bar disappears after 2.5
  seconds, on errors it stays next to the error line.

## [0.42] - 2026-11-21

- Files: upload whole folders. New "Upload folder" button plus drag & drop onto the file list:
  folders including all subfolders are transferred recursively and keep their structure
  (`Mods/<Mod>/Config/...`). Previously only single files could be dropped into the open folder and
  subfolders had to be created by hand. Progress ("uploading 12/53") and errors show up in the Files
  tab; uploads run one by one, so the 2 GB per-file limit still applies.

## [0.41] - 2026-11-21

- The SFTP port died a few seconds after start. The service closed and rebuilt every listener
  every 30 seconds; asyncssh's `wait_closed()` can hang when no connection ever existed. After that
  the port (2225 by default) stayed closed while the unit kept running, so clients got
  "Connection refused". The service now binds once and keeps the listeners; it only rebinds when
  port, user, password or chroot of an instance change (checked every 10 seconds).

## [0.40] - 2026-11-21

- 7 Days to Die: the join password is a field of its own now. `ServerPassword` was tied to
  `rcon_password` (`ALIASES`, `write_config`, core field), so saving the server password overwrote
  the RCON password and vice versa. The panel kept showing the randomly generated hex value, and a
  password that was entered was gone after the next start. It now uses `inst.server_password` (as
  Empyrion/StarRupture do) and leaves `rcon_password` untouched.

## [0.24] - 2026-11-16

- Empyrion: all config files in the "Settings" tab (80 fields): `dedicated.yaml` in full
  (ServerConfig + GameConfig, incl. reserve playfields, LogFlags, KickPlayerWithPing,
  PlayerLoginParallelCount, EnableDLC, Seed, Notes), the multiplayer block of the scenario's
  `gameoptions.yaml` (49 gameplay rules) and the admin list from `adminconfig.yaml`
  (SteamID64:level). The singleplayer block is never touched.

## [0.23] - 2026-11-15

- Empyrion: every setting in the panel. The "Settings" tab now exposes the keys from
  `dedicated.yaml` (ServerConfig and GameConfig): name, port, players, password, description,
  visibility, reserve playfields, auto restart, EAC, size class, blueprints, heartbeat, start
  timeout, telnet (on/port/password), save name, mode, scenario and save directory. Values are
  edited in place - indentation, order and comments of the template are preserved, commented-out
  passwords are not shown as set.

## [0.22] - 2026-11-15

- Empyrion now actually starts. Three profile fixes: the start file is
  `DedicatedServer/EmpyrionDedicated.exe` (the root only holds batch files and the launcher),
  Unity needs `-nographics` **together with** `-batchmode`, and `dedicated.yaml` is only edited
  inside the `ServerConfig:` block - top-level keys are rejected with "config file is updated to
  the current server version".

## [0.21] - 2026-11-15

- Empyrion: Galactic Survival game profile. Dedicated server via SteamCMD
  (app 530870, Windows binary under Wine). Configuration in `dedicated.yaml`
  (`Srv_Name`, `Srv_Port`, `Srv_MaxPlayers`, `Srv_Password`) - comments and key order of the
  template are preserved, unknown keys stay untouched. Started without graphics via
  `EmpyrionDedicated_NoGraphics.exe`, game port UDP 30000. No RCON, no mods tab.

## [0.20] - 2026-11-15

- The card shows what is happening. Previously an update in progress showed only
  "STOPPED". Now a hint line appears (⏳ UPDATING, INSTALLING, RESTARTING, STOPPING,
  DELETING, SETTING UP ASAPI), sourced from the panel's running actions.

## [0.19] - 2026-11-15

- StarRupture without a mods tab. The game has no mods; the "Mods" tab is hidden for this game
  type instead of offering an empty search.
- StarRupture installation failed with "Invalid platform". The
  `+@sSteamCmdForcePlatformType windows` switch was only set for ARK; StarRupture also ships a
  Windows-only server. The list of Windows-only games now lives in `installer.py`
  (`WINDOWS_ONLY_APPS`).

## [0.18] - 2026-11-15

- StarRupture game profile. Dedicated server via SteamCMD (app ID 3809400, Windows binary under
  Wine). Instances are created like any other: name, port (UDP 7777), player count. The start file is
  located automatically (`StarRuptureServerEOS.exe`, `StarRuptureServer.exe` or a path under
  `Binaries/Win64`), configuration is written to `DSSettings.txt` next to it (ServerName, Port,
  MaxPlayers, password if set). There is no control channel - start, stop, update, backups and the
  file browser work, RCON/console and player list do not; "ready" is detected by the bound UDP port.

## [0.17] - 2026-11-14

- No extra window when creating or installing. The panel used to open a separate window with the
  setup page for the new instance. Creating now stays on the overview (the new card appears there),
  and the installation shows its progress in the same tab.

## [0.16] - 2026-11-14

- AsaApi is part of the installation for ARK instances. After the SteamCMD run the panel sets up
  AsaApi automatically (the complete release including `config.json` and the bundled DLLs) and starts
  the instance through `AsaApiLoader.exe` from then on. The **"API"** button on the instance card
  installs or updates the API by hand at any time; it only appears when there is something to do and
  shows a version badge for a newer release. A checkbox in the "Mods" tab turns the API and its
  plugins off again. Other games are unaffected - neither the button nor the checkbox appears there.
- Firewall comes along. On start the panel adds the instance's game port (UDP) to `ufw`, and
  removes those rules when the instance is deleted. Without them the server runs but cannot be
  reached from outside. For `ufw` the installer creates a tightly scoped `sudo` rule (only
  `/usr/sbin/ufw`); if it is missing, the server still starts and the panel log names the reason.
- **Paste mod IDs directly** (ARK). The "Mods" tab has a field for mod IDs (comma, semicolon or space
  as separator). It shows the active list and replaces it on save.

- Metrics count every process of the instance. Previously only the starter PID and its direct
  children were measured; under Wine/Proton and with the API loader the actual server process is not
  attached to them, so CPU and RAM showed up as 0. All processes of the instance are now found via
  their command line and summed up.
- SessionName and MaxPlayers survive (ARK): values changed in `GameUserSettings.ini` are carried
  back into the instance instead of being overwritten on the next start.
- The section in `Game.ini` is recognised regardless of its capitalisation, so no second `ActiveMods`
  line is created.

- Starting through `AsaApiLoader.exe` aborted with "LoaderFailed, Reason: UnknownLoaderResult" when
  the API release's `config.json` was missing in the Win64 directory.
- A duplicate `ActiveMods` line could make the server silently ignore configured mods on start.

## [0.15] - 2026-11-14

- File browser inside the panel. The "Files" tab of an instance shows its directory in the
  browser: open folders, upload files (several at once), download, rename, delete and create new
  folders. Everything stays inside the instance directory - paths with `..` are rejected and
  downloads are streamed. Read and edit files: clicking a name opens the content in the browser
  (text up to 2 MB, binary files rejected), "Save" writes it back and keeps a `.bak` copy first.
- Per-instance SFTP access. Each instance card can switch SFTP on and off; access is confined to
  the instance directory (chroot), user and password are generated per instance, and the port comes
  from `sftp_base_port + running number` (default 2225). "New password" immediately creates one and
  copies it to the clipboard.
- The SFTP service runs as its own systemd unit `polypanel-sftp` (user or system service, following
  how the panel itself is installed) and re-reads ports/passwords every 30 seconds. It is independent
  of the instance runtime state: uploading works while the server is stopped.

- Token stays the same. The web token is generated on the very first start only and is read from
  `~/.config/polypanel/token` afterwards - restarts, updates and self-updates do not change it, so old
  links keep working. A new token is only created when that file is deleted.
- The instance JSON gained `sftp_enabled`, `sftp_user`, `sftp_password`, `sftp_port`; the address
  `sftp://user@host:port` is shown on the card and works with FileZilla (SFTP, not FTP).

### Requirement
- `asyncssh` (e.g. `apt install python3-asyncssh`). Without it the panel keeps working unchanged and
  only the SFTP service reports the missing module in the panel log.

## [0.14] - 2026-11-13

- Map and RCON now appear on every instance card. The card line only showed the map name for ASA
  instances - ARK: Survival Evolved, Satisfactory, 7D2D and Space Engineers dropped map and RCON port.
  Now for all: `<map> · <game> · Port <n> · RCON <n>`, empty parts are left out.

## [0.13] - 2026-11-13

### New
- Download speed in the install window. Alongside step and percentage the current rate in MB/s is
  shown - computed from the byte counters in the steamcmd lines and smoothed so the number does not
  jump around.

## [0.12] - 2026-11-13

- Instances no longer start by themselves after installation. The supervisor was enabled right
  after the install; as a freshly installed server never ran, it read "process gone" as a crash and
  started it immediately. The instance is now marked as "stopped" (`runner.mark_stopped`) before the
  service starts - starting only happens via "Start" in the panel. The marker is cleared on start, so
  crash detection works as before, and an instance that was never started also stays off after a
  system boot.

## [0.11] - 2026-11-13

### Overview
Rough summary of what the panels contain.

- Two panels, one base: AscendedPanel for ARK: Survival Ascended, PolyPanel for ASA, ASE,
  Satisfactory, 7 Days to Die and Space Engineers. Browser UI, service on the server.
- **Dashboard:** instance cards with status, map, ports, build, CPU/RAM, players and uptime; start,
  restart, update, stop and delete right on the card, buttons locked by state (while stopping only
  the menu stays available, and so on).
- Instance page: live log, config editor with backup and validation (INI values as a form or
  raw), mod management with CurseForge search and update check, backups, snapshots, schedule and an
  RCON console with one-click commands.
- **Players:** list with kick, ban, whitelist and giving items - catalogue with search and a
  quantity window; the required player id (ARKID) is read from the `.arkprofile` files because ARK
  only exposes the EOS id over RCON.
- **Bans:** its own "banned players" window with per-row unban and an honest note on why ARK does
  not hand out its ban list over RCON.
- **Operation:** crash detection with automatic restart, Discord notifications, German/English
  switchable at any time, several instances in one process.
- Bug reports: button in the panel, report goes to the operator (webhook, console-only) with
  version, instance, system and log excerpt, passwords stripped.

- Space Engineers no longer starts in Experimental mode. At startup SE checks CPU cores, clock
  and RAM (`ProcessorCount >= 3`, `CPUFrequency >= 3.2 GHz`, at least 6 GB RAM) and otherwise forces
  Experimental - players are rejected until they enable Experimental in their game options. SE reads
  the clock via WMI, which Wine feeds from `/proc/cpuinfo`, and VMs report e.g. 2095 MHz there.
  PolyPanel now builds a small LD_PRELOAD shim at start time
  (`~/.local/share/polypanel/se-cpufix/fakecpu.so`) that reports 3.6 GHz to Wine; the server log then
  shows `Experimental mode: No`. Requires a C compiler (`build-essential`/`gcc`) - if it is missing,
  nothing changes and the start log says so.
- Experimental-mode popup removed. Now that the server passes the hardware check, the "server is
  running in experimental mode" window (and the warning bar in the settings tab) only got in the way -
  it covered the whole page and swallowed clicks. Both are gone, together with `/api/experimental` and
  the related language keys; the `ExperimentalMode` field still shows "effective: on/off" from the
  server log in case SE flips it by itself.
- "Install" shows the progress again. If the remembered tab was "Settings", it covered the install
  panel - the click looked like it landed in the settings while the install ran correctly in the
  background. During a running install the instance page now switches to "Overview" by itself, with
  progress bar and log.
- A fresh install now really starts without Experimental. The template shipped
  `PhysicsIterations 1` and `BlockLimitsEnabled NONE`, and new instances added `MaxPlayers 20` - three
  deviations from the vanilla set, which is exactly why SE forces Experimental on its own
  (`Experimental mode reason: MaxPlayers, PhysicsIterations, BlockLimitsEnabled`). Template and
  instance default are now vanilla: physics 8, block limits GLOBALLY, 16 players; that more than 16
  players forces Experimental is stated as a hint on the field.
- Deleting no longer blocks the UI. Stopping (SE saves for up to 90 s) and removing several GB now
  run as a background job; the card shows "stopping the server …", then "deleting server files …" and
  finally the freed size. Every delete is also logged with timestamp and freed MB in `panel.log`.
- Wine is installed without asking: like Xvfb and `gcc`. The "install Wine?" question was answered
  with "no" in practice, and afterwards no Windows game started.
