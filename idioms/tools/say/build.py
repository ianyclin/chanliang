import pickle, json, collections, load
import scan_texts as T
sub, cand = pickle.load(open('sub.pkl', 'rb'))
PICK = dict(x.split(':') for x in '''長ㄓㄤˇ:掌 種ㄓㄨㄥˋ:眾 中ㄓㄨㄥˋ:眾 倒ㄉㄠˋ:到 傳ㄓㄨㄢˋ:撰 重ㄔㄨㄥˊ:崇 相ㄒㄧㄤˋ:向 教ㄐㄧㄠˋ:叫 當ㄉㄤˋ:蕩 好ㄏㄠˋ:耗 處ㄔㄨˇ:楚 轉ㄓㄨㄢˋ:撰 曾ㄗㄥ:增 差ㄔㄞ:拆 比ㄅㄧˋ:必 背ㄅㄟ:揹 少ㄕㄠˋ:紹 行ㄏㄤˊ:航 曲ㄑㄩ:屈 車ㄐㄩ:居 便ㄆㄧㄢˊ:駢 縫ㄈㄥˋ:鳳 見ㄒㄧㄢˋ:現 應ㄧㄥ:英 累ㄌㄟˇ:磊 答ㄉㄚ:搭 惡ㄨˋ:悟 樂ㄩㄝˋ:岳 勝ㄕㄥ:升 興ㄒㄧㄥˋ:幸 塞ㄙㄜˋ:瑟 量ㄌㄧㄤˋ:亮 調ㄉㄧㄠˋ:掉 露ㄌㄡˋ:漏 禁ㄐㄧㄣ:今 當ㄉㄤˇ:擋 參ㄕㄣ:深 藉ㄐㄧˊ:集 和ㄏㄜˋ:賀 為ㄨㄟˋ:位 數ㄕㄨˋ:述 食ㄙˋ:四 奄ㄧㄢ:淹 予ㄩˊ:余 看ㄎㄢ:刊 塞ㄙㄞˋ:賽 行ㄒㄧㄥˋ:幸 空ㄎㄨㄥˋ:控 分ㄈㄣˋ:份 差ㄘ:疵 著ㄓㄨㄛˊ:卓 放ㄈㄤˇ:仿 鮮ㄒㄧㄢˇ:顯 華ㄏㄨㄚ:花 盛ㄕㄥˋ:聖 文ㄨㄣˋ:問 省ㄒㄧㄥˇ:醒 載ㄗㄞˇ:宰 削ㄒㄩㄝˋ:穴 散ㄙㄢˇ:傘 葉ㄕㄜˋ:社 馮ㄆㄧㄥˊ:平 否ㄆㄧˇ:痞 喝ㄏㄜˋ:賀 蜚ㄈㄟ:非 蠡ㄌㄧˊ:黎 搶ㄑㄧㄤ:腔 舍ㄕㄜˇ:捨 委ㄨㄟ:威 蛇ㄧˊ:移 枕ㄓㄣˋ:鎮 臭ㄒㄧㄡˋ:嗅 艾ㄧˋ:益 從ㄘㄨㄥ:匆 暴ㄆㄨˋ:曝 衣ㄧˋ:益 燕ㄧㄢ:焉 結ㄐㄧㄝ:接 擔ㄉㄢˋ:但 冠ㄍㄨㄢˋ:貫 彈ㄉㄢˋ:蛋 漂ㄆㄧㄠˋ:票 長ㄓㄤˋ:丈 降ㄒㄧㄤˊ:祥 乾ㄑㄧㄢˊ:前'''.split())
# 替身兩關：辭典只有一個讀音、跟正確讀音相同
for k, v in PICK.items():
    c, r = k[0], k[1:]
    assert load.CH.get(v) and set(load.CH[v]) == {r}, (k, v, load.CH.get(v))
SAY = collections.defaultdict(dict); skipped = collections.Counter(); used = collections.Counter()
parts = collections.defaultdict(dict)
for w, pi, i, c, r, how in sub:
    key = c + r
    if key not in PICK: skipped[key] += 1; continue
    parts[(w, pi)][i] = PICK[key]; used[key] += 1
for (w, pi), m in parts.items():
    t = T.texts(w)[pi]; s = list(t)
    for i, ch in m.items(): s[i] = ch
    SAY[w][t] = ''.join(s)
json.dump({'說明': '念故事用的讀音替身：破音字換成只有一個讀音的同音字，畫面不變。鍵是原句（去掉引號），值是送給語音的句子。由 scratchpad/poly 產生。', '句': SAY}, open('/home/user/chanliang/idioms/say.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('idioms', len(SAY), 'parts', sum(len(v) for v in SAY.values()), 'subs', sum(used.values()), 'skipped', dict(skipped))
