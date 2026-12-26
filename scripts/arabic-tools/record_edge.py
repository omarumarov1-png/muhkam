#!/usr/bin/env python3
"""Fast recording of story texts with edge-tts (fixed voices). Only adds files. usage: record_edge.py LEVEL..."""
import asyncio, hashlib, json, os, sys
import edge_tts
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from build_story import parse
A = H + '/../../data/audio-arabic/'; SIDE = A + 'manifest-edge.json'
MEN = {'طَارِقٌ', 'كَرِيمٌ', 'الدُّكْتُورُ حَدَّادٌ', 'جَامِعُ التُّحَفِ', 'الْمُحَقِّقُ', 'الْمُدِيرُ', 'أَبُو نَبِيلٍ', 'الْحَارِسُ', 'الْعَجُوزُ', 'سَامِي'}
F, M = 'ar-SA-ZariyahNeural', 'ar-SA-HamedNeural'
old = json.load(open(A + 'manifest.json')); done = json.load(open(SIDE)) if os.path.exists(SIDE) else {}; job = {}
for lv in sys.argv[1:]:
    for u in parse(lv):
        for s, a, _ in u['D']: job.setdefault(a, M if s in MEN else F)
        for i, (a, _) in enumerate(u['W'] + u['P']): job.setdefault(a, M if i % 2 else F)
job = {t: v for t, v in job.items() if t not in old and t not in done}
async def main():
    q = asyncio.Semaphore(3); bad = []
    async def one(t, v):
        f = f"ar_{hashlib.sha1(t.encode()).hexdigest()[:16]}.mp3"
        if os.path.exists(A + f): return bad.append(('exists', t))
        async with q:
            for k in range(4):
                try: await asyncio.wait_for(edge_tts.Communicate(t, v, rate='-8%').save(A + f), 10); done[t] = dict(file=f, voice=v); return
                except Exception as e:
                    if os.path.exists(A + f): os.remove(A + f)
                    await asyncio.sleep(1 + k)
            bad.append(('failed', t))
    print('to record', len(job)); L = list(job.items())
    for i in range(0, len(L), 30):
        await asyncio.gather(*[one(*x) for x in L[i:i + 30]]); json.dump(done, open(SIDE, 'w'), ensure_ascii=False, indent=0); print(i + 30, 'bad', len(bad), flush=True)
    print('FINISHED', len(done), bad[:5])
asyncio.run(main())
