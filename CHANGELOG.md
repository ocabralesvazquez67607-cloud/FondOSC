# Changelog

Author: Óscar Cabrales

## 1.0.0 - 2026-12-21
First public version.

- English (`fondosc.py`) and Spanish (`fondosc_es.py`) command lines sharing one core (`fondosc_core.py`).
- One generated `.tns` works on every supported OS: it asks Ndless for the OS index and uses that OS's table of
  hook addresses and icon numbers.
- Supported (TI-Nspire CX / CX CAS): 4.0.3.93, 4.2.0.532, 4.4.0.532, 4.5.0.1180, 4.5.3.14, 4.5.4.48.
- Safety check: before hooking, the program verifies that the 2 OS instructions it replaces are not PC-relative.
- Swap backgrounds without rebooting (the "tag" mechanism).
- Thank-you dialog shown when a background is installed (English or Spanish, depending on the tool used).
- Developer tools: OS discoverer and icon logger (`tools/`).
- Released under the MIT license.
- Not supported yet: 4.5.5.79 (Ndless could not be installed in the emulator to measure it).
