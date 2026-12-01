#!/usr/bin/env python3
"""Layer 1: `file swamp` says "data", the PNG signature is missing. Put it back.
Layer 2: after the IEND chunk there is extra text. Layer 3: it is an Atbash cipher."""
import os, re
d = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = b"\x89PNG\r\n\x1a\n" + open(os.path.join(d, "swamp"), "rb").read()
open("/tmp/swamp_fixed.png", "wb").write(data)         # opens as an image now
tail = data[data.index(b"IEND") + 8:].decode().strip()   # skip IEND + its CRC
def atbash(s):
    return "".join(chr(ord("a") + 25 - (ord(c) - ord("a"))) if c.islower() else
                   chr(ord("A") + 25 - (ord(c) - ord("A"))) if c.isupper() else c for c in s)
print("hidden text:", tail)
print(atbash(tail))
