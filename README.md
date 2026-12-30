# PyAmIDE 1.0.0

A small editor and development environment for MicroPython on AmigaOS 3.x, written in 68020 assembler:
syntax colouring, completion, snippets, tabs, project search, debugger, REPL, 46 examples,
a package installer and an optional AI chat. Menus and manual in English, German, French, Spanish and Polish.

This repository holds the ready-to-use release. The source code of the IDE is not included.

**Author:** Jarek Karaszewski · <jaroslaw.karaszewski@gmail.com>

## Contents

| Path | What it is |
|---|---|
| `PyAmIDE-Install/` | the program with its installer (the unpacked Aminet archive) |
| `adf/PyAmIDE-floppy.adf` | 880 KB install disk (hard disk installer) |
| `docs/` | user manual in five languages |
| `videos/` | instructional films |

## Download

The archive for the Amiga is on Aminet: <https://aminet.net/package/dev/lang/PyAmIDE>

Use the Aminet archive or the ADF on a real machine: a ZIP download from GitHub does not keep Amiga file attributes.

## Requirements

- 68020 or better, AmigaOS 3.0 or newer, 2 MB Chip RAM (stock A1200); Fast RAM recommended
- for packages and AI chat: a TCP/IP stack with `bsdsocket.library`
- AI chat over HTTPS: AmiSSL 6.2 or newer and 8 MB of Fast RAM

Tested in an emulator only, not yet on real hardware.

## Installation

1. Unpack the archive (or insert the install disk).
2. Open `PyAmIDE-Install` and double click `Install`. Default target: `SYS:PyAmIDE`.

## MicroPython

**MicroPython and AmiSSL are not included.** When the network works, the installer downloads them.
The ports are the work of other people.

MicroPython 1.28 (default):

> MicroPython for AmigaOS (m68k), by Fabrice Labatut: a port of MicroPython 1.28 for AmigaOS 3.0 or higher and a 68020 or better. It includes networking, HTTPS through AmiSSL, ARexx and native AmigaOS requesters. MIT licence.
> Aminet: dev/lang/micropython.lha
> Source: https://github.com/OoZe1911/micropython-amiga-port

Latest binary from Fabrice's GitHub: <https://github.com/OoZe1911/micropython-amiga-port/blob/main/ports/amiga/build/micropython>

MicroPython 1.29 by Simon Dick (windows, graphics, asyncio):
<https://github.com/sidick/micropython/releases/tag/v1.29.0-amiga>

## Videos

[English](videos/PyAmIDE_1.0_en.mp4) · [Deutsch](videos/PyAmIDE_1.0_de.mp4) ·
[Français](videos/PyAmIDE_1.0_fr.mp4) · [Español](videos/PyAmIDE_1.0_es.mp4) · [Polski](videos/PyAmIDE_1.0_pl.mp4)

## Manual

[English](docs/USER_MANUAL_en.md) · [Deutsch](docs/USER_MANUAL_de.md) · [Français](docs/USER_MANUAL_fr.md) ·
[Español](docs/USER_MANUAL_es.md) · [Polski](docs/USER_MANUAL.md)

## Feedback and licence

Ideas and bug reports are welcome: open an issue.

PyAmIDE is released under the MIT licence, see [LICENSE](LICENSE).

## Author and feedback

PyAmIDE is written by Jarek Karaszewski. Got an idea or found a bug? Please write to me, every note helps to make PyAmIDE better: <jaroslaw.karaszewski@gmail.com>

PyAmIDE is released under the MIT licence, © 2026 Jarek Karaszewski.
