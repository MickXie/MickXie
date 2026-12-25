#!/bin/sh
# 改了圖上的文字後跑這支：在 Mac 上重做字形外框，再重畫全部的圖
set -e
cd "$(dirname "$0")/.."
rm -f scripts/glyphs.json
{ python3 scripts/gen_chart.py --data design/sample.json --needs; python3 design/figures.py --needs; if [ -f design/linkedin.py ]; then python3 design/linkedin.py --needs; fi; } \
  | python3 -c "import sys,json; print(json.dumps(sorted({k for l in sys.stdin for k in json.loads(l)}), ensure_ascii=False))" > /tmp/needs.$$
swift design/glyphs.swift < /tmp/needs.$$ > scripts/glyphs.json; rm /tmp/needs.$$
python3 scripts/gen_chart.py --data design/sample.json
python3 design/figures.py
if [ -f design/linkedin.py ]; then python3 design/linkedin.py; fi
ls -la assets scripts/glyphs.json
