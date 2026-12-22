# FondOSC

[English](README.md) | **Español**

Fondos personalizados para el menú principal de la **TI-Nspire CX / CX CAS** (pantalla a color). Le das cualquier
imagen y genera un programa `.tns` para [Ndless](https://github.com/ndless-nspire/Ndless) que, al abrirlo en la
calculadora, pone la imagen detrás del menú principal, cambia el azul del OS (títulos, barra de selección, letras) y deja
ver el fondo a través de los paneles negros.

FondOSC es un programa creado y desarrollado por **Óscar Cabrales**.

> **Estado:** proyecto de pasatiempo, funcionando. Probado sobre todo en el emulador Firebird. Todo vive en RAM: al
> reiniciar la calculadora se quita el fondo. Úsalo bajo tu propio riesgo (ver [Aviso](#aviso)).

## Características
- Cualquier imagen (jpg, png, bmp, webp...) -> fondo de 320x240; ajustes: cubrir, ajustar, estirar.
- Colores: títulos ("Scratchpad" / "Documentos"), barra de selección (translúcida) y letras del menú.
- Los paneles se vuelven transparentes, con oscuridad ajustable detrás del texto.
- **Un solo `.tns` para todos los OS soportados**: detecta el OS de la calculadora y usa los datos de esa versión.
- Seguro por diseño: en un OS desconocido no hace nada y revisa las instrucciones del OS antes de enganchar.
- Cambia de fondo sin reiniciar (abre el nuevo y reemplaza al anterior).
- Línea de comandos **en inglés (`fondosc.py`) y en español (`fondosc_es.py`)**, con modo interactivo.

## OS soportados
TI-Nspire CX / CX CAS (primera generación): **4.0.3, 4.2.0.532, 4.4.0.532, 4.5.0.1180, 4.5.3.14, 4.5.4.48**.
La 4.5.5.79 aún no. La CX II y las calculadoras clásicas no están soportadas. Detalle y estado por versión:
[docs/SUPPORTED_OS.md](docs/SUPPORTED_OS.md) (en inglés).

## Requisitos
- Python 3 y [Pillow](https://python-pillow.org/) (`sudo apt install python3-pil` o `pip install pillow`).
- El **SDK de Ndless** en el `PATH` (`nspire-gcc`, `nspire-ld`, `genzehn`, `make-prg`) y `make`.
- Una calculadora (o el emulador Firebird) con Ndless instalado.
- En Windows, usa Ubuntu con WSL.

## Inicio rápido
```bash
export PATH=$PATH:$HOME/Ndless/ndless-sdk/bin     # ruta de tu SDK
python3 fondosc_es.py                             # modo interactivo (pregunta imagen, colores, ajuste...)
# o en una sola línea:
python3 fondosc_es.py foto.jpg --color rojo --texto blanco --oscuridad 0
```
El resultado es `FondOSC.tns` en la carpeta actual (los archivos intermedios quedan en `build_FondOSC/`, con una
`preview_320x240.png` del fondo).

En la calculadora: reiníciala, activa Ndless, manda `FondOSC.tns`, ábrelo desde *Mis documentos*, acepta el cuadro y
vuelve al menú principal.

## Opciones
| Opción | Significado |
|---|---|
| `imagen` | imagen de entrada (omítela para el modo interactivo) |
| `--color` | color de los títulos: nombre, `#hex` o `r,g,b` (def. rojo) |
| `--color-barra` | color de la barra de selección (def. el mismo de los títulos) |
| `--texto` | color de las letras de las opciones (def. blanco) |
| `--ajuste` | `cubrir` (def.), `ajustar`, `estirar` |
| `--oscuridad` | 0-100, oscuridad detrás de las letras (def. 0) |
| `--barra` | 0-100, cuánto color tiene la barra (def. 65; 100 = opaca) |
| `--modo` | `completo` (def.) o `basico` (solo fondo y color) |
| `--nombre` | nombre del programa (def. `FondOSC`) |
| `--salida` | carpeta de salida (def. `build_<nombre>`) |
| `--no-compilar` | solo genera los archivos |

Nombres de color: rojo, naranja, amarillo, verde, cyan, azul, morado, rosa, dorado, blanco, negro, gris (también
funcionan los nombres en inglés). Un título o barra en negro puro se sube a gris muy oscuro; si no, desaparecería sobre
el negro del OS.

## Cómo funciona
FondOSC no dibuja el menú. El programa generado se engancha (hook) en 4 funciones del OS (`gui_gc_drawIcon`,
`gui_gc_setColor`, `gui_gc_setColorRGB`, `gui_gc_fillGradient`) y se queda residente. Dibuja tu imagen cuando el OS pinta
el ícono de fondo del menú, cambia el azul del OS por tus colores y retoca el buffer del menú ya pintado (íconos blancos,
transparencia, letras). Los datos propios de cada OS (direcciones, números de ícono) están en una tabla indexada por el
índice de OS de Ndless. Ver [docs/ADDING_A_NEW_OS.md](docs/ADDING_A_NEW_OS.md) (en inglés).

## Limitaciones
- Vive solo en RAM; al reiniciar vuelve el menú original.
- Las cajitas grises de los badges (A, B, 1-5) son imágenes del OS y no se pueden quitar.
- El texto de ayuda de abajo ("Agregar Calculadora a:") sigue blanco.
- Ndless en la 4.5.5.79 es poco fiable, por eso esa versión no está soportada.

## Estructura del repositorio
```
fondosc.py / fondosc_es.py    líneas de comandos en inglés / español
fondosc_core.py               código compartido y todos los textos
template/                     plantillas de C y Makefile que llena la herramienta
tools/discover/               descubridor de OS de solo lectura (para agregar versiones)
tools/icon-logger/            registrador de íconos + lector (para medir números de ícono)
docs/                         versiones soportadas, cómo agregar un OS nuevo
```

## Contribuir
Ver [CONTRIBUTING.md](CONTRIBUTING.md). Las mediciones de versiones nuevas del OS son muy bienvenidas.

## Licencia
[MIT](LICENSE) - Copyright (c) 2026 Óscar Cabrales. Cubre solo los archivos propios de FondOSC; Ndless y el software de TI
tienen sus propios términos. Avisos de terceros: [THIRD_PARTY.md](THIRD_PARTY.md).

## Aviso
FondOSC es un proyecto independiente, sin relación con Texas Instruments ni con los autores de Ndless. Modifica el OS en
ejecución, en memoria, mediante Ndless; un error en un hook puede colgar la calculadora (se arregla reiniciando). Sin
garantía de ningún tipo. No subas ni compartas archivos del sistema operativo de TI ni imágenes de arranque.

## Autor
**Óscar Cabrales**
