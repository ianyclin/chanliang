import openpyxl, pickle, os, json
S = os.path.dirname(os.path.abspath(__file__)) + '/../'
pk = S + 'poly/dict.pkl'
if not os.path.exists(pk):
    wb = openpyxl.load_workbook(S + 'moe/concised/dict_concised_2014_20260929.xlsx', read_only=True); ws = wb.active
    rows = ws.iter_rows(values_only=True); head = next(rows); CH = {}; W = {}
    for r in rows:
        d = dict(zip(head, r)); n = (d['字詞名'] or '').strip(); z = (d['注音一式'] or '').strip()
        if not n or not z: continue
        z = z.split('（變）')[0].replace('（讀音）', '').replace('（語音）', '').strip()
        if len(n) == 1: CH.setdefault(n, []).append((str(d['多音排序'] or '0'), z))
        else: W.setdefault(n, set()).add(z)
    CH = {c: [z for o, z in sorted(v)] for c, v in CH.items()}
    pickle.dump((CH, W), open(pk, 'wb'))
CH, W = pickle.load(open(pk, 'rb'))
