#!/usr/bin/env python3
"""Invert the check one byte at a time; `acc` only depends on earlier bytes.
Same result by hand: add a print(acc) inside check() and watch it run."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from try_debug_me import T, check
acc, out = 0x5a, ""
for i, t in enumerate(T):
    ch = ((t - i * 3) & 0xff) ^ acc
    out += chr(ch)
    acc = (acc + ch) & 0xff
assert check(out)
print(out)
