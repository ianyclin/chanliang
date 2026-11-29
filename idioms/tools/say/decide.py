import pickle, re, collections, json
import scan_texts as T, load
from rules import R
occ = pickle.load(open('occ.pkl', 'rb'))
out = []
for o in occ:
    w, pi, i, c, rd, how = o
    if c not in R: continue
    t = T.texts(w)[pi]; DEF, rules = R[c]
    if rd is None:
        rd = DEF; how = 'default'
        for pre, post, r in rules:
            if re.search('(' + pre + ')$', t[:i]) and re.match(post, t[i + 1:]):
                rd = r; how = 'rule'; break
    out.append((w, pi, i, c, rd, how))
pickle.dump(out, open('final.pkl', 'wb'))
need = [x for x in out if x[4] != R[x[3]][0]]
print(len(out), 'need substitute', len(need), collections.Counter(x[5].split(':')[0] for x in need))
print(collections.Counter((x[3], x[4]) for x in need).most_common())

TTSDEF = {'將': 'ㄐㄧㄤ'}
def tdef(c): return TTSDEF.get(c) or (R[c][0] if c in R else load.CH[c][0])
# 成語本身的每個破音字也算（不只 R 裡的字）
final = []
for o in occ:
    w, pi, i, c, rd, how = o
    if how == 'idiom' and c not in R: final.append(o)
final += out
sub = [x for x in final if x[5] in ('rule', 'idiom') and x[4] != tdef(x[3])]
print('to substitute', len(sub), collections.Counter(x[5] for x in sub))
pairs = collections.Counter((x[3], x[4]) for x in sub)
# 候選替身：單一讀音、同音
freq = collections.Counter()
for line in open('../freq/jieba-0.42.1/jieba/dict.txt', encoding='utf-8'):
    p = line.split()
    for ch in p[0]: freq[ch] += int(p[1])
by = collections.defaultdict(list)
for ch, rs in load.CH.items():
    if len(set(rs)) == 1: by[rs[0]].append(ch)
cand = {}
for (c, r), n in pairs.most_common():
    cs = sorted(by.get(r, []), key=lambda x: -freq[x])[:6]
    cand[(c, r)] = cs
    print(c, r, n, ' '.join(cs))
pickle.dump((sub, cand), open('sub.pkl', 'wb'))
