#!/usr/bin/env bash
# Rebuild viking-game/index.html from the base file and the patch scripts.
# Run from anywhere: bash viking-game/tools/build.sh
set -euo pipefail
cd "$(dirname "$0")"
python3 patch/run.py
python3 -c "import re;s=open('fjordheim.html',encoding='utf-8').read();open('check.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])"
node --check check.js && rm check.js
{ printf '<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n</head>\n<body>\n'; cat fjordheim.html; printf '\n</body>\n</html>\n'; } > ../index.html
echo "built ../index.html"
