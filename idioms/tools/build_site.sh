#!/usr/bin/env bash
# 成語網站獨立網域（idioms.sanbaofang.com）用的打包腳本。
# Cloudflare Pages 設定：Build command `bash idioms/tools/build_site.sh`、Build output directory `_site`。
# 把 idioms/ 的內容放到網站根目錄，再把頁面用到的 data/成語*.csv 放到 _site/data/
# （頁面寫的是 ../data/…，在根目錄會自動變成 /data/…）。
set -euo pipefail
cd "$(dirname "$0")/../.."
rm -rf _site
mkdir -p _site/data
cp -R idioms/. _site/
rm -rf _site/tools _site/build_data.py
cp data/成語*.csv _site/data/
echo "built _site: $(find _site -type f | wc -l) files"
