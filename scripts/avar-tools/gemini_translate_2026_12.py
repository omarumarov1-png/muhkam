#!/usr/bin/env python3
"""Gemini pass over native Avar Tatoeba sentences: translate the Russian gloss
to English and flag Avar sentences that look broken (typos, non-Avar, mismatch).
The Avar text is never changed; flagged sentences are simply left out.
usage: gemini_translate_2026_12.py <candidates.json> <out.json>"""
import json, os, sys, time, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "course-tools"))
from gemini_client import ask_json
PROMPT = """You help build an Avar language course. For each item you get an Avar sentence (written by a native speaker on Tatoeba) and its Russian (or English) translation.
Return ONLY a JSON array of objects {"n": number, "en": natural English translation of the meaning (use the Russian as the reference), "ok": true/false, "note": short reason if not ok}.
Set ok=false if the Avar sentence looks broken: obvious typo, Latin letters, not Avar, or clearly does not match the translation. Otherwise ok=true. Keep "en" short and natural; keep names like Tom/Mary.

"""
def ask(items):
    res, m = ask_json(PROMPT + json.dumps(items, ensure_ascii=False))
    return res
cands = json.load(open(sys.argv[1]))
out = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else []
done = {x["n"] for x in out}
todo = [{"n": i, "av": c["av"], "ru": (c["ru"] or [""])[0], "en": (c["en"] or [""])[0]} for i, c in enumerate(cands) if i not in done]
for i in range(0, len(todo), 100):
    out += ask(todo[i:i + 100]); json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
    print(len(out), "/", len(cands), flush=True)
