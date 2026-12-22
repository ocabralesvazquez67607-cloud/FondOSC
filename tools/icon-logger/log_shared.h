/*
 * FondOSC tools - icon logger (shared header)
 * Author: Óscar Cabrales
 * SPDX-License-Identifier: MIT
 *
 * Layout of the log kept in memory by logger.c and read back by reader.c.
 */
#ifndef LOG_SHARED_H
#define LOG_SHARED_H

#define MAXLOG 300

typedef struct {
    unsigned magic[4];            /* signature (written at run time, see magic()) */
    unsigned n;                   /* distinct entries stored */
    unsigned total;               /* total calls seen */
    unsigned short icon[MAXLOG];
    unsigned short res[MAXLOG];
    short x[MAXLOG];              /* x/y are NOT reliable (kept for reference only) */
    short y[MAXLOG];
    unsigned short count[MAXLOG];
} Log;

/* The signature never exists as a constant in the programs (built with XOR), so the reader cannot find itself. */
static inline unsigned magic(int i) {
    static const unsigned K[4] = { 0x1F2E3D4Cu, 0x5B6A7988u, 0x97A6B5C4u, 0xD3E2F100u };
    return K[i] ^ 0x5A5A5A5Au;
}
#endif
