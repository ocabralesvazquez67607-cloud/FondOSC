#!/bin/bash
# FondOSC tools - builds the icon logger (logger.tns) and its reader (reader.tns).
# Author: Óscar Cabrales
# SPDX-License-Identifier: MIT
# Needs the Ndless SDK in the PATH. If reader.c fails on uart_printf, run:  READER_FLAGS=-DNO_UART ./build.sh
set -e
build() {  # name source [extra flags]
  nspire-gcc -Wall -W -marm -Os $3 -c "$2" -o "$1.o"
  nspire-ld "$1.o" -o "$1.elf" -Wl,--nspireio
  genzehn --input "$1.elf" --output "$1.tns.zehn" --name "$1" --240x320-support true
  make-prg "$1.tns.zehn" "$1.tns"
  rm -f "$1.tns.zehn"
}
build logger logger.c
build reader reader.c "$READER_FLAGS"
echo "Built logger.tns and reader.tns"
