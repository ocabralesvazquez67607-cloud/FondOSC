# -*- coding: utf-8 -*-
"""
FondOSC - custom main-menu backgrounds for the TI-Nspire CX CAS (Ndless).
Author: Óscar Cabrales
License: MIT (see the LICENSE file).

Shared code for fondosc.py (English) and fondosc_es.py (Spanish).
It turns ANY image into a .tns Ndless program that, when opened on the calculator, puts the image
behind the main menu, recolors the OS blue and lets the background show through the black panels.

Supported OS (TI-Nspire CX / CX CAS): see docs/SUPPORTED_OS.md
"""

import argparse
import os
import re
import shutil
import subprocess
import sys

try:
    from PIL import Image
except ImportError:
    print("Pillow is missing / Falta Pillow.  Install / Instala:  sudo apt install python3-pil   (or / o:  pip install pillow)")
    sys.exit(1)

__version__ = "1.0.0"
AUTHOR = "Óscar Cabrales"
HERE = os.path.dirname(os.path.abspath(__file__))
WIDTH, HEIGHT = 320, 240

# ----------------------------------------------------------------------------
# Named colors (the shades are chosen to look good on a dark background).
# Names are accepted in English AND Spanish, whichever command line you use.
# ----------------------------------------------------------------------------
COLORS = {
    "red":     (198, 49, 49),
    "orange":  (230, 120, 30),
    "yellow":  (225, 190, 40),
    "green":   (46, 170, 80),
    "cyan":    (40, 190, 190),
    "blue":    (49, 158, 198),    # the original OS blue (changes nothing)
    "purple":  (140, 80, 190),
    "pink":    (220, 90, 150),
    "gold":    (212, 160, 40),
    "white":   (235, 235, 235),
    "black":   (0, 0, 0),
    "gray":    (150, 150, 150),
}
ALIASES = {
    "rojo": "red", "naranja": "orange", "amarillo": "yellow", "verde": "green", "azul": "blue",
    "morado": "purple", "rosa": "pink", "dorado": "gold", "blanco": "white", "negro": "black",
    "gris": "gray", "grey": "gray",
}
NAMES = {
    "en": list(COLORS),
    "es": ["rojo", "naranja", "amarillo", "verde", "cyan", "azul", "morado", "rosa", "dorado",
           "blanco", "negro", "gris"],
}
FIT_ALIASES = {"cover": "cover", "cubrir": "cover", "fit": "fit", "ajustar": "fit",
               "stretch": "stretch", "estirar": "stretch"}
MODE_ALIASES = {"full": "full", "completo": "full", "basic": "basic", "basico": "basic"}

# Command-line option names per language
OPTS = {
    "en": {"bar_color": "--bar-color", "name": "--name", "fit": "--fit", "darkness": "--darkness",
           "text": "--text", "bar": "--bar", "mode": "--mode", "no_compile": "--no-compile",
           "output": "--output"},
    "es": {"bar_color": "--color-barra", "name": "--nombre", "fit": "--ajuste", "darkness": "--oscuridad",
           "text": "--texto", "bar": "--barra", "mode": "--modo", "no_compile": "--no-compilar",
           "output": "--salida"},
}

# ----------------------------------------------------------------------------
# Texts. c_* are the messages shown ON THE CALCULATOR (ASCII only, so any font displays them).
# ----------------------------------------------------------------------------
M = {
    "en": {
        "default_red": "red", "default_white": "white", "default_fit": "cover",
        "desc": "Creates a .tns background program for the main menu of the TI-Nspire CX CAS "
                "(OS 4.0.3 / 4.2 / 4.4 / 4.5.x).",
        "h_image": "input image (jpg, png, bmp, webp...)",
        "h_color": "color of the 'Scratchpad' and 'Documents' titles: name, #hex or r,g,b (default red)",
        "h_bar_color": "color of the selection bar (default: same as the titles; if that is dark or gray, red)",
        "h_name": "program name (default FondOSC)",
        "h_fit": "cover (fills the screen and crops), fit (whole image, with black bars), stretch",
        "h_darkness": "0-100: how dark the background is behind the menu letters and the bottom text "
                      "(default 0 = full image; 100 = black)",
        "h_text": "color of the menu option letters (Calculate, Graph, New Document...): "
                  "name, #hex or r,g,b (default white)",
        "h_bar": "0-100: how much color the selection bar has (default 65; 100 = opaque)",
        "h_mode": "full = background + color + icons + transparency; basic = background and color only",
        "h_no_compile": "only generate the files, do not compile",
        "h_output": "output folder (default: ./build_<name>)",
        "banner": "=== FondOSC - background maker for the TI-Nspire CX CAS (OS 4.0.3 / 4.2 / 4.4 / 4.5.x) - by %s ===",
        "tip_drag": "Tip: you can drag the image into the terminal to type its path.\n",
        "ask_path": "Image path",
        "named_colors": "Named colors: %s",
        "title_intro": "\nColor of the 'Scratchpad' and 'Documents' TITLES (not the color of the option letters):",
        "ask_title": "Title color (name, #hex or r,g,b)",
        "bar_intro": "\nColor of the BAR that highlights the selected option.",
        "ask_bar": "Bar color (Enter = same as the titles)",
        "ask_fit": "Image fit: cover / fit / stretch",
        "dark_intro": ["\nHow dark do you want the background behind the menu letters (number from 0 to 100):",
                       "    0 = none: the full image shows",
                       "   50 = the image is shown at half brightness",
                       "  100 = total black"],
        "ask_dark": "Darkness from 0 to 100",
        "dark_nan": "  Type just a number, for example 0 or 40.",
        "dark_range": "  It must be between 0 and 100.",
        "text_intro": "\nColor of the option letters (Calculate, Graph, New Document, My Documents...)",
        "text_named": "Named colors: white, black, %s",
        "ask_text": "Letter color (name, #hex or r,g,b)",
        "bad_color": "Invalid color: %r. Use a name (%s), a hex like #ff8800 or r,g,b",
        "no_image": "I cannot find the image: %r",
        "bad_fit": "Invalid fit: %r",
        "bad_range": "The value of %s must be between %d and %d.",
        "warn_bar_red": "the selection bar will be RED because the titles are very dark (an almost black bar would "
                        "make the selected row unreadable). If you want another one, use %s.",
        "warn_title_black": "a pure black title is changed to very dark gray (24,24,24); with exact black it would disappear.",
        "warn_bar_black": "a pure black bar is changed to very dark gray (24,24,24); with exact black it would disappear.",
        "warn_bar_white": "with an almost white bar the letter color of the selected row cannot be changed "
                          "(the other rows do change).",
        "i_image": "\nImage  : %s  (fit: %s)",
        "i_colors": "Titles : RGB%s   Bar: RGB%s",
        "i_warn": "Warning: %s",
        "i_name": "Name   : %s   Folder: %s",
        "i_mode": "Mode   : %s",
        "i_swap": "Swap   : this background replaces another one made with this tool WITHOUT rebooting the calculator",
        "i_dark": "Dark background behind the letters: %d%%   Letters: RGB%s",
        "w_basic": "Warning: basic mode = background and menu color only (no white icons, no transparency).",
        "w_opaque": "Warning: with that color (or with --bar 100) the selection bar stays opaque.",
        "w_text_basic": "Warning: the letter color is NOT applied in basic mode; the letters stay white.",
        "w_text_similar": "Warning: the letter color and the bar color are very similar: the selected row will be hard to read.",
        "w_dark_titles": "Warning: titles that dark are hard to read if your image is dark. Light images are fine.",
        "done_nocompile": "\nDone (not compiled). Files in: %s",
        "missing_tools": "\nThese tools are not in the PATH: %s",
        "add_sdk": "Add the Ndless SDK, for example:",
        "rerun": "and run the program again. The files are already in %s (compile there with: make).",
        "compiling": "\nCompiling...",
        "compile_failed": "\nCompilation failed (see the messages above).",
        "ready": "\n=== READY ===",
        "program": "Program : %s",
        "preview": "Background preview: %s",
        "usage": ["\nTo use it: reboot the calculator (virtual or real), activate Ndless, send the .tns,",
                  "open it from My Documents and go back to the main menu."],
        "c_thanks": "Thanks for using FondOSC!\\nFondOSC is a program created and developed by Oscar Cabrales.",
        "c_cannot_replace": "A previous background could not be replaced. Restart the calculator and open this program again.",
        "c_incompatible": "This OS version is not compatible with the background (the OS instructions cannot be hooked). Nothing was installed.",
    },
    "es": {
        "default_red": "rojo", "default_white": "blanco", "default_fit": "cubrir",
        "desc": "Crea un fondo .tns para el menu principal de la TI-Nspire CX CAS (OS 4.0.3 / 4.2 / 4.4 / 4.5.x).",
        "h_image": "imagen de entrada (jpg, png, bmp, webp...)",
        "h_color": "color de los titulos 'Scratchpad' y 'Documentos': nombre, #hex o r,g,b (def. rojo)",
        "h_bar_color": "color de la barra de seleccion (def. el mismo de los titulos; si este es oscuro o gris, rojo)",
        "h_name": "nombre del programa (por defecto FondOSC)",
        "h_fit": "cubrir (llena y recorta), ajustar (se ve completa, con barras negras), estirar",
        "h_darkness": "0-100: que tan oscuro queda el fondo detras de las letras del menu y del texto de abajo "
                      "(def. 0 = se ve la imagen completa; 100 = negro)",
        "h_text": "color de las letras de las opciones del menu (Calcular, Grafico, Nuevo Archivo...): "
                  "nombre, #hex o r,g,b (def. blanco)",
        "h_bar": "0-100: cuanto color tiene la barra de seleccion (def. 65; 100 = opaca)",
        "h_mode": "completo = fondo + color + iconos + transparencia; basico = solo fondo y color",
        "h_no_compile": "solo genera los archivos, no compila",
        "h_output": "carpeta de salida (por defecto: ./build_<nombre>)",
        "banner": "=== FondOSC - Creador de fondos para TI-Nspire CX CAS (OS 4.0.3 / 4.2 / 4.4 / 4.5.x) - por %s ===",
        "tip_drag": "Tip: puedes arrastrar la imagen a la terminal para escribir su ruta.\n",
        "ask_path": "Ruta de la imagen",
        "named_colors": "Colores con nombre: %s",
        "title_intro": "\nColor de los TITULOS 'Scratchpad' y 'Documentos' (no es el color de las letras de las opciones):",
        "ask_title": "Color de los titulos (nombre, #hex o r,g,b)",
        "bar_intro": "\nColor de la BARRA que resalta la opcion seleccionada.",
        "ask_bar": "Color de la barra (Enter = igual que los titulos)",
        "ask_fit": "Ajuste de la imagen: cubrir / ajustar / estirar",
        "dark_intro": ["\nQue tan oscuro quieres el fondo detras de las letras del menu (numero de 0 a 100):",
                       "    0 = nada: se ve la imagen completa",
                       "   50 = la imagen se ve a la mitad de brillo",
                       "  100 = negro total"],
        "ask_dark": "Oscuridad de 0 a 100",
        "dark_nan": "  Escribe solo un numero, por ejemplo 0 o 40.",
        "dark_range": "  Tiene que estar entre 0 y 100.",
        "text_intro": "\nColor de las letras de las opciones (Calcular, Grafico, Nuevo Archivo, Mis documentos...)",
        "text_named": "Colores con nombre: blanco, negro, %s",
        "ask_text": "Color de las letras (nombre, #hex o r,g,b)",
        "bad_color": "Color no valido: %r. Usa un nombre (%s), un hex como #ff8800 o r,g,b",
        "no_image": "No encuentro la imagen: %r",
        "bad_fit": "Ajuste no valido: %r",
        "bad_range": "El valor de %s debe estar entre %d y %d.",
        "warn_bar_red": "la barra de seleccion sera ROJA porque los titulos son muy oscuros (una barra casi negra "
                        "dejaria la fila seleccionada ilegible). Si quieres otra, usa %s.",
        "warn_title_black": "el titulo en negro puro se cambia a gris muy oscuro (24,24,24); con negro exacto desapareceria.",
        "warn_bar_black": "la barra en negro puro se cambia a gris muy oscuro (24,24,24); con negro exacto desapareceria.",
        "warn_bar_white": "con una barra casi blanca no se puede cambiar el color de las letras de la fila seleccionada "
                          "(las demas filas si cambian).",
        "i_image": "\nImagen : %s  (ajuste: %s)",
        "i_colors": "Titulos: RGB%s   Barra: RGB%s",
        "i_warn": "Aviso : %s",
        "i_name": "Nombre : %s   Carpeta: %s",
        "i_mode": "Modo   : %s",
        "i_swap": "Cambio : este fondo reemplaza a otro hecho con esta herramienta SIN reiniciar la calculadora",
        "i_dark": "Fondo oscuro detras de las letras: %d%%   Letras: RGB%s",
        "w_basic": "Aviso : modo basico = solo fondo y color del menu (sin iconos blancos ni transparencia).",
        "w_opaque": "Aviso : con ese color (o con --barra 100) la barra de seleccion queda opaca.",
        "w_text_basic": "Aviso : el color de letras NO se aplica en el modo basico; las letras se quedan blancas.",
        "w_text_similar": "Aviso : el color de las letras y el de la barra son muy parecidos: la fila seleccionada se va a leer mal.",
        "w_dark_titles": "Aviso : titulos tan oscuros se leen mal si tu imagen es oscura. Con imagenes claras no hay problema.",
        "done_nocompile": "\nListo (sin compilar). Archivos en: %s",
        "missing_tools": "\nNo encuentro estas herramientas en el PATH: %s",
        "add_sdk": "Agrega el SDK de Ndless, por ejemplo:",
        "rerun": "y vuelve a correr el programa. Los archivos ya estan en %s (compila ahi con: make).",
        "compiling": "\nCompilando...",
        "compile_failed": "\nLa compilacion fallo (revisa los mensajes de arriba).",
        "ready": "\n=== LISTO ===",
        "program": "Programa : %s",
        "preview": "Vista previa del fondo: %s",
        "usage": ["\nPara usarlo: reinicia la calculadora (virtual o real), activa Ndless, manda el .tns,",
                  "abrelo desde Mis documentos y vuelve al menu principal."],
        "c_thanks": "Gracias por usar FondOSC.\\nFondOSC es un programa creado y desarrollado por Oscar Cabrales.",
        "c_cannot_replace": "Hay un fondo anterior que no se puede reemplazar. Reinicia la calculadora y vuelve a abrir este programa.",
        "c_incompatible": "Este OS no es compatible con el fondo (las instrucciones del OS no se pueden enganchar). No se instalo nada.",
    },
}


# ----------------------------------------------------------------------------
# Colors
# ----------------------------------------------------------------------------
def parse_color(text, lang="en"):
    t = text.strip().lower()
    t = ALIASES.get(t, t)
    if t in COLORS:
        return COLORS[t]
    t = t.lstrip("#")
    if len(t) == 6:
        try:
            return (int(t[0:2], 16), int(t[2:4], 16), int(t[4:6], 16))
        except ValueError:
            pass
    if "," in t:
        try:
            r, g, b = [int(x) for x in t.split(",")]
            if all(0 <= v <= 255 for v in (r, g, b)):
                return (r, g, b)
        except ValueError:
            pass
    raise ValueError(M[lang]["bad_color"] % (text, ", ".join(NAMES[lang])))


def parse_text_color(text, lang="en"):
    """Like parse_color, but 'white' is pure white (255,255,255): the original letter color."""
    t = text.strip().lower()
    if ALIASES.get(t, t) == "white":
        return (255, 255, 255)
    return parse_color(text, lang)


def sdk_has_msgbox():
    """True if the Ndless SDK on this machine declares show_msgbox(const char*, const char*)."""
    gcc = shutil.which("nspire-gcc")
    if not gcc:
        return False
    inc = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(gcc))), "include")
    pattern = re.compile(r"show_msgbox\s*\(\s*const\s+char\s*\*\s*\w*\s*,\s*const\s+char\s*\*\s*\w*\s*\)")
    try:
        for root, _, files in os.walk(inc):
            for n in files:
                if n.endswith(".h"):
                    with open(os.path.join(root, n), "r", errors="replace") as f:
                        if pattern.search(f.read()):
                            return True
    except OSError:
        pass
    return False


# ----------------------------------------------------------------------------
# Image -> RGB565 320x240
# ----------------------------------------------------------------------------
def prepare_image(path, fit):
    im = Image.open(path)
    # PNG with transparency: put it over black
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        im = im.convert("RGBA")
        base = Image.new("RGBA", im.size, (0, 0, 0, 255))
        base.alpha_composite(im)
        im = base
    im = im.convert("RGB")
    w, h = im.size

    if fit == "stretch":
        return im.resize((WIDTH, HEIGHT), Image.LANCZOS)

    if fit == "fit":      # the whole image shows, with black bars if needed
        scale = min(WIDTH / w, HEIGHT / h)
        nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
        r = im.resize((nw, nh), Image.LANCZOS)
        canvas = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
        canvas.paste(r, ((WIDTH - nw) // 2, (HEIGHT - nh) // 2))
        return canvas

    # "cover": fills the whole screen and crops the excess, centered
    scale = max(WIDTH / w, HEIGHT / h)
    nw, nh = max(WIDTH, round(w * scale)), max(HEIGHT, round(h * scale))
    r = im.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - WIDTH) // 2, (nh - HEIGHT) // 2
    return r.crop((x0, y0, x0 + WIDTH, y0 + HEIGHT))


def to_rgb565(im):
    px = im.load()
    out = []
    for y in range(HEIGHT):
        for x in range(WIDTH):
            r, g, b = px[x, y]
            out.append(((r >> 3) << 11) | ((g >> 2) << 5) | (b >> 3))
    return out


def write_header(path, values):
    lines = []
    for i in range(0, len(values), 16):
        lines.append(",".join("0x%04X" % v for v in values[i:i + 16]))
    body = ",\n".join(lines)
    with open(path, "w") as f:
        f.write("#ifndef BACKGROUND_H\n#define BACKGROUND_H\n#include <os.h>\n\n")
        f.write("/* 320x240 RGB565 image with a TI image header (generated by FondOSC, author: %s) */\n" % "Oscar Cabrales")
        f.write("static const struct {\n    gui_gc_Image_header hdr;\n    unsigned short px[320 * 240];\n} background_img = {\n")
        f.write("    { 320, 240, 0, 640, 2, 1 },\n    {\n")
        f.write(body + "\n    }\n};\n\n#endif\n")


# ----------------------------------------------------------------------------
# C program generation
# ----------------------------------------------------------------------------
def read_template(name):
    with open(os.path.join(HERE, "template", name), encoding="utf-8") as f:
        return f.read()


def generate_c(title, bar_color, darkness, bar, pixel_mode, text, use_msgbox, lang):
    r, g, b = bar_color
    saturated = 1 if (max(bar_color) - min(bar_color)) >= 40 else 0
    # If the color is almost gray/white, a translucent bar would be confused with the text
    bar_translucent = 1 if saturated and bar < 100 else 0
    # the letter color works with any bar color (gray too); it only fails in basic mode
    text_recolor = 1 if (text != (255, 255, 255) and pixel_mode) else 0
    channels = [r, g, b]
    acc_val = min(channels)
    acc_ch = channels.index(acc_val)
    acc_inv = (65536 // (255 - acc_val)) if acc_val < 255 else 0
    c = read_template("main.c.in")
    m = M[lang]
    for k, v in (("@@R@@", r), ("@@G@@", g), ("@@B@@", b), ("@@PANEL@@", 100 - darkness),
                 ("@@TTR@@", title[0]), ("@@TTG@@", title[1]), ("@@TTB@@", title[2]),
                 ("@@BARRA@@", bar), ("@@BT@@", bar_translucent), ("@@MP@@", pixel_mode),
                 ("@@LUMMAX@@", 255), ("@@MSGBOX@@", 1 if use_msgbox else 0),
                 ("@@TR@@", text[0]), ("@@TG@@", text[1]), ("@@TB@@", text[2]), ("@@TC@@", text_recolor),
                 ("@@ACCOK@@", 1 if (255 - acc_val) >= 40 else 0), ("@@ACCH@@", acc_ch),
                 ("@@ACCV@@", acc_val), ("@@ACCI@@", acc_inv),
                 ("@@MSG_THANKS@@", m["c_thanks"]), ("@@MSG_CANNOT_REPLACE@@", m["c_cannot_replace"]),
                 ("@@MSG_INCOMPATIBLE@@", m["c_incompatible"])):
        c = c.replace(k, str(v))
    return c, bar_translucent, text_recolor


# ----------------------------------------------------------------------------
# Command line
# ----------------------------------------------------------------------------
def ask(prompt, default=None):
    suffix = " [%s]" % default if default is not None else ""
    r = input("%s%s: " % (prompt, suffix)).strip()
    return r if r else default


def limit(name, v, lo, hi, lang):
    if not (lo <= v <= hi):
        print(M[lang]["bad_range"] % (name, lo, hi))
        sys.exit(1)
    return v


def build_parser(lang):
    m, o = M[lang], OPTS[lang]
    prog = "fondosc.py" if lang == "en" else "fondosc_es.py"
    ap = argparse.ArgumentParser(prog=prog, description=m["desc"])
    ap.add_argument("image", nargs="?", help=m["h_image"])
    ap.add_argument("--color", help=m["h_color"])
    ap.add_argument(o["bar_color"], dest="bar_color", help=m["h_bar_color"])
    ap.add_argument(o["name"], dest="name", help=m["h_name"])
    ap.add_argument(o["fit"], dest="fit", choices=list(FIT_ALIASES), default=None, help=m["h_fit"])
    ap.add_argument(o["darkness"], dest="darkness", type=int, default=0, help=m["h_darkness"])
    ap.add_argument(o["text"], dest="text", default=None, help=m["h_text"])
    ap.add_argument(o["bar"], dest="bar", type=int, default=65, help=m["h_bar"])
    ap.add_argument(o["mode"], dest="mode", choices=list(MODE_ALIASES), default="full", help=m["h_mode"])
    ap.add_argument(o["no_compile"], dest="no_compile", action="store_true", help=m["h_no_compile"])
    ap.add_argument(o["output"], dest="output", default=None, help=m["h_output"])
    ap.add_argument("--version", action="version", version="FondOSC %s - %s" % (__version__, AUTHOR))
    return ap


def main(lang="en"):
    m, o = M[lang], OPTS[lang]
    args = build_parser(lang).parse_args()

    if args.image is None:                       # interactive mode
        print(m["banner"] % AUTHOR)
        print(m["tip_drag"])
        args.image = ask(m["ask_path"])
        if args.image:
            args.image = args.image.strip("'\"")
        print(m["named_colors"] % ", ".join(NAMES[lang]))
        print(m["title_intro"])
        while True:
            t = ask(m["ask_title"], m["default_red"])
            try:
                parse_color(t, lang)
                args.color = t
                break
            except ValueError as e:
                print("  " + str(e))
        print(m["bar_intro"])
        while True:
            t = ask(m["ask_bar"], None)
            if t is None:
                args.bar_color = None
                break
            try:
                parse_color(t, lang)
                args.bar_color = t
                break
            except ValueError as e:
                print("  " + str(e))
        args.fit = ask(m["ask_fit"], m["default_fit"])
        for line in m["dark_intro"]:
            print(line)
        while True:
            v = ask(m["ask_dark"], str(args.darkness))
            try:
                v = int(v)
            except (TypeError, ValueError):
                print(m["dark_nan"])
                continue
            if 0 <= v <= 100:
                args.darkness = v
                break
            print(m["dark_range"])
        print(m["text_intro"])
        print(m["text_named"] % ", ".join(k for k in NAMES[lang] if k not in ("white", "black", "blanco", "negro")))
        while True:
            t = ask(m["ask_text"], m["default_white"])
            try:
                parse_text_color(t, lang)
                args.text = t
                break
            except ValueError as e:
                print("  " + str(e))

    if not args.image or not os.path.isfile(args.image):
        print(m["no_image"] % args.image)
        return 1
    fit = FIT_ALIASES.get((args.fit or "cover").strip().lower())
    if fit is None:
        print(m["bad_fit"] % args.fit)
        return 1
    mode = MODE_ALIASES[args.mode]
    try:
        title = parse_color(args.color or "red", lang)
        bar_color = parse_color(args.bar_color, lang) if args.bar_color else None
    except ValueError as e:
        print(e)
        return 1
    light = lambda c: (299 * c[0] + 587 * c[1] + 114 * c[2]) // 1000
    color_warnings = []
    if bar_color is None:
        if light(title) >= 60:
            bar_color = title
        else:
            bar_color = COLORS["red"]
            color_warnings.append(m["warn_bar_red"] % o["bar_color"])
    if max(title) < 24:
        # a pure black title over the OS black panel is indistinguishable: the panel becomes background and the title vanishes
        title = (24, 24, 24)
        color_warnings.append(m["warn_title_black"])
    if max(bar_color) < 24:
        bar_color = (24, 24, 24)
        color_warnings.append(m["warn_bar_black"])
    if (255 - min(bar_color)) < 40:
        color_warnings.append(m["warn_bar_white"])
    bar = limit(o["bar"], args.bar, 0, 100, lang)
    darkness = limit(o["darkness"], args.darkness, 0, 100, lang)
    try:
        text = parse_text_color(args.text or "white", lang)
    except ValueError as e:
        print(e)
        return 1

    name = args.name or "FondOSC"
    name = "".join(ch if (ch.isalnum() or ch in "_-") else "_" for ch in name)[:24] or "FondOSC"
    folder = args.output or ("build_" + name)
    os.makedirs(folder, exist_ok=True)

    print(m["i_image"] % (args.image, fit))
    print(m["i_colors"] % (title, bar_color))
    for w in color_warnings:
        print(m["i_warn"] % w)
    print(m["i_name"] % (name, folder))
    print(m["i_mode"] % mode)
    print(m["i_swap"])
    print(m["i_dark"] % (darkness, text))

    # 1) image -> background.h (+ preview)
    im = prepare_image(args.image, fit)
    write_header(os.path.join(folder, "background.h"), to_rgb565(im))
    im.save(os.path.join(folder, "preview_320x240.png"))

    # 2) main.c and Makefile
    pixel_mode = 1 if mode == "full" else 0
    use_msgbox = sdk_has_msgbox()
    code, translucent, text_recolor = generate_c(title, bar_color, darkness, bar, pixel_mode, text, use_msgbox, lang)
    with open(os.path.join(folder, "main.c"), "w", encoding="utf-8") as f:
        f.write(code)
    with open(os.path.join(folder, "Makefile"), "w", encoding="utf-8") as f:
        f.write(read_template("Makefile.in").replace("@@NAME@@", name))
    if mode == "basic":
        print(m["w_basic"])
    elif not translucent:
        print(m["w_opaque"])
    if text != (255, 255, 255) and not text_recolor:
        print(m["w_text_basic"])
    elif text_recolor and abs(light(text) - light(bar_color)) < 90:
        print(m["w_text_similar"])
    if max(title) < 90 and max(title) >= 24:
        print(m["w_dark_titles"])

    if args.no_compile:
        print(m["done_nocompile"] % folder)
        return 0

    # 3) compile
    missing = [t for t in ("nspire-gcc", "nspire-ld", "genzehn", "make-prg", "make") if shutil.which(t) is None]
    if missing:
        print(m["missing_tools"] % ", ".join(missing))
        print(m["add_sdk"])
        print("    export PATH=$PATH:$HOME/Ndless/ndless-sdk/bin")
        print(m["rerun"] % folder)
        return 1
    print(m["compiling"])
    r = subprocess.run(["make"], cwd=folder)
    tns = os.path.join(folder, name + ".tns")
    if r.returncode != 0 or not os.path.isfile(tns):
        print(m["compile_failed"])
        return 1
    dest = os.path.join(os.getcwd(), name + ".tns")
    shutil.copy2(tns, dest)
    print(m["ready"])
    print(m["program"] % dest)
    print(m["preview"] % os.path.join(folder, "preview_320x240.png"))
    for line in m["usage"]:
        print(line)
    return 0
