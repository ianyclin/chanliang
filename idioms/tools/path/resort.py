import os, sys, csv, collections, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diff import rank, diff, levels
from theme import theme
rows = list(csv.DictReader(open('data/成語路線.csv', encoding='utf-8-sig')))
head = [r for r in rows if int(r['週']) <= 12]
D = {w: diff(w) for w in rank.rest}
TH = {w: theme(w) for w in rank.rest}
items = sorted(rank.rest, key=lambda w: D[w])
BAND = 70
weeks = []  # (theme, [words])
carry = []  # (word, age)
for b in range(0, len(items), BAND):
    last = b + BAND >= len(items)
    pool = [(w, 0) for w in items[b:b + BAND]] + carry
    carry = []
    g = collections.defaultdict(list)
    for w, a in pool: g[TH[w]].append((w, a))
    bw, rest = [], []
    for t, lst in g.items():
        lst.sort(key=lambda x: D[x[0]])
        if t == '綜合':
            rest += lst; continue
        k = len(lst) // 7 * 7
        for i in range(0, k, 7): bw.append((t, [x[0] for x in lst[i:i + 7]]))
        for w, a in lst[k:]:
            if a == 0 and not last: carry.append((w, 1))
            else: rest.append((w, a))
    rest.sort(key=lambda x: D[x[0]])
    k = len(rest) if last else len(rest) // 7 * 7
    for i in range(0, k, 7): bw.append(('綜合', [x[0] for x in rest[i:i + 7]]))
    carry += [(w, 1) for w, _ in rest[k:]]
    bw.sort(key=lambda x: st.mean(D[w] for w in x[1]))
    weeks += bw
assert sorted(w for _, ws in weeks for w in ws) == sorted(rank.rest), 'lost words'
NUMS = '一二三四五六七八九十'
def cn(n):
    if n <= 10: return NUMS[n - 1]
    if n < 20: return '十' + NUMS[n - 11]
    if n < 100: return NUMS[n // 10 - 1] + '十' + (NUMS[n % 10 - 1] if n % 10 else '')
    return NUMS[n // 100 - 1] + '百' + ('' if n % 100 == 0 else ('零' + NUMS[n % 100 - 1] if n % 100 < 10 else ('一' + cn(n % 100) if n % 100 < 20 else cn(n % 100))))
cnt = collections.Counter(r['主題'].split('（')[0] for r in head if True)
cnt = collections.Counter({t.split('（')[0]: 0 for t in {r['主題'] for r in head}})
for t in {r['主題'] for r in head}: cnt[t.split('（')[0]] += 1
out = [dict(週=r['週'], 主題=r['主題'], 成語=r['成語']) for r in head]
info = []
for i, (t, ws) in enumerate(weeks):
    n = 13 + i
    cnt[t] += 1
    name = '' if t == '綜合' else f'{t}（{cn(cnt[t])}）'
    for w in ws: out.append(dict(週=str(n), 主題=name, 成語=w))
    info.append((n, name, ws, max(levels(w)[0] for w in ws), sorted(levels(w)[0] for w in ws)[len(ws)//2]))
if __name__ == '__main__':
    with open(sys.argv[1], 'w', encoding='utf-8', newline='', ) as f:
        wr = csv.DictWriter(f, fieldnames=['週', '主題', '成語'], lineterminator='\n'); wr.writeheader(); wr.writerows(out)
    for n, name, ws, mx, md in info:
        if n < 40 or n % 10 == 0 or n > 245: print(n, name, mx, md, ' '.join(ws))
    # 各學期：該週 7 個成語的中位「最難字」≤ 該學期
    S = ['一上', '一下', '二上', '二下', '三上', '三下', '四上', '四下', '五上', '五下', '六上', '六下', '國中以上']
    for lv in range(1, 14):
        ws_ = [n for n, _, _, _, md in info if md <= lv]
        print(S[lv - 1], '最後一週', max(ws_) if ws_ else '-', '週數', len(ws_))
