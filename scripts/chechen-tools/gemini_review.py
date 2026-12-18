#!/usr/bin/env python3
"""Second-opinion review of authored Chechen sentences by Gemini.
usage: gemini_review.py <input.txt: "N. ce — en" lines> <out.json>
Key is read from ~/.gemini_key (never printed). Gemini's verdicts are advice:
every FIX is re-checked against the corpus (attest.py) before being applied."""
import json, os, re, sys, time, urllib.request
KEY = open(os.path.expanduser("~/.gemini_key")).read().strip()
MODELS = os.environ.get("GEMINI_MODEL", "gemini-3.1-pro-preview,gemini-pro-latest,gemini-3.8-flash").split(",")
PROMPT = """Ты — эксперт по чеченскому языку (литературная норма). Проверь каждое предложение для учебного курса.
Верни ТОЛЬКО JSON-массив объектов {"n": номер, "verdict": "OK"|"FIX"|"UNSURE", "fix": исправленное чеченское предложение или "", "reason": кратко по-русски}.
OK — грамматически правильно, естественно, перевод точный. FIX — есть ошибка (класс в/й/б/д, падеж, эргатив, форма глагола, неверное слово, перевод). UNSURE — не уверен.
Строго проверяй согласование по классам, эргатив и формы глаголов. Не пропускай строки.

"""
def ask(lines):
    body = {"contents": [{"parts": [{"text": PROMPT + "\n".join(lines)}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    for t in range(12):
        model = MODELS[t % len(MODELS)]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        try:
            req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
            r = json.load(urllib.request.urlopen(req, timeout=600))
            res = json.loads(r["candidates"][0]["content"]["parts"][0]["text"])
            for x in res: x["model"] = model
            return res
        except Exception as e:
            msg = e.read().decode()[:200] if hasattr(e, "read") else str(e)[:200]
            print("retry", t, model, type(e).__name__, msg.replace("\n", " "), flush=True); time.sleep(30 * (1 + t // len(MODELS)))
    raise SystemExit("Gemini failed")
lines = [l.strip() for l in open(sys.argv[1]) if re.match(r"^\d+\. ", l)]
out = []
for i in range(0, len(lines), 40):
    out += ask(lines[i:i + 40]); print(len(out), "/", len(lines), flush=True)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
