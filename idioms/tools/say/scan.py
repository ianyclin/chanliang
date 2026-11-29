import json, re, collections, pickle
import load
CH, W = load.CH, load.W
R = '/home/user/chanliang/idioms/'
D = json.load(open(R + 'data.json')); K = json.load(open(R + 'kids.json')); TB = json.load(open(R + 'textbook.json'))
ZY = {e['w']: e['zy'] for e in D['entries']}
for w, t in TB.items():
    if w not in ZY: ZY[w] = t['zy']
    if w not in K: K[w] = {'話': t['話'], '故事': t['故事'], '例': t['例']}
def syl(z): return [s for s in z.split('（變）')[0].replace('　', ' ').split() if s and s != '，']
POLY = {c for c, v in CH.items() if len(set(v)) > 1} - {'一', '不'}
def texts(w):
    k = K[w]
    return [x.replace('「', '').replace('」', '').replace('『', '').replace('』', '') for x in [w, k['話'], *k.get('故事', []), *(k.get('例') or [])[:1]] if x]
occ = []  # (w, part, pos, char, reading or None, how)
for w in K:
    if w not in ZY: continue
    wz = syl(ZY[w])
    for pi, t in enumerate(texts(w)):
        fixed = {}
        if len(wz) == len(w):
            for m in re.finditer(re.escape(w), t):
                for j in range(len(w)): fixed[m.start() + j] = wz[j]
        for i, c in enumerate(t):
            if c not in POLY: continue
            if i in fixed: occ.append((w, pi, i, c, fixed[i], 'idiom')); continue
            best = None; cands = []
            for L in range(8, 1, -1):
                for s in range(max(0, i - L + 1), min(i, len(t) - L) + 1):
                    sub = t[s:s + L]
                    if sub in W:
                        rs = {syl(z)[i - s] for z in W[sub] if len(syl(z)) == L}
                        if rs: cands.append((L, sub, rs))
                if cands: break
            if not cands: occ.append((w, pi, i, c, None, 'none')); continue
            rs = set.union(*[x[2] for x in cands])
            if len(rs) == 1: occ.append((w, pi, i, c, rs.pop(), 'word:' + cands[0][1]))
            else: occ.append((w, pi, i, c, None, 'conflict:' + '/'.join(x[1] for x in cands)))
pickle.dump(occ, open('occ.pkl', 'wb'))
print('occurrences', len(occ))
st = collections.Counter(o[5].split(':')[0] for o in occ); print(st)
nondef = [o for o in occ if o[4] and o[4] != CH[o[3]][0]]
print('resolved non-default', len(nondef))
print(collections.Counter((o[3], o[4]) for o in nondef).most_common(60))
un = [o for o in occ if not o[4]]
print('unresolved by char', collections.Counter(o[3] for o in un).most_common(80))
