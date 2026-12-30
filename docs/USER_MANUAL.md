# PyAmIDE 1.0.0 — instrukcja użytkownika

**Autor:** Jarek Karaszewski · <jaroslaw.karaszewski@gmail.com>

Ta instrukcja jest też w formacie AmigaGuide: `PyAmIDE.guide`. Program otwiera ją w języku wybranym
w ustawieniach (polski, angielski, niemiecki, francuski, hiszpański).

PyAmIDE to edytor i środowisko do pisania programów w MicroPythonie na Amidze.

## 1. Czego potrzebujesz

- Amiga z procesorem 68020 lub nowszym (np. A1200), AmigaOS 3.0 lub nowszy
- do internetu (pakiety, czat AI): stos TCP/IP z `bsdsocket.library`
- do czatu AI przez HTTPS: AmiSSL 6.2 lub nowszy, szybszy procesor i co najmniej 8 MB pamięci Fast

## 2. Instalacja

1. Otwórz szufladę `PyAmIDE-Install`.
2. Uruchom `Install` (dwuklik albo `Execute Install` w Shellu).
3. Instalator o nic nie pyta. Domyślnie program trafia do `SYS:PyAmIDE`; inny katalog: `Execute Install Work:PyAmIDE`.

### MicroPython i AmiSSL

W paczce PyAmIDE nie ma MicroPythona ani AmiSSL. Gdy ich brakuje, a Amiga ma działający TCP/IP, instalator
sam pobiera je z internetu (do 6 MB):

- MicroPython 1.28 z Aminetu,
- AmiSSL 6 z Aminetu; potem otwiera się instalator AmiSSL (potrzebny `C:Installer` z płyt AmigaOS),
- MicroPython 1.29 z GitHuba (dopiero gdy działa AmiSSL i przypisanie `AmiSSL:`).

Bez sieci pobierz pliki sam i przed uruchomieniem `Install` włóż je do `PyAmIDE-Install/src`:

| Port | Skąd pobrać | Który plik | Jako |
|---|---|---|---|
| 1.28 (domyślny), Fabrice Labatut | Aminet, `micropython.lha` | `micropython/micropython` | `src/micropython128` |
| 1.29, Simon Dick | GitHub, archiwum `.lha` | `micropython.standard` z archiwum | `src/micropython129` |

1.28: https://aminet.net/package/dev/lang/micropython

MicroPython for AmigaOS (m68k), by Fabrice Labatut: a port of MicroPython 1.28 for AmigaOS 3.0 or higher and a 68020 or better. It includes networking, HTTPS through AmiSSL, ARexx and native AmigaOS requesters. MIT licence.

Aminet: dev/lang/micropython.lha

Source: https://github.com/OoZe1911/micropython-amiga-port

W nowym wydaniu port 1.28 ma liczby zmiennoprzecinkowe podwójnej precyzji, działające `time.ticks_ms()` i `ticks_us()` oraz sprawdza certyfikaty TLS. Do HTTPS wymaga AmiSSL 6.2 lub nowszego (AmiSSL 5 już nie działa), a zegar Amigi musi być ustawiony poprawnie, inaczej ważne certyfikaty są odrzucane.

1.29: https://github.com/sidick/micropython/releases/tag/v1.29.0-amiga

AmiSSL 6 (tylko do HTTPS; port 1.28 wymaga 6.2 lub nowszego): https://aminet.net/package/util/libs/AmiSSL-v6-OS3

Po instalacji te same pliki można skopiować wprost do `SYS:PyAmIDE/lib`. Do okien, grafiki i `asyncio`
potrzebny jest 1.29.

**Nie masz stosu TCP/IP?** Darmowy AmiTCP 3.0b2 pobierzesz z Aminetu:
https://aminet.net/package/comm/net/AmiTCP-bin-30b2
Rozpakuj go, otwórz szufladę i uruchom `Install_AmiTCP`. Potrzebny jest sterownik SANA-II karty sieciowej
(lub modem) oraz adresy Twojej sieci.

### Miejsce na dysku

| Co | Ile |
|---|---|
| PyAmIDE z obydwoma portami MicroPythona | ok. 2 MB |
| AmiSSL 6 (w `SYS:AmiSSL`) | ok. 6 MB |
| wolne miejsce na czas instalacji z pobieraniem | ok. 30 MB |

### Język instalatora

Na początku instalator pyta o język (polski, angielski, niemiecki, francuski, hiszpański); w tym języku
wyświetla komunikaty i ustawia go w PyAmIDE, jeśli nie ma jeszcze pliku ustawień. W Shellu:
`Execute Install SYS:PyAmIDE pl` (`en`, `de`, `fr`, `es`) pomija pytanie.

### Dyskietka instalacyjna

`PyAmIDE-floppy.adf` to dyskietka 880 KB z instalatorem na dysk twardy. Nie ma na niej MicroPythona, AmiSSL ani
plików AmigaOS. Uruchom Workbench, włóż dyskietkę i kliknij `Install` (albo `Execute PyAmIDE:Install`).
Brakujące składniki instalator pobiera z sieci, a bez sieci pisze, co ściągnąć i gdzie skopiować
(do `SYS:PyAmIDE/lib`).

## 3. Pierwszy program

PyAmIDE otwiera się w oknie na Workbenchu. Własny ekran wybierzesz w **Plik → Ustawienia**
(„Automatycznie” oznacza okno na Workbenchu).

Przy starcie pojawia się ekran powitalny bez ramki, z wersją i autorem. Znika sam po około sekundzie, po kliknięciu
lub po naciśnięciu klawisza. Tę samą grafikę pokazuje **Pomoc → O programie**. Instrukcję otwiera **Pomoc → Instrukcja** (program MultiView).

1. Uruchom `PyAmIDE`.
2. Wpisz `print("Cześć")`.
3. Naciśnij **F5**. Program poprosi o nazwę pliku, a wynik pokaże w panelu na dole okna.
   Panel pojawia się tylko wtedy, gdy program coś wypisze (tekst lub błąd). Długie linie przewiniesz
   suwakiem pod tekstem (strzałki `<` `>`, przeciąganie myszą) albo **Shift+←/→**. Po zakończeniu
   **Enter** otwiera REPL, a **F10** zamyka panel.

### Goła A1200 (2 MB Chip, bez Fast RAM)

Programy tekstowe, REPL i debugger działają w IDE jak zwykle.

Program z oknem lub własnym ekranem (taki, który używa `amigaui`, `OpenWindow` albo `OpenScreen`)
nie mieści się w pamięci obok IDE. Dlatego po F5:

1. PyAmIDE pyta o zapis niezapisanych kart i zamyka się,
2. po chwili rusza program,
3. po zamknięciu programu PyAmIDE wraca z tym samym plikiem (pozostałe karty trzeba otworzyć ponownie).

Komunikaty i błędy programu pojawiają się w osobnym oknie "PyAmIDE output". Debugger nie obsłuży
programu z oknem na takiej konfiguracji. Większy program potrzebuje chwili na załadowanie (Amber ok. pół minuty).

Czat AI przez `https://` wymaga co najmniej 6 MB Fast RAM (w praktyce 8 MB). Bez tego menu **AI** jest
wyszarzone. Model pod adresem `http://` (np. we własnej sieci) menu nie wyłącza; na 2 MB nie był sprawdzany.

## 4. Edytor

- **Podpowiedzi:** zacznij pisać i naciśnij **Tab**.
- **Snippety:** wpisz skrót i naciśnij **Tab**.

| Skrót | Co wstawia |
|---|---|
| `cls` | klasa |
| `def` | funkcja |
| `main` | program główny |
| `for`, `while` | pętle |
| `try`, `with` | obsługa błędów, odczyt pliku |
| `init` | konstruktor |
| `req` | okienko z komunikatem |
| `lib` | wywołanie biblioteki Amigi |
| `win` | okno z kontrolkami: pola tekstu i liczby, lista, suwaki, przełączniki, paleta, przyciski, zoom, rozmiar (1.29) |

- **Dymek:** zatrzymaj mysz nad poleceniem Pythona (czas ustawisz w **Ustawienia → Dymek po**, domyślnie 2 s) (np. `print`, `os.listdir`). Zobaczysz składnię
  i opis (po polsku lub angielsku). Kliknięcie w dymek otwiera w MultiView stronę z przykładem.
- **Eksplorator symboli:** **Widok → Eksplorator symboli**. Lista obejmuje bieżący plik i pozostałe `*.py`
  z jego katalogu (bez podkatalogów). Zaznacz pozycję i wybierz **Idź do**.
- **Po kropce:** po `self.`, obiekcie własnej klasy, własnym module z tego samego katalogu i nazwie klasy
  podpowiadane są ich składniki (bez dziedziczenia).
- **Okienka:** **Esc** zamyka okienko z pytaniem, ustawienia, okno zamiany i okna z listą.
- **Rozmiar pliku:** limit zależy od pamięci Fast Amigi (bez Fast 64 KB); za duży plik nie jest wczytywany.
- **Zaznaczanie:** Shift + strzałki, przeciąganie myszą, dwuklik na słowie.
- **Schowek i cofanie:** Ctrl-X, Ctrl-C, Ctrl-V, Ctrl-Z, Ctrl-Y.

- **Zamiana:** **Ctrl-R**, wpisz czego szukać i na co zamienić, wybierz **Znajdź**, **Zamień** lub **Wszystkie**.
- **Litery:** **Edycja → Tekst** zmienia na małe lub wielkie albo odwraca zaznaczenie (bez zaznaczenia: słowo pod kursorem).
- **Docstring:** ustaw kursor w funkcji lub klasie i wybierz **Edycja → Docstring**. Napis „Opis.” jest zaznaczony,
  więc pisanie od razu go zastępuje. Docstring skryptu trafia na początek pliku.
- **Pasek narzędzi:** od góry: nowy, otwórz, zapisz, cofnij, ponów, wytnij, kopiuj, wklej, szukaj, zamień, uruchom, terminal.
- **Dolna belka:** wiersz (W), kolumna (K), liczba linii i znaków.

### Karty i pliki
Otwarte pliki widać na belce tytułu. Kliknięcie w nazwę (lub **Ctrl-T**) przełącza kartę, **×** (lub **Ctrl-W**)
ją zamyka, `*` oznacza niezapisane zmiany. **Plik → Ostatnie pliki** pokazuje 8 ostatnio używanych.
Niezapisane karty są co ok. 30 s kopiowane do katalogu programu; po zawieszeniu Amigi IDE zapyta, czy je odzyskać.
**Plik → Zapisz jako** podpowiada nazwę bieżącego pliku; przed nadpisaniem innego, istniejącego pliku IDE pyta o zgodę.

### Poruszanie się po kodzie
- **Shift+F4** skacze do definicji słowa pod kursorem, **Shift+F3** pokazuje jego użycia.
- **Edycja → Nawigacja i projekt:** szukanie i zamiana we wszystkich kartach i plikach `*.py` z katalogu.
  Zmienione pliki otwierają się w kartach i trzeba je zapisać.
- **Ctrl-B** stawia zakładkę (`#`), **Ctrl-U** skacze do następnej.
- **Shift+F6** zwija lub rozwija blok (`+`); to samo robi klik tuż za numerem linii.
- **Ctrl-/** komentuje lub odkomentowuje linię albo zaznaczone linie.
- Nawias przy kursorze i jego para są podświetlone.

### Błędy i debugger
Po błędzie IDE skacze do właściwej linii i pokazuje komunikat na dolnej belce.
**Program → Sprawdź składnię** sprawdza plik bez uruchamiania.

Pułapkę ustawisz **Ctrl-P** albo klikając numer linii, a **Shift+F5** uruchamia debugger. Bez pułapek
zatrzymuje się na pierwszej linii. Polecenia w panelu wyniku:

| Wpisz | Działanie |
|---|---|
| Enter | jedna instrukcja, także w głąb funkcji |
| `n` | następna linia bez wchodzenia w funkcje |
| `r` | do powrotu z funkcji |
| `c` | dalej do następnej pułapki |
| `v` | zmienne lokalne i globalne |
| `p wyrażenie` | oblicz i pokaż |
| `b 12` | włącz lub wyłącz pułapkę w linii 12 |
| `l` | kod wokół bieżącej linii |
| `q` | zakończ |

Pełną listę klawiszy zawiera [README.md](../README.md) oraz pomoc w programie (**F1**).

## 5. Menu

| Menu | Zawartość |
|---|---|
| Plik | nowy, otwórz, ostatnie pliki, zapisz, zapisz jako, karty, ustawienia, koniec |
| Edycja | cofnij, ponów, zaznaczanie, schowek, szukaj, zamień, komentowanie, idź do linii, Nawigacja i projekt, Tekst, Docstring |
| Widok | pasek narzędzi, terminal REPL, terminal w osobnym oknie, eksplorator symboli, zakładki i zwijanie |
| Snippety | gotowe fragmenty kodu |
| Program | uruchom, sprawdź składnię, debuguj, Narzędzia (rozdział 12), pułapka, wybór MicroPythona 1.29 lub 1.28, eksplorator przykładów |
| Pakiety | lista bibliotek, instalacja po nazwie lub z pliku, usuwanie |
| AI | czat, wstawianie kodu, nowa rozmowa |
| Pomoc | instrukcja, klawisze, o programie |

## 6. Przykłady

Menu **Program → Eksplorator przykladow**. Po kliknięciu pozycji widać opis,
wymagania i nazwę pliku. **Otworz** ładuje kod do edytora, **Uruchom** od razu go startuje.
Jeśli przykład wymaga portu 1.29, **Uruchom** sam na niego przełącza; wrócisz do 1.28 w menu **Program**.

| Plik | Co robi | Wymaga |
|---|---|---|
| `editor.py` | edytor tekstu z szukaniem i zawijaniem | 1.29 |
| `paint.py` | malowanie, zapis IFF | 1.29 |
| `modplayer.py` | odtwarzacz MOD | 1.29, Paula, pamięć Chip |
| `iiot_dashboard.py` | wykresy z danych MQTT (ma tryb demo) | 1.29, TCP/IP i broker dla danych na żywo |
| `calculator.py` | kalkulator | 1.29 |
| `clock.py` | zegar | 1.29 |
| `timer.py` | stoper i minutnik | 1.29 |
| `iffview.py` | przeglądarka obrazków IFF | 1.29 |
| `filemanager.py` | menedżer plików | 1.29 |
| `chart.py` | wykres z CSV | 1.29 |
| `hexview.py` | podgląd szesnastkowy | 1.29 |
| `mqtt_client.py` | klient MQTT | TCP/IP, broker |
| `nettool.py` | DNS, skaner portów, TCP | TCP/IP |
| `passwords.py` | manager haseł (przykład, bez audytu) | 1.28 lub 1.29 |
| `todo.py`, `contacts.py`, `budget.py` | zadania, adresy, budżet | 1.28 lub 1.29 |
| `find_in_files.py`, `duplicates.py`, `backup.py` | praca z plikami | 1.28 lub 1.29 |
| `webserver.py` | serwer WWW | TCP/IP |
| `download.py` | pobieranie po http/https | TCP/IP, AmiSSL dla https |
| `chat.py` | czat w sieci lokalnej | TCP/IP, drugi komputer |
| `ntp_clock.py` | czas z internetu | TCP/IP |
| `sysinfo.py` | informacje o komputerze | 1.28 lub 1.29 |
| `unitconv.py` | przelicznik jednostek | 1.28 lub 1.29 |
| `csvview.py`, `jsonview.py`, `logview.py` | przeglądarki tabel CSV, plików JSON i logów | 1.29 |
| `diskusage.py` | co zajmuje miejsce na dysku | 1.29 |
| `renamer.py` | zmiana nazw wielu plików naraz | 1.28 lub 1.29 |
| `calendar_view.py`, `snake.py`, `mines.py` | kalendarz, wąż, saper | 1.29 |

### IoT

| Plik | Co robi | Wymaga |
|---|---|---|
| `modbus_client.py` | odczyt i zapis rejestrów Modbus TCP | TCP/IP, urządzenie lub symulator |
| `modbus_server.py` | symulator urządzenia Modbus TCP | TCP/IP |
| `sensor_logger.py` | dane z MQTT do pliku CSV z alarmami | TCP/IP, broker |
| `thermostat.py` | termostat stref ogrzewania (dane symulowane) | 1.29 |
| `tasmota.py` | gniazdka i przekaźniki Tasmota | TCP/IP, urządzenie |
| `rest_sensor.py` | odczyty Amigi jako JSON przez HTTP | TCP/IP |
| `host_monitor.py` | sprawdza, czy urządzenia w sieci odpowiadają | TCP/IP |
| `lora_decoder.py` | dekoder danych LoRaWAN (Cayenne LPP) | 1.28 lub 1.29 |
| `gps_nmea.py` | pozycja GPS z pliku lub portu szeregowego | 1.28 lub 1.29 |

## 7. Co jest z MicroPythona, a co z PyAmIDE

Nie wszystko, co przykłady importują, należy do MicroPythona.

| Moduł | Skąd | Co robi |
|---|---|---|
| `time`, `sys`, `os`, `gc`, `socket`, `struct` i inne standardowe | port MicroPythona | zwykły Python |
| `amiga`, `_amiga` | port MicroPythona 1.29 | dostęp do bibliotek i pamięci Amigi |
| `amigalite` | **PyAmIDE** | lekki zamiennik `amiga`, ładuje się szybciej |
| `amigaui` | **PyAmIDE** | proste okna, menu i zdarzenia |

`amigaui` i `amigalite` są napisane w Pythonie, bez asemblera i C. Potrzebują MicroPythona 1.29.
W paczce są skompilowane do plików `amigaui.mpy` i `amigalite.mpy`.

Przykład, który ich potrzebuje, ma to napisane w nagłówku.

Programy uruchamiane z PyAmIDE znajdują te biblioteki same. Własny program uruchamiany poza
PyAmIDE potrzebuje obu plików `.mpy` w swojej szufladzie (w szufladzie `examples` już są).
`amigaui` wymaga `amigalite`.

We własnym programie `import amiga` działa z samym portem 1.29. `import amigalite as amiga`
startuje szybciej, ale wymaga pliku z PyAmIDE; funkcje spoza jego listy doładowuje z `amiga`.

## 8. Biblioteki

Menu **Pakiety → Lista bibliotek**: wybierz pozycję i naciśnij **Zainstaluj**.
**Inna nazwa** pozwala wpisać pakiet spoza listy. Biblioteki pochodzą z micropython-lib;
nie wszystkie zostały sprawdzone na Amidze.

## 9. Czat AI

1. **F7** otwiera czat.
2. Napisz pytanie i naciśnij **F7** ponownie.
3. **F9** wstawia kod z odpowiedzi do programu. Wcześniej pokazuje okno zmian: linie `-` znikną,
   linie `+` dojdą. **Wstaw** zatwierdza, **Anuluj** porzuca.

**AI → Popraw ostatni blad** (albo przycisk **[ AI: popraw ]** w nagłówku panelu wyniku) wysyła błąd
ostatniego uruchomienia do czatu.

Domyślny model jest darmowy (OVHcloud, 2 pytania na minutę). Inny model ustawisz w
**Plik → Ustawienia**. Pytanie razem z kodem trafia na wybrany serwer.

**Darmowy model bez klucza** (serwer `.ovh.`, puste pole klucza) przyjmuje do 1000 znaków.
IDE wysyła wtedy tylko ostatnie pytanie, a kod dołącza, gdy ma on do 600 znaków
(cały plik albo zaznaczony blok). Wcześniejsza rozmowa nie jest wysyłana. Z kluczem
ograniczenie nie obowiązuje.

**Plik → Ustawienia → Kod z AI** wybiera miejsce wstawiania: pytaj, na początku pliku
albo za blokiem z kursorem.

### Profile modeli i cała aplikacja
W **Ustawieniach** pole **Profil** przechowuje do 8 modeli. Nowy: naciśnij `+`, wpisz adres, nazwę
i klucz, potem **Zapisz**. `-` usuwa wybrany profil.

**AI → Utwórz aplikację** pyta o opis, a po odpowiedzi pokazuje listę plików i prosi o katalog
(sama nazwa trafia do `projekty/` obok programu). Istniejącego katalogu IDE nie nadpisze.
**AI → Utwórz pliki z odpowiedzi** powtarza zapis z ostatniej odpowiedzi.

### Kolory
**Ustawienia → Kolory**: Auto, Systemowe, Ciemne, Jasne. Motywy działają od 16 kolorów ekranu,
pełny efekt od 256.

## 10. Terminal REPL i wynik programu

**F10** (lub **Widok → Terminal REPL**) otwiera MicroPythona na dole okna. Kliknięcie w terminal
daje mu klawiaturę, kliknięcie w tekst wraca do edytora. Wysokość zmienisz, przeciągając belkę „REPL”.
**F10** chowa terminal, a Python działa dalej i pamięta zmienne. Po wyjściu z Pythona (Ctrl-D)
**Enter** uruchamia go od nowa. **Widok → Terminal w osobnym oknie** przenosi go do własnego okna.

## 11. Gdy coś nie działa

| Objaw | Co zrobić |
|---|---|
| czat: „https wymaga AmiSSL 5/6” | zainstaluj AmiSSL, sprawdź przypisanie `AmiSSL:` |
| czat długo czeka | na gołej A1200 HTTPS praktycznie nie działa |
| „Brak schowka systemowego” | potrzebne `DEVS:clipboard.device` i przypisanie `CLIPS:` |
| „Brak SYS:Utilities/MultiView” | dymek otwiera pomoc przez MultiView z Workbencha |
| program z oknem nie startuje | ustaw MicroPython 1.29 |

## 12. Narzędzia i projekty

Menu **Program → Narzedzia**. Każde narzędzie działa z plikiem otwartym w edytorze, a po jego zamknięciu
wraca IDE. Działają na gołej A1200.

| Narzędzie | Co robi |
|---|---|
| Projekt | New, Open, Docs, Version, Package |
| Projektant okien | układanie przycisków, napisów, pól i pól wyboru myszą; Make code zapisuje program |
| Edytor grafiki | rysowanie na własnym ekranie z własną paletą, klatki animacji, zapis do .py |
| Historia pliku | 5 ostatnich wersji pliku, porównanie i przywrócenie |
| Pomiar szybkosci | czas funkcji programu; Return zamyka wynik |
| Paczka programu | szuflada gotowa do przekazania innym, z MicroPythonem i ikoną |

### Projekt

Wybierz typ (Console, Window, Game, IoT) i naciśnij **New**. Powstaje szuflada:

| Element | Zawartość |
|---|---|
| `main.py` | start programu |
| `app/` | moduły i numer wersji |
| `tests/` | sprawdzenia, uruchamiane F5 |
| `docs/` | dokumentacja |
| `project.ini`, `README.md`, `CHANGELOG.md` | opis i historia zmian |

**Docs** tworzy `docs/API.md` z docstringów. **Version** pyta o nowy numer i opis zmiany.
**Package** tworzy paczkę. Spakowanie do LhA wymaga `C:LhA`.

## 13. Licencja

PyAmIDE jest wydawane na licencji MIT, © 2026 Jarek Karaszewski. Pełny tekst znajdziesz w pliku `LICENSE` obok programu. Porty MicroPythona i AmiSSL nie wchodzą w skład paczki i mają własne licencje.

## Autor

PyAmIDE napisał Jarek Karaszewski. Masz pomysł albo widzisz błąd? Napisz do mnie, każda uwaga pomaga ulepszać PyAmIDE: <jaroslaw.karaszewski@gmail.com>
