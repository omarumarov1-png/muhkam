import re,glob,os
S=os.path.dirname(os.path.abspath(__file__))+'/'
T=re.compile('[\u064b-\u0652\u0670]'); o={}; v={}
for l in open(S+'all.txt'):
    if '|' in l: n,t=l.rstrip('\n').split('|',1); o[int(n)]=t
bad=0; OK={450,769,1229,1240}
for f in sorted(glob.glob(S+'v*.txt')):
    for l in open(f):
        if '|' not in l: continue
        n,t=l.rstrip('\n').split('|',1); n=int(n); v[n]=t
        if T.sub('',t)!=T.sub('',o[n]).replace('بدلاً','بدلًا') and n not in OK: bad+=1; print('LETTERS',n,o[n],'=>',t)
        for w in re.findall('[\u0621-\u0652\u0670]+',t):
            # every consonant (not alef/waw/ya as long vowels, not final) needs a mark; words need a final mark
            for m in re.finditer('([\u0621-\u0626\u0628-\u063a\u0641-\u0648\u064a])(?![\u064b-\u0652\u0670])',w):
                ch=m.group(1); i=m.start()
                if ch=='\u0644' and i<=4 and '\u0651' in w[i+2:i+4]: continue
                if ch=='\u0644' and w[i+1:i+2]=='\u0644': continue
                if ch in '\u0648\u064a' and i: continue
                if ch in '\u0622': continue
                print('NOVOWEL',n,w,ch)
print('done',len(v),'of',len(o),'| letters changed:',bad,'| next missing:',next((i for i in sorted(o) if i not in v),None))
