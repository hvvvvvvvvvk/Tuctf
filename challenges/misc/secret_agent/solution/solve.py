#!/usr/bin/env python3
"""Directed weighted graph, cheapest path: Dijkstra with a heap."""
import heapq, os, subprocess, sys
d = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = {}
for line in open(os.path.join(d, "graph.txt")):
    src, dsts, ws = line.strip().split(":")
    g[src] = dict(zip(dsts.split(","), map(int, ws.split(","))))
src = next(iter(g)); dst = "Sablen"
pq, seen = [(0, src, [src])], set()
while pq:
    cost, u, path = heapq.heappop(pq)
    if u == dst: break
    if u in seen: continue
    seen.add(u)
    for v, w in g.get(u, {}).items():
        heapq.heappush(pq, (cost + w, v, path + [v]))
route = ",".join(path)
print("route:", route, "cost:", cost)
print(subprocess.run([sys.executable, os.path.join(d, "check.py"), route], capture_output=True, text=True).stdout.strip())
