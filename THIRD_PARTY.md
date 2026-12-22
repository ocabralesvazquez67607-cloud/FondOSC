# Third-party software and notices

Author of FondOSC: Óscar Cabrales

## Ndless
FondOSC programs are built with the **Ndless SDK** (`nspire-gcc`, `nspire-ld`, `genzehn`, `make-prg`, headers such as
`os.h` and `hook.h`) and run on top of **Ndless**. Ndless is NOT part of this repository and is NOT redistributed here.

According to the Ndless README, most of Ndless is covered by the Mozilla Public License 1.1 (MPL), some parts by other
licenses and some are in the public domain; the README asks you to read the license carefully before distributing any
part of Ndless, with or without modification. Get Ndless and its license from the official repository:
https://github.com/ndless-nspire/Ndless

FondOSC's own files (`fondosc*.py`, `template/`, `tools/`, docs) are separate files and are released under the MIT
license (see `LICENSE`); that license does not extend to Ndless or to Texas Instruments software. This is not legal advice: if you
redistribute generated `.tns` files or copy SDK headers/macros, check the Ndless license terms yourself.

## Texas Instruments
TI-Nspire is a trademark of Texas Instruments. FondOSC is an independent hobby project: it is **not** affiliated with,
endorsed by or supported by Texas Instruments or the Ndless authors. TI operating-system files (`.tcc`, `.tco`) and the
calculator boot images (`boot1.img`, `boot2.img`) are copyrighted: do NOT commit them to this repository.

## Python
`fondosc_core.py` uses [Pillow](https://python-pillow.org/) (image handling), installed separately by the user.

## Images
This repository ships no wallpapers. Use images you have the right to use; the generated `.tns` embeds your image.
