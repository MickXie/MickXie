#!/usr/bin/env python3
"""六張作品圖。每張只講一件能驗證的事，數字都來自各專案的 README 或測試紀錄。"""
import json
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import ink
from ink import DAY, NIGHT, HEI, NUM, NUM_L, SONG, circle, line, rect, text

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
W, H = 640, 380
L, T, R, B = 22, 22, 618, 358


def frame(C, sea, body):
    s = rect(0, 0, W, H, C["paper"]) + rect(L, T, R - L, B - T, sea)
    s += body
    s += rect(L, T, R - L, B - T, "none", C["ink"], 1.2)
    s += ink.scale_bar(L, B + 3, R - L, 5, 24, C["ink"], C["paper"]) + ink.scale_bar(L, T - 8, R - L, 5, 24, C["ink"], C["paper"])
    return s + rect(L - 11, T - 11, R - L + 22, B - T + 22, "none", C["ink"], 1.8)


def head(C, big, unit, cap):
    s = text(50, 98, big, 58, C["ink"], NUM_L)
    s += text(50 + ink.width(big, 58, NUM_L) + 12, 98, unit, 24, C["ink"], SONG)
    return s + text(50, 132, cap, 18, C["ink2"])


def news(C):
    s = head(C, "109 / 112", "格正確", "新聞開始的那一分鐘，逐格對照截圖核對")
    n, cw, gap = 112, 15, 4.3
    for i in range(n):
        x, y = 50 + (i % 28) * (cw + gap), 172 + (i // 28) * 31
        ok = i < 109
        s += rect(x, y, cw, 23, C["water"] if ok else C["paper"], C["water"] if ok else C["mark"], 1 if ok else 1.8)
    s += text(588, 326, "3 格錯", 18, C["mark"], anchor="end")
    s += text(50, 326, "一個方格，就是核對過的一格", 16, C["ink2"])
    return frame(C, C["mid"], s)


def ruview(C):
    s = head(C, "7 / 12", "次跌倒偵測到", "模型定案之後才錄的測試；規則法只抓到 2 次")
    pts, y0 = [], 236
    for i in range(0, 541):
        x = 50 + i
        if i < 190:
            a = 11 * math.sin(i / 9) * math.sin(i / 47 + .4) + 4 * math.sin(i / 3.7)
        elif i < 236:
            k = (i - 190) / 46
            a = 62 * math.sin(i / 3.1) * math.exp(-3.2 * abs(k - .35)) + 5 * math.sin(i / 2)
        else:
            a = 1.6 * math.sin(i / 6)
        pts.append(f"{x} {y0 - a:.1f}")
    s += rect(286, 178, 206, 114, C["deep"], C["grid"], 1)
    s += f'<path d="M{"L".join(pts)}" fill="none" stroke="{C["water"]}" stroke-width="2" stroke-linejoin="round"/>'
    s += line(492, 170, 492, 300, C["mark"], 2)
    s += text(50, 326, "走動", 16, C["ink2"]) + text(262, 326, "倒下", 16, C["ink2"], anchor="middle")
    s += text(389, 326, "7.5 秒沒有動靜", 16, C["ink2"], anchor="middle") + text(588, 326, "發出警報", 16, C["mark"], anchor="end")
    s += text(588, 160, "波形為示意", 14, C["ink2"], anchor="end")
    return frame(C, C["mid"], s)


def fairdrop(C):
    s = head(C, "0", "張超賣", "120 人同時搶 10 張票的自動測試")
    for i in range(120):
        x, y = 60 + (i % 24) * 22.7, 182 + (i // 24) * 25
        got = i < 10
        s += circle(x, y, 7, C["mark"] if got else "none", C["mark"] if got else C["water"], 1.4)
    s += text(50, 326, "10 人買到", 17, C["mark"]) + text(588, 326, "110 人沒買到", 16, C["ink2"], anchor="end")
    return frame(C, C["mid"], s)


def credpass(C):
    s = head(C, "150% → 50%", "抵押", "出示「信用分數過門檻」的證明，分數本身不公開")
    base, top = 326, 168
    for i, (v, lab) in enumerate(((150, "沒有證明"), (100, "過第一道門檻"), (50, "過第二道門檻"))):
        x, h = 50 + i * 186, (base - 26 - top) * v / 150
        s += rect(x, base - 26 - h, 166, h, [C["shoal"], C["mid"], C["deep"]][i], C["water"], 1.4)
        s += text(x + 12, base - 38, f"{v}%", 26, C["ink"], NUM)
        s += text(x, base + 2, lab, 16, C["ink2"])
    s += line(50, base - 26, 588, base - 26, C["ink"], 1.6)
    return frame(C, C["paper"], s)


def scoot(C):
    s = head(C, "5.7–6.4", "秒收到通知", "從警報觸發，到手機跳出訊息；室內實測 5 次")
    x0, x1, y = 60, 580, 262
    X = lambda t: x0 + (x1 - x0) * t / 8
    s += rect(X(0), y - 34, X(5.7) - X(0), 34, C["shoal"], C["water"], 1.2)
    s += rect(X(5.7), y - 34, X(6.4) - X(5.7), 34, C["mark"])
    s += line(x0, y, x1, y, C["ink"], 1.6)
    for t in range(9):
        s += line(X(t), y, X(t), y + 10, C["ink"], 1.4) + text(X(t), y + 30, str(t), 17, C["ink"], NUM, "middle")
        if t < 8:
            s += line(X(t + .5), y, X(t + .5), y + 6, C["ink"], 1)
    s += text(X(0), y - 48, "警報觸發", 17, C["ink"]) + text(X(6.05), y - 48, "手機收到", 17, C["mark"], anchor="middle")
    s += text(50, 326, "AI 超過 4 秒沒寫好，就改送固定範本", 16, C["ink2"]) + text(588, 326, "單位：秒", 16, C["ink2"], anchor="end")
    return frame(C, C["mid"], s)


def quant(C):
    s = head(C, "1,296", "次回測", "17 段往前滾動驗證，6.4 年的行情資料")
    x0, x1, y0 = 50, 588, 164
    step, train = (x1 - x0) / 23, 6
    for i in range(17):
        y, x = y0 + i * 8.2, x0 + i * step
        s += rect(x, y, step * train, 5, C["shoal"], C["water"], .7) + rect(x + step * train, y, step, 5, C["mark"])
    s += rect(50, 313, 26, 9, C["shoal"], C["water"], .8) + text(84, 323, "找參數", 16, C["ink2"])
    s += rect(160, 313, 26, 9, C["mark"]) + text(194, 323, "沒看過的資料，拿來驗證", 16, C["ink2"])
    s += text(588, 323, "分段為示意", 14, C["ink2"], anchor="end")
    return frame(C, C["paper"], s)


FIGS = {
    "news": (news, "新聞監看自動填表：核對 112 格的新聞開始時間，109 格正確，3 格錯誤"),
    "ruview": (ruview, "RuView：模型定案後才錄的 12 次跌倒，抓到 7 次。波形示意倒下後 7.5 秒沒有動靜才發警報"),
    "fairdrop": (fairdrop, "FairDrop：120 人同時搶 10 張票，10 人買到，0 張超賣"),
    "credpass": (credpass, "CredPass：出示信用分數過門檻的證明，抵押從 150% 降到 100%，再到 50%"),
    "scootguard": (scoot, "ScootGuard：從警報觸發到手機收到通知 5.7 到 6.4 秒，室內實測 5 次"),
    "quant": (quant, "網格交易研究：17 段往前滾動驗證，共 1,296 次回測，資料長 6.4 年"),
}

if __name__ == "__main__":
    for name, (fn, label) in FIGS.items():
        for C in (DAY, NIGHT):
            (OUT / f"{name}-{C['name']}.svg").write_text(ink.svg(W, H, fn(C), label))
    if "--needs" in sys.argv:
        print(json.dumps(sorted(ink.MISSING), ensure_ascii=False))
    elif ink.MISSING:
        raise SystemExit(f"缺字：{sorted(ink.MISSING)}")
