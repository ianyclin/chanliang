#!/usr/bin/env bash
# 今日清單網站（Cloudflare Pages）用的打包腳本。
# 只把網站會用到的檔案放進 _site；家長筆記（docs/）、apps-script/、CLAUDE.md、README.md 不會被放上網。
# Cloudflare Pages 設定：Build command `bash tools/build_site.sh`、Build output directory `_site`。
# 成語網站是另一個 Cloudflare Pages 專案（idioms/tools/build_site.sh），這裡不打包漫畫，只留一條轉址。
# 演說練習也是另一個專案（sanbaofang-speech，直接拿 speech/ 當網站，網址 speech.sanbaofang.com），這裡同樣只留轉址。
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site
mkdir -p _site/data
cp index.html favicon.png icon.png icon-512.png icon.svg _site/
cp data/*.csv _site/data/
rm -f _site/data/成語*.csv
cp -R practice _site/
cat > _site/_redirects <<'RULES'
/idioms https://idioms.sanbaofang.com/ 302
/idioms/* https://idioms.sanbaofang.com/:splat 302
/speech https://speech.sanbaofang.com/ 302
/speech/* https://speech.sanbaofang.com/:splat 302
RULES
cat > _site/_headers <<'RULES'
/*
  X-Robots-Tag: noindex
RULES
echo "built _site: $(find _site -type f | wc -l) files"
