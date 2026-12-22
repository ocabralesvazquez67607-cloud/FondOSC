/*
 * FondOSC tools - OS "discoverer"
 * Author: Óscar Cabrales
 * SPDX-License-Identifier: MIT
 *
 * Read-only helper used to add support for a new OS version. It hooks NOTHING: it only reads memory.
 * It shows (1) the Ndless OS index of the running OS and (2) the first 4 instructions of each function
 * FondOSC hooks, flagging the ones that depend on the PC (those cannot be hooked).
 *
 * Build:  ./build.sh NAME DRAW_ADDR GRAD_ADDR RGB_ADDR COL_ADDR      (see docs/ADDING_A_NEW_OS.md)
 */
#include <os.h>
#include <stdio.h>

#ifndef A_DRAW
#error "Define A_DRAW, A_GRAD, A_RGB and A_COL (addresses of the 4 functions, taken from the Ndless .idc file)"
#endif

static const unsigned fn[4] = { A_DRAW, A_GRAD, A_RGB, A_COL };
static const char *name[4] = { "drawIcon", "fillGradient", "setColorRGB", "setColor" };

/* Heuristic: PC-relative instruction (branch, literal ldr, operation with pc as base) */
static const char *rel(unsigned w) {
    if ((w >> 28) == 0xF) return "?";
    if (((w >> 25) & 7) == 5) return "REL";
    if (((w >> 26) & 3) == 1 && ((w >> 16) & 15) == 15) return "REL";
    if (((w >> 26) & 3) == 0 && ((w >> 16) & 15) == 15 && (w & 0x0FFFFFF0) != 0x012FFF10) return "REL";
    return "ok";
}

int main(void) {
    char buf[300];
    unsigned table[64];
    for (int i = 0; i < 64; i++) table[i] = 100 + i;
    unsigned v = nl_osvalue(table, 64);     /* returns table[os_index] */
    if (v >= 100) sprintf(buf, "OS index: %u", v - 100);
    else sprintf(buf, "OS index outside the table (0..63)");
    show_msgbox("Ndless OS index", buf);

    for (int k = 0; k < 4; k++) {
        const unsigned *w = (const unsigned*)fn[k];
        sprintf(buf, "%s @%08X\n%08X %s\n%08X %s\n%08X %s\n%08X %s",
                name[k], fn[k],
                w[0], rel(w[0]), w[1], rel(w[1]), w[2], rel(w[2]), w[3], rel(w[3]));
        show_msgbox("FondOSC discoverer", buf);
    }
    return 0;
}
