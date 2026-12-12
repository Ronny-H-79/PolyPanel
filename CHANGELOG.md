## [1.0] - 2026-12-12

### Neu
- **PolyPanel 1.0** — erster stabiler Meilenstein des Multigame-Servermanagers: reines Python
  (nur Standardbibliothek), Web-UI auf Deutsch/Englisch (jederzeit umschaltbar, handyfreundlich),
  mehrere Instanzen in einem Prozess, MIT-Lizenz.
- **31 Spiele** (Liste unten): von ARK: Survival Ascended/Evolved, Satisfactory, 7 Days to Die und
  Space Engineers bis Palworld, Valheim, Rust, Conan Exiles und 22 weitere. Der Kern (Start/Stop,
  Updates, Backups, Zeitplan, Web-UI) ist spielunabhängig; Spielprofile und -vorlagen liefern die
  spielspezifischen Teile (Startzeile, Config-Dateien, Steuerkanal).
- **SteamCMD-Anbindung**: Installation und Update automatisch, Selbstreparatur des Clients bei
  „Missing configuration“, Steam-Anmeldung für gesperrte Depots — das Passwort wird nicht
  gespeichert, nur das Session-Token. Windows-Server starten ueber Wine + Xvfb; Wine, Xvfb und ein
  C-Compiler werden bei Bedarf automatisch nachinstalliert.
- **Instanz-Verwaltung**: Start, Stop, Restart und Loeschen laufen als Hintergrund-Jobs mit
  Fortschritt; Live-Log, RCON/Serverkonsole, Konfigurations-Editor (INI-Werte als Formular oder roh,
  mit Prüfung und Sicherung), Mod-Verwaltung mit Workshop-/CurseForge-Suche, SFTP-Zugang je Instanz.
- **Spielerverwaltung**: Spielerliste mit Kick, Ban, Whitelist und Gegenstaende verteilen; eigenes
  Fenster fuer gesperrte Spieler mit ehrlichem Hinweis zu ARKs RCON-Grenzen.
- **Zeitplan und Ueberwachung**: Start-/Stop-/Restart-/Update-/Backup-Zeiten; Supervisor mit
  Sperrdatei (genau ein Prozess); Absturzerkennung mit automatischem Neustart; Discord-Meldungen.
- **Backups und Snapshots**: geplante Sicherungen, `.trash`-Schutz vor versehentlichem Loeschen,
  Wiederherstellung aus dem Panel.
- **Selbst-Update**: Update von GitHub mit Rueckweg ueber `git archive`; Fehlermelde-Knopf im Panel
  (Webhook, mit Version/Instanz/Logauszug, Passwoerter entfernt).

### Spiele (31)
ARK: Survival Ascended · ARK: Survival Evolved · Satisfactory · Space Engineers · 7 Days to Die ·
StarRupture · Empyrion: Galactic Survival · Euro Truck Simulator 2 · Palworld · Project Zomboid ·
Valheim · Core Keeper · Unturned · Avorion · Rust · Conan Exiles · Abiotic Factor · Alien Swarm ·
ASKA · Bellwright · DayZ · Enshrouded · FOUNDRY · Garry's Mod · Motor Town: Behind The Wheel ·
Nightingale · SCUM · Sons of the Forest · Soulmask · The Forest · V Rising