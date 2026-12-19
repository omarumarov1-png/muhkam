#!/usr/bin/env python3
"""Write data/greek-src/<level>.json + <level>-reading.json from the authored scripts/greek-tools/<level>.py."""
import json, sys, importlib.util
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE.parent.parent / "data" / "greek-src"; OUT.mkdir(exist_ok=True)
for lv in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location(lv, HERE / f"{lv}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    topics = {k: {**{x: v[x] for x in ("title", "pattern", "explanation", "fact")}, "dialogue": [{"sp": a, "native": b, "en": c} for a, b, c in v["dialogue"]]} for k, v in m.TOPICS.items()}
    lessons = []
    for n, (t, tn, top, items) in enumerate(m.L, 1):
        les = {"number": n, "title": t, "titleNative": tn, "items": [{"el": a, "en": b} for a, b in items]}
        if top: les["topicId"] = top
        lessons.append(les)
    (OUT / f"{lv}.json").write_text(json.dumps({"level": lv, "grammarTopics": topics, "lessons": lessons}, ensure_ascii=False, indent=1), encoding="utf-8")
    reading = [{"number": 101 + i, "title": t, "titleNative": tn, "context": ctx, "paragraphs": [{"el": a, "en": b} for a, b in paras],
                "questions": [{"question": q, "options": o, "answerIndex": ai} for q, o, ai in qs]} for i, (t, tn, ctx, paras, qs) in enumerate(m.READ)]
    (OUT / f"{lv}-reading.json").write_text(json.dumps({"level": lv, "lessons": reading}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(lv, len(lessons), "lessons +", len(reading), "readings")
