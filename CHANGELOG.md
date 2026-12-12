## [0.114] - 2026-12-12

### Neu
- **Nur ein Supervisor**: `supervise` nimmt beim Start eine Sperre (`~/.config/polypanel/supervisor.lock`).
  Ein zweiter Prozess beendet sich mit "Supervisor laeuft bereits", statt dieselben Instanzen doppelt zu
  betreuen und Zeitplan-Aufgaben doppelt auszufuehren.

## [0.113] - 2026-12-12

### Geaendert
- **Zeitplan respektiert "gewollt aus"**: `start`-Aufgaben starten keine Instanz mehr, die ueber das
  Panel gestoppt wurde (Marker `<Instanz>.stopped`) - Log "uebersprungen: manuell gestoppt".
  Geplante `restart`-Aufgaben werden fuer solche Instanzen gar nicht erst angesetzt.

## [0.112] - 2026-12-11

### Geaendert
- **Zeitplan-Updates lassen gestoppte Karten gestoppt**: Lief eine Instanz vor dem Update nicht,
  wird sie aktualisiert, aber nicht gestartet - und die Notstart-Aufgaben des Tages greifen fuer
  sie nicht. Bisher hat der Zeitplan jede faellige Karte hochgefahren, auch wenn sie absichtlich
  aus war. Das Supervisor-Log sagt jetzt "aktualisiert, bleibt aus (war vorher aus)" bzw.
  "uebersprungen: war beim Update aus".

## [0.111] - 2026-12-10

### Behoben
- **Backup-Ordner wuchs unbegrenzt**: `prune()` verschiebt alte Backups nach `.trash/`, dort wurde
  aber nie etwas geloescht (am 11.12.2026: 132 GB auf dem ARK-Host). Jetzt begrenzt `_trash_purge()`
  den Ordner auf die zwei neuesten Eintraege und loescht alles ueber drei Tage - bei jedem Prune-Lauf.

## [0.110] - 2026-12-10

### Behoben
- "UPDATE LAEUFT" blieb nach einem abgebrochenen Update stehen (Prozess weg, Lock-Datei blieb).
  Jetzt prueft `runner.update_laeuft()` die PID aus der Lock-Datei; ist der Prozess nicht mehr da,
  wird die Datei entfernt und im Verlauf eine Zeile "ABBRUCH ... war nicht mehr da" ergaenzt.

## [0.109] - 2026-12-10

### Geaendert
- Haken "mitlaufen" sitzt jetzt links direkt neben dem Text statt mittig in der Zeile.

## [0.108] - 2026-12-10

### Neu
- Die SteamCMD-Ausgabe **scrollt mit**: neuer Haken "mitlaufen" springt automatisch ans Ende,
  solange man nicht selbst hochscrollt (dann schaltet er sich ab, damit man lesen kann).

## [0.107] - 2026-12-10

### Neu
- Der Update-Verlauf laeuft jetzt **live mit**: alle 3 s (nur bei sichtbarem Tab), Statuszeile
  "Update laeuft" waehrend des Laufs, SteamCMD-Ausgabe wird mitgestreamt, "Update beendet"
  bleibt 30 s stehen.

### Behoben
- "UPDATE LAEUFT" blieb haengen, obwohl nichts lief. Quelle ist jetzt die Datei
  `<Instanz>/.update.lock` (von `runner.update()` angelegt, im finally entfernt) statt eines
  Prozess-Flags - korrekt auch bei Updates aus Zeitplan oder Kommandozeile.

## [0.106] - 2026-12-10

### Behoben
- Der Update-Verlauf blieb weiter leer, weil in den beiden JS-Zeilen ein echter Zeilenumbruch
  statt der Escape-Folge stand (`join('` + Umbruch + `')`) - das war ein Syntaxfehler, der den
  ganzen Skriptblock lahmlegte. Jetzt `join(String.fromCharCode(10))`, ohne Escape-Zeichen.
  Im Browser geprueft: Verlauf und SteamCMD-Ausgabe werden gefuellt.

## [0.105] - 2026-12-10

### Behoben
- Der Update-Verlauf blieb in der Uebersicht leer ("…"), weil das Fuellen am Skriptblock der
  Seite haengt. Jetzt fuellt ein kleiner eigenstaendiger Skriptblock direkt an der Sektion die
  beiden Felder (Verlauf + letzte SteamCMD-Ausgabe) - unabhaengig davon, wann der Rest laedt.

## [0.104] - 2026-12-10

### Geaendert
- Der **Update-Verlauf** steht jetzt in der **Uebersicht** der Instanz (direkt ueber dem
  Server-Log), nicht mehr unter Verwaltung: Verlaufszeilen oben, die letzte SteamCMD-Ausgabe
  aufklappbar darunter. Wird beim Oeffnen der Instanz geladen.

## [0.103] - 2026-12-10

### Neu
- **Update-Verlauf** im Reiter Verwaltung: pro Update eine Zeile mit Zeitpunkt, Build vorher,
  Ergebnis (rc) und Build nachher - mit Vermerk "(neu)", wenn sich der Build geaendert hat.
  Darunter steht die letzte vollstaendige SteamCMD-Ausgabe.
- Die Historie liegt in `<Instanz>/.update-history.log` (letzte 400 Zeilen), gefuellt von
  `runner.update()`; automatische Updates laufen durch denselben Code und erscheinen ebenfalls.
- Neuer Endpunkt `/api/update/history`.

### Warum
- Bisher war der Update-Text nur waehrend des Laufs sichtbar (`/api/update/progress`), danach
  ueberschrieb ihn der naechste Lauf. Jetzt bleibt nachvollziehbar, wann was installiert wurde.

## [0.102] - 2026-12-10

### Behoben
- "Alle stoppen" war als Zweig in `_post_server` gelandet, gehoert aber als eigene Methode
  `_post_stop_all` in die Route-Tabelle - der Test `test_jede_route_hat_eine_methode` hat es
  gefunden. Jetzt eigene Methode, Tests wieder gruen (30/30).

## [0.101] - 2026-12-10

### Neu
- Leiste **mittig zwischen Panels und Instanzkarten** mit Zaehler ("2 laufend von 3") und Knopf
  **"Alle stoppen"** - wie im AscendedPanel. Stoppt nacheinander inklusive Speichern, fragt vorher
  nach, laedt die Seite danach neu.
- Neuer Endpunkt `/api/stop-all`.

## [0.100] - 2026-12-10

### Behoben
- Der Hinweis nannte den falschen Ort fuer die Steam-Anmeldung. Sie liegt im Reiter
  **Verwaltung** (Instanz → Verwaltung → Steam-Anmeldung), nicht unter Einstellungen.

## [0.99] - 2026-12-10

### Geaendert
- Der Hinweis-Kasten stimmt jetzt fuer **jedes** Spiel: Groesse, Ports und RAM kommen aus einer
  Tabelle (`hints.py`) statt aus sieben fest eingetragenen Spielen. Vorher blieben bei den neuen
  Spielen die ARK-Werte stehen, sobald man die Auswahl wechselte.
- Groessen sind, wo moeglich, **gemessen** (ETS2 1,3 GB, Palworld 4,6 GB, Zomboid 6,8 GB,
  Valheim 2 GB, Core Keeper 570 MB, Unturned 1,9 GB, Avorion 185 MB, Rust 5,3 GB, Conan 4,3 GB,
  V Rising 2,0 GB, Garry's Mod 6,5 GB, Sons of the Forest 3,3 GB, Soulmask 5,4 GB,
  Nightingale 11 GB, ASKA 1,2 GB). Bei den sieben Spielen mit Steam-Anmeldung steht das im Feld.
- Ports werden aus dem Spielprofil abgeleitet (Steuerkanal nur, wenn das Spiel wirklich einen hat).
- Die Auswahl "Neue Instanz" aktualisiert den Hinweis jetzt beim Wechseln.

## [0.98] - 2026-12-10

### Neu
- Der **Hinweis** rechts oben erklaert jetzt die Steam-Anmeldung: Spiele mit dem Zusatz
  "· Steam-Anmeldung" liegen in Depots, die SteamCMD nur mit einem Konto ausliefert; angemeldet
  wird unter Instanz → Einstellungen → Steam-Anmeldung, das Passwort wird nicht gespeichert.
  Darunter steht der aktuelle Status ("nicht angemeldet" bzw. "angemeldet als <Konto>").

## [0.97] - 2026-12-10

### Geaendert
- Aktionsleiste in schmalen Karten (sechs Instanzen nebeneinander) zeigt nur noch die Symbole -
  vorher wurden die Beschriftungen zu "ENTFE…" und "RESTA…" abgeschnitten. Ab 430 px Kartenbreite
  stehen die Texte wieder dabei. Tooltips bleiben in beiden Faellen.

## [0.96] - 2026-12-10

### Behoben
- Aktionsleiste der Instanzkarten unten: Die drei Farbgruppen (rot/blau/gruen) durften umbrechen,
  dadurch rutschte die gruene Gruppe (START/RESTART) unter die Leiste und die Karte wirkte unten
  schief. Jetzt ein Raster mit drei gleich breiten Gruppen in einer Zeile, Beschriftungen werden
  bei Platzmangel gekuerzt statt die Zeile zu sprengen.

## [0.95] - 2026-12-10

### Neu
- **13 Windows-Spiele als Vorlagen** aus dem AMP-Katalog uebernommen (echte Dedicated-Server-IDs,
  Startprogramm, Ports, Argumente): V Rising, Enshrouded, DayZ, Garry's Mod, Sons of the Forest,
  SCUM, The Forest, Soulmask, Nightingale, ASKA, Abiotic Factor, Bellwright, FOUNDRY.
  Alle als `(ungeprueft)` gekennzeichnet - sie sind noch nicht auf diesem Server gestartet.
- Vorlagen koennen `"login": true` tragen; dann steht im Auswahlfeld **"· Steam-Anmeldung"**.

### Gemessen (anonymer SteamCMD-Download, 90 s je App)
- Inhalt kommt an: V Rising 2,0 GB · Garry's Mod 6,5 GB · Sons of the Forest 3,3 GB ·
  Soulmask 5,4 GB · Nightingale 11 GB · ASKA 1,2 GB
- Nur Steamworks-Redistributables (also Login noetig): Enshrouded, DayZ, SCUM, The Forest,
  Abiotic Factor, Bellwright, FOUNDRY - diese sieben sind mit "Steam-Anmeldung" markiert.

## [0.94] - 2026-12-10

### Neu
- **Steam-Anmeldung** im Panel (Einstellungen → "Steam-Anmeldung"): Benutzername, Passwort und
  optional Steam-Guard-Code eingeben, "Anmelden". SteamCMD bekommt die Eingaben ueber ein PTY
  und legt danach einen Sitzungs-Token in `~/Steam/config/config.vdf` ab.
- Solange ein Token gueltig ist, installiert PolyPanel mit `+login <Benutzer>` statt
  `+login anonymous` - damit sind Dedicated Server erreichbar, deren Depots anonym gesperrt
  sind (Enshrouded & Co.).
- Neue Endpunkte `/api/steam` (Status) und `/api/steam-login` (Anmeldung).

### Sicherheit
- Das Passwort wird **nicht** gespeichert; in `settings.json` steht nur der Benutzername (600).
  Die Login-Ausgabe wird nicht an die Oberflaeche zurueckgegeben, nur Erfolg/Grund und Konto.

## [0.93] - 2026-12-10

### Geaendert
- Beispielvorlage **Enshrouded** wieder entfernt, nachdem der Test eindeutig war: SteamCMD laedt
  anonym nur 107 MB (Steamworks-Redistributables) - der eigentliche Serverinhalt steckt in einem
  Depot, das einen Steam-Account mit dem Spiel verlangt. Damit ist das Spiel auf diesem Server
  nicht installierbar, eine Katalogleiche im Auswahlfeld waere irrefuehrend.

### Notiz
- Die Vorlagen-Mechanik selbst bleibt (siehe `templates/README.md`); zum Testen war Enshrouded
  gut, zum Ausliefern nicht.

## [0.92] - 2026-12-10

### Neu
- **Spielvorlagen aus JSON**: Ein Spiel laesst sich jetzt ohne Python-Code hinzufuegen. Die
  Vorlage beschreibt App-ID, Startprogramm (nativ oder Wine), Argumente mit Platzhaltern,
  Ports, Ready-Erkennung (Port/Log/RCON) und Config-Dateien (`ini`, `json`, `text`). Ordner:
  `polypanel/templates/` (mitgeliefert) und `~/.config/polypanel/templates/` (eigene, gewinnt).
- Eintrag **Enshrouded** als erstes Beispiel - bewusst mit `"verified": false`, im Panel also
  als **"Enshrouded (ungeprueft)"** sichtbar. Damit ist klar, was getestet ist und was Katalog.
- `templates/README.md` dokumentiert alle Felder und Platzhalter.

### Geaendert
- JSON-Configs werden typgerecht geschrieben (Zahlen als Zahl, `true`/`false` als Boolean).

## [0.91] - 2026-12-10

### Behoben
- RCON-Antworten werden jetzt auch angenommen, wenn der Server eine andere Paket-ID
  zurueckschickt (Conan nutzt 0/1 statt der Anfrage-ID). Vorher kamen Befehle leer zurueck,
  obwohl die Anmeldung geklappt hatte. Das Echo des eigenen Befehls wird dabei ignoriert.

## [0.90] - 2026-12-10

### Neu
- Spielprofil **Conan Exiles** (Steam-App 443030): `ConanSandboxServer.sh -log -Port -QueryPort`,
  Standardport 7781, weil 7777 belegt ist. Das Profil schreibt RCON in `Game.ini`
  (`[RconPlugin] RconEnabled/RconPort/RconPassword`) und Name/Passwoerter/Spielerzahl in
  `ServerSettings.ini`.

### Behoben
- RCON-Anmeldung erkennt jetzt auch die Conan-Variante: Der Server antwortet mit
  `"Authenticated."` (Typ 2) statt mit einer leeren Bestaetigung, bei falschem Passwort mit
  `-1 "Authentication failed."`. Der Client prueft ID **und** Text - damit funktionieren Rust,
  Project Zomboid und Conan mit demselben Code.

## [0.89] - 2026-12-10

### Neu
- Spielprofil **Rust** (Steam-App 258550): `RustDedicated` mit `+server.hostname`,
  `+server.port`, `+server.queryport`, `+rcon.port`, `+rcon.password`, `+server.identity`,
  `+server.maxplayers` und `+server.worldsize`; RCON im klassischen TCP-Modus (`+rcon.web 0`).
  Welt und Config in `server/<Identitaet>/`. Im Test: Login, `playerlist` antwortet mit `[]`.

### Behoben
- RCON-Client akzeptiert die Anmeldung jetzt auch, wenn der Server mit Pakettyp 0 statt 2
  antwortet (so macht es Rust, Project Zomboid ebenso). Ausschlaggebend ist die Paket-ID:
  `-1` = Passwort falsch, eigene ID = angenommen. Vorher meldete das Panel bei Rust
  "keine Auth-Antwort".

## [0.88] - 2026-12-10

### Neu
- Spielprofil **Unturned** (Headless, Steam-App 1110390): Start mit `-Name`, `-Port`, `-Players`
  und `+InternetServer/<ServerId>` (ohne diesen Schalter startet der Server gar nicht). Daten in
  `Servers/<ServerId>/`, Query-Port = Port, Spielport = Port+1. Kein RCON.
- Spielprofil **Avorion** (Steam-App 565060): `bin/AvorionServer` mit `--galaxy-name`,
  `--server-name`, `--port`, `--query-port`, `--datapath` und `--max-players`, dazu
  `LD_LIBRARY_PATH=./linux64`. Galaxie/Spielstand in `galaxies/<Galaxie>/`. Kein RCON,
  Adminrechte ueber Steam-ID.

## [0.87] - 2026-12-10

### Geaendert
- Kartenraster enger: Mindestbreite 280 px, Abstand und Innenabstand der Kartenliste auf 12 px
  reduziert. Bei 1920 px passen damit sechs Instanzen nebeneinander (je ~300 px), ab 1366 px
  vier, auf dem Handy eine.

## [0.86] - 2026-12-10

### Geaendert
- Instanzkarten sind wieder alle gleich breit: laufende Server belegen keine zweite Rasterspalte
  mehr. Bei 1920 px stehen damit sechs Karten nebeneinander (je ~300 px), Hinweis bleibt rechts
  oben.

## [0.85] - 2026-12-10

### Geaendert
- Ansicht der Startseite auf den Stand vor drei Wochen zurueckgesetzt: Panels liegen wieder als
  Rasterzellen nebeneinander (`auto-fit`, min. 340 px), dadurch steht der Hinweis wie frueher
  rechts oben statt in voller Breite darunter. Karten wieder `auto-fill` mit 300 px Mindestbreite,
  laufende Server belegen ab 900 px zwei Spalten, gestoppte eine. Schriftgroessen wieder fest
  (Titel 14 px, Metazeile 11,5 px) statt `clamp`.

## [0.84] - 2026-12-10

### Geaendert
- Kartenraster nutzt jetzt `auto-fit` statt `auto-fill`: leere Spuren fallen zusammen, dadurch
  werden die Karten bei wenigen Instanzen breiter und nutzen die Zeile aus (bei drei Instanzen
  auf 1920 px rund 600 px statt 363 px), bei vielen Instanzen bleiben sie bei 360 px.
  Obergrenze 760 px, damit eine einzelne Instanz nicht die ganze Seite fuellt.

## [0.83] - 2026-12-10

### Geaendert
- Kartenraster der Startseite richtet sich nach Inhalt und Fensterbreite: Karten sind
  mindestens 360 px breit und wachsen mit der verfuegbaren Breite (`minmax(360px,1fr)`),
  statt auf zwei 180-px-Spalten festgenagelt zu sein. Damit stehen Name, Spiel und Belegung
  in einer Zeile und brechen bei langen Servernamen nicht mehr um.
- Schriftgroessen der Karten skalieren mit der Breite (`clamp`): Titel 13-17 px,
  Metazeile 11-13 px, so bleibt das Verhaeltnis bei schmalen und breiten Fenstern gleich.

## [0.82] - 2026-12-10

### Neu
- Spielprofil **Valheim** (Dedicated Server, Steam-App 896660): natives Unity-Binary mit
  `-nographics -batchmode`, Name, Port, Welt und Passwort (mind. 5 Zeichen). Kein RCON -
  bereit gilt der Server, wenn das Log "Game server connected" meldet oder der Nachbarport
  2457 belegt ist. Im Test nach ~60 s soweit.
- Spielprofil **Core Keeper** (Steam-App 1963720): Unity-Server, startet ueber `xvfb-run`
  (wie das mitgelieferte `_launch.sh`), Argumente aus der beiliegenden `ARGUMENTS.txt`
  (`-worldname`, `-world`, `-datapath`, `-port`, `-maxplayers`). Mit `-port` gibt es direkte
  Verbindungen statt nur Steam-Relay; die Game-ID steht in `GameID.txt`.

### Behoben
- Beide Server brauchten `~/.steam/sdk64/steamclient.so`, sonst scheiterte die
  Steam-Initialisierung stillschweigend (Valheim beendete sich, Core Keeper meldete
  "InitGameServer returned false"). Das Profil kopiert die Datei nach der Installation
  dorthin - im Test danach "Game server connected" bzw. "Listening on ip:0.0.0.0:<Port>".

## [0.81] - 2026-12-10

### Neu
- Spielprofil **Project Zomboid** (Dedicated Server, Steam-App 380870). Start ueber
  `bash start-server.sh` mit `-servername`, eigenem `-cachedir` (sonst teilen sich Instanzen
  `~/.local/share/Zomboid`) sowie Port und UDP-Port. Einstellungen und Spielstand liegen damit
  komplett in `<Instanz>/zomboid/`. Steuerung per Source-RCON (Port 27015): `save`, `quit`,
  `players` im Test bestaetigt. Erster Start braucht ~105 s bis die Karte geladen ist - so lange
  meldet die Karte "startet", erst danach ist RCON offen.

## [0.80] - 2026-12-10

### Neu
- Spielprofil **Palworld** (Dedicated Server, Steam-App 2394010), natives Linux-Binary
  `Pal/Binaries/Linux/PalServer-Linux-Shipping`. Startzeile mit Port, Spielerzahl und den
  Performance-Schaltern (`-useperfthreads -NoAsyncLoadingThread -UseMultithreadForDS`).
  Einstellungen schreibt das Panel in `Pal/Saved/Config/LinuxServer/PalWorldSettings.ini` -
  erzeugt aus der mitgelieferten Vorlage, damit alle uebrigen Spielwerte unveraendert bleiben.
  Steuerung per Source-RCON auf Port 25575 (im Test: `Info` antwortet, `ShowPlayers` verfuegbar).

## [0.79] - 2026-12-10

### Neu
- Spielprofil **Euro Truck Simulator 2** (Dedicated Server, Steam-App 1948160). Der Panel-Kern
  installiert den Server per SteamCMD; Start ueber `bin/linux_x64/eurotrucks2_server -server` mit
  `LD_LIBRARY_PATH=./linux64`. Kein RCON - Status kommt aus dem UDP-Port (27015), Befehle gibt es
  nicht. Karte, DLCs und Mods kommen aus dem Spiel: im ETS2-Client `export_server_packages`
  ausfuehren und `server_packages.sii`/`.dat` in den Instanzordner legen; fehlen sie, meldet das
  Panel das im Startlog statt mit dem kryptischen Abbruch des Servers.

## [0.78] - 2026-12-09

### Behoben
- Dateiliste: die Aktions-Symbole (Herunterladen, Vollansicht, Umbenennen, Loeschen) standen
  untereinander in einer schmalen Spalte statt nebeneinander. Die Zelle war gleichzeitig
  Tabellenzelle und Flex-Container mit Umbruch; jetzt stecken die Symbole in einer eigenen
  Symbolgruppe (`.fakt-icons`, `inline-flex`, kein Umbruch), die Zelle bleibt rechtsbuendig.

## [0.77] - 2026-12-08

### Behoben
- Karten zeigten „Startet", obwohl der Server seit Stunden lief: die Bereitschaft wurde bei jedem
  Abruf neu aus den letzten 64 KB des Logs gelesen, der Marker „has successfully started" war dort
  laengst herausgerutscht. Jetzt merkt sich das Panel die erkannte Bereitschaft zusammen mit der PID
  (neue PID = Neustart, dann wird neu geprueft); ein Prozess, der laenger als fuenf Minuten laeuft,
  gilt ebenfalls als bereit. Beim Stoppen wird die Markierung entfernt.

## [0.76] - 2026-12-08

### Geändert
- Startseite: das Spaltenraster steht auf 180 px statt 240 px, Instanzkarten und die Panels
  darueber sind damit rund 374 px breit (vorher 494 px). Bei 1920 px passen fünf Karten
  nebeneinander, Karten und obere Panels bleiben gleich breit.

## [0.75] - 2026-12-07

- Aktionsknoepfe tragen jetzt Text: STOP, LOESCHEN, MENUE, UPDATE, API, START, RESTART (und
  INSTALLIEREN bei neuen Instanzen). Vorher waren es reine Symbole, deren Bedeutung man raten
  musste; die Farbe (rot/blau/gruen) bleibt als Gruppenhinweis erhalten.
- Handy: die drei Farbgruppen stehen dort als je eine volle Zeile untereinander, die Knoepfe sind
  52 px hoch und die Beschriftung 11 px statt 8,5 px. Auf schmalen Karten bricht die Leiste um,
  statt seitlich herauszulaufen.

## [0.74] - 2026-11-26

- Zeilennummern stehen jetzt als eigene Spalte links neben dem Text. Beim ersten Anlauf wurden sie
  als Zahlenreihe ueber der Datei angezeigt, weil der CSS-Block auf der Instanzseite nicht geladen
  wurde — die Abmessungen stehen jetzt direkt am Element und greifen damit auf jeder Seite.

## [0.73] - 2026-11-26

- Zeilennummern in der Datei-Ansicht: links am Rand, mitlaufend beim Scrollen und Tippen. Gilt im
  Editor des Instanz-Reiters und in der Vollansicht. Zeilenumbrueche sind dort abgeschaltet, damit
  Nummer und Zeile exakt auf einer Hoehe stehen.

## [0.72] - 2026-11-25

- Der Zustand der AsaApi-Abfrage liefert den Rückfall-Schalter jetzt auch bei Spielen ohne ARK,
  sonst blieb die neue Checkbox leer.

## [0.71] - 2026-11-25

- Neuer Schalter unter Mods: startet den Server ohne AsaApi, wenn der Loader nach einem ARK-Update
  nicht mehr passt. Der Server bleibt damit erreichbar; im Spiel fehlen dann Quests, Startpaket und
  Kill-Zaehlung. Zurueckstellen, sobald der Loader wieder laeuft.

## [0.70] - 2026-11-25

- Vor jedem Löschen kommt jetzt eine Rückfrage: Datei, Mod, Mod-Dateien, Snapshot, Backup und
  Whitelist-Eintrag. Die Texte stehen in beiden Sprachen, bisher waren sie fest auf Deutsch.

## [0.69] - 2026-11-24

- Dateien im Editor: lange Zeilen werden nicht mehr umbrochen, sondern seitlich gescrollt.

## [0.68] - 2026-11-24

- Fußzeile auch auf dem Dashboard. Version, Lizenz-Link, PayPal und Discord standen bisher nur auf
  der Instanzseite, weil die Vorlage den Platzhalter nicht kannte.

## [0.67] - 2026-11-24

- Tests statt „läuft bei mir". 27 Prüfungen mit der Standardbibliothek (`tests/`): Ini-Behandlung
  (doppelte Schlüssel, Kommentare, CRLF, Idempotenz), Mod-Reihenfolge und Anpinnen, Update-Entscheidung
  (kein Rückwärts-Angebot), Vollständigkeit der Routen und ein Rauchtest, der den Webserver in einem
  temporären Verzeichnis startet und Anmeldung, Kernrouten und Instanzverwaltung prüft.
- **GitHub Actions** (`.github/workflows/ci.yml`): bei jedem Push und Pull Request auf Python 3.10,
  3.12 und 3.13 - Stilprüfung, Textprüfung, Tests.
- **`ruff` sauber** mit Konfiguration in `pyproject.toml`; dabei gefundene echte Fehler behoben:
  doppelte Textschlüssel (der zweite Eintrag hat den ersten still überschrieben), unbenutzte
  Zuweisungen, fehlendes `raise … from`, mehrdeutige Variablennamen.
- Der POST-Handler ist zerlegt. Statt einer 559-Zeilen-Kette gibt es jetzt 22 Methoden je
  Fachthema (Mods, Dateien, Backups, Zeitplan …) und eine Route-Tabelle `_POST_ROUTES`. Verhalten
  unverändert: gegen die Vorgängerfassung wurden 31 Anfragen verglichen, keine Abweichung.
- `CONTRIBUTING.md` beschreibt Testlauf, Regeln für Änderungen und Fehlermeldungen.

## [0.66] - 2026-11-24

- Freie Lizenz: MIT. Das Projekt stand bisher unter „alle Rechte vorbehalten". Ab jetzt darf
  jeder es nutzen, ändern, weitergeben und auch kommerziell einsetzen - Bedingung ist nur, dass
  Copyright-Hinweis und Haftungsausschluss erhalten bleiben. `LICENSE` enthält den vollständigen
  Text, README und Dokumentation sind angepasst, die Fußzeile zeigt „MIT-Lizenz".

## [0.65] - 2026-11-24

- Handy-Regeln fehlten auf der Instanzseite. Der Instanz-Reiter hatte ein eigenes
  `<style>`-Element, in dem der Handy-Block nicht angehängt war - dort blieb die Dateiliste breit
  und die Kästchen klein. Die Regeln stehen jetzt auch dort am Ende.

## [0.64] - 2026-11-24

- Dateiliste auf dem Handy ohne Seitwärts-Scrollen. Jede Zeile ist jetzt ein kleiner Block:
  Dateiname oben links, Größe oben rechts, Datum unten links, die vier Aktions-Kästchen unten
  rechts. Statt die 520-px-Tabelle seitlich zu schieben, passt alles in die Bildschirmbreite.

## [0.63] - 2026-11-24

- Aktions-Kästchen auf dem Handy 36 × 36 px. Beim Aufräumen war die Vergrößerung für schmale
  Bildschirme verloren gegangen; die Felder bleiben jetzt auch mobil groß genug für den Daumen.

## [0.62] - 2026-11-24

- Streuklammer im Stylesheet. Nach dem Umbau der Handy-Regeln blieb eine überzählige `}` in
  den Basisstilen stehen; die Dateiliste verlor dadurch ihr `overflow-x` und schob die Seite auf
  543 px. Regel sitzt jetzt im Handy-Block, die Seite bleibt bei 375 px.

## [0.61] - 2026-11-24

- Dateiliste schob die Seite in die Breite. Die Tabelle mit 520 px Mindestbreite zwang die
  ganze Seite auf 556 px, obwohl der Bildschirm 390 px hat - man musste die Seite seitlich
  schieben. Abschnitte und Karten dürfen jetzt schrumpfen (`min-width:0`), die Tabelle scrollt
  nur in ihrem eigenen Kasten.

## [0.60] - 2026-11-24

- Server-Log auf dem Handy lesbar. Schrift von winzig auf 12 px, mehr Zeilenhöhe und ein
  höherer Logkasten (58 vh), damit man nicht zoomen muss. Statusabzeichen in der Kopfzeile sind
  etwas größer und besser zu treffen.

## [0.59] - 2026-11-24

- Kopfzeile auf dem Handy ist eine Zeile. CPU, RAM, Version, Changelog, Panel-Neustart und
  Sprachwahl stehen nebeneinander und lassen sich seitlich wischen, statt in vier Zeilen
  untereinander zu laufen. Der Kopf schrumpft dadurch von 227 auf rund 90 Pixel.

## [0.58] - 2026-11-24

- Handy-Regeln griffen nicht. Der Mobile-Block stand mitten im Stylesheet und wurde von
  späteren Basisregeln überschrieben - Eingabefelder blieben bei 14 px (und das iPhone zoomt beim
  Antippen hinein), die Kopfzeile blieb 248 px hoch. Die Regeln stehen jetzt als eigener Block am
  Ende des Stylesheets und gelten sicher.

## [0.57] - 2026-11-24

- Handy-Ansicht aufgeräumt. Unter 720 px Breite: einspaltiges Layout, Karten und Abschnitte
  in voller Breite, Kennzahlen 2×2 statt 4 nebeneinander, Einstellungen mit Beschriftung über dem
  Feld statt daneben, Tabs waagerecht scrollbar, Knöpfe mindestens 40 px hoch und Eingabefelder
  mit 16 px Schrift (verhindert das Hineinzoomen auf dem iPhone). Kopfzeile bricht um, statt
  über den Rand zu laufen.

## [0.56] - 2026-11-24

- Aktions-Symbole in der Dateiliste sind jetzt Kästchen. Statt nackter kleiner Symbole steht
  jede Aktion in einem eigenen Feld (30×30 px, auf dem Handy 34×34): Herunterladen grün umrandet,
  Löschen rot. Dadurch sind sie mit dem Finger sicher zu treffen.
- Die Dateiliste scrollt auf schmalen Bildschirmen waagerecht, statt Spalten zu quetschen.

## [0.55] - 2026-11-24

- Vollansicht lag im falschen Abschnitt. Das Overlay stand im Übersichts-Reiter (der beim
  Öffnen ausgeblendet ist) statt außerhalb der Tabs - dadurch blieb es unsichtbar, obwohl der
  Inhalt geladen wurde. Es hängt jetzt direkt hinter `<main>` und deckt die Seite unabhängig vom
  aktiven Reiter ab.

## [0.54] - 2026-11-24

- Dateien herunterladen. Jede Datei hat in der Liste einen eigenen Download-Pfeil (⬇) - ein
  echter Link, der Browser speichert die Datei direkt, ohne Umweg über den Editor. Endung und
  Name bleiben erhalten (`Content-Disposition`).
- Direkte Vollansicht. Das Symbol ⤢ öffnet die Datei im Vollbild über die ganze Seite: großer
  Editor, Speichern, Herunterladen, Schließen. `Esc` schließt sie wieder. Der kleine Vorschaukasten
  darunter bleibt für den schnellen Blick.

- Aktionsspalte in der Dateiliste. Herunterladen, Vollansicht, Umbenennen und Löschen stehen
  jetzt als eigene Symbole rechts in der Zeile statt zwischen Dateinamen und Größe.

## [0.53] - 2026-11-24

- Die Update-Anzeige bot einen Rückschritt an. Stand lokal schon eine neuere Version als auf
  GitHub (eigener Deploy vor dem Push), meldete das Panel „update 0.52 → 0.51“ - also ein
  Downgrade als Update. Jetzt gilt nur noch eine **höhere** GitHub-Version als Update; ist die
  eigene Fassung voraus, bleibt die Anzeige auf „aktuell“.
- Veralteter Cache hielt die alte Anzeige fest. Der 10-Minuten-Cache wurde auch dann
  ausgeliefert, wenn die darin vermerkte „neue“ Version älter war als die installierte. Solche
  Einträge werden jetzt verworfen und frisch geprüft.
- Die Build-Datei wird nicht mehr mitgeliefert. `.build` lag im Repo und wurde bei jedem
  Deploy mit einer uralten Fassung  überschrieben - dadurch meldete das Panel dauerhaft
  „neuer Build verfügbar“, obwohl Version und Commit schon stimmten. Die Datei entsteht jetzt nur
  noch beim Update bzw. Deploy.

## [0.52] - 2026-11-24

- Aktionsleiste der Instanzkarten. Statt sechs grauer Textknöpfe steht auf jeder Karte eine
  farbige Pille mit drei Gruppen - wie in einem Dateimanager: **rot** anhalten und löschen,
  **blau** Menü, Update, AsaApi, **grün** starten und neu starten. Die Symbole tragen den Text als
  Tooltip, gesperrte Aktionen bleiben sichtbar (blass) statt zu verschwinden, und ein kleiner Punkt
  am AsaApi-Symbol zeigt an, dass dort ein Update wartet.

## [0.51] - 2026-11-24

- Mods sortieren und anpinnen. Im Mods-Reiter lassen sich aktive Mods mit ▲/▼ oder per
  Drag & Drop umsortieren; ein Pin (📍) hält eine Mod dauerhaft oben (📌), etwa Stacking-Mods, die
  früh laden müssen. Die Reihenfolge ist die **Ladeliste**: sie wandert in `-mods=` der Startzeile
  und in `ActiveMods` der Game.ini. Reine Umsortierung schreibt nur diese eine Zeile - die Game.ini
  bleibt sonst Byte für Byte unangetastet.

- Die Game.ini wird nicht mehr neu geschrieben. `ark_write_ini()` hat die Datei über
  `configparser` komplett neu erzeugt; der Parser hält je Sektion nur einen Wert pro Schlüssel und
  wirft Wiederholungen weg. In einer echten ARK-Datei verschwanden so 795 `EngramEntryAutoUnlocks`,
  156 `ConfigOverrideItemMaxQuantity` und 99 `OverridePlayerLevelEngramPoints` (1.182 Zeilen und
  121 KB wurden zu 128 Zeilen und 18 KB), Werte wurden umgeschrieben (`true` → `True`,
  `DifficultyOffset=4` → `1.0`). Jetzt werden nur einzelne Zeilen gesetzt; alles andere bleibt erhalten.
- Das Server-Passwort bleibt stehen. `ark_write_ini()` hat `ServerPassword` bei jedem Start fest
  auf leer gesetzt; ein eingetragenes Beitrittspasswort war damit nach dem nächsten Start weg.
- Admin-Werte in der GameUserSettings.ini bleiben stehen. `ServerPVE`, `DifficultyOffset`,
  `ServerCrosshair` und `ShowMapPlayerLocation` werden nur noch eingetragen, wenn sie fehlen.
- INI-Sicherungen landen im Unterordner `backup/` neben den INIs statt als `.bak` daneben
  (je Datei die letzten 20 Fassungen). Der Serverordner sammelt keine Sicherungsdateien mehr.
- Zeilenenden bleiben erhalten. Gespeicherte INIs wurden mit LF statt CRLF geschrieben und
  schrumpften dabei um ein Byte je Zeile.
- Backups „vor Update“ werden als solche benannt statt unter „älter“ zu laufen.
## [0.50] - 2026-11-21

- Satisfactory: Spieler-Bereich war im Panel ausgeblendet. Eine alte CSS-Regel
  (`body[data-game="satisfactory"] #secPlayers{display:none}`) versteckte die Spielerliste
  vollstaendig - die Daten kamen an, waren aber nie zu sehen. Die Regel ist entfernt.
- Spielerliste: keine wirkungslosen Knoepfe mehr. Bei Spielern ohne ID (Satisfactory nennt
  nur Namen) wurden Kick/Ban/Whitelist/Item-Knoepfe mit leerem Wert angezeigt; sie erscheinen nur
  noch, wenn eine ID vorliegt.

## [0.49] - 2026-11-21

- Satisfactory: Spielernamen kommen jetzt aus dem Serverlog. Ab Spielversion 1.2 liefert
  `QueryServerState` keine `playerStates` mehr - die API meldet nur noch
  `numConnectedPlayers`. Das Panel liest die Namen deshalb aus dem Log des laufenden Servers
  (`LogNet: Join succeeded: <Name>`, beim Gehen `UNetConnection::Close ... Name: <Name>`) und
  beginnt erst an der Startmarke des letzten Serverlaufs, damit alte Sitzungen nicht mitzaehlen.
  Aeltere Serverversionen mit `playerStates` liefern weiterhin direkt aus der API.

## [0.48] - 2026-11-21

- Satisfactory: Spielerliste blieb leer, auch mit API-Token. Das Panel fragte die Spieler immer
  ueber `ListPlayers` ab - einen Befehl, den Satisfactory nicht kennt (die Abfrage endete im
  `insufficient_scope`-Fehler des API-Aufrufs und die Liste blieb leer). Jetzt hat der spieleigene
  Weg Vorrang: Satisfactory liefert die Spieler aus `QueryServerState`, alle anderen Spiele
  weiterhin ueber RCON/Telnet.

## [0.47] - 2026-11-21

- Satisfactory: API-Token im Panel eintragbar. Ohne Token antwortet der Server auf
  `QueryServerState` und `RunCommand` mit `insufficient_scope` - im Panel blieb die Spielerliste
  deshalb leer und Befehle liefen ins Leere. Das Feld gab es bisher gar nicht. Token im Spiel
  erzeugen (Server Manager -> Konsole -> `server.GenerateAPIToken`) und im Panel unter
  „API-Token" eintragen; er landet in der Instanz, nicht in einer Weltdatei.

## [0.46] - 2026-11-21

- Satisfactory: Server-Passwort laesst sich jetzt wirklich aendern und entfernen. Das Profil
  schrieb `ServerPassword` nur, wenn ein Wert gesetzt war - beim Leeren blieb der alte Wert in der
  `GameUserSettings.ini` stehen, der Server fragte weiter danach. Jetzt wird der Eintrag immer
  geschrieben (leer = kein Passwort).
- Einstellungen: geleerte Felder werden gesendet. Das Formular schickte nur nicht-leere Werte;
  dadurch liess sich kein Passwort entfernen (Meldung „keine Aenderungen"). Leere Werte gehen jetzt
  mit, wenn vorher etwas drinstand - unveraenderte leere Felder bleiben ausgespart.
- Einstellungen: Passwortfelder werden als Passwortfelder angezeigt (vorher Klartext-Textfeld
  mit sichtbarem Passwort).

## [0.45] - 2026-11-21

- Panel-Oberflaeche: Syntaxfehler in 0.44 behoben. Die Datei-Beschriftung fuer die neuen
  Live-Regeln brachte eine zusaetzliche Klammer in das Panel-JavaScript; das Panel blieb leer,
  weil keine Funktion definiert wurde. Jetzt korrekt verkettet, JavaScript geprueft (`node --check`).
- Panel-Quelltext: keine Python-Syntaxwarnungen mehr. Zwei JavaScript-Regexe (`\/` und `\d`)
  waren als einfache Zeichenkette notiert; sie stehen jetzt korrekt maskiert, die Ausgabe bleibt gleich.

## [0.44] - 2026-11-21

- 7 Days to Die: Blutmond und Spielregeln im Panel. Ab Version 2.0 des Spiels stehen
  Blutmond, Schwierigkeit, Loot, XP, Zombie-Tempo und aehnliche Regeln nicht mehr einzeln in der
  `serverconfig.xml` - FFP hat sie in den `SandboxCode` gepackt. Das Panel zeigt sie deshalb als
  eigene Gruppen „Blutmond" (Haeufigkeit, Gegnerzahl, Fenster, Warnung) und „Spielregeln (live)"
  (Schwierigkeit, XP, Loot, Luftabwurf, Tag-Nacht-Laenge, Todesstrafe, Zombie-Tempo, Block-Schaden,
  Quest-Limit). Die Werte gehen per `setgamepref` sofort an den laufenden Server; die Ist-Werte
  liest das Panel mit einem einzigen `getgamepref` (15 Sekunden zwischengespeichert).

- 7 Days to Die: gesetzte Live-Regeln ueberleben einen Neustart. Das Panel merkt sich die
  Werte in der Instanz und setzt sie nach jedem Serverstart automatisch erneut - einmal je
  Server-PID, damit haeufige Statusabfragen keinen zweiten Aufruf ausloesen.

## [0.43] - 2026-11-21

- Dateien: Fortschrittsbalken beim Hochladen. Ueber der Dateiliste laeuft ein Balken mit
  Prozentwert mit; die Statuszeile zeigt zusaetzlich Datei, Nummer und Prozent
  („lade 12/53 (42%): Mods/…/ModInfo.xml"). Der Upload laeuft ueber XMLHttpRequest, weil nur so
  der tatsaechliche Fortschritt der Leitung bekannt ist (`fetch` kann das nicht). Prozent bezieht
  sich auf die Gesamtgroesse aller Dateien im Stapel; beim Erfolg verschwindet der Balken nach
  2,5 Sekunden, bei Fehlern bleibt er mit der Fehlerzeile stehen.

## [0.42] - 2026-11-21

- Dateien: ganze Ordner hochladen. Neuer Knopf „Ordner hochladen" und Drag & Drop auf die
  Dateiliste: Ordner mit allen Unterordnern werden rekursiv uebertragen, die Struktur bleibt
  erhalten (`Mods/<Mod>/Config/...`). Bisher wanderten nur einzelne Dateien in den offenen Ordner,
  Unterordner musste man von Hand anlegen. Fortschritt („lade 12/53") und Fehlerzeile stehen
  im Dateien-Tab, Uploads laufen einzeln und ueberstehen damit die 2-GB-Grenze je Datei.

## [0.41] - 2026-11-21

- SFTP-Zugang blieb nach kurzer Zeit tot. Der Dienst hat alle 30 Sekunden alle Listener
  geschlossen und neu gebunden; das `wait_closed()` des asyncssh-Servers kann ohne bestehende
  Verbindung haengenbleiben. Danach war der Port (Standard 2225) dauerhaft geschlossen, obwohl die
  Unit weiterlief - Verbindungen wurden mit „Connection refused" abgewiesen. Der Dienst bindet
  jetzt einmal und laesst die Listener stehen; neu gebunden wird nur, wenn sich Port, Benutzer,
  Passwort oder Chroot einer Instanz aendern (Pruefung alle 10 Sekunden).

## [0.40] - 2026-11-21

- 7 Days to Die: Beitritts-Passwort ist jetzt ein eigenes Feld. `ServerPassword` hing an
  `rcon_password` (`ALIASES`, `write_config`, Kernfeld) - jedes Speichern des Server-Passworts
  überschrieb damit das RCON-Passwort und umgekehrt. Im Panel stand dauerhaft der zufällig erzeugte
  Hex-Wert, ein eingetragenes Passwort war nach dem nächsten Start wieder weg. Jetzt gilt
  `inst.server_password` (wie bei Empyrion/StarRupture), `rcon_password` bleibt unberührt.

## [0.24] - 2026-11-16

- Empyrion: alle Konfigurationsdateien im Reiter „Einstellungen" (80 Felder):
  `dedicated.yaml` vollständig (ServerConfig + GameConfig, inkl. Reserve-Playfields, LogFlags,
  KickPlayerWithPing, PlayerLoginParallelCount, EnableDLC, Seed, Notes), der Mehrspieler-Block aus
  `gameoptions.yaml` des Szenarios (49 Spielregeln: Verfall, Anti-Grief, Handel, Strukturen …) und
  die Adminliste aus `adminconfig.yaml` (SteamID64:Stufe - 3 GameMaster, 6 Moderator, 9 Admin).
  Die Adminliste wird beim ersten Speichern aus `adminconfig.example.yaml` angelegt.
- Der Einzelspieler-Block in `gameoptions.yaml` bleibt unangetastet.

## [0.23] - 2026-11-15

- Empyrion: alle Einstellungen im Panel. Der Reiter „Einstellungen" zeigt jetzt die
  Schlüssel aus `dedicated.yaml` (ServerConfig und GameConfig): Name, Port, Spielerzahl,
  Passwort, Beschreibung, Sichtbarkeit, Reserve-Playfields, Auto-Neustart, EAC, Bauklasse,
  Blueprints, Heartbeat, Start-Timeout, Telnet (an/Port/Passwort), Spielstand-Name, Modus,
  Szenario und Speicherordner. Werte werden direkt in der YAML gepflegt - Einrückung,
  Reihenfolge und Kommentare der Vorlage bleiben erhalten, auskommentierte Passwörter werden
  nicht als gesetzt angezeigt.

## [0.22] - 2026-11-15

- Empyrion startet jetzt wirklich. Drei Korrekturen am Profil: Startdatei ist
  `DedicatedServer/EmpyrionDedicated.exe` (im Wurzelordner liegen nur Batchdateien und der
  Launcher), Unity braucht `-nographics` **zusammen mit** `-batchmode` (einzeln: „requires
  -batchmode"), und `dedicated.yaml` wird nur innerhalb des `ServerConfig:`-Blocks gepflegt -
  Schlüssel auf oberster Ebene lehnt der Server mit „config file is updated to the current
  server version" ab und bricht ab.

## [0.21] - 2026-11-15

- Empyrion: Galactic Survival als Spielprofil. Dedicated Server über SteamCMD
  (App 530870, Windows-Binary unter Wine). Konfiguration in `dedicated.yaml`
  (`Srv_Name`, `Srv_Port`, `Srv_MaxPlayers`, `Srv_Password`) - Kommentare und Reihenfolge
  der Vorlage bleiben erhalten, unbekannte Schlüssel werden nicht angefasst. Start ohne
  Grafik über `EmpyrionDedicated_NoGraphics.exe`, Spielport UDP 30000. Kein RCON; kein
  Mod-Reiter (die Modverwaltung im Panel ist ARK-spezifisch).

## [0.20] - 2026-11-15

- Karte zeigt, was gerade läuft. Bisher stand bei einem laufenden Update nur "AUS".
  Jetzt erscheint eine Hinweiszeile (⏳ UPDATE LÄUFT, INSTALLATION LÄUFT, NEUSTART LÄUFT,
  WIRD GESTOPPT, WIRD GELÖSCHT, ASAPI WIRD EINGERICHTET). Quelle sind die laufenden
  Aktionen im Panel (Installation, SteamCMD-Update, Start/Stop/Restart/Löschen).

## [0.19] - 2026-11-15

- StarRupture ohne Mod-Reiter. Das Spiel kennt keine Mods; der Reiter „Mods" wird bei dieser
  Spielart ausgeblendet, statt eine leere Suche anzubieten.
- StarRupture-Installation scheiterte mit „Invalid platform". Der Schalter
  `+@sSteamCmdForcePlatformType windows` wurde nur für ARK gesetzt; StarRupture hat ebenfalls nur
  einen Windows-Server. Die Liste der Windows-Only-Spiele steht jetzt zentral in `installer.py`
  (`WINDOWS_ONLY_APPS`).

## [0.18] - 2026-11-15

- StarRupture als Spielprofil. Dedicated Server über SteamCMD (App-ID 3809400, Windows-Binary
  unter Wine). Angelegt wird die Instanz wie jede andere: Name, Port (UDP 7777), Spielerzahl. Die
  Startdatei wird gesucht (`StarRuptureServerEOS.exe`, `StarRuptureServer.exe` oder Pfad unter
  `Binaries/Win64`), die Konfiguration landet in `DSSettings.txt` neben der Startdatei
  (ServerName, Port, MaxPlayers, Passwort wenn gesetzt). Es gibt keinen Steuerkanal - Start, Stop,
  Update, Backups und Datei-Browser funktionieren, RCON/Spielerkonsole nicht; „Bereit" erkennt das
  Panel am belegten UDP-Port.

## [0.17] - 2026-11-14

- Kein zusätzliches Fenster mehr beim Anlegen und Installieren. Bisher öffnete das Panel für die
  neue Instanz ein eigenes Fenster mit der Einrichtung. Jetzt bleibt das Anlegen in der Übersicht
  (die neue Karte erscheint dort), und die Installation zeigt ihren Fortschritt im selben Tab.

## [0.16] - 2026-11-14

- AsaApi gehört bei ARK-Instanzen zur Installation. Nach dem SteamCMD-Lauf richtet das Panel
  AsaApi automatisch ein (komplettes Release inklusive `config.json` und der mitgelieferten DLLs) und
  startet die Instanz danach über `AsaApiLoader.exe`. Der Knopf **„API"** auf der Instanzkarte
  installiert oder aktualisiert die API jederzeit von Hand; er erscheint nur, wenn er etwas zu tun
  hat, und trägt bei einem neueren Release ein Badge mit der Version. Im Reiter „Mods" schaltet eine
  Checkbox die API samt Plugins wieder aus. Andere Spiele bleiben unberührt - dort taucht weder der
  Knopf noch die Checkbox auf.
- Firewall wird mitgemacht. Beim Start trägt das Panel Spiel- und Port der Instanz (UDP) in `ufw`
  ein, beim Löschen der Instanz werden die Regeln wieder entfernt. Ohne diese Freigaben läuft der
  Server, ist aber von aussen nicht erreichbar. Für `ufw` legt der Installer eine eng begrenzte
  `sudo`-Regel an (nur `/usr/sbin/ufw`); fehlt sie, startet der Server trotzdem und das Panel-Log
  nennt den Grund.
- **Mod-IDs direkt eintragen** (ARK). Im Reiter „Mods" gibt es ein Feld für die Mod-IDs (Komma,
  Semikolon oder Leerzeichen als Trenner). Es zeigt die aktive Liste und ersetzt sie beim Speichern.

- Metriken zählen alle Prozesse der Instanz. Bisher wurden nur die Starter-PID und ihre direkten
  Kinder gemessen; unter Wine/Proton und mit API-Loader hängt der eigentliche Serverprozess aber nicht
  daran, sodass CPU und RAM als 0 erschienen. Jetzt werden alle Prozesse der Instanz über ihre
  Kommandozeile gefunden und summiert.
- SessionName und MaxPlayers bleiben erhalten (ARK): Werte, die in der `GameUserSettings.ini`
  geändert werden, wandern zurück in die Instanz statt beim nächsten Start überschrieben zu werden.
- Die Sektion in der `Game.ini` wird unabhängig von der Schreibweise erkannt, damit keine zweite
  `ActiveMods`-Zeile entsteht.

- Start über `AsaApiLoader.exe` brach mit „LoaderFailed, Reason: UnknownLoaderResult" ab, wenn im
  Win64-Ordner die `config.json` des API-Releases fehlte.
- Eine doppelte `ActiveMods`-Zeile konnte dafür sorgen, dass eingetragene Mods beim Start
  stillschweigend ignoriert wurden.

## [0.15] - 2026-11-14

- Datei-Browser im Panel. Der Reiter „Dateien" der Instanzseite zeigt den Instanzordner im
  Browser: Ordner öffnen, Dateien hochladen (mehrere gleichzeitig), herunterladen, umbenennen,
  löschen und neue Ordner anlegen. Alles bleibt im Instanzordner - Pfade mit `..` werden abgewiesen
  (`Pfad liegt ausserhalb der Instanz`), Downloads laufen als Stream auch bei großen Dateien.
  Dateien lesen und ändern: Klick auf den Namen öffnet den Inhalt im Browser (Text bis 2 MB,
  Binärdateien werden abgewiesen), „Speichern" schreibt zurück und legt vorher eine `.bak`-Sicherung an.
- SFTP-Zugang pro Instanz. Auf der Instanzkarte läßt sich SFTP ein- und ausschalten; der
  Zugang ist auf den Instanzordner beschränkt (Chroot), Benutzer und Passwort werden je Instanz
  erzeugt, der Port kommt aus `sftp_base_port + laufender Nummer` (Standard 2225). „Neues Passwort"
  legt sofort ein neues an und kopiert es in die Zwischenablage.
- Der SFTP-Dienst läuft als eigener systemd-Dienst `polypanel-sftp` (Benutzer- oder Systemdienst,
  je nachdem wie das Panel installiert ist) und liest die Ports/Passwörter alle 30 Sekunden neu ein.
  Er hängt nicht am Laufzeitzustand der Instanz: Dateien hochladen geht auch bei gestopptem Server.

- Token bleibt gleich. Der Web-Token wird nur beim allerersten Start erzeugt und danach immer aus
  `~/.config/polypanel/token` gelesen - Neustart, Update und Selbst-Update ändern ihn nicht. Alte Links
  funktionieren also weiter; ein neuer Token entsteht erst, wenn die Datei gelöscht wird.
- Instanz-JSON kennt `sftp_enabled`, `sftp_user`, `sftp_password`, `sftp_port`; die Adresse
  `sftp://benutzer@host:port` steht auf der Karte, FileZilla-kompatibel (SFTP, kein FTP).

### Voraussetzung
- `asyncssh` (z. B. `apt install python3-asyncssh`). Fehlt es, läuft das Panel unverändert weiter,
  nur der SFTP-Dienst meldet im Panel-Log, was fehlt.

## [0.14] - 2026-11-13

- Karte und RCON stehen jetzt auf jeder Instanzkarte. Die Zeile zeigte den Kartennamen nur bei
  ASA-Instanzen - bei ARK: Survival Evolved, Satisfactory, 7D2D und Space Engineers fehlten Karte und
  RCON-Port. Jetzt gilt für alle: `<Karte> · <Spiel> · Port <n> · RCON <n>`, leere Angaben fallen weg.

## [0.13] - 2026-11-13

- Download-Geschwindigkeit im Installationsfenster. Neben Schritt und Prozent steht jetzt die
  aktuelle Rate in MB/s - berechnet aus den Byte-Zahlen der steamcmd-Zeilen und geglättet, damit
  die Anzeige nicht springt.

## [0.12] - 2026-11-13

- Instanzen starten nach der Installation nicht mehr von selbst. Der Supervisor wurde direkt
  nach der Installation aktiviert; weil ein frisch installierter Server noch nie lief, deutete er
  „Prozess weg" als Absturz und fuhr den Server sofort hoch. Jetzt wird die Instanz vor dem
  Dienststart als „gestoppt" markiert (`runner.mark_stopped`) - Start nur noch über „Start" im
  Panel. Der Marker verschwindet beim Start, die Absturz-Erkennung arbeitet danach wie gewohnt;
  auch nach einem Systemstart bleibt eine nie gestartete Instanz aus.

## [0.11] - 2026-11-13

### Überblick
Grobe Zusammenfassung dessen, was in den Panels steckt.

- Zwei Panels, ein Unterbau: AscendedPanel für ARK: Survival Ascended, PolyPanel für ASA, ASE,
  Satisfactory, 7 Days to Die und Space Engineers. Bedienung im Browser, Dienst auf dem Server.
- **Dashboard:** Instanzkarten mit Status, Karte, Ports, Build, CPU/RAM, Spielern und Laufzeit;
  Start, Restart, Update, Stop und Löschen direkt auf der Karte, Knöpfe sperren sich nach Zustand
  (läuft Stop, ist nur noch Menü frei usw.).
- **Instanzseite:** Live-Log, Konfigurationseditor mit Sicherung und Prüfung (INI-Werte als Formular
  oder roh), Mod-Verwaltung mit CurseForge-Suche/Update-Prüfung, Backups, Snapshots, Zeitplan und
  RCON-Konsole mit Ein-Klick-Befehlen.
- **Spieler:** Liste mit Kick, Ban, Whitelist und Gegenstände verteilen - Katalog mit Suche und
  Mengenfenster; die nötige Spieler-ID (ARKID) wird aus den `.arkprofile`-Dateien gelesen, weil
  ARK per RCON nur die EOS-ID liefert.
- **Sperren:** eigenes Fenster „Gesperrte Spieler" mit Entbannen je Zeile und ehrlichem Hinweis,
  warum ARK seine Ban-Liste nicht über RCON herausgibt.
- **Betrieb:** Absturz-Erkennung mit automatischem Neustart, Discord-Benachrichtigungen,
  Sprache Deutsch/Englisch jederzeit umschaltbar, mehrere Instanzen in einem Prozess.
- **Fehlermeldungen:** Knopf im Panel, Meldung geht an den Betreiber (Webhook, nur auf der Konsole
  setzbar) - mit Version, Instanz, System und Logauszug, Passwörter entfernt.

- Space Engineers startet nicht mehr im Experimental-Modus. SE prüft beim Start Prozessorkerne,
  Takt und RAM (`ProcessorCount >= 3`, `CPUFrequency >= 3.2 GHz`, mindestens 6 GB RAM) und erzwingt
  sonst Experimental - Gäste werden dann abgewiesen, bis sie Experimental in ihren Spieloptionen
  einschalten. Den Takt liest SE per WMI, das unter Wine aus `/proc/cpuinfo` gespeist wird, und VMs
  melden dort z. B. 2095 MHz. PolyPanel baut beim Start jetzt einen kleinen LD_PRELOAD-Shim
  (`~/.local/share/polypanel/se-cpufix/fakecpu.so`), der Wine 3.6 GHz meldet; im Serverlog steht
  danach `Experimental mode: No`. Voraussetzung ist ein C-Compiler (`build-essential`/`gcc`) -
  fehlt er, bleibt alles wie bisher und das Startlog sagt es.
- Hinweis-Popup zum Experimental-Modus entfernt. Seit der Server die Hardwareprüfung besteht, war
  das Fenster „Server läuft im Experimental-Modus" (plus die Warnleiste im Einstellungsreiter) nur noch
  im Weg - es legte sich über die ganze Seite und schluckte Klicks. Beides ist raus, samt
  `/api/experimental` und den zugehörigen Sprachschlüsseln; am Feld `ExperimentalMode` steht weiter
  „wirksam: AN/aus" aus dem Serverlog, falls SE doch einmal selbst umschaltet.
- „Installieren" öffnet wieder den Fortschritt. Lag der zuletzt gemerkte Reiter auf
  „Einstellungen", verdeckte er das Installationsfenster - der Klick wirkte, als lande man in den
  Einstellungen, während im Hintergrund korrekt installiert wurde. Während einer laufenden
  Installation schaltet die Instanzseite jetzt selbst auf „Übersicht" mit Balken und Log.
- Frische Installation startet jetzt wirklich ohne Experimental. Die Vorlage lieferte
  `PhysicsIterations 1` und `BlockLimitsEnabled NONE`, neue Instanzen zusätzlich `MaxPlayers 20` -
  drei Abweichungen vom Vanilla-Satz, wegen denen SE von sich aus auf Experimental schaltet
  (`Experimental mode reason: MaxPlayers, PhysicsIterations, BlockLimitsEnabled`). Vorlage und
  Instanz-Vorgabe sind jetzt Vanilla: Physics 8, Block-Limits GLOBALLY, 16 Spieler; dass mehr als
  16 Spieler Experimental erzwingt, steht als Hinweis am Feld.
- Löschen blockiert die Oberfläche nicht mehr. Stoppen (SE speichert bis zu 90 s) und das
  Entfernen mehrerer GB laufen jetzt als Hintergrund-Job; die Karte zeigt „Server wird gestoppt …",
  dann „Serverdateien werden gelöscht …" und am Ende die freigegebene Größe. Jeder Löschvorgang steht
  außerdem mit Zeitstempel und freigegebenen MB im `panel.log`.
- Wine wird im Installer ohne Rückfrage installiert - wie Xvfb und `gcc`. Die Frage „Wine
  installieren?" wurde erfahrungsgemäß mit „nein" beantwortet, danach startete kein Windows-Spiel.
