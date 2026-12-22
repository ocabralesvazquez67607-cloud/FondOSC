# Supported OS versions

Author: Óscar Cabrales

FondOSC supports the **TI-Nspire CX and CX CAS (first generation, color screen)**. The CX II family (OS 5.x / 6.x) is a
different platform and is not supported. Classic (non-color) calculators do not apply.

| OS | Ndless OS index | Status |
|---|---|---|
| 4.0.3.93 | 21 | Works (tested in Firebird) |
| 4.2.0.532 | 23 | Works (tested in Firebird) |
| 4.4.0.532 | 27 | Works (tested in Firebird and on a physical calculator, with an earlier revision of the tool) |
| 4.5.0.1180 | 29 | Works (tested in Firebird) |
| 4.5.3.14 | 33 | Works (tested in Firebird) |
| 4.5.4.48 | 38 | Works (tested in Firebird) |
| 4.5.5.79 | - | **Not supported yet** (Ndless could not be installed in the emulator to measure it) |
| any other | - | The program exits without touching the calculator |

"Tested" means: the OS booted in Firebird with Ndless, the generated `.tns` was opened and the menu showed the
background, colors and transparency. Not every version was re-tested after every later change to the tool.

## Data per version (all values measured/verified, never guessed)

`gui_gc_*` addresses come from the Ndless `.idc` files; the first instructions of each function were read on the real OS
with `tools/discover`. `drawIcon` is hooked 4 bytes inside the function (`+4`); the other three at their first instruction.

| OS | drawIcon + 4 | setColor | setColorRGB | fillGradient |
|---|---|---|---|---|
| 4.0.3.93 | `0x1002F494` | `0x1002FC88` | `0x1002FBF0` | `0x1002F560` |
| 4.2.0.532 | `0x1002F8D4` | `0x100300C8` | `0x10030030` | `0x1002F9A0` |
| 4.4.0.532 | `0x10031034` | `0x10031828` | `0x10031790` | `0x10031100` |
| 4.5.0.1180 | `0x100310A4` | `0x100317A0` | `0x10031708` | `0x10031140` |
| 4.5.3.14 | `0x10031198` | `0x10031894` | `0x100317FC` | `0x10031234` |
| 4.5.4.48 | `0x10031660` | `0x10031D5C` | `0x10031CC4` | `0x100316FC` |

Icon numbers (`icon` argument of `gui_gc_drawIcon`) measured with `tools/icon-logger`:

| OS | menu background | icon next to "Scratchpad" | application icons (bottom row) |
|---|---|---|---|
| 4.0.3.93 / 4.2.0.532 | 369 | 391 | 370 .. 389 |
| 4.4.0.532 / 4.5.0.1180 / 4.5.3.14 | 370 (`0x172`) | 394 | 371 .. 390 |
| 4.5.4.48 | 396 | 421 | 398 .. 417 |

Other known menu numbers (4.4/4.5.0): title bar 343/344, badges 105..118, icon next to "Documents" 402.
