#!/usr/bin/env python3
"""Organizer script: builds `swamp` (a PNG with the first 8 bytes removed and a
message hidden after the image data)."""
import os, struct, zlib
def chunk(t, d):
    c = struct.pack(">I", len(d)) + t + d
    return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
W = H = 96
rows = []
for y in range(H):
    row = bytearray([0])
    for x in range(W):
        row += bytes((40 + x, 90 + (y // 2), 60))
    rows.append(bytes(row))
png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(b"".join(rows))) + chunk(b"IEND", b""))
def atbash(s):
    return "".join(chr(ord("a") + 25 - (ord(c) - ord("a"))) if c.islower() else
                   chr(ord("A") + 25 - (ord(c) - ord("A"))) if c.isupper() else c for c in s)
hidden = atbash("TUCTF{0gr3s_h4v3_l4y3rs}").encode()
data = png + b"\n" + hidden + b"\n"
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "swamp"), "wb").write(data[8:])
