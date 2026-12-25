<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chart-night.svg"><img width="100%" src="assets/chart-day.svg" alt="謝侑均 You-Jun (Mick) Xie，國立臺灣海洋大學資訊工程三年級、IDA Lab 專題生。把一再重複的人工作業，做成自己會跑的程式。底圖是用最近 26 週的 GitHub 貢獻數當水深畫成的海圖。"></picture>

這裡是我的作品集。每件作品配一張圖，講一件做到的事；還沒做到的，也寫在旁邊。

學歷和經歷請看 [LinkedIn](https://www.linkedin.com/in/you-jun-xie-7507b3455/)。我正在找台北的軟體或資料工程實習。

<sub>In English: I'm a third-year CS student at National Taiwan Ocean University. Each figure below shows one thing the project achieved. My résumé is on [LinkedIn](https://www.linkedin.com/in/you-jun-xie-7507b3455/), and I'm looking for a software or data engineering internship in Taipei.</sub>

## 作品

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/MickXie/news-monitor-autofill"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/news-night.svg"><img width="100%" src="assets/news-day.svg" alt="核對 112 格的新聞開始時間，109 格正確"></picture></a>
<br><br>
<a href="https://github.com/MickXie/news-monitor-autofill"><b>新聞監看自動填表</b></a><br>
電視台要有人盯著四台新聞，逐分鐘把內容打進 Excel。我寫的程式讀側錄影片，自己找出每則新聞幾點開始、寫好標題、填進表格，人只要抽查。標題文字人工抽查約九成正確。
<br><br>
<sub>2026.11 · 個人 · Python、OCR、LLM</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/OscarAFK-code/wifi-csi-guardian"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/ruview-night.svg"><img width="100%" src="assets/ruview-day.svg" alt="模型定案後才錄的 12 次跌倒，偵測到 7 次"></picture></a>
<br><br>
<a href="https://github.com/OscarAFK-code/wifi-csi-guardian"><b>RuView 浴室跌倒偵測</b></a><br>
浴室不能裝鏡頭，長輩洗澡也不會戴手環，所以改看 WiFi 訊號。兩片 ESP32 對著收發，人倒下後不動，就通知家人。平常每小時還會誤報約 6 次，也只在一間浴室測過，不能取代緊急救援。
<br><br>
<sub>2026.10–12 · 主要開發者 · Python、C、scikit-learn</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/tomato0123/fairdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/fairdrop-night.svg"><img width="100%" src="assets/fairdrop-day.svg" alt="120 人同時搶 10 張票，0 張超賣"></picture></a>
<br><br>
<a href="https://github.com/tomato0123/fairdrop"><b>FairDrop 公平售票</b></a><br>
一個人只能搶一次，抽籤結果誰都可以自己重算。票數由後端逐張扣，鏈上只存證明，所以搶票的速度不會被區塊鏈拖慢。120 人是模擬測試，接上真的資料庫只測過 50 筆同時下單。
<br><br>
<sub>2026.12 · 隊長 · TypeScript、Next.js、PostgreSQL、Solidity</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/MickXie/credpass"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/credpass-night.svg"><img width="100%" src="assets/credpass-day.svg" alt="抵押從 150% 降到 50%"></picture></a>
<br><br>
<a href="https://github.com/MickXie/credpass"><b>CredPass 信用護照</b></a><br>
按時付房租的紀錄，換個平台就沒人認得。CredPass 讓你證明「我的信用過門檻」，但不用交出分數和紀錄。不好的紀錄也藏不掉，少算一筆，證明就做不出來。目前在測試網上跑。
<br><br>
<sub>2026.12 · TypeScript、Solidity、Circom</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/MickXie/ScootGuard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/scootguard-night.svg"><img width="100%" src="assets/scootguard-day.svg" alt="從警報觸發到手機收到通知，5.7 到 6.4 秒"></picture></a>
<br><br>
<a href="https://github.com/MickXie/ScootGuard"><b>ScootGuard 會說話的機車防盜</b></a><br>
分得出是路過碰到，還是有人一直在搖。先出聲警告，再傳訊息給車主。車子沒有網路時，靠附近的手機用藍牙轉送加密過的狀態。
<br><br>
<sub>2026.11–12 · 物聯網期末專題 · C、Python、TypeScript</sub>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/quant-night.svg"><img width="100%" src="assets/quant-day.svg" alt="17 段往前滾動驗證，1,296 次回測"></picture>
<br><br>
<b>網格交易研究</b><br>
回測好看很容易，難的是確認它不是湊出來的。這套系統每次都拿沒看過的行情來驗證，再用隨機打亂的資料對照，檢查結果是不是運氣。原始碼沒有公開。
<br><br>
<sub>2026.05–09 · 個人 · TypeScript</sub>
</td>
</tr>
</table>

## 其他做過的

| 作品 | 做了什麼 |
|---|---|
| **EBUS 電動巴士排班** | 幫客運業者排司機和車輛的班表。我整理了 6 個月的班次資料，也追出模型輸入錯誤其實來自後端。原始碼未公開。 |
| **校務資料同步** | 每天把學校 8 個來源的資料整理進 Notion，早上用 LINE 傳摘要給我。我自己每天在用，原始碼未公開。 |
| [**KissLink**](https://github.com/MickXie/Java_FinalProject) | 兩支 Android 手機碰一下就能互傳檔案，不用網路。三人專題。 |
| [**Brain Barter**](https://github.com/MickXie/2025_WebProgram_Final_Project) | 用自己會的技能，換別人教你想學的。兩人專題。 |
| [**Reddit 熱門瀏覽器**](https://github.com/MickXie/RedditAnalyticsApp) | 看 Reddit 現在在討論什麼的 C# 程式。 |
| [**MyProgram**](https://github.com/MickXie/MyProgram) | 課程作業和練習，從資料結構到作業系統。 |

## 比賽

| 時間 | 比賽 | 結果 |
|---|---|---|
| 2026.12 | 全國 AI 專題創意競賽，資電領域組 | 決賽（RuView） |
| 2026.12 | Meta Earth Hackathon · BEACON | 參賽，隊長（FairDrop） |
| 2026.11 | AI 企業創新實戰營，三立新聞台命題 | 初選 93 分，入圍複選（新聞監看） |
| 2026.11 | NextWave AI 法創黑客松 | 參賽，帶 5 人完成 3 份提案 |
| 2025 | 總統盃黑客松 | 國際組決賽（EBUS） |
| 2023 | 高中校內科展，資訊類 | 特優（32 種蝶蛾辨識） |

## 平常用的工具

Python、TypeScript、C/C++、Java、C#、SQL<br>
Next.js、React、Node.js、PostgreSQL、Cloudflare Workers、GitHub Actions<br>
scikit-learn、TensorFlow、pandas、ESP32、Unity

<br>

<sub>最上面的海圖每天早上 8 點重畫一次，水深是我最近 26 週每天的貢獻數。畫圖的程式在 <a href="scripts/gen_chart.py">scripts/gen_chart.py</a>。</sub>
