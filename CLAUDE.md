# 展諒課業

展諒，國小三年級（115 學年度上學期）。這個 repo 是他的 iPad 今日清單網站，加上家長和 Claude 共用的課業筆記。

網站：https://today.sanbaofang.com/ （Cloudflare Pages 專案 `sanbaofang-today`，從 `main` 用 `bash tools/build_site.sh` 打包成 `_site`；只改 `idioms/` 的 commit 不會觸發這個專案重建）。
演說練習：https://speech.sanbaofang.com/ （Cloudflare Pages 專案 `sanbaofang-speech`，不用打包，直接拿 `speech/` 當網站；只有改到 `speech/` 的 commit 會重建）。每篇演說一個資料夾，例如 `speech/super-mario/`；`speech/index.html` 現在直接轉到唯一的一篇，有第二篇時改成選單。
舊網址 https://ianyclin.github.io/chanliang/ （GitHub Pages，repo 改成 private 之後會關掉）和 https://sanbaofang-today.pages.dev/ 都不要再給；這兩個網址上的今日清單會顯示搬家按鈕，把 iPad 上的紀錄帶到新網址。
網站要多放新的資料夾或根目錄檔案時，記得加進 `tools/build_site.sh`，不然不會上線；`docs/` 等家長筆記故意不打包。

## 開工前先讀
1. `docs/展諒課業資訊.md`：教材版本、考試、課表、作文規則、做過的決定、待辦提醒。
2. `docs/評量目次.md`：各科評量的頁碼和回數。
3. `docs/錯題紀錄.md`：常錯題型總表和逐題紀錄。

## 規矩
- **直接推 `main`**。這個 repo 不開 PR、不用草稿分支。
- **三年級程度**：出題、寫解答只用他學過的方法。三上期中前還沒學除法，填空格題用「從個位往前推」或「代入選項驗算」。
- **計畫資料**在 `data/*.csv`。改資料不用改版本號；改 `index.html` 要同步改 `CONFIG.VERSION`（格式 `2026.MM.DDx`）。
- **網頁不自動重排計畫**。小孩在 iPad 上的勾選、改天、新增只存在 iPad 本機，正式計畫以 GitHub 為準。
- **練習題格式**：放 `practice/日期.html`，並加進 `practice/index.html`。每組第一題是原題（紅標），後面是延伸題（藍標）；題目在上、解答在下，解答預設收起；解答第一行是答案，下面一步一行，最後一行說明誘答。答案要用程式驗算過。
- **錯題**：家長拍照來，就追加到 `docs/錯題紀錄.md`，更新總表的次數。
- **繁體中文、台灣用語**；對家長的說明要白話，不用技術名詞。
- 改完網頁先用 Playwright 在本機跑過（`python3 -m http.server 8765`，網址加 `?date=YYYY-MM-DD` 可固定日期）再推。
