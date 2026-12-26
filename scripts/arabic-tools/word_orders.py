"""Other correct answers for a sentence-building exercise.
Only two safe rules: a closing/opening time phrase may move to the other end of a
simple one-clause sentence, and an opening "I" may be left out before an I-verb."""
import re
MARKS = re.compile('[\u064b-\u0652\u0670]')
def bare(w): return re.sub('[^\u0621-\u064a ]', '', MARKS.sub('', w)).strip()
# exact vowelled forms: only the adverbial (accusative) shape is free to move
def clean(w): return re.sub('[.،؟!]', '', w)
ONE = {'غَدًا', 'أَمْسِ', 'الْآنَ', 'الْيَوْمَ', 'مَسَاءً', 'صَبَاحًا', 'أَحْيَانًا', 'دَائِمًا', 'عَادَةً', 'اللَّيْلَةَ'}
FRONT = {'غَدًا', 'أَمْسِ', 'الْآنَ', 'أَحْيَانًا'}  # may also move from the front to the end
UNIT = {'يوم', 'صباح', 'مساء', 'أسبوع', 'شهر', 'سنة', 'عام', 'ليلة', 'جمعة', 'سبت', 'أحد', 'صيف', 'شتاء'}
SEASON = {'الصيف', 'الشتاء', 'الربيع', 'الخريف', 'الصباح', 'المساء', 'الليل'}
STOP = {'أن', 'أنه', 'أنها', 'لكن', 'لكنني', 'لكنه', 'لكنها', 'ثم', 'لأن', 'لأنني', 'لأنه', 'لأنها', 'الذي', 'التي', 'الذين', 'إذا', 'لو', 'عندما', 'بينما', 'إن', 'حيث',
        'هل', 'ماذا', 'متى', 'أين', 'كيف', 'لماذا', 'من', 'ما', 'لا', 'كم', 'أو', 'أم', 'ليس', 'ليست', 'حتى', 'لكي', 'كي', 'قبل', 'بعد', 'منذ', 'إلا', 'قد', 'كما', 'لن', 'لم'}
def phrase(ws, end):
    """length of the movable time phrase at this end, or 0"""
    c = [clean(w) for w in ws]; b = [bare(w) for w in ws]
    if len(c) < 3: return 0
    if end and c[-2] in ('غَدًا', 'أَمْسِ') and c[-1] in ('مَسَاءً', 'صَبَاحًا'): return 2
    i, j = (-2, -1) if end else (0, 1)
    if (c[i] == 'كُلَّ' and b[j] in UNIT) or (c[i] == 'فِي' and b[j] in SEASON): return 2
    if not end: return 1 if c[0] in FRONT and not (c[1] in ('مَسَاءً', 'صَبَاحًا')) else 0
    if c[-1] not in ONE or b[-2] in ('ليلة', 'صباح', 'مساء', 'طوال') or any(x == 'الساعة' for x in b[-4:]): return 0
    return 1
def alts(answer, question=False):
    b = [bare(w) for w in answer]; out = []
    simple = not question and not any(re.search('[،؟!]', w) for w in answer) and not any(x in STOP - {'من'} or re.match('^(و|ف).{4,}', x) and i for i, x in enumerate(b))
    # imperatives and vocatives keep their order
    if simple and 'يا' not in b and not answer[0].startswith(('اِ', 'اُ')):
        k = phrase(answer, True)
        if k and len(b) - k >= 2 and not phrase(answer, False): out.append(answer[-k:] + answer[:-k])
        k = phrase(answer, False)
        if k and len(b) - k >= 2 and not phrase(answer, True): out.append(answer[k:] + answer[:k])
    if b[0] == 'أنا' and len(b) > 2 and re.match('^(أَ|أُ|سَأَ|سَأُ)', answer[1]) and re.search('[ُي]$', answer[1]) and len(b[1]) >= 4 \
       and not re.search('[ٌ]', answer[1]):
        out.append(answer[1:]); out += [a[:0] + [w for w in a if bare(w) != 'أنا'] for a in list(out) if bare(a[0]) != bare(answer[1])]
    seen = {tuple(answer)}; res = []
    for a in out:
        if tuple(a) not in seen: seen.add(tuple(a)); res.append(a)
    return res
