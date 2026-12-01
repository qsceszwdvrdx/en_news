# 運作原理：從 RSS 到單字卡

本文說明每天自動抓新聞、整理單字的完整流程。對應程式：[`main.py`](main.py)、[`config.yaml`](config.yaml)、[`.github/workflows/daily-news.yml`](.github/workflows/daily-news.yml)。

## 1. 整體流程

```mermaid
flowchart TD
    A([⏰ GitHub Actions 排程<br/>每天 UTC 20:07 = 台灣 04:07（避開整點）<br/>或手動 workflow_dispatch]) --> B[checkout + 安裝 Python 套件]
    B --> C[python main.py<br/>讀取 config.yaml / GEMINI_API_KEY]
    C --> D[抓取 RSS 並挑選 5 則新聞]
    D --> E[組成一個 prompt<br/>一次呼叫 Gemini]
    E --> F[驗證 JSON 結構]
    F --> G[轉成 Markdown / Anki CSV / README]
    G --> H{有檔案變動?}
    H -- 是 --> I[git commit + push<br/>github-actions bot]
    H -- 否 --> J([結束])
    I --> J
```

## 2. 抓新聞與挑選 5 則

```mermaid
flowchart TD
    S([開始]) --> L[讀取 config.yaml 的 feeds 清單]
    L --> F1[BBC World]
    L --> F2[The Guardian World]
    L --> F3[NPR News]
    L --> F4[Reuters via Google News]
    F1 & F2 & F3 & F4 --> P{單一來源<br/>抓取失敗?}
    P -- 是 --> SK[印出警告並跳過<br/>不中斷流程]
    P -- 否 --> T[只保留過去 24 小時內的文章<br/>去 HTML、清理標題]
    SK --> M
    T --> M[合併所有文章]
    M --> U{不同主題數 &lt; 5?}
    U -- 是 --> FB[加入 Google News 備援 RSS]
    U -- 否 --> D1
    FB --> D1[依連結去重]
    D1 --> CL[依標題相似度聚類成「主題」]
    CL --> RK[排序主題]
    RK --> PK[每個主題取摘要最長的一篇<br/>取前 5 個主題]
    PK --> Z{一則都沒有?}
    Z -- 是 --> ERR([報錯結束])
    Z -- 否 --> OK([得到 5 則新聞])
```

### 如何判斷「重要」與「避免重複」

| 步驟 | 作法 |
| --- | --- |
| 相似標題 | 標題轉小寫、去掉停用字後取關鍵詞集合；兩篇的重疊比例 ≥ 0.5 視為同一主題 |
| 重要程度 | 報導該主題的**不同媒體數**越多越重要 |
| 同分排序 | 取該主題在各來源 RSS 中的**最前面名次**（媒體通常把重要新聞排前面） |
| 代表文章 | 同一主題中挑摘要最長的，讓 Gemini 有較多內容可用 |

## 3. 呼叫 Gemini（一次處理 5 則）

```mermaid
flowchart TD
    A[5 則新聞的 標題 + 摘要] --> B[組成單一 prompt<br/>含學習者程度與輸出規則]
    B --> C[取得候選模型清單<br/>config 主模型 + fallback_models<br/>+ API 查到的 flash 模型]
    C --> D[用第一個模型呼叫 generate_content<br/>要求 JSON，並附上結構 schema]
    D --> R{結果?}
    R -- 成功 --> V[解析成 DailyResult]
    R -- 429 / 503 --> W{已重試 3 次?}
    W -- 否 --> WT[等待 60 秒] --> D
    W -- 是 --> N
    R -- 其他錯誤<br/>404 / 504 / JSON 無法解析 --> N{還有下一個模型?}
    N -- 是 --> D2[換下一個模型] --> D
    N -- 否 --> X([失敗：workflow 標示紅燈])
    V --> OUT([回傳結構化資料])
```

要點：

- **一次請求**處理 5 則，節省免費額度。
- 每次呼叫有 120 秒逾時，避免卡死。
- Gemini 必須回傳固定 JSON 結構，Markdown 由程式自己產生，格式才穩定。

### Gemini 回傳的資料結構

```mermaid
classDiagram
    class DailyResult {
        items: NewsItem[]
    }
    class NewsItem {
        index
        title_en / title_zh
        summary_en / summary_zh
        why_important_en / why_important_zh
        vocab: Vocab[]（偶數個）
    }
    class Vocab {
        word
        pos
        kk
        meaning_zh / definition_en
        sentence_en / sentence_zh
        synonyms 1-2 個
        collocations 1-2 個
        toeic_common
    }
    DailyResult "1" --> "5" NewsItem
    NewsItem "1" --> "4" Vocab
```

## 4. 輸出與發佈

```mermaid
flowchart LR
    R[DailyResult] --> M[news/YYYY-MM-DD.md<br/>中文版：英文摘要 + 中文翻譯]
    R --> E[news_en/YYYY-MM-DD.md<br/>純英文版：無中文]
    R --> W[docs/ 網站 + audio/*.mp3<br/>edge-tts 英文語音]
    R --> A[anki/YYYY-MM-DD.csv<br/>單字;中文意思;例句]
    R --> RD[README.md<br/>最新一期 + 歷史清單]
    M & E & W & A & RD --> G[git add / commit / push]
    G --> REPO[(GitHub repo)]
```

- 檔名日期使用台灣時間（`timezone_offset: 8`）。
- Anki CSV 會依單字去重；匯入 Anki 時分隔符號選「分號」。
- 同一天重跑會覆蓋當天檔案，不會產生重複。

## 5. 錯誤處理一覽

| 狀況 | 處理 |
| --- | --- |
| 某個 RSS 失敗或無內容 | 跳過該來源，其他照常 |
| 新聞不足 5 則 | 改用 Google News RSS 補足 |
| 所有來源都沒新聞 | 報錯，workflow 失敗 |
| Gemini 429 / 503 | 等 60 秒重試，最多 3 次 |
| 主模型仍失敗、模型下架或 JSON 無法解析 | 自動換下一個候選模型 |
| 全部模型都失敗 | 不寫入檔案，workflow 失敗，可在 Actions 頁面看日誌 |
| 沒有檔案變動 | 不 commit |

## 6. 常用調整

| 想做的事 | 修改位置 |
| --- | --- |
| 新增 / 移除新聞來源 | `config.yaml` → `feeds` |
| 改新聞數量、時間範圍 | `config.yaml` → `news_count`、`lookback_hours` |
| 換 Gemini 模型 | `config.yaml` → `gemini.model` / `fallback_models` |
| 改執行時間 | `.github/workflows/daily-news.yml` → `cron`（UTC，台灣時間減 8 小時） |
| 暫停排程 | GitHub → Actions → Daily News → ⋯ → Disable workflow |

## 7. 語音與網站（GitHub Pages）

- 網址：https://qsceszwdvrdx.github.io/en_news/
- 每天產生 `docs/YYYY-MM-DD.html`、`docs/index.html`，以及 `docs/audio/YYYY-MM-DD/*.mp3`。
- 語音由 `edge-tts` 產生（免費、免 API Key）：每則英文摘要、每個單字、每個例句。聲音與速度在 `config.yaml` 的 `tts` 設定。
- 某個語音檔產生失敗時，網頁會自動改用瀏覽器內建朗讀，不影響日報。
- Pages 設定：Settings → Pages → Deploy from a branch → `main` / `/docs`。
- 每天音檔約 1 MB，一年約 400 MB；之後若太大可刪除舊的 `docs/audio/日期/` 資料夾。

## 8. 過期檔案檢查

每天產生完成後執行 `check_stale.py`：依檔名日期找出超過 7 天的檔案（news、news_en、anki、docs、logs），報告寫到 `logs/stale-files.md`；其中 `docs/audio/日期/` 的過期語音會自動刪除（網頁改用瀏覽器內建朗讀），其他檔案只列出不刪除。另外，**超過 15 天**的新聞紀錄（news、news_en、anki、網頁、資料、語音）會整天刪除，並從 README 歷史清單與網站移除；`logs/` 執行記錄保留。天數可在 `config.yaml` 的 `stale.days`、`stale.delete_news_days` 調整（0 = 不刪）。

## 9. 單字分類：陌生 / 熟悉

- 每個單字卡右上角有兩個 icon：🌙 月亮＝陌生、☀️ 太陽＝熟悉（滑鼠移上去有文字提示），記錄存在瀏覽器（localStorage）；預設都是陌生。
- 網站的「📚 我的單字」頁（`docs/words.html`）彙整所有日期的單字，分成 **陌生**、**熟悉** 兩個分頁。
- 按「同步到 GitHub」會開啟 GitHub 新增檔案頁（內容已填好），按 **Commit changes** 即建立 `docs/learned/時間.txt`。
- 下次 `main.py` 執行時讀取最新一份清單放進 prompt，請 Gemini 盡量避開這些字；同時產生 `docs/data/learned.json`，其他裝置開網站會自動套用。只保留最新 5 份清單。
- 每則新聞的單字數固定為偶數（`config.yaml` → `learner.words_per_news`，預設 4）；Gemini 若回傳奇數，會優先刪掉已學過的字。
- 首頁每一天的卡片會標示「● 未讀 / ✓ 已讀」：打開過該日頁面即算已讀，記錄存在瀏覽器。
- **永久單字庫** `docs/data/vocab.json`：每次產生網站時累積所有出現過的單字（中文意思、音標、詞性、英文解釋、例句、出現日期），不會被 15 天清理刪除。新聞刪除後，陌生與熟悉的單字都仍完整顯示在「我的單字」頁，日期改為不可點並標示「原新聞已刪除」；語音檔已刪除時改用瀏覽器朗讀。

## 10. 立即更新今天新聞

- 首頁上方有「⟳ 立即更新今天新聞」按鈕：開啟 GitHub Actions 頁面，按 **Run workflow** 即可手動執行（等同 `workflow_dispatch`），不需在網站存任何金鑰。
- 首頁會透過 GitHub 公開 API 讀取最近一次執行狀態：等待開始 → ⏳ 執行中（每 20 秒更新）→ ✓ 完成（提示重新整理）或 ✗ 失敗（附紀錄連結）。
- 同一天重跑會覆蓋當天的新聞與單字；完成後 GitHub Pages 約需 1 分鐘部署。

## 11. 跨裝置同步（GitHub Gist）

- 所有「陌生／熟悉」標記（含修改時間）存在一個**私人 Gist** 的 `learned.json`。網站每次標記後約 2.5 秒自動上傳；打開網站或切回分頁時自動下載並合併（同一個單字以最後修改的為準）。
- **讀取**不需要 Token；**上傳**需要 Token。Token 只存在該裝置的瀏覽器，請使用只有 Gist 權限的 fine-grained token，外洩也碰不到 repo。
- 每天產生單字時，`main.py` 從 `config.yaml` 的 `vocab_sync.gist_id` 讀取 Gist，避開「熟悉」的字；Gist 沒有紀錄的字再參考 `docs/learned/` 的手動備份。
- 設定：
  1. GitHub → Settings → Developer settings → Fine-grained tokens → Generate new token；Expiration 自訂；Repository access 選 **Public repositories (read-only)** 即可；Account permissions → **Gists：Read and write**。
  2. 網站「我的單字」頁 → ☁️ 跨裝置同步 → 貼上 Token → 「還沒有 Gist？建立一個」，記下顯示的 Gist ID。
  3. 把 Gist ID 填入 `config.yaml` 的 `vocab_sync.gist_id` 並 push；之後所有裝置自動使用這個 Gist。
  4. 其他裝置：打開「我的單字」頁貼上 Token（只看不改的裝置可以不貼）。
