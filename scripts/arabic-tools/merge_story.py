#!/usr/bin/env python3
"""Put the written story units into the course made by build_path.py.
A2: story unit + 4 chosen everyday topics + 2 readings; the rest is optional practice / reading library.
B2: a story unit opens every two or three topic units.   usage: merge_story.py IN.json OUT.json"""
import json, os, re, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_story import build
from word_orders import alts
d = json.load(open(sys.argv[1])); c = d['course']; LV = {l['id']: l for l in c['levels']}
A2 = ['At Home|Furniture & House Items|Renting an Apartment|Neighbors & Community', 'Phone Calls|At the Bank and Post Office|Emergencies|Lost and Found',
      'At the Café|Daily Routine|Describing Personality|Hobbies & Free Time', 'Making Plans|Telling Time|Transportation|At the Airport',
      'Directions|In the City|Public Transport Etiquette|Apologizing', 'Weather|Emotions & Feelings|At the Doctor|Health & Illness',
      'Shopping|Money & Prices|At the Market|Moving to a New City', 'Describing People: Physical|Clothes|Traffic Accidents|Family Members',
      'Jobs & Professions|Job Interviews|Talking About News|Discussing Books', 'Invitations|Congratulations|Holidays & Celebrations|Dreams & Goals']
def ids(): return Counter((e.get('gid') or f"{l['id']}:{i}") for L in c['levels'] for l in L['lessons'] for i, e in enumerate(l['exercises']))
before = ids(); units = {}
def story(lv):
    ls, meta, top = build(lv); c['grammarTopics'].update(top); by = {u: [l for l in ls if l['unit'] == u] for u in meta}; return by, meta
# ---- A2
by, meta = story('a2'); old = LV['a2']['lessons']; name = lambda l: re.sub(r'\s+\d+$', '', l['title'])
taken = set(); out = []; uids = list(by); reads = [l for l in old if l.get('readingPassage')]; lib = reads[2 * len(uids):]
size = -(-len(old) // len(uids)); extra = {u: [] for u in uids}
for i, u in enumerate(uids):
    mine = by[u][:4]
    for t in A2[i].split('|'):
        l = next((l for l in old if l['kind'] == 'topic' and name(l) == t and l['id'] not in taken), None)
        if not l: sys.exit(f'no topic lesson for {t}')
        taken.add(l['id']); mine.append(dict(l, unit=u))
    rs = [dict(r, unit=u) for r in reads[2 * i:2 * i + 2]]; taken |= {r['id'] for r in rs}
    mine[6:6] = rs[:1]; mine += rs[1:]; out += mine + by[u][4:]; units[u] = meta[u]
seen = set()
for l in out:
    seen |= {e.get('gid') or f"{l['id']}:{j}" for j, e in enumerate(l['exercises'])}
for n, l in enumerate(old):
    if l['id'] in taken or l.get('readingPassage'): continue
    for j, e in enumerate(l['exercises']):
        g = e.get('gid') or f"{l['id']}:{j}"
        if g not in seen: seen.add(g); extra[uids[min(n // size, len(uids) - 1)]].append(dict(e, gid=g))
for u in uids: out.append(dict(id=f'ar-{u}-more', title='More practice', titleNative='تَدْرِيبَاتٌ إِضَافِيَّة', description='Optional. A new short set each time you open it.', unit=u, kind='extra', optional=True, exercises=extra[u]))
if lib:
    units['a2-library'] = dict(title='Reading library', native='مَكْتَبَةُ الْقِرَاءَةِ', pattern=[]); out += [dict(l, unit='a2-library', free=True) for l in lib]
LV['a2']['lessons'] = out
# ---- B2
by, meta = story('b2'); old = LV['b2']['lessons']; order = list(dict.fromkeys(l['unit'] for l in old)); b2 = []; s = list(by); k = len(order) / len(s); at = {round(i * k): u for i, u in enumerate(s)}
b2units = {}
for i, u in enumerate(order):
    if i in at: b2 += by[at[i]]; b2units[at[i]] = meta[at[i]]
    b2 += [l for l in old if l['unit'] == u]; b2units[u] = c['units'][u]
LV['b2']['lessons'] = b2
rest = {u: m for u, m in c['units'].items() if not u.startswith(('a2-', 'b2-'))}
c['units'] = {**units, **{u: m for u, m in rest.items() if u[:2] == 'b1'}, **b2units, **{u: m for u, m in rest.items() if u[:2] == 'c1'}}
c['pathVersion'] = 3; na = 0
for L in c['levels']:
    for n, l in enumerate(L['lessons'], 1):
        l['number'] = n
        for e in l['exercises']:
            if e['type'] == 'word-bank' and e.get('direction') == 'en-ar' and 'alts' not in e:
                a = alts(e['answer'], '?' in e['prompt'])
                if a: e['alts'] = a; na += 1
json.dump(d, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
after = ids(); lost = [g for g in before if g not in after]
allid = [l['id'] for L in c['levels'] for l in L['lessons']]
print('exercises lost', len(lost), lost[:5], '| lesson ids unique', len(allid) == len(set(allid)), '| more word orders accepted in', na)
for L in c['levels']:
    r = [l for l in L['lessons'] if not l.get('optional')]; print(L['id'], 'steps', len(r), 'units', len({l['unit'] for l in r}), dict(Counter(l['kind'] for l in r)))
