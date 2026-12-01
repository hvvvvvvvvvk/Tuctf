#!/usr/bin/env python3
"""Usage: python3 check.py Aldora,Brevik,...   (cheapest route from the first to the last city)
Prints the flag only if the route is exactly the cheapest one."""
import hashlib, sys
SEALED = bytes.fromhex("00b8eb1860d09d9ca3380124ab1fe213109f6a2ff0514fc092f5bdb54c0d39dc20b2da7c12cf84")
route = sys.argv[1] if len(sys.argv) > 1 else ""
key = hashlib.sha256(route.encode()).digest()
out = bytes(b ^ key[i % 32] for i, b in enumerate(SEALED))
print(out.decode() if out.startswith(b"TUCTF{") else "Not the cheapest route.")
