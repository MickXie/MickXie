# 謝侑均 You-Jun (Mick) Xie

國立臺灣海洋大學資訊工程學系三年級，IDA Lab 專題生。主要方向為資料處理與流程自動化，目前尋找台北地區的軟體或資料工程實習。

學經歷請見 [LinkedIn](https://www.linkedin.com/in/you-jun-xie-7507b3455/)。

*Third-year Computer Science student at National Taiwan Ocean University, working on data processing and workflow automation. Seeking a software or data engineering internship in Taipei.*

## 代表作品

### [新聞監看自動填表系統](https://github.com/MickXie/news-monitor-autofill)

2026.11｜個人開發｜Python、OCR、LLM

讀取電視新聞側錄影片，辨識每則新聞的開始時間與標題，自動填入電視台的 Excel 監看表。

- 新聞開始時間經截圖逐格核對，112 格中 109 格正確（97.3%）；標題文字人工抽查約九成正確
- AI 企業創新實戰營（三立新聞台命題）初選 93 分，入圍複選

### [RuView 浴室跌倒偵測](https://github.com/OscarAFK-code/wifi-csi-guardian)

2026.10 – 2026.12｜主要開發者｜Python、C、scikit-learn、ESP32

以兩片 ESP32 量測 WiFi 訊號變化，偵測浴室內的跌倒並通知家屬，不需鏡頭或穿戴裝置。

- 模型定案後另行錄製的 12 次模擬跌倒中偵測到 7 次，F1 0.67，規則式方法為 0.25
- 現階段限制：一般活動時每小時約 5.7 次誤報，僅於單一浴室測試
- 2026 全國 AI 專題創意競賽資電領域組決賽

### [FairDrop 公平售票平台](https://github.com/tomato0123/fairdrop)

2026.12｜隊長｜TypeScript、Next.js、PostgreSQL、Solidity

限制每人一次購票資格的售票平台，抽籤結果公開，任何人都能重新計算驗證。

- 120 人同時搶購 10 張票的模擬測試無超賣；另以 PostgreSQL 完成 50 筆併發測試
- 合約部署於 ME 測試網；Meta Earth Hackathon · BEACON 參賽作品

### [CredPass 信用護照](https://github.com/MickXie/credpass)

2026.12｜TypeScript、Solidity、Circom

以零知識證明讓借款人證明信用分數達到門檻，而不揭露分數與紀錄內容。

- 依證明的門檻，抵押比率可由 150% 降至 50%
- 75 項合約測試通過，完整流程於 ME 測試網執行完成

### [ScootGuard 機車防盜與尋車系統](https://github.com/MickXie/ScootGuard)

2026.11 – 2026.12｜物聯網課程期末專題｜C、Python、TypeScript、ESP32

區分短暫碰撞與持續搖晃，現場播放語音警告並通知車主；車輛沒有網路時，由附近手機以藍牙轉送加密狀態。

- 室內實測 5 次，警報觸發後 5.7 至 6.4 秒送達手機

### 網格交易與量化研究系統

2026.05 – 2026.09｜個人開發｜TypeScript｜原始碼未公開

約一萬行的現貨網格交易系統，包含風險控管與訂單對帳。

- 以 6.4 年行情資料進行 17 段 walk-forward 驗證，共 1,296 次回測
- 以置換檢定與 PBO 檢查過度擬合

## 其他作品

- **EBUS 電動巴士排班系統**：整理 6 個月班次資料，並追查出模型輸入錯誤源自後端。原始碼未公開
- **個人資料同步平台**：每日將 8 個校務資料來源同步至 Notion，並以 LINE 傳送摘要。原始碼未公開
- [**KissLink**](https://github.com/MickXie/Java_FinalProject)：以 NFC 配對的 Android 離線檔案傳輸，三人專題
- [**Brain Barter**](https://github.com/MickXie/2025_WebProgram_Final_Project)：技能交換學習平台，兩人專題
- [**Reddit Trending Explorer**](https://github.com/MickXie/RedditAnalyticsApp)：以 C# 開發的 Reddit 熱門話題瀏覽工具
- [**MyProgram**](https://github.com/MickXie/MyProgram)：資料結構、作業系統等課程作業與練習

## 競賽

| 時間 | 競賽 | 成績 |
|---|---|---|
| 2026.12 | 全國 AI 專題創意競賽，資電領域組 | 決賽（RuView） |
| 2026.12 | Meta Earth Hackathon · BEACON | 參賽，隊長（FairDrop） |
| 2026.11 | AI 企業創新實戰營，三立新聞台命題 | 初選 93 分，入圍複選 |
| 2026.11 | NextWave AI 法創黑客松 | 參賽，帶領 5 人完成 3 份提案 |
| 2025 | 總統盃黑客松 | 國際組決賽（EBUS） |
| 2023 | 麗山高中科展，資訊類 | 特優 |

## 技術

- **程式語言**：Python、TypeScript、C/C++、Java、C#、SQL
- **網頁與後端**：Next.js、React、Node.js、PostgreSQL、Cloudflare Workers
- **資料與機器學習**：pandas、scikit-learn、TensorFlow
- **其他**：GitHub Actions、ESP32、Unity
