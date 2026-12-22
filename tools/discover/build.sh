#!/bin/bash
# FondOSC tools - builds the OS discoverer for one OS version.
# Author: Óscar Cabrales
# SPDX-License-Identifier: MIT
# Usage: ./build.sh NAME DRAW_ADDR GRAD_ADDR RGB_ADDR COL_ADDR
#   e.g. ./build.sh d_4_2_0 0x1002F8D0 0x1002F9A0 0x10030030 0x100300C8
# Needs the Ndless SDK in the PATH (nspire-gcc, nspire-ld, genzehn, make-prg).
set -e
if [ "$#" -ne 5 ]; then
  echo "Usage: $0 NAME DRAW_ADDR GRAD_ADDR RGB_ADDR COL_ADDR"
  exit 1
fi
NAME="$1"
nspire-gcc -Wall -W -marm -Os -DA_DRAW="$2" -DA_GRAD="$3" -DA_RGB="$4" -DA_COL="$5" -c discover.c -o "$NAME.o"
nspire-ld "$NAME.o" -o "$NAME.elf" -Wl,--nspireio
genzehn --input "$NAME.elf" --output "$NAME.tns.zehn" --name "$NAME" --240x320-support true
make-prg "$NAME.tns.zehn" "$NAME.tns"
rm -f "$NAME.tns.zehn"
echo "Built $NAME.tns"
