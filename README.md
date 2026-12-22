<img width="766" height="580" alt="image" src="https://github.com/user-attachments/assets/97b702c9-e889-48bf-8b6e-e483c8aaa5f7" />

# FondOSC

**English** | [Español](README.es.md)

Custom main-menu backgrounds for the **TI-Nspire CX / CX CAS** (color screen). Give it any picture and it builds a
`.tns` program for [Ndless](https://github.com/ndless-nspire/Ndless) that, when you open it on the calculator, puts the
picture behind the main menu, recolors the OS blue (titles, selection bar, letters) and lets the background show
through the black panels.

FondOSC is a program created and developed by **Óscar Cabrales**.

> **Status:** hobby project, working. Tested mostly in the Firebird emulator. Everything lives in RAM: rebooting the
> calculator removes the background. Use it at your own risk (see [Disclaimer](#disclaimer)).

## Features
- Any image (jpg, png, bmp, webp...) -> 320x240 background; fit modes: cover, fit, stretch.
- Colors: titles ("Scratchpad" / "Documents"), selection bar (translucent), menu letters.
- Panels become see-through, with an adjustable darkness behind the text.
- **One `.tns` for every supported OS**: it detects the OS on the calculator and uses that OS's data.
- Safe by design: on an unknown OS it does nothing, and it checks the OS instructions before hooking them.
- Swap backgrounds without rebooting (open the new one and it replaces the old one).
- Command line **in English (`fondosc.py`) and Spanish (`fondosc_es.py`)**, with an interactive mode.

## Supported OS
TI-Nspire CX / CX CAS (first generation): **4.0.3, 4.2.0.532, 4.4.0.532, 4.5.0.1180, 4.5.3.14, 4.5.4.48**.
4.5.5.79 is not supported yet. CX II and classic calculators are not supported. Details and per-version status:
[docs/SUPPORTED_OS.md](docs/SUPPORTED_OS.md).

## Requirements
- Python 3 and [Pillow](https://python-pillow.org/) (`sudo apt install python3-pil` or `pip install pillow`).
- The **Ndless SDK** in your `PATH` (`nspire-gcc`, `nspire-ld`, `genzehn`, `make-prg`) and `make`.
- A calculator (or the Firebird emulator) with Ndless installed.
- On Windows, use Ubuntu under WSL.

## Quick start
```bash
export PATH=$PATH:$HOME/Ndless/ndless-sdk/bin     # your SDK path
python3 fondosc.py                                # interactive mode (asks for image, colors, fit...)
# or in one line:
python3 fondosc.py photo.jpg --color red --text white --darkness 0
```
The result is `FondOSC.tns` in the current folder (the intermediate files go to `build_FondOSC/`, including a
`preview_320x240.png` of the background).

On the calculator: reboot it, activate Ndless, send `FondOSC.tns`, open it from *My Documents*, accept the
dialog and go back to the main menu.

## Options
| Option | Meaning |
|---|---|
| `image` | input picture (omit it for interactive mode) |
| `--color` | color of the titles: name, `#hex` or `r,g,b` (default red) |
| `--bar-color` | color of the selection bar (default: same as the titles) |
| `--text` | color of the option letters (default white) |
| `--fit` | `cover` (default), `fit`, `stretch` |
| `--darkness` | 0-100, darkness behind the letters (default 0) |
| `--bar` | 0-100, how much color the bar has (default 65; 100 = opaque) |
| `--mode` | `full` (default) or `basic` (background and color only) |
| `--name` | program name (default `FondOSC`) |
| `--output` | output folder (default `build_<name>`) |
| `--no-compile` | only generate the files |

Color names: red, orange, yellow, green, cyan, blue, purple, pink, gold, white, black, gray (Spanish names also work).
A pure black title or bar is raised to very dark gray, otherwise it would vanish against the OS black.

## How it works
FondOSC does not draw the menu. The generated program hooks 4 OS functions (`gui_gc_drawIcon`, `gui_gc_setColor`,
`gui_gc_setColorRGB`, `gui_gc_fillGradient`) and stays resident. It draws your image when the OS paints the menu
background icon, swaps the OS blue for your colors, and then touches up the already-painted menu buffer (white icons,
transparency, letters). All OS-specific values (addresses, icon numbers) live in a table indexed by Ndless's OS index.
See [docs/ADDING_A_NEW_OS.md](docs/ADDING_A_NEW_OS.md).

## Limitations
- Lives in RAM only; reboot = back to the stock menu.
- The gray badges (A, B, 1-5) are OS images and cannot be removed.
- The bottom hint text ("Add Calculator to:") stays white.
- Ndless on OS 4.5.5.79 is unreliable, so that version is not supported.

## Repository layout
```
fondosc.py / fondosc_es.py    English / Spanish command lines
fondosc_core.py               shared code and all texts
template/                     C and Makefile templates filled in by the tool
tools/discover/               read-only OS discoverer (for adding new OS versions)
tools/icon-logger/            icon logger + reader (for measuring icon numbers)
docs/                         supported versions, how to add a new OS
```

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). New OS measurements are especially welcome.

## License
[MIT](LICENSE) - Copyright (c) 2026 Óscar Cabrales. This covers FondOSC's own files only; Ndless and the TI software have
their own terms. Third-party notices: [THIRD_PARTY.md](THIRD_PARTY.md).

## Disclaimer
FondOSC is an independent project, not affiliated with Texas Instruments or the Ndless authors. It modifies the running
OS in memory through Ndless; a bug in a hook can freeze the calculator (a reboot fixes it). No warranty of any kind.
Do not commit or share TI operating-system files or boot images.

## Author
**Óscar Cabrales**
