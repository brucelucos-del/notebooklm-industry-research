---
name: notebooklm-industry-research
description: >-
  NotebookLM 產業研究工作流：7 步驟把一個公司或產業研究到理解、內化成知識。
  用 Deep Research 收集資料、篩選補齊、建立術語表與全局觀，用顆粒度三連問深挖商業邏輯，
  填學習單內化，存回 Obsidian 知識庫。Use when the user wants to research a company or industry
  with NotebookLM, mentions Deep Research, 顆粒度三連問, 產業研究, 學習單,
  NotebookLM 產業研究工作流, or wants to turn a company/industry into a story they can explain.
---

# NotebookLM 產業研究工作流

7 步驟把一個公司或產業「研究到理解、內化成知識」，搭配 NotebookLM MCP 工具或 `nlm` CLI 半自動執行，最後存回 Obsidian vault。

## 前置條件

- **NotebookLM（已更名為 Gemini Notebook）**：URL 從 `notebooklm.google.com` → `notebook.google.com`。需 `nlm` CLI v0.9.6+（舊版 v0.6.5 因 URL 變更無法認證）。用 `nlm --version` 確認，`uv tool upgrade notebooklm-mcp-cli` 升級。
- **NotebookLM MCP 已連線**（確認 `notebook_list` 能回應）。若 MCP 未配置，在 `~/.codex/config.toml` 加入以下設定後重啟 Codex：

  ```toml
  [mcp_servers.notebooklm]
  command = 'C:\Users\Bruce.Lee\.local\bin\notebooklm-mcp.EXE'
  args = ['--transport', 'stdio']
  startup_timeout_sec = 120

  [mcp_servers.notebooklm.env]
  NOTEBOOKLM_HL = "zh-TW"
  ```

- **MCP 未連線時的 fallback**：所有 MCP 工具都有對應的 `nlm` CLI 指令（見下方對照表），可直接用 CLI 執行完整工作流。
- Obsidian vault 路徑：`C:\Users\Bruce.Lee\Documents\Obsidian-Codex-Vault`
- 知識庫目錄：`知識庫/`
- 來源知識頁：`[[NotebookLM 產業研究工作流 7 步驟]]`

## MCP 工具與 CLI 指令對照表

| MCP 工具 | nlm CLI 指令 | 說明 |
|---|---|---|
| `notebook_create` | `nlm create notebook "標題"` | 建立新筆記本 |
| `notebook_list` | `nlm list notebooks` | 列出所有筆記本 |
| `notebook_get` | `nlm get notebook "ID"` | 取得筆記本詳情與來源 |
| `research_start` | `nlm research start "查詢" --mode deep -n "ID"` | 啟動 Deep Research |
| `research_status` | `nlm research status "ID" --max-wait 0` | 輪詢研究狀態 |
| `research_import` | `nlm research import "ID" "TASK_ID"` | 匯入研究來源 |
| `source_add` | `nlm source add "ID" --url "URL"` 或 `--text "內容"` | 新增來源 |
| `source_delete` | `nlm source delete "SOURCE_ID" -y` | 刪除來源 |
| `notebook_query` | `nlm query notebook "ID" "問題" --timeout 120` | 向筆記本提問 |
| `note(action=create)` | `nlm note create "ID" --title "標題" --content "內容"` | 新增 note |
| `studio_create(mind_map, confirm=True)` | `nlm create mindmap "ID" --title "標題" -y` | 使用者確認後建立心智圖 |
| `studio_create(report)` | `nlm create report "ID" --format "Briefing Doc" -y` | 建立報告 |
| `studio_create(data_table)` | `nlm create data-table "ID" "描述" -y` | 建立資料表（需 description） |
| `studio_status` | `nlm studio status "ID"` | 查詢 Studio 產出狀態 |
| `chat_configure` | `nlm chat configure "ID" --goal default` | 調整聊天設定 |

## 開始前｜你需要準備的東西

| 必要工具 | 建議資料 | 操作原則 |
|---|---|---|
| 可登入的 NotebookLM 帳號 | 公司官網、年報、法說會簡報 | 每一輪研究只放一個題目進同一個 Notebook |
| 要研究的公司或產業名稱 | 長篇訪談、Podcast、YouTube 或產業報告 | 重要結論都回看來源，不把 AI 摘要直接當成事實 |
| 30–60 分鐘的專注時間 | 先不用蒐集太多；Step 1 會先幫你找到起點 | — |

## 流程總覽

| 步驟 | 做什麼 | MCP 工具 | 自動/人工 |
|---|---|---|---|
| Step 0 | 定義主角與主線、建 Notebook | `notebook_create` | 人工選主題 → 自動建本 |
| Step 1 | Deep Research 破冰 | `research_start` → `research_status` → `research_import` | 自動跑 → 人工確認方向 |
| Step 2 | 篩選來源 + 補資料 | `notebook_get` / `source_add` / `source_delete` | 人工篩選 → Codex 執行 |
| Step 3 | 建立術語表 | `studio_create(report)` 或 `notebook_query` | 自動 |
| Step 4 | 掌握全局觀 | `studio_create(mind_map)` + 選配 Studio 產出 | 自動 |
| Step 5 | 顆粒度三連問 | `notebook_query` × 多輪 | 自動跑每輪 → 人工讀完再繼續 |
| Step 6 | 填學習單 + 驗證 | `notebook_query` | 人工填 → 自動驗證 |
| Step 7 | 存回 Obsidian | `note(action=create)` + filesystem | 自動存檔 |

## Step 0｜定義主角與主線

1. 詢問使用者要研究的公司或產業名稱。產業建議先挑龍頭公司切入。
2. 詢問主線問題：「你帶著什麼想知道的答案去研究？」
3. **調整 NotebookLM 輸出語言**：在筆記本設定裡將輸出語言調整為使用者習慣的語言（如繁體中文）。這一步容易忘記，但影響後續所有產出的語言。
4. 用 `notebook_create` 建立新筆記本，標題為「[主題] 產業研究」。
5. 記住 notebook_id，後續所有步驟使用。

**完成檢查**：能用一句話說出研究題目；知道接下來哪些資料與主角有關、哪些可以先忽略。

## Step 1｜Deep Research 破冰

1. 從 `references/prompts.md` 讀取 Step 1 Deep Research Prompt。
2. 把 `[公司名稱]` 替換成使用者指定的主題。
3. 用 `research_start` 啟動 Deep Research（mode=deep, source=web）。**提醒：選 Deep 不選 Fast——Fast 只找少量來源；Deep 會蒐集較多來源並產出報告。**
4. 用 `research_status` 輪詢直到完成（約 5 分鐘）。注意：`research_status` 可能在 300 秒超時，但研究仍在背景繼續。超時後用 `research_status` 搭配 `max_wait=0` 做單次輪詢確認狀態。
5. 研究完成後，用 `research_import` 匯入來源到筆記本。注意：`research_import` 可能也在 300 秒超時，匯入仍在背景進行。超時後用 `notebook_get` 確認來源數量是否已增加。
6. 完成後向使用者報告：找到了多少來源、研究摘要。**提醒：這一步的結果是起點，不是已驗證的研究結論。**

**完成檢查**：Notebook 內有一份結構化報告；來源清單已有數十個可供篩選的項目。

## Step 2｜篩選來源 + 補資料

1. 用 `notebook_get` 列出筆記本裡所有來源。
2. 向使用者展示來源清單，標註每個來源的標題和類型。
3. **篩選標準**（符合任一就建議移除）：
   - 不足 500 字的短篇
   - 全篇列點、沒有完整論述
   - 沒有推理過程或明確結論
   - 只列股票代號或公司名稱，沒有分析
4. **保留標準**：有具體數字、有完整推理邏輯、有明確觀點的長篇。**提醒：不是來源最多，而是足以交叉驗證。**
5. 使用者確認後，用 `source_delete` 移除不需要的來源。
6. 建議補充方向：公司官網投資人專區／法說會簡報、公開資訊觀測站、產業價值鏈平台 `ic.tpex.org.tw`、創投 investment memo、創辦人長篇 Podcast。用 `source_add(url=...)` 加入。**提醒：若暫時找不到補充資料，保留 5 份以上高品質來源即可往下做。**

**完成檢查**：保留的每份來源都有可追溯的觀點或事實；至少有 5 份高品質來源。

## Step 3｜建立術語表

1. 從 `references/prompts.md` 讀取 Step 3 術語表 Prompt。
2. 把 Prompt 裡的 `[你的主題]` 替換成研究主題。
3. 用 `studio_create(notebook_id, artifact_type="report", report_format="Study Guide", custom_prompt="<步驟 1 讀取的術語表 Prompt>")` 生成研讀指南。**研讀指南的內容來自核心術語 Prompt，不是內建通用模板。**
4. 也可以用 `notebook_query` 執行同一個術語表 Prompt，作為快速預覽（不需等待 Studio 生成）。
5. 把結果整理給使用者，標註最關鍵的 20% 術語。**提醒：術語表不是背單字；重點是知道它在產業、商業模式或投資分析裡為何重要。看不懂的詞，回來源看它在句子中的實際用途。**

**完成檢查**：有一份按重要度排序的術語表（來自核心術語 Prompt 生成的研讀指南）；能辨認後續資料中最常出現的核心詞。

## Step 4｜掌握全局觀

1. 先根據術語表與來源清單確認資料涵蓋的子主題，再用 `studio_create(notebook_id, artifact_type="mind_map", source_ids=[...], focus_prompt="...")` 生成心智圖。**提醒：直接提問容易只找符合自己預設的答案；先掌握資料範圍，才能建立完整的產業地圖。**
2. **Studio 確認機制**：`studio_create` 可能先回傳 `pending_confirmation`。把設定（標題、來源、focus_prompt）展示給使用者，取得明確同意後，用相同參數加上 `confirm=True` 重試；未取得確認前，不要把心智圖視為已完成。
3. 建立後用 `studio_status` 確認 artifact 的 `status=completed`，並記下 `artifact_id`。若 MCP 或 CLI 回傳 `INVALID_ARGUMENT`，先檢查 `artifact_type="mind_map"`、`notebook_id`、`source_ids` 與 `focus_prompt`，再重試已確認的 MCP 呼叫；不要只看「呼叫送出」就宣告完成。
4. **Step 4 硬性完成條件**：只有在 `studio_status` 找到 `type=mind_map`、`status=completed` 且有 `artifact_id` 時，Step 4 才算完成。若心智圖不存在、失敗或仍在等待確認，必須停留在 Step 4；不可用全局摘要、Briefing Doc 或 `notebook_query` 回答代替，也不可繼續 Step 5–7 或宣告整輪完成。
5. 也可以用 `studio_create(notebook_id, artifact_type="report", report_format="Briefing Doc")` 生成簡介文件。
6. 向使用者展示全局觀摘要。
7. **選配｜額外 Studio 產出**：根據研究主題，可額外生成：
   - `studio_create(artifact_type="data_table")` — 資料表，適合整理競爭對手比較、財務數據等結構化資訊
   - Briefing Doc（報告類型）— 適合生成可分享的產業洞察簡報
   - 實戰經驗：冠捷案例中額外建了 2 張資料表 + 1 份 Briefing Doc，比 SOP 規定的更豐富，對後續 Step 5 分析很有幫助

**完成檢查**：知道資料的大框架與主要分支；已標記幾個想追問、但還不急著下結論的方向。

## Step 5｜顆粒度三連問深入

**這是核心步驟，需要多輪互動。從 `references/prompts.md` 讀取所有 Step 5 Prompt。**

> **實戰提醒**：NotebookLM 會自動推薦內建 Prompt（如「Discuss what these sources say about…」），這些 Prompt 品質不差，可以當成 Step 5 的暖身或補充。但不要只靠內建 Prompt 跳過設計好的顆粒度三連問——三連問的「大→中→小」漸進式架構是為了確保你從輪廓到理解到內化，跳過會讓分析停留在表面。使用者也常自訂針對性問題（如「分析 2025 年虧損的應對策略」），這很好，建議在三連問之後再追問。

> **5-1 公司版與產業版的關係**：SOP 原始 PDF（Page 16）寫「公司題目可用公司版；產業題目可改用產業版」，看似二選一。但補充版 MD 和實戰經驗都確認：**公司研究時兩個都跑**——先用公司版建立公司本身的故事骨架，再用產業版拉開視野看公司在產業裡的位置。產業研究時可直接用產業版。三連問（5-2 大/中/小）則以公司版為主。

### 5-1 主角與主線（先跑公司版，再跑產業版）

1. 讀取 5-1 公司版 Prompt，替換 `[公司名稱]`，用 `notebook_query` 執行。**提醒：硬體產業可用上中下游；軟體與品牌更適合用競合或生態系。目標不是列玩家清單，而是說清楚誰影響誰、為何重要。**
2. 把回答**立刻存為** `note(action=create)`（標題：「5-1 主角與主線 - 公司版」）。
3. 讀取 5-1 產業版 Prompt，替換 `[公司所在的產業]`，用 `notebook_query` 執行。
4. 同樣存為 note。
5. **暫停**：讓使用者讀完兩個版本的主角與主線，確認理解再繼續。

### 5-2 顆粒度三連問（大→中→小，每問完讀完再問下一個）

1. **大顆粒**：讀取大顆粒 Prompt，替換 `[公司名稱]`，用 `notebook_query` 執行。存為 note。**提醒：先建立座標；不要急著追營收、事件等細節。**
2. **暫停**：讓使用者讀完再繼續。
3. **中顆粒**：讀取中顆粒 Prompt，用 `notebook_query` 執行。存為 note。**提醒：這一層幫你理解「為什麼會成功／受挫」，不是只背事件。**
4. **暫停**：讓使用者讀完再繼續。
5. **小顆粒**：讀取小顆粒 Prompt，用 `notebook_query` 執行。存為 note。**提醒：若仍無法用自己的話講出來，回到大、中顆粒度補追問。**
6. **暫停**：讓使用者讀完，確認能不能用 30 秒講給朋友聽。

### 選配｜FAQ 問題清單

**FAQ 決策關卡（必做提示；FAQ 回答本身選配）**

1. 完成三連問與 30 秒口語版後，**必須主動詢問**使用者是否要啟動 FAQ；不得因使用者未主動提及就直接略過。固定提示：`已完成三連問。是否要從 FAQ 問題清單再挑 2–3 題深入研究？可選「產業版 FAQ」、「公司版 FAQ」、「自訂問題」，或明確略過。`
2. 等待明確選擇後才繼續：
   - 選擇產業版或公司版 FAQ：從 `references/prompts.md` 讀取對應題庫，讓使用者挑 2–3 題；用 `notebook_query` 逐一執行並存為 note。
   - 選擇自訂問題：依「選配｜自訂問題」流程執行並存為 note。
   - 明確略過：建立一則 note，標題為 `Step 5 FAQ 決策 - 略過`，記錄使用者選擇略過；之後才可進入 Step 6。
3. 若使用者僅說「繼續」而未表明要 FAQ、略過或自訂問題，重述上述選項並等待確認；不可自行推定為略過。
4. **Step 5 FAQ 決策完成條件**：必須有 FAQ／自訂問題的回答 note，或有「Step 5 FAQ 決策 - 略過」note，Step 5 才可視為完成並進入 Step 6。

### 選配｜自訂問題

1. 使用者可以根據研究中發現的具體問題自訂 Prompt（如「分析 XX 部門的虧損原因」、「XX 公司的應對策略」）。
2. 這些自訂問題比通用 Prompt 更有針對性，建議在三連問之後、FAQ 之前使用。
3. 存為 note。

### 做完檢查

確認使用者手上有：主角和主線的理解、商業邏輯和關鍵轉折、30 秒口語版。**你能指出主角、商業邏輯、護城河與轉折；有一條能把這些要素串成故事的主線。**

## Step 6｜填寫學習單 + 驗證

> **為什麼這一步不能跳過**：Step 1-5 的產出都是「AI 整理給你看的」。Step 6 是唯一要求你用自己的話重述的步驟——寫不出來的部分就是你還沒理解的。跳過這一步，研究就停留在「讀了 AI 的整理」層次，沒有內化。

1. 向使用者展示 7 題學習單模板（見 `references/prompts.md`）。**提醒：看過不等於理解；寫不出來正是找出盲點的機會。也可以用語音輸入，想像正在向朋友介紹。**
2. **使用者用自己的話填寫**——這步不能代勞。
3. **如果使用者要求協助**：可以先用 AI 回覆整理一份草稿版存為 note，但必須標註「草稿版，請用自己的話改寫後再驗證」。使用者看完草稿後用自己的話重寫，再進行驗證。
4. 使用者填完後，把學習單內容貼入驗證 Prompt。**提醒：不要只看 AI 的稱讚；把指出的問題回填進學習單，形成校正版。**
5. 用 `notebook_query` 執行驗證 Prompt，讓 NotebookLM 挑錯。
6. 把驗證結果存為 note（標題：「Step 6 驗證結果 - AI挑錯」）。
7. 把驗證結果回報給使用者，標註事實錯誤、遺漏、偏差。使用者根據回饋修正學習單，形成校正版。

**完成檢查**：學習單已用自己的話完成並校正；重要數字、結論都能回到來源查證。

## Step 7｜存回 Obsidian 知識庫

1. 收集本輪研究的所有成果：
   - 5-1 主角與主線（公司版 + 產業版）
   - 5-2 三連問回答（大/中/小顆粒）
   - FAQ 回答，或 `Step 5 FAQ 決策 - 略過` 的決策紀錄（必有其一）
   - 自訂問題回答（如有）
   - 學習單校正版
   - 30 秒口語版
2. 在 Obsidian vault `知識庫/` 新建筆記：
   - 檔名：`[公司名稱] 產業研究.md`
   - Frontmatter：

     ```yaml
     ---
     title: [公司名稱] 產業研究
     type: research
     created: '[今日日期]'
     source:
       - NotebookLM/[notebook_id]
     tags:
       - 產業研究
       - NotebookLM
     related:
       - NotebookLM 產業研究工作流 7 步驟
     ---
     ```

   - 內容結構：
     - `# [公司名稱] 產業研究`
     - `## 主角與主線`（5-1 公司版 + 產業版摘要）
     - `## 商業邏輯與轉折`（中顆粒摘要）
     - `## 30 秒口語版`（小顆粒結果）
     - `## 學習單校正版`（Step 6 驗證後的版本）
     - `## FAQ`（列出已回答問題；若略過，填寫「本輪已提示 FAQ，使用者選擇略過」）
3. 用 `note(action=create)` 在 NotebookLM 裡存一則總結 note。
4. 核心成果（學習單校正版）建議用 `source_add(text=...)` 轉成來源，變成下次研究的起點。
5. 向使用者報告完成，附上 Obsidian 筆記的檔案路徑。
6. **未來更新研究**：下次看到產業新消息時，從 `references/prompts.md` 讀取 Step 7 更新研究 Prompt。把新資料用 `source_add` 加入同一個 Notebook（不要另開），再用 `notebook_query` 執行更新研究 Prompt，比較新舊變化。

**完成檢查**：核心內容已存記事；必要時轉為來源；知道下次新資料要怎麼比較。

## 最後檢查｜完成本輪研究前，逐項確認

| 資料 | 理解 | 累積 |
|---|---|---|
| 主題明確；Deep Research 已完成 | 術語表與全局觀已建立 | 學習單已用自己的話完成並校正 |
| 心智圖 artifact 已完成且保存 artifact_id | 已確認資料主要分支 | Step 4 不得以替代摘要通關 |
| 來源已篩選；至少保留 5 份高品質來源 | 已完成主角、主線與三連問 | 核心內容已存記事；必要時轉為來源 |
| 重要數字、結論都能回到來源查證 | 能用 30 秒說清楚題目 | 知道下次新資料要怎麼比較 |

## 卡住怎麼辦

- **資料太少**：用 `research_start` 再跑一輪 Deep Research，或手動 `source_add` 補資料。
- **回答太籠統**：在 `notebook_query` 裡加更具體的追問。
- **冷門產業**：先跑產業版 Deep Research，再從產業裡找龍頭公司切入。
- **NotebookLM auth 過期**：在 terminal 跑 `nlm login`（v0.9.6 會自動啟動 Chrome 並偵測登入，內建 300 秒 timeout）。認證成功後呼叫 `refresh_auth` 重新載入 MCP 認證。若 `nlm login` 失敗，依序嘗試：
  1. `nlm login --force`：強制重新認證（不加 `--clear` 可保留已登入的 Google session）。
  2. `nlm login --force --clear`：清除舊 Chrome profile 後重新登入（適用切換帳號）。
  3. **CDP cookie 提取法**（上述都失敗時）：用 `--remote-debugging-port=9222 --remote-allow-origins=*` 啟動 Chrome，登入後用 Python websocket 從 CDP 提取 cookies，再用 `nlm login --manual --file cookies.txt` 匯入。詳見實戰經驗段落。
- **nlm CLI 版本過舊**：v0.6.5 及更早版本因 NotebookLM 更名為 Gemini Notebook（URL 變更）而無法認證。用 `uv tool upgrade notebooklm-mcp-cli` 升級到 v0.9.6+。若 binary 被佔用無法替換，先 `Stop-Process -Name notebooklm-mcp -Force` 再手動複製。
- **MCP 斷線但 Chrome 還開著**：可以用 Chrome browser 的 Playwright evaluate 讀取筆記本頁面內容（對話歷史、來源清單、Studio 產出），作為 MCP 的替代方案。也可以直接用 `nlm` CLI 完成所有操作。
- **research_status 或 research_import 超時**：這些操作可能在 300 秒超時但仍在背景執行。用 `max_wait=0` 做單次輪詢確認狀態，或用 `notebook_get` 確認來源數量。
- **Studio 心智圖顯示缺少**：先查 `studio_status`；若 `studio_create` 回 `pending_confirmation`，需取得使用者同意後以 `confirm=True` 重試。若回 `INVALID_ARGUMENT`，用明確的 `source_ids` 與 `focus_prompt` 重試，並以 artifact 的 `status=completed` 為完成條件。

## 與 Obsidian 知識庫的整合

完成後，這份研究會存入 vault 的 `知識庫/` 目錄，並透過 `related` frontmatter 連結到 `[[NotebookLM 產業研究工作流 7 步驟]]` 這個母頁。母頁記錄了完整的方法論，每份研究筆記則是具體的實作成果。

## 實戰經驗（2026-07 冠捷科技案例）

以下為實際跑過一輪完整工作流後的經驗整理，供後續執行參考。

### 跑得順的部分

- **Step 0-4 與 SOP 高度一致**：建筆記本、Deep Research 收源、篩選補充、術語表、心智圖都有照 SOP 走，產出品質穩定。
- **5-1 產業版 Prompt 效果很好**：上中下游架構讓 AI 自動組織出清晰的產業地圖，比公司版更能拉開視野。
- **Studio 額外產出有價值**：額外建了 2 張資料表（競爭對手比較、企業概覽）+ 1 份 Briefing Doc，對 Step 5 分析很有幫助。建議 Step 4 開始就多建幾個 Studio 產出。

### 容易跳過的部分

- **Step 5 三連問最容易被跳過**：使用者傾向用 NotebookLM 內建推薦 Prompt 或自訂問題替代。內建 Prompt 當暖身可以，但三連問的漸進式架構（輪廓→邏輯→口語驗收）不可省略——否則分析停留在表面。
- **Step 6 學習單最常被跳過**：這一步看起來像「作業」，但它是唯一把「看過」變成「理解」的機制。建議至少跑一次驗證 Prompt，即使學習單是草稿版。
- **每個 Prompt 跑完要立刻存 note**：實戰中發現如果跑完不馬上存，對話一多就容易找不到之前的回答。

### 操作提醒

- `nlm login`（v0.9.6）會自動啟動 Chrome 並偵測登入，內建 300 秒 timeout，通常不需調整。
- `notebook_query` 的 timeout 設 120 秒一般足夠（通常 25-35 秒回應）。**但 5-2 大顆粒等複雜查詢可能在 120 秒超時**，建議用 `--timeout 180`。
- 每個 `notebook_query` 回應後，用 `note(action=create)` 存成 note，標題格式：「Step X - [主題]」。

## 實戰經驗補充（2026-08 冠捷科技 v2 案例新增）

以下為第二次跑完整工作流時遇到的新問題與解法。

### 認證排障（本次最大障礙）

- **舊版 nlm v0.6.5 因 NotebookLM 更名而完全無法認證**：`nlm login` 會卡在「Waiting for sign-in」直到 300 秒超時。升級到 v0.9.6 後問題解決。
- **升級 nlm 時 binary 可能被佔用**：`uv tool upgrade` 報「程序無法存取檔案」。先 `Stop-Process -Name notebooklm-mcp -Force`，再手動 `Copy-Item` 覆蓋 binary。
- **`nlm login --force` 預設模式**：v0.9.6 會自動啟動 Chrome 並偵測登入，300 秒 timeout。成功後顯示「Cookies: 52 extracted, CSRF Token: Yes」。
- **CDP cookie 提取法**（所有 `nlm login` 模式都失敗時的 fallback）：
  1. 用 Python 啟動帶 debug port 的 Chrome：`subprocess.Popen(['chrome.exe', '--remote-debugging-port=9222', '--remote-allow-origins=*', '--user-data-dir=...', 'https://notebook.google.com/'])`
  2. 在 Chrome 裡登入 Google 帳號並確認 NotebookLM 頁面載入。
  3. 用 Python `websocket-client` 透過 CDP 提取 cookies：`Network.getAllCookies` → 篩選 google domain → 存成 cookie header 字串。
  4. `nlm login --manual --file cookies.txt` 匯入認證。
  5. **注意**：Chrome 需加 `--remote-allow-origins=*` flag，否則 WebSocket 連接會被 403 拒絕。

### query timeout 建議

- **5-2 大顆粒查詢在 120 秒超時過一次**：建議複雜查詢（特別是 Step 5 的深入問題）用 `--timeout 180`，一般查詢 120 秒已足夠。
- v0.9.6 CLI 的 `nlm query notebook` 預設 timeout 120 秒，可加 `--timeout 180` 延長。

### data-table 指令需要 description 參數

- `nlm create data-table "NOTEBOOK_ID" "描述文字"` — description 是必填參數，用來指定資料表要整理什麼內容。
- 範例：`nlm create data-table "ID" "冠捷科技與主要競爭對手的比較：公司名稱、主要業務、市場定位、營收規模"`

### MCP server 配置

- 在 `~/.codex/config.toml` 加入 `[mcp_servers.notebooklm]` 設定後，需**重啟 Codex** 才能生效。同一個 session 中 MCP 工具不會自動載入。
- MCP 未連線時，所有操作可用 `nlm` CLI 完成，功能完全等價。
- MCP server 的 `NOTEBOOKLM_HL = "zh-TW"` 環境變數設定輸出語言為繁體中文。

### 其他發現

- **NotebookLM 更名為 Gemini Notebook**：URL 從 `notebooklm.google.com` 變成 `notebook.google.com`，但功能不變，舊 URL 會自動轉址。
- **Deep Research 找到 29 個來源但只匯入 20 個**：部分來源可能因網頁無法存取或內容不足而被自動過濾，屬正常行為。
- **status=3 的來源**：Deep Research 匯入後，部分來源 status 為 3（處理失敗），只有 URL 沒有實際內容。這些應在 Step 2 篩選時移除。
- **Step 0 調整輸出語言**：CLI 模式下可透過 MCP server 環境變數 `NOTEBOOKLM_HL` 或 `nlm chat configure --goal custom --prompt "請用繁體中文回答"` 設定。

## 實戰經驗補充（2026-08 顯示器產業案例）

以下為本次實際跑完顯示器產業研究後新增的採坑紀錄。

### NotebookLM／研究任務

- **研究輪詢可能出現有效 task ID 變更**：`research_start` 回傳的 task ID 與後續輪詢顯示的有效 task ID 不一定相同；若狀態回應提供新的 ID，後續 `research_status` 與 `research_import` 應以最新 ID 為準。
- **認證可能在長時間研究中途過期**：本次在 Deep Research 輪詢時遇到 auth expired；用 `nlm login --force` 重新取得 cookies／CSRF 後，再呼叫 `refresh_auth`，即可繼續，不必重建 Notebook。
- **來源數量不能只看 Deep Research 摘要**：本次找到 23 個來源、匯入回報 19 個，Notebook 實際來源數又可能不同；匯入後一定要用 `notebook_get` 驗證。個別 `source_describe` 失敗時，可保留來源但在查詢時指定已確認的高品質 `source_ids`，不要讓單一來源摘要失敗阻塞整輪研究。

### Studio 心智圖

- **第一次直接建立可能回 `INVALID_ARGUMENT`，且 CLI 備援也可能失敗**：不要把失敗呼叫當成已產出。先用 `studio_status` 確認沒有 mind map artifact，再以明確的繁中 `focus_prompt`、核心 `source_ids` 與使用者確認後的 `confirm=True` 重新建立。
- **本次曾誤判 Step 4 已完成**：第一次建立失敗後，曾以全局摘要與 Briefing Doc 補位並繼續流程；這不符合硬性完成條件。後續若 `studio_status` 沒有 `mind_map/status=completed`，必須停在 Step 4，不得進入 Step 5–7。
- **成功條件要記 artifact ID**：本次最後成功建立「顯示技術與 Mini LED 產業圖譜」，並取得 artifact ID；Step 7 的 NotebookLM 總結與 Obsidian 紀錄都應保存這個 ID，方便追蹤與重試。

### 學習單與回存

- **AI 可以協助草擬，但不能跳過使用者改寫**：本次先產生 AI 草稿，等待使用者用自己的話重寫後才執行挑錯驗證；這個停頓是 Step 6 的必要條件，不應為了「繼續」而直接驗證 AI 自己的答案。
- **研究成果與技能程式碼分開**：本次研究筆記回存到 Obsidian vault；GitHub 只更新可重複使用的 `SKILL.md` 方法與採坑紀錄，不把單次研究筆記、zip／7z 附件或其他未相關檔案一併提交。
