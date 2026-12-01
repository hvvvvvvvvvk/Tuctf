#!/usr/bin/env python3
"""Runs every reference solution against its local challenge and checks that
each one prints a TUCTF{...} flag. Needs only python3 (gcc/git optional).
Usage: python3 selftest.py"""
import os, re, shutil, subprocess, sys, time
ROOT = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(ROOT, "challenges")
PY = sys.executable
FLAG = re.compile(r"TUCTF\{[^}\n]*\}")
results = []

def run(name, cmd, **kw):
    out = subprocess.run(cmd, capture_output=True, text=True, **kw).stdout
    m = FLAG.search(out)
    results.append((name, bool(m), m.group(0) if m else out.strip()[:80]))

def with_server(path, port, solver):
    p = subprocess.Popen([PY, os.path.join(C, path, "server.py"), "--port", str(port)],
                         stdout=subprocess.PIPE, text=True)
    p.stdout.readline()
    time.sleep(0.3)
    try:
        run(path, [PY, os.path.join(C, path, "solution", "solve.py"), str(port)])
    finally:
        p.terminate()

with_server("web/aspiring_calculator", 18001, None)
with_server("misc/combination_lock", 18002, None)

d = os.path.join(C, "pwn/hidden_value")
if shutil.which("gcc"):
    exe = os.path.join("/tmp", "tuctf_hidden_value")
    subprocess.run(["gcc", "-w", "-fno-stack-protector", "-O0", "-o", exe, os.path.join(d, "hidden_value.c")], check=True)
    run("pwn/hidden_value (C)", [PY, os.path.join(d, "solution/solve.py"), exe], cwd=d)
run("pwn/hidden_value (python sim)", [PY, os.path.join(d, "solution/solve.py"), os.path.join(d, "hidden_value_sim.py")])
run("rev/try_debug_me", [PY, os.path.join(C, "rev/try_debug_me/solution/solve.py")])
run("crypto/table_encryption", [PY, os.path.join(C, "crypto/table_encryption/solution/solve.py")])
run("forensics/swamp_layers", [PY, os.path.join(C, "forensics/swamp_layers/solution/solve.py")])
if shutil.which("git"):
    run("forensics/state_of_the_git", ["sh", os.path.join(C, "forensics/state_of_the_git/solution/solve.sh")])
run("misc/secret_agent", [PY, os.path.join(C, "misc/secret_agent/solution/solve.py")])

ok = True
for name, good, info in results:
    print(("PASS " if good else "FAIL ") + name + "  " + info)
    ok &= good
sys.exit(0 if ok else 1)
