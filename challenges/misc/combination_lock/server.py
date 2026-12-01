#!/usr/bin/env python3
"""Local practice challenge: a 4-wheel combination lock (each wheel 0-9).
Run: python3 server.py [--port 8002]     Connect: nc 127.0.0.1 8002
Commands: "set A B C D" to set the wheels, "open" to try. A new random code is
picked for each connection. Binds to 127.0.0.1 only."""
import argparse, os, random, socketserver
HERE = os.path.dirname(os.path.abspath(__file__))
FLAG = open(os.path.join(HERE, "flag.txt")).read().strip()

class H(socketserver.StreamRequestHandler):
    def handle(self):
        code = [random.randrange(10) for _ in range(4)]
        wheels = [0, 0, 0, 0]
        self.wfile.write(b"Combination lock. Commands: set A B C D | open\n")
        for raw in self.rfile:
            parts = raw.decode(errors="replace").split()
            if not parts: continue
            if parts[0] == "set" and len(parts) == 5 and all(p.isdigit() and len(p) == 1 for p in parts[1:]):
                wheels = [int(p) for p in parts[1:]]
                self.wfile.write(b"ok\n")
            elif parts[0] == "open":
                if wheels == code:
                    self.wfile.write(("Unlocked! " + FLAG + "\n").encode()); return
                hits = sum(1 for a, b in zip(wheels, code) if a == b)
                self.wfile.write(("Stuck. %d wheel(s) aligned.\n" % hits).encode())
            else:
                self.wfile.write(b"?\n")

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--port", type=int, default=8002)
    a = ap.parse_args()
    print("listening on 127.0.0.1:%d" % a.port, flush=True)
    S(("127.0.0.1", a.port), H).serve_forever()
