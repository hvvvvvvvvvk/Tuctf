#!/usr/bin/env python3
"""Organizer script: builds table_encryption.xml.enc (repeating-key XOR).
Players do not need to run this; the .enc file is already in the folder."""
import itertools, os
KEY = b"s3cr3tK3y"
rows = [("Alice", "Engineering", 71000), ("Bob", "Sales", 58000), ("Chen", "Support", 49000),
        ("Dara", "Engineering", 83000), ("Eli", "Finance", 64000), ("Farah", "Sales", 61000)]
xml = ['<?xml version="1.0" encoding="UTF-8"?>', "<table>"]
for n, d, s in rows:
    xml.append('  <row><name>%s</name><dept>%s</dept><salary>%d</salary></row>' % (n, d, s))
xml.append("  <note>TUCTF{kn0wn_pl41nt3xt_br34ks_x0r}</note>")
xml.append("</table>")
pt = ("\n".join(xml) + "\n").encode()
ct = bytes(b ^ k for b, k in zip(pt, itertools.cycle(KEY)))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "table_encryption.xml.enc"), "wb").write(ct)
