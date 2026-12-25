#!/usr/bin/env python3
"""從 GitHub API 產生個人頁用的 SVG 卡片（tokyonight 配色），輸出到 assets/。

需要環境變數 GH_TOKEN（Actions 裡用內建的 GITHUB_TOKEN 即可）與 GH_USER。
只用 Python 標準函式庫，不依賴任何外部服務，所以不會因為別人的伺服器掛掉而破圖。
"""
import re
import datetime as dt
import html
import json
import os
import pathlib
import urllib.request

USER = os.environ.get("GH_USER", "MickXie")
TOKEN = os.environ["GH_TOKEN"]
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
# 精選作品：自己的 repo 寫名稱；隊友帳號下、我共同主導的作品寫 owner/name
FEATURED = ["ScootGuard", "OscarAFK-code/wifi-csi-guardian", "tomato0123/fairdrop", "credpass",
            "news-monitor-autofill", "tky-kevin/UniDays", "tky-kevin/KissLink", "2025_WebProgram_Final_Project"]
DISPLAY = {"2025_WebProgram_Final_Project": "Brain Barter", "tky-kevin/KissLink": "KissLink · 碰一下傳檔案",
           "tomato0123/fairdrop": "FairDrop", "credpass": "CredPass",
           "ScootGuard": "ScootGuard · 機車防盜", "tky-kevin/UniDays": "UniDays · 畢業學分檢核",
           "OscarAFK-code/wifi-csi-guardian": "RuView · WiFi 跌倒偵測"}
# 卡片上的說明與標籤；沒列在這裡的，用 repo 自己的說明
TEXT_FOR = {
    "ScootGuard": {
        "description": "有人一直搖車就出聲警告，約 6 秒通知車主。韌體、oneM2M 平台、網頁和 Android App 都有做",
        "topics": ["esp32", "iot", "onem2m"]},
    "tomato0123/fairdrop": {
        "description": "公平售票與可驗證抽籤：ME ID 一人一籤、押金防放鳥，120 人搶 10 張票 0 超賣（BEACON 黑客松參賽作品）",
        "topics": ["hackathon", "web3", "ticketing"]},
    "OscarAFK-code/wifi-csi-guardian": {
        "description": "無鏡頭的浴室守護者：ESP32-S3 擷取 WiFi CSI，兩段式隨機森林偵測長者跌倒（全國 AI 專題創意競賽決賽）",
        "topics": ["esp32", "wifi-csi", "machine-learning"]},
    "tky-kevin/UniDays": {
        "description": "匯入修課紀錄，就知道離畢業還差哪些學分，也能排未來的課。5 人團隊，我負責介面和規則編輯器",
        "topics": ["react", "postgresql", "vitest"]},
    "tky-kevin/KissLink": {
        "description": "兩支 Android 手機碰一下就能互傳檔案，不用網路也不用帳號。3 人專題，我寫了第一版原型",
        "topics": ["nfc", "ble", "wifi-direct"]},
}
SKIP_LANGS = {"Makefile", "CMake", "Batchfile", "Dockerfile", "Shell", "PowerShell", "ShaderLab", "HLSL"}

# tokyonight
BG, BORDER, TITLE, TEXT, ICON, MUTED = "#1a1b27", "#2a2e42", "#70a5fd", "#a9b1d6", "#bf91f3", "#565f89"
ACCENT = "#38bdae"
FONT = "'Segoe UI', Ubuntu, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"


def gql(query: str, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def card(w: int, h: int, inner: str, title: str | None = None) -> str:
    head = f'<text x="25" y="35" class="title">{esc(title)}</text>' if title else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<style>
  text {{ font-family: {FONT}; }}
  .title {{ font-size: 18px; font-weight: 600; fill: {TITLE}; }}
  .label {{ font-size: 14px; fill: {TEXT}; }}
  .value {{ font-size: 14px; font-weight: 700; fill: {TEXT}; }}
  .muted {{ font-size: 12px; fill: {MUTED}; }}
  .fade {{ opacity: 0; animation: fade .6s ease-in-out forwards; }}
  @keyframes fade {{ to {{ opacity: 1; }} }}
</style>
<rect x="0.5" y="0.5" rx="10" width="{w-1}" height="{h-1}" fill="{BG}" stroke="{BORDER}"/>
{head}
{inner}
</svg>"""


def wrap(text: str, width: int) -> list[str]:
    """粗略換行：中文字算 2 格、英數算 1 格。英數字串（如 120、ESP32-S3）不拆開，
    結尾標點（、，）等）不放行首。"""
    tokens = re.findall(r"[A-Za-z0-9][A-Za-z0-9.\-+/%]*|.", text)
    lines, cur, n = [], "", 0
    for tok in tokens:
        tw = sum(2 if ord(c) > 0x2E80 else 1 for c in tok)
        if n + tw > width and cur and tok not in "、，。；：）」』！？,.;:)":
            lines.append(cur.rstrip())
            cur, n = "", 0
            if tok == " ":
                continue
        cur += tok
        n += tw
    if cur:
        lines.append(cur.rstrip())
    return lines


def tags(topics: list, x0: float) -> str:
    """專案卡底部的標籤膠囊（最多 3 個，放不下就停）。"""
    out, x = "", x0
    for t in topics[:3]:
        w = 7.2 * len(t) + 16
        if x + w > 380:
            break
        out += (f'<rect x="{x:.0f}" y="122" rx="9" width="{w:.0f}" height="19" fill="{BORDER}"/>'
                f'<text x="{x + w/2:.0f}" y="136" text-anchor="middle" class="muted" style="font-size:11px;fill:{TITLE}">{esc(t)}</text>')
        x += w + 6
    return out


def main():
    OUT.mkdir(exist_ok=True)
    today = dt.date.today()
    data = gql("""
    query($login: String!) {
      user(login: $login) {
        createdAt
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
          totalCount
          nodes { name description stargazerCount forkCount
                  repositoryTopics(first: 5) { nodes { topic { name } } }
                  primaryLanguage { name color }
                  languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } } }
        }
        contributionsCollection {
          totalCommitContributions totalPullRequestContributions totalIssueContributions
          contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
        }
        repositoriesContributedTo(first: 1, contributionTypes: [COMMIT, PULL_REQUEST, ISSUE]) { totalCount }
      }
    }""", login=USER)["user"]

    repos = data["repositories"]["nodes"]
    cc = data["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    days = [d for d in days if dt.date.fromisoformat(d["date"]) <= today]

    # ---- 全期間的每日貢獻（GraphQL 一次最多一年，逐年抓） ----
    all_days: dict[str, int] = {}
    for year in range(int(data["createdAt"][:4]), today.year + 1):
        start = dt.datetime(year, 1, 1, tzinfo=dt.timezone.utc)
        end = min(dt.datetime(year, 12, 31, 23, 59, 59, tzinfo=dt.timezone.utc),
                  dt.datetime.now(dt.timezone.utc))
        yc = gql("""query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
                 contributionsCollection(from:$from,to:$to){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}""",
                 login=USER, **{"from": start.isoformat(), "to": end.isoformat()})
        for w in yc["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in w["contributionDays"]:
                all_days[d["date"]] = d["contributionCount"]
    seq = sorted((k, v) for k, v in all_days.items() if dt.date.fromisoformat(k) <= today)

    # ---- 連續貢獻天數 ----
    cur, cur_start = 0, None
    for date, n in reversed(seq):
        if n > 0:
            cur, cur_start = cur + 1, date
        elif date != today.isoformat():  # 今天還沒貢獻不算斷
            break
    longest = run = 0
    best = (None, None)
    run_start = None
    for date, n in seq:
        if n > 0:
            run_start = run_start if run else date
            run += 1
            if run > longest:
                longest, best = run, (run_start, date)
        else:
            run = 0

    langs_all = {e["node"]["name"] for r in repos for e in r["languages"]["edges"] if e["node"]["name"] not in SKIP_LANGS}

    # ---- 統計卡 ----
    stars = sum(r["stargazerCount"] for r in repos)
    rows = [
        ("Public Repos", data["repositories"]["totalCount"]),
        ("Pull Requests (past year)", cc["totalPullRequestContributions"]),
        ("Commits (past year)", cc["totalCommitContributions"]),
        ("Languages Used", len(langs_all)),
        ("Contributed to (past year)", data["repositoriesContributedTo"]["totalCount"]),
    ]
    inner = ""
    for i, (label, val) in enumerate(rows):
        y = 70 + i * 26
        inner += (f'<g class="fade" style="animation-delay:{150 + i*120}ms">'
                  f'<text x="25" y="{y}" class="label">{esc(label)}</text>'
                  f'<text x="330" y="{y}" class="value" text-anchor="end">{esc(str(val))}</text></g>')
    # 右側圓環：過去一年貢獻
    total = cc["contributionCalendar"]["totalContributions"]
    inner += (f'<g transform="translate(400,105)">'
              f'<circle r="42" fill="none" stroke="{BORDER}" stroke-width="7"/>'
              f'<circle r="42" fill="none" stroke="{ICON}" stroke-width="7" stroke-linecap="round" '
              f'stroke-dasharray="264" stroke-dashoffset="264" transform="rotate(-90)">'
              f'<animate attributeName="stroke-dashoffset" from="264" to="{264 - 264*min(total, 1000)/1000:.0f}" dur="1.2s" fill="freeze"/></circle>'
              f'<text y="6" text-anchor="middle" class="title" style="font-size:20px">{total}</text>'
              f'<text y="62" text-anchor="middle" class="muted">contributions</text></g>')
    (OUT / "stats.svg").write_text(card(467, 205, inner, f"{USER}'s GitHub Stats"), encoding="utf-8")

    # ---- 連續貢獻卡（與統計卡同高） ----
    fmt = lambda s: dt.date.fromisoformat(s[:10]).strftime("%Y/%-m/%-d") if s else "—"
    total_all = sum(v for _, v in seq)
    cols = [
        (70, str(total_all), "Total Contributions", f"{fmt(data['createdAt'])} – Now", TITLE),
        (210, str(cur), "Current Streak", f"{fmt(cur_start)} – Today" if cur else "Start one today!", ICON),
        (350, str(longest), "Longest Streak", f"{fmt(best[0])} – {fmt(best[1])}" if longest else "—", ACCENT),
    ]
    inner = (f'<line x1="140" y1="35" x2="140" y2="170" stroke="{BORDER}"/>'
             f'<line x1="280" y1="35" x2="280" y2="170" stroke="{BORDER}"/>'
             f'<circle cx="210" cy="88" r="40" fill="none" stroke="{ICON}" stroke-width="5" '
             f'stroke-dasharray="252" stroke-dashoffset="252"><animate attributeName="stroke-dashoffset" to="0" dur="1s" fill="freeze"/></circle>'
             '')
    for i, (x, big, label, sub, color) in enumerate(cols):
        y = 98 if i == 1 else 95
        inner += (f'<g class="fade" style="animation-delay:{200 + i*150}ms">'
                  f'<text x="{x}" y="{y}" text-anchor="middle" style="font-size:28px;font-weight:700;fill:{color}">{big}</text>'
                  f'<text x="{x}" y="150" text-anchor="middle" class="label" style="font-size:13px;fill:{color}">{label}</text>'
                  f'<text x="{x}" y="172" text-anchor="middle" class="muted" style="font-size:10px">{esc(sub)}</text></g>')
    (OUT / "streak.svg").write_text(card(420, 205, inner), encoding="utf-8")

    # ---- 語言卡 ----
    langs: dict[str, list] = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n in SKIP_LANGS:
                continue
            langs.setdefault(n, [0, e["node"]["color"] or MUTED])
            langs[n][0] += e["size"]
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:8]
    tot = sum(v[0] for _, v in top) or 1
    bar, x = "", 25
    for name, (size, color) in top:
        w = 300 * size / tot
        bar += f'<rect x="{x:.1f}" y="50" width="{w:.1f}" height="8" fill="{color}"/>'
        x += w
    inner = f'<mask id="m"><rect x="25" y="50" width="300" height="8" rx="4" fill="#fff"/></mask><g mask="url(#m)">{bar}</g>'
    for i, (name, (size, color)) in enumerate(top):
        cx, cy = 25 + (i % 2) * 155, 85 + (i // 2) * 25
        inner += (f'<g class="fade" style="animation-delay:{150 + i*100}ms"><circle cx="{cx+5}" cy="{cy-4}" r="5" fill="{color}"/>'
                  f'<text x="{cx+16}" y="{cy}" class="label" style="font-size:12px">{esc(name)} {100*size/tot:.1f}%</text></g>')
    (OUT / "langs.svg").write_text(card(350, 205, inner, "Most Used Languages"), encoding="utf-8")

    # ---- 活動曲線（近 31 天） ----
    last = days[-31:]
    W, H, L, T, PW, PH = 900, 260, 50, 60, 820, 150
    mx = max([d["contributionCount"] for d in last] + [4])
    pts = [(L + i * PW / (len(last) - 1), T + PH - d["contributionCount"] / mx * PH) for i, d in enumerate(last)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"{L},{T+PH} " + line + f" {L+PW},{T+PH}"
    grid = "".join(f'<line x1="{L}" x2="{L+PW}" y1="{T + PH*k/4:.1f}" y2="{T + PH*k/4:.1f}" stroke="{BORDER}"/>'
                   f'<text x="{L-10}" y="{T + PH*k/4 + 4:.1f}" class="muted" text-anchor="end">{round(mx*(4-k)/4)}</text>' for k in range(5))
    ticks = "".join(f'<text x="{x:.1f}" y="{T+PH+20}" class="muted" text-anchor="middle">{dt.date.fromisoformat(d["date"]).day}</text>'
                    for i, ((x, _), d) in enumerate(zip(pts, last)) if i % 3 == 0)
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{ACCENT}"/>' for x, y in pts)
    inner = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ICON}" stop-opacity=".45"/>'
             f'<stop offset="1" stop-color="{ICON}" stop-opacity="0"/></linearGradient></defs>{grid}'
             f'<polygon points="{area}" fill="url(#g)"/>'
             f'<polyline points="{line}" fill="none" stroke="{ICON}" stroke-width="2.5" stroke-linejoin="round" '
             f'stroke-dasharray="3000" stroke-dashoffset="3000"><animate attributeName="stroke-dashoffset" to="0" dur="1.6s" fill="freeze"/></polyline>'
             f'{dots}{ticks}<text x="{L+PW/2}" y="{H-8}" class="muted" text-anchor="middle">Days · {last[0]["date"]} → {last[-1]["date"]}</text>')
    (OUT / "activity.svg").write_text(card(W, H, inner, f"{USER}'s Contribution Graph · last 31 days"), encoding="utf-8")

    # ---- 精選專案卡 ----
    for key in FEATURED:
        owner, name = key.split("/") if "/" in key else (USER, key)
        r = gql("""query($o:String!,$n:String!){repository(owner:$o,name:$n){
                     description primaryLanguage{name color}
                     repositoryTopics(first:5){nodes{topic{name}}}}}""", o=owner, n=name)["repository"]
        if not r:
            continue
        fb = TEXT_FOR.get(key, {})
        description = fb.get("description") or r["description"] or ""
        topics = fb.get("topics") or [n["topic"]["name"] for n in r["repositoryTopics"]["nodes"]]
        title = DISPLAY.get(key, name)
        head, sep, rest = description.partition("：")
        if sep and head.split()[0] in title:      # 「CredPass 信用護照：…」開頭跟標題重複就拿掉
            description = rest
        lines = wrap(description, 52)[:3]
        desc = "".join(f'<tspan x="25" dy="{0 if i == 0 else 19}">{esc(t)}</tspan>' for i, t in enumerate(lines))
        lang = r["primaryLanguage"] or {"name": "", "color": MUTED}
        inner = (f'<text x="25" y="35" class="title" style="font-size:16px">{esc(title)}</text>'
                 f'<text x="25" y="65" class="label" style="font-size:13px">{desc}</text>'
                 f'<circle cx="30" cy="132" r="6" fill="{lang["color"] or MUTED}"/>'
                 f'<text x="42" y="137" class="muted" style="font-size:13px;fill:{TEXT}">{esc(lang["name"])}</text>'
                 + tags(topics, 42 + 9 * len(lang["name"]) + 18))
        (OUT / f"repo-{name}.svg").write_text(card(400, 155, inner), encoding="utf-8")

    print(f"cards written to {OUT}: stars={stars} contributions={total} streak={cur}/{longest} langs={[n for n, _ in top]}")


if __name__ == "__main__":
    main()
