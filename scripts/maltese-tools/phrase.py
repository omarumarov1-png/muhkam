"""Count exact phrase occurrences in the Maltese Wikipedia text (scripts/mt-dict/mtwiki.txt); show one context line."""
import sys, re, os
T = open(os.path.join(os.path.dirname(__file__), "..", "mt-dict", "mtwiki.txt"), encoding="utf-8").read()
for p in sys.argv[1:]:
    hits = [m.start() for m in re.finditer(r"(?<![\w])" + re.escape(p), T, re.I)]
    ctx = T[max(0, hits[0]-60):hits[0]+len(p)+60].replace("\n", " ") if hits else ""
    print(f"{len(hits):5d}  {p}  | {ctx}")
