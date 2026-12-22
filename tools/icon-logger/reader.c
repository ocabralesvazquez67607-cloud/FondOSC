/*
 * FondOSC tools - icon logger (reader)
 * Author: Óscar Cabrales
 * SPDX-License-Identifier: MIT
 *
 * Finds the log left in memory by logger.c and prints it to the UART (Firebird's Serial Monitor).
 * Build with -DNO_UART to show it in message boxes instead (8 entries per box).
 */
#include <os.h>
#include <nspireio/nspireio.h>
#include <stdio.h>
#include "log_shared.h"

#define N_OS 64
static const unsigned dir_hook[N_OS] = { [21] = 0x1002F494, [23] = 0x1002F8D4, [27] = 0x10031034,
                                         [29] = 0x100310A4, [33] = 0x10031198, [38] = 0x10031660 };
#define RAM_MIN 0x10000000u
#define RAM_MAX 0x13FD0000u
#define WINDOW  0x100000u      /* search 1 MB on each side of the hook function */

int main(void) {
    char buf[300];
    unsigned dir = nl_osvalue(dir_hook, N_OS);
    if (dir == 0) { show_msgbox("Icon reader", "Unsupported OS."); return 0; }
    if (*(volatile unsigned*)dir != 0xE51FF004u) {
        show_msgbox("Icon reader", "The icon logger is not installed.");
        return 0;
    }
    unsigned fn = *(volatile unsigned*)(dir + 4);
    if (fn < RAM_MIN || fn > RAM_MAX) { show_msgbox("Icon reader", "The installed hook is not valid."); return 0; }

    unsigned start = (fn - RAM_MIN > WINDOW) ? fn - WINDOW : RAM_MIN;
    unsigned stop  = (RAM_MAX - fn > WINDOW) ? fn + WINDOW : RAM_MAX;
    start &= ~3u;
    const Log *g = 0;
    for (unsigned p = start; p + sizeof(Log) <= stop; p += 4) {
        const volatile unsigned *w = (const volatile unsigned*)p;
        if (w[0] == magic(0) && w[1] == magic(1) && w[2] == magic(2) && w[3] == magic(3)) {
            g = (const Log*)p;
            break;
        }
    }
    if (!g || g->n > MAXLOG) { show_msgbox("Icon reader", "Log not found in memory."); return 0; }

    sprintf(buf, "Log found: %u distinct entries, %u calls.", g->n, g->total);
    show_msgbox("Icon reader", buf);

#ifndef NO_UART
    uart_printf("=== drawIcon LOG: %u distinct, %u calls ===\r\n", g->n, g->total);
    uart_printf("order icon res x y count\r\n");
    for (unsigned i = 0; i < g->n; i++)
        uart_printf("%u %u %u %d %d %u\r\n", i, g->icon[i], g->res[i], g->x[i], g->y[i], g->count[i]);
    uart_printf("=== END ===\r\n");
    show_msgbox("Icon reader", "Done: copy the text from Firebird's Serial Monitor.");
#else
    for (unsigned i = 0; i < g->n; i += 8) {
        int len = 0;
        for (unsigned j = i; j < i + 8 && j < g->n; j++)
            len += sprintf(buf + len, "%u: i%u r%u (%d,%d) x%u\n", j, g->icon[j], g->res[j], g->x[j], g->y[j], g->count[j]);
        show_msgbox("Log", buf);
    }
#endif
    return 0;
}
