#!/usr/bin/env python3
"""The file is XML, so it starts with a known prologue. XOR the first bytes with
it to read the key, then decrypt everything."""
import itertools, os
d = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ct = open(os.path.join(d, "table_encryption.xml.enc"), "rb").read()
known = b'<?xml version="1.0" encoding="UTF-8"?>'
stream = bytes(c ^ k for c, k in zip(ct, known))
# the key repeats: find the shortest period that fits the recovered stream
for n in range(1, len(stream)):
    if all(stream[i] == stream[i % n] for i in range(len(stream))):
        key = stream[:n]
        break
pt = bytes(c ^ k for c, k in zip(ct, itertools.cycle(key)))
print("key:", key.decode())
print([l for l in pt.decode().splitlines() if "TUCTF" in l][0].strip())
