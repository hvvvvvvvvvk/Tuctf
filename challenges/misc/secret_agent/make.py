#!/usr/bin/env python3
"""Organizer script: builds graph.txt and check.py's sealed flag."""
import hashlib, heapq, os, random
here = os.path.dirname(os.path.abspath(__file__))
random.seed(7)
names = ["Aldora","Brevik","Camlo","Dunmar","Eskel","Fenwick","Garrow","Halvar","Isten","Jorvik",
         "Kellan","Lorne","Mirren","Norwick","Ostara","Pellam","Quill","Rhosyn","Sablen"]
edges = {n: {} for n in names}
for i, n in enumerate(names):
    for m in random.sample(names[i+1:i+5], min(3, len(names[i+1:i+5]))):   # one-way roads, forward only
        edges[n][m] = random.randint(2, 12)
# make sure the last city is reachable
for i in range(len(names)-1):
    edges[names[i]].setdefault(names[i+1], random.randint(8, 20))
with open(os.path.join(here, "graph.txt"), "w") as f:
    for n in names:
        if edges[n]:
            f.write("%s:%s:%s\n" % (n, ",".join(edges[n]), ",".join(map(str, edges[n].values()))))
def shortest(src, dst):
    pq=[(0,src,[src])]; seen=set()
    while pq:
        d,u,p=heapq.heappop(pq)
        if u==dst: return d,p
        if u in seen: continue
        seen.add(u)
        for v,w in edges[u].items(): heapq.heappush(pq,(d+w,v,p+[v]))
d, path = shortest(names[0], names[-1])
answer = ",".join(path)
flag = b"TUCTF{d1jkstr4_f1nds_th3_qu1ck3st_r04d}"
key = hashlib.sha256(answer.encode()).digest()
sealed = bytes(b ^ key[i % 32] for i, b in enumerate(flag)).hex()
open(os.path.join(here, "check.py"), "w").write('''#!/usr/bin/env python3
"""Usage: python3 check.py Aldora,Brevik,...   (cheapest route from the first to the last city)
Prints the flag only if the route is exactly the cheapest one."""
import hashlib, sys
SEALED = bytes.fromhex("%s")
route = sys.argv[1] if len(sys.argv) > 1 else ""
key = hashlib.sha256(route.encode()).digest()
out = bytes(b ^ key[i %% 32] for i, b in enumerate(SEALED))
print(out.decode() if out.startswith(b"TUCTF{") else "Not the cheapest route.")
''' % sealed)
print("answer:", answer, d)
