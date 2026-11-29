# 第 13 週以後的學習路線排序（由易到難）。需要 pip install opencc-python-reimplemented，和 jieba 0.42.1 的 dict.txt（放在這支程式旁邊的 jieba-0.42.1/jieba/dict.txt）。
import csv, json, math, os, opencc, statistics as st
cc = opencc.OpenCC('t2s')
F = {}
for l in open(os.path.dirname(__file__) + '/jieba-0.42.1/jieba/dict.txt', encoding='utf-8'):
    a = l.split(); F[a[0]] = int(a[1])
rows = list(csv.DictReader(open('data/成語路線.csv', encoding='utf-8-sig')))
ws = [r['成語'] for r in rows]
first = [r['成語'] for r in rows if int(r['週']) <= 12]
rest = [w for w in ws if w not in first]
book = {}
for r in csv.DictReader(open('data/成語課本.csv', encoding='utf-8-sig')):
    w = r.get('成語典主條') or r['語詞']; g = int(r['冊別'][0]); book[w] = min(book.get(w, 9), g)
drawn = {f[:-5] for f in os.listdir('idioms/comics') if f.endswith('.webp')}
def score(w):
    s = cc.convert(w)
    wf = math.log10(F.get(s, 0) + 2)
    cf = min(math.log10(F.get(c, 0) + 10) for c in s)
    sc = wf + 0.5 * (cf - 4) - 0.15 * max(0, len(w) - 4)
    if w in book: sc += 1.2 - 0.12 * book[w]
    return sc
S = {w: score(w) for w in rest}
order = sorted(rest, key=lambda w: -S[w])
med = st.median(S.values())
if __name__ == '__main__':
    print('median', round(med, 2))
    for i in range(0, 300, 7): print(i // 7 + 13, ' '.join(order[i:i + 7]))
    print('...tail', ' '.join(order[-30:]))
    print('drawn ranks', sorted(order.index(w) for w in rest if w in drawn))

# ---- 第二版：小朋友熟悉的故事加分、大人味的扣分、疊字好懂加分 ----
STORY = set('''坐井觀天 班門弄斧 指鹿為馬 盲人摸象 精衛填海 三顧茅廬 草木皆兵 紙上談兵 南轅北轍 囫圇吞棗 青出於藍 樂不思蜀 黔驢技窮 毛遂自薦 退避三舍 百步穿楊 愚公移山 鷸蚌相爭 臥薪嘗膽 三人成虎 完璧歸趙 一箭雙鵰 夸父追日 女媧補天 程門立雪 鑿壁偷光 囊螢映雪 望洋興嘆 杯水車薪 唇亡齒寒 一鳴驚人 圍魏救趙 破鏡重圓 江郎才盡 入木三分 洛陽紙貴 名落孫山 東山再起 一字千金 投筆從戎 背水一戰 守口如瓶 曾參殺人 莊周夢蝶 庖丁解牛 朝秦暮楚 削足適履 鄭人買履 雞鳴狗盜 狡兔三窟 一葉障目 黃粱一夢 南柯一夢 夜郎自大 抱薪救火 釜底抽薪 唇槍舌劍 開天闢地 天衣無縫 天花亂墜 世外桃源 鐵杵磨針 望穿秋水 臨渴掘井 打草驚蛇 調虎離山 聲東擊西 一飯千金 金蟬脫殼 懸梁刺股 韋編三絕 手不釋卷 走馬看花 管中窺豹 狗尾續貂 魚目混珠 鵬程萬里 一日千里 呆若木雞 對症下藥 諱疾忌醫 道聽塗說 三令五申 千鈞一髮 百聞不如一見 百發百中 孔融讓梨 七步成詩 聞雞起舞 一諾千金 大公無私 舉案齊眉 指桑罵槐 驚天動地 如虎添翼 龍飛鳳舞 對答如流 亡羊補牢 千里送鵝毛 一毛不拔 半途而廢 鐵面無私 杞人憂天 唇齒相依 投桃報李 退避三舍 塞翁失馬 揚湯止沸 葉落歸根 草船借箭 三過家門而不入 不入虎穴，焉得虎子 近朱者赤，近墨者黑 螳臂當車 割雞焉用牛刀 依樣畫葫蘆'''.split())
ADULT = {'撥亂反正': 1, '責無旁貸': .5, '同歸於盡': 1, '新陳代謝': .5, '全軍覆沒': .5, '不共戴天': 1, '花天酒地': 1.5, '大逆不道': 1, '傷天害理': .5,
 '歌功頌德': 1, '孤注一擲': .5, '倒行逆施': 1, '三教九流': 1, '權宜之計': .5, '門當戶對': 1, '先發制人': .5, '東道主': .5, '中流砥柱': .5,
 '深惡痛絕': .5, '不置可否': .5, '出生入死': .5, '光天化日': .5, '流離失所': .5, '安身立命': 1, '衣冠禽獸': 1.5, '實事求是': .3,
 '如花似玉': .5, '肆無忌憚': .3, '作姦犯科': 1.5, '恬不知恥': .5, '同室操戈': 1, '風燭殘年': .5, '兵荒馬亂': .3, '天經地義': .3, '大聲疾呼': .3}
BAD = set('殺死屍姦淫妓娼嫖賭毒刑戮誅斬弒葬喪奸')
def score2(w):
    sc = score(w)
    if w in STORY: sc += 1.2
    sc -= ADULT.get(w, 0)
    if any(c in BAD for c in w): sc -= 0.8
    c = list(w)
    if len(c) == 4 and (c[0] == c[2] or c[1] == c[3] or c[0] == c[1] or c[2] == c[3]): sc += 0.3
    return sc
order2 = sorted(rest, key=lambda w: -score2(w))
if __name__ == '__main__':
    print('==== v2')
    for i in range(0, 350, 7): print(i // 7 + 13, ' '.join(order2[i:i + 7]))
    print('story missing', [w for w in STORY if w not in ws])
