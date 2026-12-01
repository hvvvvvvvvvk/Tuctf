#!/usr/bin/env python3
"""Pure-Python stand-in for hidden_value.c, for machines without gcc.
It models the same memory layout: 44 bytes of buffer, then a 4-byte value."""
import os, struct, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.write("What is the hidden value? "); sys.stdout.flush()
data = sys.stdin.buffer.read(48)
mem = bytearray(48)
mem[:len(data)] = data          # no bounds check between buf and check
check = struct.unpack("<I", bytes(mem[44:48]))[0]
if check == 0xdeadbeef:
    print(open("flag.txt").readline().strip())
else:
    print("Wrong. check = 0x%08x" % check)
