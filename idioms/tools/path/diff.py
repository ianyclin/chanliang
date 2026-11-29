import sys, os, json, re, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rank  # cwd must be repo
LV = {}
for l in open(HERE + '/字_學期.txt'):
    g, c = l.rstrip('\n').split('\t')
    for ch in c: LV[ch] = int(g)
for l in open(HERE + '/字_年級上.txt'):
    g, c = l.rstrip('\n').split('\t')
    for ch in c: LV[ch] = min(LV.get(ch, 99), (int(g) - 1) * 2 + 1)
def levels(w):
    return sorted((LV.get(c, 13) for c in w if '一' <= c <= '鿿'), reverse=True)
def diff(w):
    L = levels(w)
    hard = L[0]; sec = L[1] if len(L) > 1 else L[0]
    # 熟悉的故事（rank.STORY）是聽故事、看漫畫學的，不用會寫那些字：往前移約 50 週（Ian 2026-11-29 同意）
    return hard + 0.35 * sec - 0.9 * rank.score2(w) - (4 if w in rank.STORY else 0)
if __name__ == '__main__':
    S = [rank.score2(w) for w in rank.rest]
    print('score2 median', st.median(S), min(S), max(S))
    H = [levels(w)[0] for w in rank.rest]
    import collections; print(sorted(collections.Counter(H).items()))
