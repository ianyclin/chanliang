import os, json, re, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diff import rank
E = {e['w']: e for e in json.load(open('idioms/data.json'))['entries']}
A = dict(json.load(open('idioms/data.json'))['alias'])
def cat(w):
    e = E.get(w) or E.get(A.get(w, ''))
    if not e: return '', ''
    u = e.get('用') or []
    t = ' '.join(x.get('類', '') for x in u[:1])
    return t, ' '.join(x.get('義', '') for x in u[:1]) + e.get('釋', '')[:40]
# 順序＝優先順序
TH = [
 ('成語故事', None),
 ('有數字的成語', None),
 ('動物', None),
 ('心情', '驚懼 恐慌 惱怒 激憤 憤怒 喜悅 歡樂 高興 悲痛 哀傷 悲傷 憂愁 憂慮 煩惱 煩悶 惶惶 不安 驚恐 驚訝 驚奇 得意 失望 感激 羞愧 慚愧 思念 懷念 心情 痛苦 快樂 激動 害怕 畏懼 緊張 擔心 滿足 陶醉 沮喪 灰心'),
 ('說話', '言語 說話 言談 言論 言辭 口才 亂說 謊 爭論 議論 談話 直言 說服 爭辯 文辭'),
 ('學習和本領', '學識 學問 讀書 學習 才識 才能 才華 本領 技藝 技術 能力 聰明 智慧 愚昧 無知 見識 文章 寫作 成章 經驗 教育 教導'),
 ('做事的方法', '方法 處事 行事 辦事 做事 計畫 計策 謀略 準備 防備 謹慎 仔細 嚴謹 敷衍 隨便 草率 失當 不當 應變 時機'),
 ('努力和堅持', '勤奮 苦幹 刻苦 堅定 堅持 努力 竭盡 奮發 勇往直前 不屈 放棄 半途 意志 專心 用功 認真 志向'),
 ('好品格', '品德 高尚 寬厚 真誠 正直 誠信 誠實 謙虛 謙遜 公正 無私 廉潔 孝順 仁慈 忠誠 守信 勇敢 大方 慷慨 磊落'),
 ('壞品行', '狡猾 詭詐 欺瞞 矇騙 欺騙 傲慢 狂妄 蠻橫 胡為 罪惡 作惡 背信 忘義 表裡不一 諂媚 討好 依勢 自私 貪婪 吝嗇 卑鄙 陰險 虛偽 懶惰 驕傲 自大'),
 ('朋友和人情', '相待 契合 友情 交情 友誼 朋友 人情 和睦 團結 合作 婚姻 親人 家庭 親情 怨恨 相仇 夫妻 感情 相處 人際'),
 ('景色和樣子', '景致 景色 景象 美好 美麗 容貌 樣子 外表 熱鬧 繁華 荒涼 景物 風景 形貌 姿態 神態 情景'),
 ('危險和困難', '危急 緊迫 困難 困境 危險 處境 艱難 毫無辦法 窘迫 危機 災難'),
 ('成功和失敗', '成功 失敗 成效 勝利 超群 卓異 出眾 自取其禍 成就 優秀 落敗 傑出'),
 ('時間和變化', '時間 時光 迅速 快速 變化 改變 長久 短暫 歲月 時機'),
 ('多少和程度', '數量 繁多 稀少 程度 相等 極為 非常 容易 很多 很少 相當'),
]
NUM = set('一二三四五六七八九十百千萬兩')
ANI = set('龍虎牛馬羊雞犬狗豬兔鼠蛇猴魚鳥雀鴉鵝鴨鶴燕鷹蛙蟲蝶蜂蟻狼狐熊象鹿豹獅驢駱蛟鳳麟鯉龜蟬螳鷸蚌貓蝦蟹鴻雁鵬驥犢羔豺貂鼠')
def theme(w):
    if w in rank.STORY: return '成語故事'
    if sum(c in NUM for c in w) >= 1 and any(c in NUM for c in w[:1] + w[2:3]): return '有數字的成語'
    if any(c in ANI for c in w): return '動物'
    t, y = cat(w)
    for name, kw in TH[3:]:
        if t and any(k in t for k in kw.split()): return name
    return '綜合'
if __name__ == '__main__':
    C = collections.Counter(theme(w) for w in rank.rest)
    print(C.most_common())
    for name in [n for n, _ in TH] + ['綜合']:
        print(name, ' '.join([w for w in rank.rest if theme(w) == name][:25]))
