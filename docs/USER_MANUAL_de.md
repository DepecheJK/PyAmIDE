# PyAmIDE 1.0.0 — Benutzerhandbuch

**Autor:** Jarek Karaszewski · <jaroslaw.karaszewski@gmail.com>

Dieses Handbuch gibt es auch als AmigaGuide. Das Programm öffnet es in der Sprache, die in den
Einstellungen gewählt ist (Polnisch, Englisch, Deutsch, Französisch, Spanisch).

PyAmIDE ist ein Editor und eine Entwicklungsumgebung für MicroPython-Programme auf dem Amiga.

## 1. Was du brauchst

- einen Amiga mit 68020 oder besser (z. B. A1200), AmigaOS 3.0 oder neuer
- für das Internet (Pakete, KI-Chat): einen TCP/IP-Stack mit `bsdsocket.library`
- für den KI-Chat über HTTPS: AmiSSL 6.2 oder neuer, einen schnelleren Prozessor und mindestens 8 MB Fast-Speicher

## 2. Installation

1. Öffne die Schublade `PyAmIDE-Install`.
2. Starte `Install` (Doppelklick oder `Execute Install` in der Shell).
3. Der Installer stellt keine Fragen. Standardziel ist `SYS:PyAmIDE`; andere Schublade: `Execute Install Work:PyAmIDE`.

### MicroPython und AmiSSL

Das PyAmIDE-Paket enthält weder MicroPython noch AmiSSL. Fehlen sie und hat der Amiga ein funktionierendes
TCP/IP, lädt der Installer sie selbst aus dem Internet (bis 6 MB):

- MicroPython 1.28 aus dem Aminet,
- AmiSSL 6 aus dem Aminet; danach öffnet sich der AmiSSL-Installer (braucht `C:Installer` von den AmigaOS-Disketten),
- MicroPython 1.29 von GitHub (erst wenn AmiSSL und die Zuweisung `AmiSSL:` funktionieren).

Ohne Netz lädst du die Dateien selbst und legst sie vor dem Start von `Install` in `PyAmIDE-Install/src`:

| Port | Woher | Welche Datei | Speichern als |
|---|---|---|---|
| 1.28 (Vorgabe), Fabrice Labatut | Aminet, `micropython.lha` | `micropython/micropython` | `src/micropython128` |
| 1.29, Simon Dick | GitHub, `.lha`-Archiv | `micropython.standard` aus dem Archiv | `src/micropython129` |

1.28: https://aminet.net/package/dev/lang/micropython

MicroPython for AmigaOS (m68k), by Fabrice Labatut: a port of MicroPython 1.28 for AmigaOS 3.0 or higher and a 68020 or better. It includes networking, HTTPS through AmiSSL, ARexx and native AmigaOS requesters. MIT licence.

Aminet: dev/lang/micropython.lha

Source: https://github.com/OoZe1911/micropython-amiga-port

Die neue Ausgabe der Portierung 1.28 bringt Gleitkommazahlen doppelter Genauigkeit, funktionierendes `time.ticks_ms()` und `ticks_us()` sowie die Prüfung von TLS-Zertifikaten. Für HTTPS braucht sie AmiSSL 6.2 oder neuer (AmiSSL 5 geht nicht mehr), und die Uhr des Amiga muss richtig gehen, sonst werden gültige Zertifikate abgelehnt.

1.29: https://github.com/sidick/micropython/releases/tag/v1.29.0-amiga

AmiSSL 6 (nur für HTTPS; Port 1.28 braucht 6.2 oder neuer): https://aminet.net/package/util/libs/AmiSSL-v6-OS3

Nach der Installation kannst du dieselben Dateien direkt nach `SYS:PyAmIDE/lib` kopieren. Fenster, Grafik
und `asyncio` brauchen 1.29.

**Kein TCP/IP-Stack?** Das kostenlose AmiTCP 3.0b2 gibt es im Aminet:
https://aminet.net/package/comm/net/AmiTCP-bin-30b2
Entpacken, Schublade öffnen und `Install_AmiTCP` starten. Du brauchst einen SANA-II-Treiber für die
Netzwerkkarte (oder ein Modem) und die Adressen deines Netzes.

### Speicherplatz

| Was | Wie viel |
|---|---|
| PyAmIDE mit beiden MicroPython-Ports | ca. 2 MB |
| AmiSSL 6 (in `SYS:AmiSSL`) | ca. 6 MB |
| freier Platz während der Installation mit Downloads | ca. 30 MB |

### Sprache des Installers

Zuerst fragt der Installer nach der Sprache (Polnisch, Englisch, Deutsch, Französisch, Spanisch), meldet sich
in ihr und stellt sie in PyAmIDE ein, wenn es noch keine Einstellungsdatei gibt. In der Shell überspringt
`Execute Install SYS:PyAmIDE de` (`pl`, `en`, `fr`, `es`) die Frage.

### Installationsdiskette

`PyAmIDE-floppy.adf` ist eine 880-KB-Diskette mit dem Festplatten-Installer. MicroPython, AmiSSL und
AmigaOS-Dateien sind nicht darauf. Workbench booten, Diskette einlegen und `Install` doppelklicken (oder
`Execute PyAmIDE:Install`). Fehlendes lädt der Installer aus dem Netz; ohne Netz sagt er, was du holen und
wohin du es kopieren musst (nach `SYS:PyAmIDE/lib`).

## 3. Das erste Programm

PyAmIDE öffnet sich in einem Fenster auf der Workbench. Einen eigenen Bildschirm wählst du unter
**Datei → Einstellungen** ("Automatisch" bedeutet ein Fenster auf der Workbench).

Beim Start erscheint ein Begrüßungsbild ohne Rahmen mit Version und Autor. Es verschwindet nach etwa
einer Sekunde, bei einem Klick oder Tastendruck. **Hilfe → Über** zeigt dasselbe Bild.
**Hilfe → Handbuch** öffnet dieses Handbuch (MultiView).

1. Starte `PyAmIDE`.
2. Tippe `print("Hallo")`.
3. Drücke **F5**. Das Programm fragt nach einem Dateinamen und zeigt das Ergebnis in einem Bereich unten
   im Fenster. Er erscheint nur, wenn das Programm etwas ausgibt (Text oder Fehler). Lange Zeilen
   schiebst du mit dem Regler unter dem Text (Pfeile `<` `>`, Ziehen mit der Maus) oder mit
   **Shift+←/→**. Nach dem Ende öffnet **Enter** die REPL, **F10** schließt den Bereich.

### Nackter A1200 (2 MB Chip, kein Fast-RAM)

Textprogramme, REPL und Debugger laufen wie gewohnt in der IDE.

Ein Programm mit Fenster oder eigenem Bildschirm (mit `amigaui`, `OpenWindow` oder `OpenScreen`) passt
nicht neben die IDE in den Speicher. Deshalb nach F5:

1. PyAmIDE fragt nach dem Speichern offener Karten und beendet sich,
2. kurz darauf startet das Programm,
3. nach dessen Ende kommt PyAmIDE mit derselben Datei zurück (die anderen Karten öffnest du selbst).

Meldungen und Fehler des Programms erscheinen in einem eigenen Fenster "PyAmIDE output". Der Debugger
kann auf so einer Konfiguration kein Programm mit Fenster bedienen. Ein größeres Programm braucht etwas
Ladezeit (Amber etwa eine halbe Minute).

Der KI-Chat über `https://` braucht mindestens 6 MB Fast-RAM (praktisch 8 MB). Sonst ist das Menü **AI**
grau. Ein Modell unter einer `http://`-Adresse (z. B. im eigenen Netz) sperrt das Menü nicht; mit 2 MB
wurde das nicht getestet.

## 4. Der Editor

- **Vorschläge:** zu tippen beginnen und **Tab** drücken.
- **Bausteine:** Kürzel tippen und **Tab** drücken.

| Kürzel | Fügt ein |
|---|---|
| `cls` | eine Klasse |
| `def` | eine Funktion |
| `main` | das Hauptprogramm |
| `for`, `while` | Schleifen |
| `try`, `with` | Fehlerbehandlung, Datei lesen |
| `init` | einen Konstruktor |
| `req` | eine Meldung |
| `lib` | einen Aufruf einer Amiga-Bibliothek |
| `win` | ein Fenster mit Bedienelementen: Text- und Zahlenfeld, Liste, Regler, Schalter, Palette, Knöpfe, Zoom, Größe (1.29) |

- **Sprechblase:** Maus über einer Python-Anweisung ruhen lassen (z. B. `print`, `os.listdir`); die Zeit
  stellst du unter **Einstellungen → Tipp nach** ein, Vorgabe 2 s. Du siehst Syntax und Beschreibung
  (Polnisch oder Englisch). Ein Klick auf die Blase öffnet in MultiView eine Seite mit Beispiel.
- **Symbol-Browser:** **Sicht → Symbol-Browser**. Die Liste umfasst die aktuelle Datei und die übrigen
  `*.py` ihrer Schublade (ohne Unterschubladen). Eintrag markieren und **Gehe zu** wählen.
- **Nach einem Punkt:** nach `self.`, einem Objekt einer eigenen Klasse, einem eigenen Modul aus
  derselben Schublade und einem Klassennamen werden deren Mitglieder angeboten (ohne Vererbung).
- **Fenster:** **Esc** schließt das Frage-Fenster, die Einstellungen, das Ersetzen-Fenster und die Listenfenster.
- **Dateigröße:** die Grenze hängt vom Fast-Speicher ab (ohne Fast 64 KB); eine zu große Datei wird
  nicht geladen.
- **Markieren:** Shift + Pfeile, Ziehen mit der Maus, Doppelklick auf ein Wort.
- **Zwischenablage und Rückgängig:** Ctrl-X, Ctrl-C, Ctrl-V, Ctrl-Z, Ctrl-Y.
- **Ersetzen:** **Ctrl-R**, Suchtext und Ersatz eingeben, **Weiter**, **Ersetzen** oder **Alle** wählen.
- **Schreibweise:** **Bearbeiten → Text** macht die Markierung klein oder groß oder kehrt sie um (ohne
  Markierung: das Wort unter dem Cursor).
- **Docstring:** Cursor in eine Funktion oder Klasse setzen und **Bearbeiten → Docstring** wählen. Das
  Wort "Summary." ist markiert, Tippen ersetzt es sofort. Ein Skript-Docstring kommt an den Dateianfang.
- **Werkzeugleiste:** von oben: neu, öffnen, speichern, rückgängig, wiederholen, ausschneiden, kopieren,
  einfügen, suchen, ersetzen, starten, Terminal.
- **Untere Leiste:** Zeile, Spalte, Anzahl der Zeilen und Zeichen.

### Karten und Dateien
Offene Dateien stehen in der Kartenleiste. Ein Klick auf den Namen (oder **Ctrl-T**) wechselt die Karte,
**×** (oder **Ctrl-W**) schließt sie, `*` zeigt ungesicherte Änderungen. **Datei → Letzte Dateien** zeigt
die 8 zuletzt benutzten. Ungesicherte Karten werden etwa alle 30 s in die Programmschublade kopiert;
nach einem Absturz fragt die IDE, ob sie wiederhergestellt werden sollen.
**Datei → Speichern als** schlägt den Namen der aktuellen Datei vor; bevor eine andere vorhandene Datei überschrieben wird, fragt die IDE nach.

### Durch den Code bewegen
- **Shift+F4** springt zur Definition des Wortes unter dem Cursor, **Shift+F3** zeigt seine Verwendungen.
- **Bearbeiten → Navigation und Projekt:** Suchen und Ersetzen in allen Karten und `*.py` der Schublade.
  Geänderte Dateien öffnen sich in Karten und müssen gesichert werden.
- **Ctrl-B** setzt ein Lesezeichen (`#`), **Ctrl-U** springt zum nächsten.
- **Shift+F6** klappt einen Block ein oder aus (`+`); ebenso ein Klick direkt hinter der Zeilennummer.
- **Ctrl-/** kommentiert die Zeile oder die markierten Zeilen ein oder aus.
- Die Klammer am Cursor und ihr Gegenstück werden hervorgehoben.

### Fehler und Debugger
Nach einem Fehler springt die IDE zur richtigen Zeile und zeigt die Meldung in der unteren Leiste.
**Programm → Syntax prüfen** prüft die Datei, ohne sie zu starten.

Einen Haltepunkt setzt du mit **Ctrl-P** oder einem Klick auf die Zeilennummer; **Shift+F5** startet den
Debugger. Ohne Haltepunkte hält er in der ersten Zeile. Befehle im Ausgabebereich:

| Eingabe | Wirkung |
|---|---|
| Enter | eine Anweisung, auch in Funktionen hinein |
| `n` | nächste Zeile ohne Funktionen zu betreten |
| `r` | bis zur Rückkehr aus der Funktion |
| `c` | weiter bis zum nächsten Haltepunkt |
| `v` | lokale und globale Variablen |
| `p Ausdruck` | berechnen und anzeigen |
| `b 12` | Haltepunkt in Zeile 12 setzen oder löschen |
| `l` | Code um die aktuelle Zeile |
| `q` | beenden |

Die vollständige Tastenliste steht in der eingebauten Hilfe (**F1**).

## 5. Menüs

| Menü | Inhalt |
|---|---|
| Datei | neu, öffnen, letzte Dateien, speichern, speichern als, Karten, Einstellungen, beenden |
| Bearbeiten | rückgängig, wiederholen, markieren, Zwischenablage, suchen, ersetzen, kommentieren, gehe zu Zeile, Navigation und Projekt, Text, Docstring |
| Sicht | Werkzeugleiste, REPL-Terminal, Terminal im eigenen Fenster, Symbol-Browser, Lesezeichen und Falten |
| Bausteine | fertige Codestücke |
| Programm | starten, Syntax prüfen, debuggen, Werkzeuge (Kapitel 12), Haltepunkt, Wahl von MicroPython 1.29 oder 1.28, Beispiel-Browser |
| Pakete | Bibliotheksliste, Installation nach Namen oder aus Datei, löschen |
| AI | Chat, Code einfügen, letzten Fehler beheben, neues Gespräch |
| Hilfe | Handbuch, Tasten, über |

## 6. Beispiele

Menü **Programm → Beispiel-Browser**. Ein Klick auf einen Eintrag zeigt Beschreibung, Anforderungen und
Dateiname. **Öffnen** lädt den Code in den Editor, **Starten** führt ihn sofort aus.
Braucht ein Beispiel den Port 1.29, schaltet **Starten** selbst um; zurück zu 1.28 geht es im Menü **Programm**. Die ersten Zeilen
jedes Beispiels nennen den verwendeten MicroPython-Port.

| Datei | Was sie tut | Braucht |
|---|---|---|
| `editor.py` | Texteditor mit Suche und Umbruch | 1.29 |
| `paint.py` | Malen, IFF speichern | 1.29 |
| `modplayer.py` | MOD-Spieler | 1.29, Paula, Chip-Speicher |
| `iiot_dashboard.py` | Diagramme aus MQTT-Daten (mit Demomodus) | 1.29, TCP/IP und Broker für echte Daten |
| `calculator.py` | Taschenrechner | 1.29 |
| `clock.py` | Uhr | 1.29 |
| `timer.py` | Stoppuhr und Kurzzeitwecker | 1.29 |
| `iffview.py` | IFF-Bildbetrachter | 1.29 |
| `filemanager.py` | Dateiverwaltung | 1.29 |
| `chart.py` | Diagramm aus CSV | 1.29 |
| `hexview.py` | Hex-Anzeige | 1.29 |
| `mqtt_client.py` | MQTT-Client | TCP/IP, Broker |
| `nettool.py` | DNS, Portscanner, TCP | TCP/IP |
| `passwords.py` | Passwortverwaltung (Beispiel, nicht geprüft) | 1.28 oder 1.29 |
| `todo.py`, `contacts.py`, `budget.py` | Aufgaben, Adressen, Budget | 1.28 oder 1.29 |
| `find_in_files.py`, `duplicates.py`, `backup.py` | Arbeit mit Dateien | 1.28 oder 1.29 |
| `webserver.py` | Webserver | TCP/IP |
| `download.py` | Herunterladen über http/https | TCP/IP, AmiSSL für https |
| `chat.py` | Chat im lokalen Netz | TCP/IP, zweiter Rechner |
| `ntp_clock.py` | Uhrzeit aus dem Internet | TCP/IP |
| `sysinfo.py` | Angaben zum Rechner | 1.28 oder 1.29 |
| `unitconv.py` | Einheitenrechner | 1.28 oder 1.29 |
| `csvview.py`, `jsonview.py`, `logview.py` | Betrachter für CSV, JSON und Logs | 1.29 |
| `diskusage.py` | was Platz auf der Platte belegt | 1.29 |
| `renamer.py` | viele Dateien auf einmal umbenennen | 1.28 oder 1.29 |
| `calendar_view.py`, `snake.py`, `mines.py` | Kalender, Schlange, Minensucher | 1.29 |

### IoT

| Datei | Was sie tut | Braucht |
|---|---|---|
| `modbus_client.py` | Modbus-TCP-Register lesen und schreiben | TCP/IP, Gerät oder Simulator |
| `modbus_server.py` | Simulator eines Modbus-TCP-Geräts | TCP/IP |
| `sensor_logger.py` | MQTT-Daten in eine CSV-Datei mit Alarmen | TCP/IP, Broker |
| `thermostat.py` | Heizungsthermostat mit Zonen (simulierte Daten) | 1.29 |
| `tasmota.py` | Tasmota-Steckdosen und -Relais | TCP/IP, Gerät |
| `rest_sensor.py` | Messwerte des Amiga als JSON über HTTP | TCP/IP |
| `host_monitor.py` | prüft, ob Geräte im Netz antworten | TCP/IP |
| `lora_decoder.py` | Decoder für LoRaWAN-Daten (Cayenne LPP) | 1.28 oder 1.29 |
| `gps_nmea.py` | GPS-Position aus Datei oder serieller Schnittstelle | 1.28 oder 1.29 |

## 7. Was von MicroPython kommt und was von PyAmIDE

Nicht alles, was die Beispiele importieren, gehört zu MicroPython.

| Modul | Herkunft | Aufgabe |
|---|---|---|
| `time`, `sys`, `os`, `gc`, `socket`, `struct` und andere Standardmodule | MicroPython-Port | normales Python |
| `amiga`, `_amiga` | MicroPython-Port 1.29 | Zugriff auf Amiga-Bibliotheken und Speicher |
| `amigalite` | **PyAmIDE** | leichter Ersatz für `amiga`, lädt schneller |
| `amigaui` | **PyAmIDE** | einfache Fenster, Menüs und Ereignisse |

`amigaui` und `amigalite` sind in Python geschrieben, ohne Assembler oder C. Sie brauchen MicroPython
1.29. Im Paket liegen sie übersetzt als `amigaui.mpy` und `amigalite.mpy`.

Ein Beispiel, das sie braucht, sagt das in seinem Kopf.

Aus PyAmIDE gestartete Programme finden diese Bibliotheken selbst. Ein eigenes Programm außerhalb von
PyAmIDE braucht beide `.mpy`-Dateien in seiner Schublade (in `examples` liegen sie schon). `amigaui`
braucht `amigalite`.

Im eigenen Programm funktioniert `import amiga` mit dem Port 1.29 allein. `import amigalite as amiga`
startet schneller, braucht aber die Datei aus PyAmIDE; Funktionen außerhalb seiner Liste werden aus
`amiga` nachgeladen.

## 8. Bibliotheken

Menü **Pakete → Bibliotheksliste**: Eintrag wählen und **Installieren** drücken. Mit **Anderer Name**
tippst du ein Paket ein, das nicht in der Liste steht. Die Bibliotheken stammen aus micropython-lib;
nicht alle wurden auf dem Amiga getestet.

## 9. KI-Chat

1. **F7** öffnet den Chat.
2. Frage eintippen und erneut **F7** drücken.
3. **F9** fügt den Code der Antwort ins Programm ein. Vorher zeigt ein Fenster die Änderungen: `-`-Zeilen
   verschwinden, `+`-Zeilen kommen hinzu. **Übernehmen** bestätigt, **Abbrechen** verwirft.

**AI → Letzten Fehler beheben** (oder der Knopf **[ KI: beheben ]** im Kopf des Ausgabebereichs) schickt
den Fehler des letzten Laufs in den Chat.

Das Standardmodell ist kostenlos (OVHcloud, 2 Fragen pro Minute). Ein anderes stellst du unter
**Datei → Einstellungen** ein. Die Frage geht zusammen mit dem Code an den gewählten Server.

**Das kostenlose Modell ohne Schlüssel** (Server `.ovh.`, leeres Schlüsselfeld) nimmt bis zu 1000
Zeichen an. Die IDE schickt dann nur die letzte Frage und hängt den Code an, wenn er bis 600 Zeichen hat
(ganze Datei oder markierter Block). Das frühere Gespräch wird nicht gesendet. Mit Schlüssel gilt die
Grenze nicht.

**Datei → Einstellungen → KI-Code** bestimmt, wo Code eingefügt wird: fragen, am Dateianfang oder hinter
dem Block mit dem Cursor.

### Modellprofile und eine ganze Anwendung
In den **Einstellungen** hält das Feld **Profil** bis zu 8 Modelle. Neu: `+` drücken, Adresse, Name und
Schlüssel eingeben, dann **Speichern**. `-` entfernt das gewählte Profil.

**AI → Anwendung erstellen** fragt nach einer Beschreibung, zeigt dann die Dateiliste und fragt nach
einer Schublade (ein bloßer Name landet in `projekty/` neben dem Programm). Eine vorhandene Schublade
überschreibt die IDE nicht. **AI → Dateien aus Antwort erstellen** speichert erneut aus der letzten
Antwort.

### Farben
**Einstellungen → Farben**: Auto, System, Dunkel, Hell. Farbschemata wirken ab 16 Bildschirmfarben,
voll ab 256.

## 10. REPL-Terminal und Programmausgabe

**F10** (oder **Sicht → REPL-Terminal**) öffnet MicroPython unten im Fenster. Ein Klick ins Terminal gibt
ihm die Tastatur, ein Klick in den Text führt zum Editor zurück. Die Höhe änderst du durch Ziehen der
Leiste "REPL". **F10** versteckt das Terminal, Python läuft weiter und behält die Variablen. Nach dem
Verlassen von Python (Ctrl-D) startet **Enter** es neu. **Sicht → Terminal im eigenen Fenster** verlegt
es in ein eigenes Fenster.

## 11. Wenn etwas nicht geht

| Anzeichen | Abhilfe |
|---|---|
| Chat: "https braucht AmiSSL 5/6" | AmiSSL installieren, Zuweisung `AmiSSL:` prüfen |
| Chat wartet lange | auf einem nackten A1200 geht HTTPS praktisch nicht |
| "Keine Zwischenablage" | `DEVS:clipboard.device` und Zuweisung `CLIPS:` nötig |
| "SYS:Utilities/MultiView fehlt" | die Blase öffnet die Hilfe mit MultiView der Workbench |
| Programm mit Fenster startet nicht | MicroPython 1.29 einstellen |

## 12. Werkzeuge und Projekte

Menü **Programm → Werkzeuge**. Jedes Werkzeug arbeitet mit der im Editor offenen Datei; nach dem
Schließen kommt die IDE zurück. Sie laufen auf einem nackten A1200. Die Texte in den Werkzeugfenstern
sind englisch.

| Werkzeug | Aufgabe |
|---|---|
| Projekt | New, Open, Docs, Version, Package |
| Fenster-Designer | Knöpfe, Texte, Felder und Häkchen mit der Maus anordnen; Make code sichert das Programm |
| Grafikeditor | Zeichnen auf eigenem Bildschirm mit eigener Palette, Animationsbilder, Sichern als .py |
| Dateiverlauf | die letzten 5 Fassungen einer Datei, vergleichen und zurückholen |
| Zeitmessung | Zeit je Funktion eines Programms; Return schließt das Ergebnis |
| Programm packen | eine Schublade zum Weitergeben, mit MicroPython und Piktogramm |

### Projekt

Typ wählen (Console, Window, Game, IoT) und **New** drücken. Es entsteht eine Schublade:

| Element | Inhalt |
|---|---|
| `main.py` | Programmstart |
| `app/` | Module und Versionsnummer |
| `tests/` | Prüfungen, mit F5 gestartet |
| `docs/` | Dokumentation |
| `project.ini`, `README.md`, `CHANGELOG.md` | Beschreibung und Änderungsgeschichte |

**Docs** erzeugt `docs/API.md` aus den Docstrings. **Version** fragt nach neuer Nummer und
Änderungsbeschreibung. **Package** erzeugt ein Paket. Zum Packen als LhA ist `C:LhA` nötig.

## 13. Lizenz

PyAmIDE steht unter der MIT-Lizenz, © 2026 Jarek Karaszewski. Der vollständige Text liegt in der Datei `LICENSE` neben dem Programm. Die MicroPython-Portierungen und AmiSSL gehören nicht zum Paket und haben eigene Lizenzen.

## Autor

PyAmIDE stammt von Jarek Karaszewski. Eine Idee oder einen Fehler gefunden? Schreib mir, jeder Hinweis macht PyAmIDE besser: <jaroslaw.karaszewski@gmail.com>
