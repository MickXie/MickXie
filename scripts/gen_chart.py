#!/usr/bin/env python3
"""把最近 26 週的 GitHub 貢獻數當成水深，畫成一張海圖（日間、夜間各一）。

環境變數：GH_TOKEN、GH_USER。或用 --data 檔案.json（{"2026-12-21": 29, …}）離線產生。
只用標準函式庫；字形已經預先轉成外框，放在 glyphs.json。
"""
import datetime as dt
import json
import math
import os
import pathlib
import sys
import urllib.request

import ink
from ink import DAY, NIGHT, HEI, NUM, NUM_L, SONG, circle, digits, line, rect, text

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
W, H = 1280, 620
L, T, R, B = 44, 44, 1236, 576          # 圖廓內緣
WEEKS = 26
X0, X1 = 578, 1204                       # 資料區
Y0, Y1 = 104, 528
CELL = 8
COAST = (500, 640)                       # 岸線從哪裡開始、到哪裡結束
LABELS = True                            # 月份、星期和「最深」標註
ROSE = (range(760, 1080, 12), range(200, 440, 12), 88)


def fetch():
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"
    req = urllib.request.Request("https://api.github.com/graphql",
                                 json.dumps({"query": q, "variables": {"u": os.environ.get("GH_USER", "MickXie")}}).encode(),
                                 {"Authorization": f"bearer {os.environ['GH_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(body["errors"])
    weeks = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def noise(x, y):
    """固定的平滑雜訊，讓岸線像岸線。同樣的輸入每天都一樣，圖不會亂跳。"""
    return (math.sin(x * .021 + 1.3 * math.sin(y * .017)) + math.sin(y * .029 + 1.7 * math.sin(x * .013 + 2))
            + .5 * math.sin(x * .061 + y * .047)) / 2.5


def smooth(a, b, v):
    t = min(1, max(0, (v - a) / (b - a)))
    return t * t * (3 - 2 * t)


def field(pts):
    cols, rows = (R - L) // CELL + 1, (B - T) // CELL + 2
    g = []
    for j in range(rows):
        y = T + j * CELL
        row = []
        for i in range(cols):
            x = L + i * CELL
            depth = sum(c ** .85 * math.exp(-((x - px) / 30) ** 2 - ((y - py) / 44) ** 2) for px, py, c in pts)
            shelf = 1.15 + .55 * noise(x, y) + .9 * smooth(COAST[1] - 20, COAST[1] + 260, x)
            coast = smooth(COAST[0] + 46 * noise(x * .8, y * 1.5) + 34 * math.sin(y / 85), COAST[1], x)
            row.append((shelf + depth) * coast)
        g.append(row)
    return g


def contour(g, lv):
    """marching squares：回傳數值 >= lv 的封閉區域。外圍補一圈低值，線一定會接回來。"""
    rows, cols = len(g), len(g[0])
    G = [[-1.0] * (cols + 2)] + [[-1.0] + r + [-1.0] for r in g] + [[-1.0] * (cols + 2)]
    nxt = {}

    def cut(a, b):
        (ja, ia), (jb, ib) = a, b
        va, vb = G[ja][ia], G[jb][ib]
        t = (lv - va) / (vb - va)
        return (round(L + (ia - 1 + (ib - ia) * t) * CELL, 2), round(T + (ja - 1 + (jb - ja) * t) * CELL, 2))

    for j in range(rows + 1):
        for i in range(cols + 1):
            a, b, c, d = (j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i)
            k = sum(1 << n for n, (q, p) in enumerate((a, b, c, d)) if G[q][p] >= lv)
            e = {0: lambda: cut(a, b), 1: lambda: cut(b, c), 2: lambda: cut(d, c), 3: lambda: cut(a, d)}
            for s, t in {1: [(3, 0)], 2: [(0, 1)], 3: [(3, 1)], 4: [(1, 2)], 5: [(3, 0), (1, 2)], 6: [(0, 2)], 7: [(3, 2)],
                         8: [(2, 3)], 9: [(2, 0)], 10: [(0, 1), (2, 3)], 11: [(2, 1)], 12: [(1, 3)], 13: [(1, 0)], 14: [(0, 3)]}.get(k, []):
                nxt.setdefault(e[s](), []).append(e[t]())
    loops = []
    while nxt:
        start = cur = next(iter(nxt))
        loop = []
        while cur in nxt:
            loop.append(cur)
            to = nxt[cur].pop()
            if not nxt[cur]:
                del nxt[cur]
            cur = to
            if cur == start:
                break
        xs, ys = [q[0] for q in loop], [q[1] for q in loop]
        if min(max(xs) - min(xs), max(ys) - min(ys)) > 20:      # 太小的圈看起來像髒點
            loops.append(loop)
    return loops


def path(loops):
    d = ""
    for p in loops:
        p = [(min(R + 1, max(L - 1, x)), min(B + 1, max(T - 1, y))) for x, y in p]
        for _ in range(2):
            p = [q for a, b in zip(p, p[1:] + p[:1])
                 for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
        p = p[::2]
        d += "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z"
    return d


def compass(cx, cy, r, c):
    s = circle(cx, cy, r, stroke=c, sw=1.2) + circle(cx, cy, r - 15, stroke=c, sw=.8) + circle(cx, cy, r * .5, stroke=c, sw=.8)
    for a in range(0, 360, 5):
        t = math.radians(a)
        n = 13 if a % 30 == 0 else 9 if a % 10 == 0 else 5
        s += line(cx + r * math.sin(t), cy - r * math.cos(t), cx + (r - n) * math.sin(t), cy - (r - n) * math.cos(t), c, 1.4 if a % 30 == 0 else .8)
    for a in range(0, 360, 30):
        t = math.radians(a)
        s += digits(cx + (r + 14) * math.sin(t), cy - (r + 14) * math.cos(t) + 4.5, str(a), 13, c, NUM)
    for a in range(0, 360, 90):
        s += f'<path d="M0 {-(r - 20)}L6 -9L0 0L-6 -9Z" fill="none" stroke="{c}" stroke-width="1" transform="translate({cx} {cy}) rotate({a})"/>'
        s += f'<path d="M0 {-(r - 20)}L0 0L-6 -9Z" fill="{c}" transform="translate({cx} {cy}) rotate({a})"/>'
    return s


def sea(days, C):
    """水深、數字、羅盤和圖廓。回傳沒有圖名的底圖。"""
    end = max(days)
    e = dt.date.fromisoformat(end)
    sunday = e - dt.timedelta(days=(e.weekday() + 1) % 7)
    first = sunday - dt.timedelta(weeks=WEEKS - 1)
    dx, dy = (X1 - X0) / (WEEKS - 1), (Y1 - Y0) / 6
    pts, months = [], []
    for n in range((e - first).days + 1):
        d = first + dt.timedelta(days=n)
        x, y = X0 + (n // 7) * dx, Y0 + (n % 7) * dy
        c = days.get(d.isoformat(), 0)
        if c:
            pts.append((x, y, c, d))
        if d.day == 1:
            months.append((x, d.month))
    g = field([p[:3] for p in pts])
    s = rect(0, 0, W, H, C["paper"])
    s += f'<clipPath id="m"><rect x="{L}" y="{T}" width="{R - L}" height="{B - T}"/></clipPath><g clip-path="url(#m)">'
    s += rect(L, T, R - L, B - T, C["land"])
    for lv, fill, stroke, sw in ((.42, C["dry"], C["ink"], 1.5), (.8, C["shoal"], C["water"], 1), (2.35, C["mid"], C["water"], .9),
                                 (5, C["deep"], C["water"], .9), (11, "none", C["water"], .8), (18, "none", C["water"], .8)):
        s += f'<path d="{path(contour(g, lv))}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{sw}"/>'
    for x, m in months:
        s += line(x, T, x, B, C["grid"], .8)
    for k in range(7):
        s += line(X0 - 20, Y0 + k * dy, R, Y0 + k * dy, C["grid"], .5)
    # 羅盤放在最安靜的水面，不蓋到數字
    best = min(((sum(c * math.exp(-((x - px) ** 2 + (y - py) ** 2) / 14000) for px, py, c, _ in pts) + abs(y - (T + B) / 2) / 900, x, y)
                for x in ROSE[0] for y in ROSE[1]))
    s += f'<g opacity=".8">{compass(best[1], best[2], ROSE[2], C["mark"])}</g>'
    top = max(pts, key=lambda p: (p[2], p[3])) if pts else None
    for x, y, c, d in pts:
        s += digits(x, y + 6, str(c), 18 if c < 10 else 19, C["ink"])
    s += "</g>"
    if top and LABELS:
        x, y, c, d = top
        s += circle(x, y, 17, stroke=C["mark"], sw=1.6)
        lab, date = "最深", f"{d.month}/{d.day}"
        w = ink.width(lab, 17) + 8 + sum(ink._shape(NUM, ch)["w"] for ch in date) * .18
        up = y - 27 if y > T + 60 else y + 40
        bx = min(x - w / 2, R - 14 - w)
        s += rect(bx - 6, up - 17, w + 12, 23, C["deep"], C["mark"], 1)
        s += text(bx, up, lab, 17, C["mark"]) + digits(bx + w, up, date, 18, C["mark"], NUM, "end")
    # 圖廓與分度
    s += rect(L, T, R - L, B - T, "none", C["ink"], 1.2)
    n = WEEKS * 2
    s += ink.scale_bar(L, T - 9, R - L, 6, n, C["ink"], C["paper"]) + ink.scale_bar(L, B + 3, R - L, 6, n, C["ink"], C["paper"])
    s += ink.scale_bar_v(L - 9, T, 6, B - T, 20, C["ink"], C["paper"]) + ink.scale_bar_v(R + 3, T, 6, B - T, 20, C["ink"], C["paper"])
    s += rect(L - 13, T - 13, R - L + 26, B - T + 26, "none", C["ink"], 2.2)
    for x, m in months if LABELS else []:
        for yy in (T - 18, B + 30):
            s += digits(x - 2, yy, str(m), 17, C["ink"], NUM, "end") + text(x, yy, "月", 14, C["ink"])
    for k, name in enumerate("日一二三四五六" if LABELS else ""):
        s += text(R + 29, Y0 + k * dy + 5, name, 14, C["ink2"], anchor="middle")
    return s


def draw(days, C):
    s = sea(days, C)
    s += text(80, 184, "謝侑均", 112, C["ink"], SONG)
    s += text(84, 250, "You-Jun (Mick) Xie", 41, C["ink"], NUM_L)
    s += line(84, 280, 440, 280, C["ink"], 1.2) + line(84, 284, 440, 284, C["ink"], .6)
    s += text(84, 322, "國立臺灣海洋大學 資訊工程三年級", 21, C["ink"])
    s += text(84, 354, "IDA Lab 專題生", 21, C["ink"])
    s += text(84, 418, "把一再重複的人工作業，", 26, C["ink"], SONG)
    s += text(84, 456, "做成自己會跑的程式。", 26, C["ink"], SONG)
    s += text(84, 522, "圖上的數字是我每天在 GitHub 的貢獻數，", 15.5, C["ink2"])
    s += text(84, 546, "當成水深來畫。數字越大，水越深。", 15.5, C["ink2"])
    return s


def main():
    if "--data" in sys.argv:
        days = json.loads(pathlib.Path(sys.argv[sys.argv.index("--data") + 1]).read_text())
    else:
        days = fetch()
    OUT.mkdir(exist_ok=True)
    for ch in "0123456789/":
        ink._shape(ink.NUM_I, ch), ink._shape(NUM, ch)
    label = "謝侑均 You-Jun (Mick) Xie，國立臺灣海洋大學資訊工程三年級、IDA Lab 專題生。把一再重複的人工作業，做成自己會跑的程式。底圖是用最近 26 週的 GitHub 貢獻數當水深畫成的海圖。"
    for C in (DAY, NIGHT):
        (OUT / f"chart-{C['name']}.svg").write_text(ink.svg(W, H, draw(days, C), label))
    return ink.MISSING


if __name__ == "__main__":
    miss = main()
    if miss and "--needs" in sys.argv:
        print(json.dumps(sorted(miss), ensure_ascii=False))
    elif miss:
        raise SystemExit(f"glyphs.json 缺字：{sorted(miss)}")
