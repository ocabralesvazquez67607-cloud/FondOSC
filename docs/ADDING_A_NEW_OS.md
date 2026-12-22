# Adding support for a new OS version

Author: Óscar Cabrales

You need: the Firebird emulator (with a `boot1.img` dumped from your calculator and the OS `.tcc` of that version),
the Ndless installer for that OS, and the Ndless source tree (for the `.idc` files and the SDK).

Rule: **never guess** addresses or icon numbers. Measure them.

## 1. Get the function addresses
The Ndless repo has one `.idc` per OS in `ndless/src/tools/MakeSyscalls/idc/` (use the `cascx` ones for CX CAS).
```
grep -iE 'gui_gc_(drawIcon|setColor|setColorRGB|fillGradient)"' OS_cascx-<version>.idc
```
Use the names **without** the leading underscore (e.g. `gui_gc_drawIcon`, not `_gui_gc_drawIcon`).

## 2. Run the discoverer (read-only)
```
cd tools/discover
./build.sh d_<ver> <drawIcon> <fillGradient> <setColorRGB> <setColor>
```
Install Ndless in Firebird, send `d_<ver>.tns` and open it. You get 5 dialogs: the **Ndless OS index** and the first 4
instructions of each function. Check that:
- the instructions look like real ARM code (typically a `stmfd` first) and match the `.idc` version;
- none is flagged `REL` at the points that will be hooked (`drawIcon+4`/`+8`, and `+0`/`+4` of the other three).
If an instruction is PC-relative (branch, literal `ldr`, `adr`), the hook cannot go there.

## 3. Measure the icon numbers
```
cd tools/icon-logger && ./build.sh        # logger.tns + reader.tns
```
Add the new `drawIcon + 4` address and OS index to the `dir_hook` table in `logger.c` and `reader.c`, rebuild, then:
1. reboot the calculator, activate Ndless, send both files, open **logger.tns** (nothing visible happens);
2. go back to the main menu and move the selection (A, B, 1, 2, 3);
3. open **reader.tns** and copy the text between `=== drawIcon LOG` and `=== END ===` from Firebird's Serial Monitor;
4. reboot the calculator (the logger hook has no tag).

Compare with a known OS, by order of first appearance: title bar, **menu background**, ..., icon next to "Scratchpad",
badges, application icons. The x/y columns are not reliable; ignore them.

## 4. Add the data
In `template/main.c.in` add the OS index to the four `dir_*` tables and the four `tab_*` icon tables (background, title icon,
first and last application icon). Update `docs/SUPPORTED_OS.md` and `CHANGELOG.md`.
Keep `N_OS` larger than the highest index.

## 5. Test
Generate a background with `fondosc.py`, restart the emulator, reactivate Ndless, open the `.tns`, go to the menu:
- background visible, colors changed -> hooks and background icon are right;
- colors changed but no background -> wrong icon numbers;
- background but no icon/panel retouch -> the menu buffer search failed (the program still writes nothing unsafe).

Use `--mode basic` (`--modo basico`) to isolate problems.
