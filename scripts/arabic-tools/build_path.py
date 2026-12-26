#!/usr/bin/env python3
"""Turn the Arabic sentence bank into a unit path.

Unit  = grammar pattern + life topic(s) + story + checkpoint + optional extra practice.
Lesson = 6 sentences, picked because their words recur, ordered so each adds little new.
Every reused exercise carries `gid` (its original "lessonId:index"), so review
cards and mistakes saved before the change still point at the same exercise;
`from` lists the old lessons, so finished work can be carried over.

usage: build_path.py SOURCE.json OUT.json
"""
import json, math, re, sys
from collections import Counter, defaultdict

SRC, OUT = sys.argv[1:3]
MARKS = re.compile('[\u064b-\u0652\u0670]')
PER_LESSON = 6
# patterns / topics per unit, by level
SHAPE = {'a2': (1, None), 'b1': (2, None), 'b2': (2, None), 'c1': (2, None)}

data = json.load(open(SRC)); course = data['course']; topics = course['grammarTopics']

def key(s): return re.sub(r'\s+', ' ', MARKS.sub('', re.sub(r'[.,،؛:؟?!"«»]', '', s))).strip()
def stem(w):
    w = re.sub('[^\u0621-\u064a]', '', MARKS.sub('', w)); w = re.sub('[أإآ]', 'ا', w)
    if len(w) > 4: w = re.sub('^(وال|بال|فال|كال|لل|ال)', '', w)
    for s in ('هما', 'كما', 'هم', 'كم', 'نا', 'ها', 'ات', 'ون', 'ين', 'ان', 'ية', 'ه', 'ة', 'ي', 'ك'):
        if w.endswith(s) and len(w) - len(s) >= 3: return w[:-len(s)]
    return w
def stems(s): return {x for x in map(stem, s.split()) if x}
def base(t): return re.sub(r'\s*(\(Part \d+\)|·\s*[\d٠-٩]+)\s*$', '', t)

def pair(e):
    t = e['type']
    if t == 'multiple-choice':
        a = e['options'][e['answerIndex']]
        return (e['prompt'], a) if e['direction'] == 'ar-en' else (a, e['prompt'])
    if t == 'word-bank':
        a = ' '.join(e['answer'])
        return (a, e['prompt']) if e['direction'] == 'en-ar' else (e['prompt'], a)
    if t == 'listening': return e['native'], e['options'][e['answerIndex']]
    if t in ('listening-tap', 'fill-blank'): return e['native'], None
    return None

freq = Counter()
def themes_of(level):
    """[(title, topicId, is_pattern, sentences, matchings, lesson)] in course order, plus readings."""
    order, by, reads = [], {}, []
    for l in level['lessons']:
        if l.get('readingPassage'): reads.append(l); continue
        t = base(l['title'])
        if t not in by:
            by[t] = dict(title=t, native=base(l.get('titleNative') or ''), topic=l.get('topicId'), auto=l.get('topicAuto'),
                         desc=l.get('description', ''), sents={}, match=[]); order.append(by[t])
        th = by[t]
        for i, e in enumerate(l['exercises']):
            g = f"{l['id']}:{i}"; e = dict(e, gid=g)
            if e.get('retired'): continue
            if e['type'] == 'matching': th['match'].append((e, l['id'])); continue
            p = pair(e)
            if not p: th['match'].append((e, l['id'])); continue
            s = th['sents'].setdefault(key(p[0]), dict(ar=p[0], en=None, ex=[], src=set(), order=len(th['sents'])))
            if e['type'] in ('listening', 'listening-tap', 'fill-blank'): s['ar'] = p[0]
            s['en'] = s['en'] or p[1]; s['ex'].append(e); s['src'].add(l['id'])
        for s in th['sents'].values(): s['w'] = stems(s['ar'])
    return order, reads

levels = []
for L in course['levels']:
    th, rd = themes_of(L); levels.append((L, th, rd))
    for t in th:
        for s in t['sents'].values(): freq.update(s['w'])
    for r in rd:
        for w in set().union(*(stems(p['native']) for p in r['readingPassage']['paragraphs'])): freq[w] += 1

GENERIC = 'a2-present-verbs'
def is_pattern(th, i, first_topic):
    # In A2 the everyday themes were all tagged "present tense"; only the pronoun lessons really teach it.
    return bool(th['topic']) and not th['auto'] and not (th['topic'] == GENERIC and i >= first_topic)

seen = set()
def value(s):
    w = s['w']
    if not w: return -9
    once = sum(freq[x] <= 1 for x in w)
    n = len(s['ar'].split())
    return sum(math.log(freq[x]) for x in w) / len(w) - 0.9 * once - 0.06 * max(0, n - 8)
def choose(th, n):
    ss = sorted(th['sents'].values(), key=lambda s: (-value(s), s['order']))
    return ss[:n], ss[n:]
def arrange(ss):
    """Start with the least new words, then always take the sentence that adds the fewest."""
    left, out = list(ss), []
    while left:
        s = min(left, key=lambda s: (len(s['w'] - seen), len(s['ar']), s['order']))
        left.remove(s); out.append(s); seen.update(s['w'])
    return out

stats = defaultdict(list); newlevels = []; units_meta = {}
RANK = {'multiple-choice': 0, 'listening': 1, 'fill-blank': 2, 'word-bank': 3, 'listening-tap': 4}
def exercises(ss): return [e for s in ss for e in sorted(s['ex'], key=lambda e: RANK.get(e['type'], 9))]
def matching(ss):
    p = [s for s in sorted(ss, key=lambda s: len(s['ar'])) if s['en']][:4]
    return [{'type': 'matching', 'pairs': [{'native': s['ar'], 'en': s['en']} for s in p]}] if len({s['en'] for s in p}) == 4 else []

for L, th, reads in levels:
    lid = L['id']
    first_topic = next((i for i, t in enumerate(th) if lid == 'a2' and t['title'].startswith('Greetings')), 10**9)
    pats = [t for i, t in enumerate(th) if is_pattern(t, i, first_topic)]
    tops = [t for i, t in enumerate(th) if not is_pattern(t, i, first_topic)]
    # each pattern gives 1-2 lessons (6 core sentences each)
    plessons = []
    for p in pats:
        k = 2 if len(p['sents']) >= 18 else 1
        core, extra = choose(p, PER_LESSON * k)
        core.sort(key=lambda s: s['order'])
        for j in range(k): plessons.append(dict(th=p, core=core[j::k], extra=extra[j::k], match=p['match'][j::k]))
    per = SHAPE[lid][0]
    groups = [plessons[i:i + per] for i in range(0, len(plessons), per)]
    if len(groups) > 1 and len(groups[-1]) < per: tail = groups.pop(); groups[-1] += tail
    n = len(groups); share = [[] for _ in range(n)]
    for i, t in enumerate(tops): share[i * n // max(1, len(tops)) if len(tops) >= n else round(i * n / len(tops))].append(t)
    uw = [set().union(*(s['w'] for g in groups[i] for s in g['core']), *(s['w'] for t in share[i] for s in t['sents'].values())) for i in range(n)]
    # stories go to the unit whose words they reuse most (keeping easy stories early)
    story = [[] for _ in range(n)]; cap = math.ceil(len(reads) / n)
    for ri, r in enumerate(reads):
        w = set().union(*(stems(p['native']) for p in r['readingPassage']['paragraphs']))
        home = ri * n / len(reads)
        best = max((i for i in range(n) if len(story[i]) < cap), key=lambda i: sum(1 / math.log(2 + freq[x]) for x in w & uw[i]) - 0.06 * abs(i - home))
        story[best].append(r)
    lessons = []; past = []; num = 0
    for ui in range(n):
        uid = f'{lid}-u{ui + 1}'; mine = []; body = []; extra = []; match = []
        def add(suffix, kind, title, native, desc, ex, src, **kw):
            global num
            num += 1
            les = dict(id=f'ar-{uid}-{suffix}', number=num, title=title, titleNative=native, description=desc, unit=uid, kind=kind, exercises=ex)
            les['from'] = sorted(src); les.update({k: v for k, v in kw.items() if v}); lessons.append(les); return les
        for gi, g in enumerate(groups[ui]):
            before = set(seen); ss = arrange(g['core']); mine += ss; extra += g['extra']; match += g['match']
            stats[lid].append(len(set().union(*(s['w'] for s in ss)) - before))
            body.append(('p%d' % (gi + 1), 'pattern', g['th'], ss))
        for ti, t in enumerate(share[ui]):
            k = 2 if len(t['sents']) >= 18 else 1
            core, ex = choose(t, PER_LESSON * k); extra += ex; match += t['match']
            core = arrange(core)
            for j in range(k):
                ss = core[j * PER_LESSON:(j + 1) * PER_LESSON]; mine += ss
                body.append(('t%d%s' % (ti + 1, 'ab'[j] if k > 1 else ''), 'topic', t, ss))
        # pattern, topic, (story), pattern, topic ... : alternate instead of blocks
        P = [b for b in body if b[1] == 'pattern']; Q = [b for b in body if b[1] == 'topic']; mixed = []
        while P or Q:
            if P: mixed.append(P.pop(0))
            take = math.ceil(len(Q) / (len(P) + 1)); mixed += Q[:take]; Q = Q[take:]
        rs = story[ui]; slots = {max(1, round((k + 1) * len(mixed) / (len(rs)))) : [] for k in range(len(rs))}
        for k, r in enumerate(rs): slots[max(1, round((k + 1) * len(mixed) / len(rs)))].append(r)
        titles = Counter(b[2]['title'] for b in mixed); used = Counter()
        for bi, (sfx, kind, t, ss) in enumerate(mixed, 1):
            used[t['title']] += 1
            tt = t['title'] + (f" {used[t['title']]}" if titles[t['title']] > 1 else '')
            add(sfx, kind, tt, t['native'], t['desc'], exercises(ss) + matching(ss), set().union(*(s['src'] for s in ss)),
                topicId=t['topic'] if kind == 'pattern' or t['auto'] else None, topicAuto=kind == 'topic' and t['auto'])
            for r in slots.get(bi, []):
                num += 1
                for w in (stems(p['native']) for p in r['readingPassage']['paragraphs']): seen.update(w)
                lessons.append(dict(r, number=num, unit=uid, kind='story'))
        # checkpoint: 8 sentences of this unit + 4 from earlier units that share its words
        own = sorted(mine, key=lambda s: -value(s))[:8]
        words = set().union(*(s['w'] for s in mine)); old = sorted(past, key=lambda s: (s['cp'], -len(s['w'] & words)))[:4]
        cps = own + old; ex = []
        want = ['listening', 'word-bank', 'multiple-choice', 'listening-tap', 'fill-blank']
        for i, s in enumerate(cps):
            s['cp'] = s.get('cp', 0) + 1
            ex.append(dict(min(s['ex'], key=lambda e: (want.index(e['type']) - i) % 5)))
        add('check', 'checkpoint', 'Checkpoint', 'مُرَاجَعَة', 'Everything from this unit, mixed with sentences from earlier units.', ex, set().union(*(s['src'] for s in own)))
        if extra or match:
            add('more', 'extra', 'More practice', 'تَدْرِيبَاتٌ إِضَافِيَّة', 'Optional. A new short set each time you open it.',
                exercises(extra) + [m for m, _ in match], {x for s in extra for x in s['src']} | {l for _, l in match}, optional=True)
        for s in mine: s.setdefault('cp', 0); past.append(s)
        names = list(dict.fromkeys(t['title'] for t in share[ui])) or list(dict.fromkeys(g['th']['title'] for g in groups[ui]))
        nat = list(dict.fromkeys(t['native'] for t in share[ui] if t['native'])) or [groups[ui][0]['th']['native']]
        units_meta[uid] = dict(title=' · '.join(names[:2]), native=nat[0], pattern=list(dict.fromkeys(topics[g['th']['topic']]['title'] for g in groups[ui])))
    newlevels.append(dict(L, lessons=lessons))

out = {'course': dict(course, pathVersion=2, units=units_meta, levels=newlevels)}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)

# ---- checks
old = {f"{l['id']}:{i}": e for L in course['levels'] for l in L['lessons'] for i, e in enumerate(l['exercises']) if not e.get('retired')}
got = defaultdict(list)
for L in newlevels:
    for l in L['lessons']:
        for i, e in enumerate(l['exercises']): got[e.get('gid') or f"{l['id']}:{i}"].append(e)
print('old exercises', len(old), '| missing from the new path', sum(g not in got for g in old), '| changed', sum(any({k: v for k, v in x.items() if k != 'gid'} != old[g] for x in got[g]) for g in old if g in got))
ids = [l['id'] for L in newlevels for l in L['lessons']]; print('lesson ids unique', len(ids) == len(set(ids)))
for L in newlevels:
    k = Counter(l['kind'] for l in L['lessons']); u = {l['unit'] for l in L['lessons']}
    sizes = Counter(sum(l['unit'] == x for l in L['lessons']) for x in u)
    print(L['id'], 'units', len(u), dict(k), 'nodes per unit', dict(sorted(sizes.items())))
