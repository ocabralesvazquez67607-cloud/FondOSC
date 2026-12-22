/*
 * FondOSC tools - icon logger (resident part)
 * Author: Óscar Cabrales
 * SPDX-License-Identifier: MIT
 *
 * Hooks gui_gc_drawIcon and records which icon numbers the OS asks for while it paints the main menu.
 * Run it, go back to the menu, move the selection around, then run reader.c to print the log.
 * Reboot the calculator afterwards (the hook has no "tag", so FondOSC cannot replace it).
 */
#include <os.h>
#include <hook.h>
#include "log_shared.h"

#define NOINLINE __attribute__((noinline))
#define N_OS 64
/* gui_gc_drawIcon + 4, by Ndless OS index:
 * 21 = 4.0.3.93, 23 = 4.2.0.532, 27 = 4.4.0.532, 29 = 4.5.0.1180, 33 = 4.5.3.14, 38 = 4.5.4.48 */
static const unsigned dir_hook[N_OS] = { [21] = 0x1002F494, [23] = 0x1002F8D4, [27] = 0x10031034,
                                         [29] = 0x100310A4, [33] = 0x10031198, [38] = 0x10031660 };

static Log lg;

static void NOINLINE note(unsigned res, unsigned icon, unsigned x, unsigned y) {
    lg.total++;
    for (unsigned i = 0; i < lg.n; i++) {
        if (lg.icon[i] == (unsigned short)icon && lg.res[i] == (unsigned short)res &&
            lg.x[i] == (short)x && lg.y[i] == (short)y) {
            if (lg.count[i] < 65535) lg.count[i]++;
            return;
        }
    }
    if (lg.n < MAXLOG) {
        unsigned k = lg.n++;
        lg.icon[k] = (unsigned short)icon;
        lg.res[k] = (unsigned short)res;
        lg.x[k] = (short)x;
        lg.y[k] = (short)y;
        lg.count[k] = 1;
    }
}

/* gui_gc_drawIcon(gc, res, icon, x, y): r[1]=res r[2]=icon r[3]=x; y is on the stack (r[18] is only an estimate) */
HOOK_DEFINE(log_hook) {
    unsigned *r = HOOK_SAVED_REGS(log_hook);
    note(r[1], r[2], r[3], r[18]);
    HOOK_RESTORE_RETURN(log_hook);
}

int main(void) {
    unsigned dir = nl_osvalue(dir_hook, N_OS);
    if (dir == 0) {
        show_msgbox("Icon logger", "Unsupported OS.");
        return 0;
    }
    if (*(volatile unsigned*)dir == 0xE51FF004u) {
        show_msgbox("Icon logger", "A hook is already installed. Reboot the calculator and open this again.");
        return 0;
    }
    for (int i = 0; i < 4; i++) lg.magic[i] = magic(i);
    HOOK_INSTALL(dir, log_hook);
    nl_set_resident();
    _exit(0);
}
