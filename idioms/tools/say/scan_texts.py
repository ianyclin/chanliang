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
