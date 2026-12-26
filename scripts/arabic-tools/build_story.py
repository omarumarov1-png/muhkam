#!/usr/bin/env python3
"""Compile the written story units (data/arabic-src/story/*.txt) into lessons.
Unit = new words -> scene -> pattern -> build it -> checkpoint (with sentences from earlier units).

Lines:  # id | title | native      G title | pattern   E explanation   F fact
        W ar | en    D speaker | ar | en    P ar | en    Q question | right | wrong | wrong
"""
import glob, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from word_orders import alts, bare
ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
PRON = {'أنا', 'أنت', 'هو', 'هي', 'نحن', 'هم', 'يا', 'جدا', 'أيضا', 'طبعا', 'نعم'}

def parse(level):
    units = []
    for f in sorted(glob.glob(f'{ROOT}/data/arabic-src/story/{level}-part*.txt')):
        for n, line in enumerate(open(f, encoding='utf-8'), 1):
            line = line.rstrip('\n')
            if not line.strip(): continue
            tag, rest = line[0], [x.strip() for x in line[1:].strip().split(' | ')]
            need = {'#': 3, 'G': 2, 'E': 1, 'F': 1, 'W': 2, 'D': 3, 'P': 2, 'Q': 4}[tag]
            if len(rest) != need: sys.exit(f'{f}:{n}: {tag} needs {need} parts, has {len(rest)}')
            if tag == '#': units.append(dict(id=rest[0], title=rest[1], native=rest[2], W=[], D=[], P=[], Q=[]))
            elif tag in 'WDPQ': units[-1][tag].append(rest)
            else: units[-1][tag] = rest
    return units

def tiles(s): return [w for w in re.sub('[.،؟?!:؛…«»"]', ' ', s).split()]
def tail(en): return re.search(r'\((to )?an? (wo)?man\)$', en)

def build(level, number=0):
    units = parse(level); lessons = []; meta = {}; topics = {}; pool = []; R = random.Random(7)
    allw = [w for u in units for w in u['W']]
    def options(right, wrong, k=3):
        w = [x for x in dict.fromkeys(wrong) if x != right]
        if len(w) < k: sys.exit(f'too few options for {right}')
        o = [right] + R.sample(w[:8], k); R.shuffle(o); return o, o.index(right)
    def mc(ar, en, wrong): o, i = options(en, wrong); return dict(type='multiple-choice', direction='ar-en', prompt=ar, options=o, answerIndex=i)
    def rev(ar, en, wrong): o, i = options(ar, wrong); return dict(type='multiple-choice', direction='en-ar', prompt=en, options=o, answerIndex=i)
    def lis(ar, en, wrong): o, i = options(en, wrong); return dict(type='listening', native=ar, options=o, answerIndex=i)
    def tap(ar): return dict(type='listening-tap', native=ar, answer=[w for w in ar.split() if bare(w)])
    def bank(ar, en, others):
        a = tiles(ar); have = {bare(w) for w in a}; d = []
        for w in R.sample(others, len(others)):
            if bare(w) not in have | PRON and len(bare(w)) > 1: d.append(w); have.add(bare(w))
            if len(d) == (1 if len(a) < 4 else 2): break
        b = a + d; R.shuffle(b); e = dict(type='word-bank', direction='en-ar', prompt=en, bank=b, answer=a)
        x = alts(a, bool(re.search('[؟،!]', ar)) or '. ' in ar)
        if x: e['alts'] = x
        return e
    def match(ps): return dict(type='matching', pairs=[dict(native=a, en=e) for a, e in ps])
    for ui, u in enumerate(units):
        uid = u['id']; W, P = u['W'], u['P']; D = [(a, e) for _, a, e in u['D']]; S = P + D
        long = [s for s in D if len(tiles(s[0])) >= 3]
        def add(sfx, kind, title, native, desc, ex, **kw):
            nonlocal number
            number += 1; lessons.append(dict(id=f'ar-{uid}-{sfx}', number=number, title=title, titleNative=native, description=desc, unit=uid, kind=kind, exercises=ex, **kw))
        wen = [e for _, e in W] ; war = [a for a, _ in W]; pen = [e for _, e in P]; par = [a for a, _ in P]; sen = [e for _, e in S]
        near = lambda x, L: L[L.index(x) + 1:] + L[:L.index(x)]
        ex = []
        for half in (W[:4], W[4:]):
            ex += [mc(a, e, near(e, wen)) for a, e in half] + [match(half)] + [lis(a, e, near(e, wen)) for a, e in half]
        ex += [rev(a, e, near(a, war)) for a, e in W[::2]]
        add('words', 'words', 'New words', 'كَلِمَاتٌ جَدِيدَةٌ', f'Eight words you need for “{u["title"]}”.', ex)
        ex = [dict(type='comprehension', question=q, **dict(zip(('options', 'answerIndex'), options(r, [w1, w2], 2)))) for q, r, w1, w2 in u['Q']]
        ex += [lis(a, e, near(e, [x for _, x in D])) for a, e in D[:4]] + [match(sorted(D, key=lambda s: len(s[0]))[:4])]
        add('scene', 'scene', 'The Blue Key ' + str(ui + 1), u['native'], 'Listen to the scene first, then answer.', ex,
            readingPassage=dict(context='', paragraphs=[dict(sp=s, native=a, en=e) for s, a, e in u['D']]))
        t = f'{level}-story-{ui + 1}'; topics[t] = dict(title=u['G'][0], pattern=u['G'][1], explanation=u['E'][0], fact=u['F'][0], dialogue=[dict(sp=s, native=a, en=e) for s, a, e in u['D'][:4]])
        ex = []
        for i, (a, e) in enumerate(P): ex += [mc(a, e, near(e, pen)), rev(a, e, near(a, par)) if i % 2 else lis(a, e, near(e, pen))]
        add('pattern', 'pattern', u['G'][0], '', u['G'][1], ex + [match(P[:4])], topicId=t)
        words = [w for a, _ in S for w in tiles(a)]
        ex = [bank(a, e, words) for a, e in P] + [bank(a, e, words) for a, e in long[:4]] + [tap(a) for a, _ in P[1:4]]
        add('build', 'build', 'Say it yourself', 'قُلْهَا بِنَفْسِكَ', 'Build the sentences. Extra words are there to make you think.', ex)
        old = R.sample(pool, min(5, len(pool))); ex = []
        for i, (a, e) in enumerate(P[::2] + long[-3:] + old): ex.append([lambda: lis(a, e, near(e, sen) if e in sen else sen), lambda: bank(a, e, words), lambda: mc(a, e, near(e, sen) if e in sen else sen)][i % 3]())
        ow = R.sample([w for w in allw[:ui * 8]], 4) if ui else W[1:5]
        ex += [match(ow)] if len({e for _, e in ow}) == 4 else []
        add('check', 'checkpoint', 'Checkpoint', 'مُرَاجَعَة', 'This unit, mixed with sentences from earlier units.', ex)
        pool += [s for s in S if len(tiles(s[0])) >= 2]
        meta[uid] = dict(title=u['title'], native=u['native'], pattern=[u['G'][0]])
    return lessons, meta, topics

def texts(level):
    """every text to record: whole sentences and words"""
    out = []
    for u in parse(level): out += [a for a, _ in u['W']] + [a for _, a, _ in u['D']] + [a for a, _ in u['P']]
    return list(dict.fromkeys(out))

if __name__ == '__main__':
    from collections import Counter
    for lv in sys.argv[1:] or ['a1']:
        L, m, t = build(lv); T = Counter(e['type'] for l in L for e in l['exercises'])
        print(lv, 'units', len(m), 'lessons', len(L), 'exercises', sum(T.values()), dict(T), 'texts', len(texts(lv)))
        for u in parse(lv):
            for k, n in (('W', 8), ('D', 6), ('P', 6), ('Q', 2)):
                if len(u[k]) != n: print('  count', u['id'], k, len(u[k]))
            g = [e for _, e in u['W']]
            if len(set(g)) < len(g): print('  repeated gloss', u['id'])
        # letters without a vowel (long vowels, al-, sun letters and final pausal letters excepted)
        for s in texts(lv):
            for w in s.split():
                w = re.sub('[.،؟!:«»…]', '', w)
                if len(bare(w)) > 2 and len(re.findall('[\u064b-\u0652]', w)) < len(bare(w)) / 3: print('  few vowels:', w, '|', s)
        for l in L:
            for e in l['exercises']:
                if e.get('alts'): print('  alt', ' '.join(e['answer']), '=>', [' '.join(a) for a in e['alts']])
