#!/usr/bin/env python3
"""The lock says how many wheels are aligned. Test one wheel at a time:
at most 4 x 10 = 40 tries instead of 10,000."""
import socket, sys
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8002
s = socket.create_connection(("127.0.0.1", port)); f = s.makefile("rw", newline="\n")
f.readline()
def ask(cmd):
    f.write(cmd + "\n"); f.flush(); return f.readline().strip()
def aligned(w):
    ask("set " + " ".join(map(str, w))); r = ask("open")
    return 4 if r.startswith("Unlocked") else int(r.split()[1]), r
guess = [0, 0, 0, 0]
for i in range(4):
    base = aligned(guess)[0]
    for d in range(10):
        t = guess[:]; t[i] = d
        n, r = aligned(t)
        if r.startswith("Unlocked"): print(r.split("! ")[1]); sys.exit()
        if n > base: guess[i] = d; break
    else:
        pass  # digit 0 was already right (base did not rise)
n, r = aligned(guess); print(r.split("! ")[1] if r.startswith("Unlocked") else r)
