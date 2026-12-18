"""Shared Gemini caller for the free API tier (20 requests/day per model).
Rotates through models; a model whose daily quota is exhausted is skipped
for the rest of the run. Key is read from ~/.gemini_key and never printed."""
import json, os, time, urllib.request, urllib.error
KEY = open(os.path.expanduser("~/.gemini_key")).read().strip()
MODELS = os.environ.get("GEMINI_MODELS", "gemini-3.8-flash,gemini-3.7-flash,gemini-3.6-flash,gemini-3.5-flash,gemini-3-flash-preview,gemini-2.5-flash").split(",")
dead = set()
def ask_json(prompt, tries=20):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    for t in range(tries):
        live = [m for m in MODELS if m not in dead]
        if not live: raise SystemExit("all Gemini models out of daily quota")
        m = live[t % len(live)]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
            r = json.load(urllib.request.urlopen(req, timeout=900))
            return json.loads(r["candidates"][0]["content"]["parts"][0]["text"]), m
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:600]
            if e.code == 429 and "per day" in msg or e.code == 404:
                dead.add(m); print("quota/unavailable:", m, flush=True); continue
            print("retry", t, m, e.code, flush=True); time.sleep(20 * (1 + t // 3))
        except Exception as e:
            print("retry", t, m, type(e).__name__, flush=True); time.sleep(20)
    raise SystemExit("Gemini failed")
