# Contributing / Contribuir

Author / Autor: Óscar Cabrales

**EN** - Contributions are welcome, especially measurements for new OS versions.

1. Open an issue first if you want to change behavior.
2. Adding an OS: follow [docs/ADDING_A_NEW_OS.md](docs/ADDING_A_NEW_OS.md) and include the discoverer and logger output.
3. Do **not** guess addresses or icon numbers: they must come from the Ndless `.idc` files and be measured on the real OS.
4. Hook code must keep these rules: heavy work in `NOINLINE` functions, no divisions, no PC-relative instructions in the
   2 replaced instructions, hooks are not re-entrant, never write to a buffer found with a weak test.
5. Test in the Firebird emulator before a physical calculator. A bug in a hook can freeze the calculator (a reboot fixes it).
6. Keep text strings in both languages in `fondosc_core.py` (`M["en"]` and `M["es"]`).
7. By contributing you agree that your contribution is released under the project's MIT license.

**ES** - Se aceptan contribuciones, sobre todo mediciones de nuevas versiones del OS.

1. Abre un issue antes si quieres cambiar el comportamiento.
2. Para agregar un OS sigue [docs/ADDING_A_NEW_OS.md](docs/ADDING_A_NEW_OS.md) e incluye la salida del descubridor y del registrador.
3. **No** inventes direcciones ni números de ícono: salen de los `.idc` de Ndless y se miden en el OS real.
4. El código de los hooks debe respetar estas reglas: trabajo pesado en funciones `NOINLINE`, sin divisiones, sin
   instrucciones relativas al PC en las 2 que se sustituyen, hooks no reentrantes, nunca escribir en un buffer detectado con una prueba débil.
5. Prueba en el emulador Firebird antes que en la calculadora física. Un error en un hook puede colgarla (se arregla reiniciando).
6. Mantén los textos en los dos idiomas en `fondosc_core.py` (`M["en"]` y `M["es"]`).
7. Al contribuir aceptas que tu aporte se publique bajo la licencia MIT del proyecto.
