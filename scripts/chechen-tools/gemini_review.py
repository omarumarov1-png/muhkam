#!/usr/bin/env python3
"""Second-opinion review of authored Chechen sentences by Gemini.
usage: gemini_review.py <input.txt: "N. ce — en" lines> <out.json>
Key is read from ~/.gemini_key (never printed). Gemini's verdicts are advice:
every FIX is re-checked against the corpus (attest.py) before being applied."""
import json, os, re, sys, time, urllib.request
KEY = open(os.path.expanduser("~/.gemini_key")).read().strip()
MODELS = os.environ.get("GEMINI_MODEL", "gemini-3.1-pro-preview,gemini-pro-latest,gemini-3.8-flash").split(",")
LANG = os.environ.get("REVIEW_LANG", "чеченскому")
NOTE = os.environ.get("REVIEW_NOTE", "Строго проверяй согласование по классам, эргатив и формы глаголов.")
PROMPT = """Ты — эксперт по {LANG} языку (литературная норма). Проверь каждое предложение для учебного курса.
Верни ТОЛЬКО JSON-массив объектов {"n": номер, "verdict": "OK"|"FIX"|"UNSURE", "fix": исправленное чеченское предложение или "", "reason": кратко по-русски}.
OK — грамматически правильно, естественно, перевод точный. FIX — есть ошибка (падеж, форма глагола, согласование, неверное слово, орфография, перевод). UNSURE — не уверен.
{NOTE} Не пропускай строки.

""".replace("{LANG}", LANG).replace("{NOTE}", NOTE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "course-tools"))
from gemini_client import ask_json
def ask(lines):
    res, m = ask_json(PROMPT + "\n".join(lines))
    for x in res: x["model"] = m
    return res
lines = [l.strip() for l in open(sys.argv[1]) if re.match(r"^\d+\. ", l)]
out = []
for i in range(0, len(lines), 100):
    out += ask(lines[i:i + 100]); print(len(out), "/", len(lines), flush=True)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
