# 聽故事的破音字替身（產生 idioms/say.json）

順序：`scan.py`（找出每一處破音字、用辭典的詞判讀音）→ `decide.py`（判不出的用 `rules.py` 逐字規則，挑出要換的）→ `build.py`（換成同音單讀音字，寫 `idioms/say.json`）。

需要教育部《國語辭典簡編本》xlsx（公眾授權網下載），`load.py` 讀 `../moe/concised/dict_concised_2014_*.xlsx`，路徑照實際位置改。`decide.py` 用 jieba 的 dict.txt 排替身候選。
小學生版（kids.json、textbook.json）文字改了要重跑。
