# PyAmIDE 1.0.0 — user manual

**Author:** Jarek Karaszewski · <jaroslaw.karaszewski@gmail.com>

This manual is also available as AmigaGuide. The program opens it in the language chosen in the
settings (Polish, English, German, French, Spanish).

PyAmIDE is an editor and development environment for writing MicroPython programs on the Amiga.

## 1. What you need

- an Amiga with a 68020 or better (e.g. A1200), AmigaOS 3.0 or newer
- for the internet (packages, AI chat): a TCP/IP stack with `bsdsocket.library`
- for AI chat over HTTPS: AmiSSL 6.2 or newer, a faster processor and at least 8 MB of Fast memory

## 2. Installation

1. Open the `PyAmIDE-Install` drawer.
2. Run `Install` (double click, or `Execute Install` in a Shell).
3. The installer asks nothing. By default the program goes to `SYS:PyAmIDE`; another drawer: `Execute Install Work:PyAmIDE`.

### MicroPython and AmiSSL

The PyAmIDE package contains neither MicroPython nor AmiSSL. When they are missing and the Amiga has a
working TCP/IP, the installer downloads them itself (up to 6 MB):

- MicroPython 1.28 from Aminet,
- AmiSSL 6 from Aminet; the AmiSSL installer then opens (needs `C:Installer` from the AmigaOS disks),
- MicroPython 1.29 from GitHub (only once AmiSSL and the `AmiSSL:` assign work).

Without a network download the files yourself and put them into `PyAmIDE-Install/src` before running `Install`:

| Port | Where from | Which file | Save as |
|---|---|---|---|
| 1.28 (default), Fabrice Labatut | Aminet, `micropython.lha` | `micropython/micropython` | `src/micropython128` |
| 1.29, Simon Dick | GitHub, `.lha` archive | `micropython.standard` from the archive | `src/micropython129` |

1.28: https://aminet.net/package/dev/lang/micropython

MicroPython for AmigaOS (m68k), by Fabrice Labatut: a port of MicroPython 1.28 for AmigaOS 3.0 or higher and a 68020 or better. It includes networking, HTTPS through AmiSSL, ARexx and native AmigaOS requesters. MIT licence.

Aminet: dev/lang/micropython.lha

Source: https://github.com/OoZe1911/micropython-amiga-port

The new release of the 1.28 port brings double precision floats, working `time.ticks_ms()` and `ticks_us()`, and verification of TLS certificates. It needs AmiSSL 6.2 or higher for HTTPS (AmiSSL 5 no longer works), and the Amiga clock must be right, or valid certificates are refused.

1.29: https://github.com/sidick/micropython/releases/tag/v1.29.0-amiga

AmiSSL 6 (for HTTPS only; the 1.28 port needs 6.2 or newer): https://aminet.net/package/util/libs/AmiSSL-v6-OS3

After installation the same files can be copied straight into `SYS:PyAmIDE/lib`. Windows, graphics and
`asyncio` need 1.29.

**No TCP/IP stack?** Get the free AmiTCP 3.0b2 from Aminet:
https://aminet.net/package/comm/net/AmiTCP-bin-30b2
Unpack it, open the drawer and run `Install_AmiTCP`. You need a SANA-II driver for your network card (or a
modem) and the addresses of your network.

### Disk space

| What | How much |
|---|---|
| PyAmIDE with both MicroPython ports | about 2 MB |
| AmiSSL 6 (in `SYS:AmiSSL`) | about 6 MB |
| free space while installing with downloads | about 30 MB |

### Installer language

The installer first asks for the language (Polish, English, German, French, Spanish), shows its messages in it
and sets it in PyAmIDE if there is no settings file yet. In a Shell `Execute Install SYS:PyAmIDE en`
(`pl`, `de`, `fr`, `es`) skips the question.

### Install disk

`PyAmIDE-floppy.adf` is an 880 KB disk with the hard disk installer. It holds no MicroPython, no AmiSSL and
no AmigaOS files. Boot Workbench, insert the disk and double click `Install` (or `Execute PyAmIDE:Install`).
The installer downloads what is missing; without a network it says what to get and where to copy it
(into `SYS:PyAmIDE/lib`).

## 3. The first program

PyAmIDE opens in a window on Workbench. Choose its own screen in **File → Settings**
("Automatic" means a window on Workbench).

At start a splash screen without a frame shows the version and the author. It disappears after about a
second, on a click or on a key press. **Help → About** shows the same picture. **Help → User manual**
opens this manual (MultiView).

1. Start `PyAmIDE`.
2. Type `print("Hello")`.
3. Press **F5**. The program asks for a file name and shows the result in a panel at the bottom of the
   window. The panel appears only when the program prints something (text or an error). Scroll long
   lines with the slider below the text (arrows `<` `>`, dragging with the mouse) or **Shift+←/→**. When
   the program has ended, **Enter** opens the REPL and **F10** closes the panel.

### A bare A1200 (2 MB Chip, no Fast RAM)

Text programs, the REPL and the debugger work inside the IDE as usual.

A program with a window or its own screen (one that uses `amigaui`, `OpenWindow` or `OpenScreen`)
does not fit in memory next to the IDE. So after F5:

1. PyAmIDE asks to save unsaved tabs and quits,
2. a moment later the program starts,
3. when the program closes, PyAmIDE comes back with the same file (reopen the other tabs yourself).

Messages and errors of the program appear in a separate "PyAmIDE output" window. The debugger cannot
handle a program with a window on such a configuration. A bigger program needs a moment to load
(Amber about half a minute).

AI chat over `https://` needs at least 6 MB of Fast RAM (in practice 8 MB). Without it the **AI** menu
is greyed out. A model at an `http://` address (e.g. in your own network) does not disable the menu; it
was not tested with 2 MB.

## 4. The editor

- **Completion:** start typing and press **Tab**.
- **Snippets:** type the abbreviation and press **Tab**.

| Short | Inserts |
|---|---|
| `cls` | a class |
| `def` | a function |
| `main` | the main program |
| `for`, `while` | loops |
| `try`, `with` | error handling, reading a file |
| `init` | a constructor |
| `req` | a message requester |
| `lib` | a call to an Amiga library |
| `win` | a window with controls: text and number fields, list, sliders, switches, palette, buttons, zoom, size (1.29) |

- **Bubble:** rest the mouse over a Python statement (e.g. `print`, `os.listdir`); set the delay in
  **Settings → Hint after**, 2 s by default. You see the syntax and a description (Polish or English).
  A click on the bubble opens a page with an example in MultiView.
- **Symbol explorer:** **View → Symbol explorer**. The list covers the current file and the other `*.py`
  files of its drawer (no subdrawers). Mark an entry and choose **Go to**.
- **After a dot:** after `self.`, an object of your own class, your own module from the same drawer and
  a class name, their members are offered (inheritance is not followed).
- **Requesters:** **Esc** closes the question window, the settings, the replace window and the list windows.
- **File size:** the limit depends on the Fast memory of the Amiga (64 KB without Fast); a file that is
  too big is not loaded.
- **Selecting:** Shift + arrows, dragging with the mouse, double click on a word.
- **Clipboard and undo:** Ctrl-X, Ctrl-C, Ctrl-V, Ctrl-Z, Ctrl-Y.
- **Replace:** **Ctrl-R**, type what to find and what to put instead, choose **Find next**, **Replace** or **All**.
- **Letter case:** **Edit → Text** turns the selection to lower or upper case or reverses it (without a
  selection: the word under the cursor).
- **Docstring:** put the cursor in a function or class and choose **Edit → Docstring**. The word
  "Summary." is selected, so typing replaces it. A script docstring goes to the start of the file.
- **Toolbar:** from the top: new, open, save, undo, redo, cut, copy, paste, find, replace, run, terminal.
- **Bottom bar:** row, column, number of lines and characters.

### Tabs and files
Open files are shown in the tab bar. A click on a name (or **Ctrl-T**) switches the tab, **×** (or
**Ctrl-W**) closes it, `*` marks unsaved changes. **File → Recent files** shows the last 8 used.
Unsaved tabs are copied to the program drawer about every 30 s; after a crash of the Amiga the IDE asks
whether to restore them.
**File → Save as** suggests the name of the current file; before another existing file is overwritten the IDE asks.

### Moving around the code
- **Shift+F4** jumps to the definition of the word under the cursor, **Shift+F3** shows its uses.
- **Edit → Navigate and project:** find and replace in all tabs and `*.py` files of the drawer. Changed
  files open in tabs and have to be saved.
- **Ctrl-B** sets a bookmark (`#`), **Ctrl-U** jumps to the next one.
- **Shift+F6** folds or unfolds a block (`+`); a click just after the line number does the same.
- **Ctrl-/** comments or uncomments the line or the marked lines.
- The bracket at the cursor and its partner are highlighted.

### Errors and the debugger
After an error the IDE jumps to the right line and shows the message in the bottom bar.
**Program → Check syntax** checks the file without running it.

Set a breakpoint with **Ctrl-P** or a click on the line number; **Shift+F5** starts the debugger.
Without breakpoints it stops at the first line. Commands in the output panel:

| Type | Action |
|---|---|
| Enter | one statement, also into functions |
| `n` | next line without entering functions |
| `r` | until the function returns |
| `c` | continue to the next breakpoint |
| `v` | local and global variables |
| `p expression` | evaluate and show |
| `b 12` | set or clear a breakpoint on line 12 |
| `l` | code around the current line |
| `q` | quit |

The full list of keys is in the built-in help (**F1**).

## 5. Menus

| Menu | Contents |
|---|---|
| File | new, open, recent files, save, save as, tabs, settings, quit |
| Edit | undo, redo, selecting, clipboard, find, replace, commenting, go to line, Navigate and project, Text, Docstring |
| View | toolbar, REPL terminal, terminal in own window, symbol explorer, bookmarks and folding |
| Snippets | ready pieces of code |
| Program | run, check syntax, debug, Tools (chapter 12), breakpoint, choice of MicroPython 1.29 or 1.28, example explorer |
| Packages | library list, install by name or from a file, remove |
| AI | chat, inserting code, fixing the last error, new chat |
| Help | manual, keys, about |

## 6. Examples

Menu **Program → Example explorer**. A click on an entry shows the description, the requirements and
the file name. **Open** loads the code into the editor, **Run** starts it at once.
If an example needs port 1.29, **Run** switches to it; you can return to 1.28 in the **Program** menu. The first lines of
each example say which MicroPython port it uses.

| File | What it does | Needs |
|---|---|---|
| `editor.py` | text editor with search and wrapping | 1.29 |
| `paint.py` | painting, IFF saving | 1.29 |
| `modplayer.py` | MOD player | 1.29, Paula, Chip memory |
| `iiot_dashboard.py` | charts from MQTT data (has a demo mode) | 1.29, TCP/IP and a broker for live data |
| `calculator.py` | calculator | 1.29 |
| `clock.py` | clock | 1.29 |
| `timer.py` | stopwatch and timer | 1.29 |
| `iffview.py` | IFF picture viewer | 1.29 |
| `filemanager.py` | file manager | 1.29 |
| `chart.py` | chart from CSV | 1.29 |
| `hexview.py` | hex viewer | 1.29 |
| `mqtt_client.py` | MQTT client | TCP/IP, broker |
| `nettool.py` | DNS, port scanner, TCP | TCP/IP |
| `passwords.py` | password manager (an example, not audited) | 1.28 or 1.29 |
| `todo.py`, `contacts.py`, `budget.py` | tasks, addresses, budget | 1.28 or 1.29 |
| `find_in_files.py`, `duplicates.py`, `backup.py` | working with files | 1.28 or 1.29 |
| `webserver.py` | web server | TCP/IP |
| `download.py` | download over http/https | TCP/IP, AmiSSL for https |
| `chat.py` | chat in the local network | TCP/IP, a second computer |
| `ntp_clock.py` | time from the internet | TCP/IP |
| `sysinfo.py` | information about the computer | 1.28 or 1.29 |
| `unitconv.py` | unit converter | 1.28 or 1.29 |
| `csvview.py`, `jsonview.py`, `logview.py` | viewers of CSV tables, JSON files and logs | 1.29 |
| `diskusage.py` | what takes up space on a disk | 1.29 |
| `renamer.py` | renaming many files at once | 1.28 or 1.29 |
| `calendar_view.py`, `snake.py`, `mines.py` | calendar, snake, minesweeper | 1.29 |

### IoT

| File | What it does | Needs |
|---|---|---|
| `modbus_client.py` | reading and writing Modbus TCP registers | TCP/IP, a device or simulator |
| `modbus_server.py` | Modbus TCP device simulator | TCP/IP |
| `sensor_logger.py` | MQTT data to a CSV file with alarms | TCP/IP, broker |
| `thermostat.py` | heating zone thermostat (simulated data) | 1.29 |
| `tasmota.py` | Tasmota sockets and relays | TCP/IP, device |
| `rest_sensor.py` | Amiga readings as JSON over HTTP | TCP/IP |
| `host_monitor.py` | checks whether devices in the network answer | TCP/IP |
| `lora_decoder.py` | LoRaWAN data decoder (Cayenne LPP) | 1.28 or 1.29 |
| `gps_nmea.py` | GPS position from a file or serial port | 1.28 or 1.29 |

## 7. What comes from MicroPython and what from PyAmIDE

Not everything the examples import belongs to MicroPython.

| Module | From | What it does |
|---|---|---|
| `time`, `sys`, `os`, `gc`, `socket`, `struct` and other standard ones | MicroPython port | ordinary Python |
| `amiga`, `_amiga` | MicroPython 1.29 port | access to Amiga libraries and memory |
| `amigalite` | **PyAmIDE** | light replacement for `amiga`, loads faster |
| `amigaui` | **PyAmIDE** | simple windows, menus and events |

`amigaui` and `amigalite` are written in Python, with no assembler or C. They need MicroPython 1.29.
In the package they are compiled to `amigaui.mpy` and `amigalite.mpy`.

An example that needs them says so in its header.

Programs run from PyAmIDE find these libraries by themselves. Your own program run outside PyAmIDE
needs both `.mpy` files in its drawer (the `examples` drawer already has them). `amigaui` needs
`amigalite`.

In your own program `import amiga` works with the 1.29 port alone. `import amigalite as amiga` starts
faster but needs the file from PyAmIDE; functions outside its list are loaded from `amiga`.

## 8. Libraries

Menu **Packages → Library list**: choose an entry and press **Install**. **Other name** lets you type a
package that is not on the list. The libraries come from micropython-lib; not all of them were tested on
the Amiga.

## 9. AI chat

1. **F7** opens the chat.
2. Type a question and press **F7** again.
3. **F9** inserts the code of the answer into the program. First a window shows the changes: `-` lines
   will disappear, `+` lines will be added. **Apply** accepts, **Cancel** drops them.

**AI → Fix the last error** (or the **[ AI: fix it ]** button in the header of the output panel) sends
the error of the last run to the chat.

The default model is free (OVHcloud, 2 questions per minute). Set another one in **File → Settings**.
The question together with the code goes to the chosen server.

**The free model without a key** (a `.ovh.` server, empty key field) accepts up to 1000 characters. The
IDE then sends only the last question and adds the code when it is up to 600 characters (the whole file
or the marked block). The earlier conversation is not sent. With a key the limit does not apply.

**File → Settings → AI code** chooses where code is inserted: ask, at the start of the file or after the
block with the cursor.

### Model profiles and a whole application
In **Settings** the **Profile** field keeps up to 8 models. New one: press `+`, type the address, name
and key, then **Save**. `-` removes the chosen profile.

**AI → Create an application** asks for a description, then shows the list of files and asks for a drawer
(a bare name goes to `projekty/` next to the program). The IDE does not overwrite an existing drawer.
**AI → Create files from the reply** saves again from the last answer.

### Colours
**Settings → Colours**: Auto, System, Dark, Light. Themes work from 16 screen colours, fully from 256.

## 10. REPL terminal and program output

**F10** (or **View → REPL terminal**) opens MicroPython at the bottom of the window. A click in the
terminal gives it the keyboard, a click in the text returns to the editor. Drag the "REPL" bar to change
the height. **F10** hides the terminal while Python keeps running and remembers the variables. After
leaving Python (Ctrl-D) **Enter** starts it again. **View → Terminal in own window** moves it to its own
window.

## 11. When something does not work

| Symptom | What to do |
|---|---|
| chat: "https needs AmiSSL 5/6" | install AmiSSL, check the `AmiSSL:` assign |
| chat waits a long time | on a bare A1200 HTTPS practically does not work |
| "No system clipboard" | `DEVS:clipboard.device` and the `CLIPS:` assign are needed |
| "No SYS:Utilities/MultiView" | the bubble opens the help with MultiView from Workbench |
| a program with a window does not start | set MicroPython 1.29 |

## 12. Tools and projects

Menu **Program → Tools**. Every tool works with the file open in the editor, and the IDE comes back when
it is closed. They work on a bare A1200. Their windows speak the language set in the settings.

| Tool | What it does |
|---|---|
| Project | New, Open, Docs, Version, Package |
| Window designer | placing buttons, labels, fields and checkboxes with the mouse; Make code saves a program |
| Pixel editor | drawing on its own screen with its own palette, animation frames, saving to .py |
| File history | the last 5 versions of a file, comparing and restoring |
| Speed measurement | time spent in the functions of a program; Return closes the result |
| Package program | a drawer ready to give to others, with MicroPython and an icon |

### Project

Choose the type (Console, Window, Game, IoT) and press **New**. A drawer is created:

| Item | Contents |
|---|---|
| `main.py` | program start |
| `app/` | modules and the version number |
| `tests/` | checks, run with F5 |
| `docs/` | documentation |
| `project.ini`, `README.md`, `CHANGELOG.md` | description and history of changes |

**Docs** creates `docs/API.md` from the docstrings. **Version** asks for the new number and a description
of the change. **Package** creates a package. Packing to LhA needs `C:LhA`.

## 13. Licence

PyAmIDE is released under the MIT licence, © 2026 Jarek Karaszewski. The full text is in the file `LICENSE` next to the program. The MicroPython ports and AmiSSL are not part of the package and keep their own licences.

## Author

PyAmIDE is written by Jarek Karaszewski. Got an idea or found a bug? Please write to me, every note helps to make PyAmIDE better: <jaroslaw.karaszewski@gmail.com>
