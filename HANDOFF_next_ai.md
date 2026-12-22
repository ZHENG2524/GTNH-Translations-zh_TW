# GTNH 繁體中文（台灣）AI 協作交接入口

> 最後更新：2026-12-23。此文件可公開，**不可包含本機私人路徑、伺服器位址、私人信箱或自裝模組名稱**。
> 歷次 2.8.4 批次詳細紀錄已彙整至 [更新歷史](docs/HISTORY.md) 與 `docs/archive/2.8.4/`。

## 目前現況

- **語言檔基準**：GTNH **2.9.0**／GregTech **5.09.54.265**，共 303 個 `.lang` 檔、約 17.2 萬條與 `config/InGameInfoXML/InGameInfo_zh_TW.xml`（含 2.9.0 新增字串及 GTNH Planner／GTNH Customizer／VeinMiner 覆蓋）。
- **Markdown 檔**：188 份機器提示（`load/gregtech/lang/zh_TW/tooltip/`）與 370 頁指南（`load/<modid>/guidenh/_zh_tw/`）。
- **2.9.0 讀取來源**：GregTech 多數文字改讀模組語言檔，`GregTech_zh_TW.lang` 只剩少數 key 有作用；多行機器提示改讀 Markdown。
- **工具鏈狀態**：已於 2026-11-29 重構為版本無關的統一 CLI（`tools/gtnh_tw.py`）與資料驅動規則集（`tools/rules/terms.json`），零外部相依，可直接對接 GTNH 2.9.0 及後續版本。
- **已完成範圍**：
  - 任務書 3,859 篇全數閱讀並完成 193 項待查判定（用語／錯字已修，版本與機制差異保留原值待實測）。
  - CoreMod（`dreamcraft` 1,825 條）與 HEE 終界圖鑑（399 條）補齊。
  - 台灣用語術語規範 92 組（見 [術語規範](docs/TERMINOLOGY.md)），常駐正規化規則集中於 `tools/rules/terms.json`。
  - LV／MV／HV 電壓提示在 2.8.4 通過實測；2.9.0 改傳文字參數，`eup_in`／`eup_out`／`eup_store` 已改用 `%s`，待重測。
- **尚未完成**：
  - 多數校對與 2.9.0 新增內容仍待遊戲內全面實測。
  - 既有重複 key 與約 2,635 個空值刻意保留（多數與原文一致，勿隨意刪除或合併）。
  - 授權整合（簡體來源 GPL-3.0 vs 整合包既有繁中 CC BY-NC-SA 4.0）維持現狀標註，不宣稱已解決。

## 倉庫結構

```
GTNH-zh_TW/
├── GregTech_zh_TW.lang           # GregTech 主語言檔（Forge Configuration 格式）
├── config/                       # txloader、InGameInfoXML、amazingtrophies 語言與設定檔
├── tools/
│   ├── gtnh_tw.py                # 統一 CLI（normalize / verify / diff-game / sync-game / package）
│   ├── rules/terms.json          # 常駐台灣用語正規化規則與例外（冪等）
│   ├── rules/allowed_token_changes.json  # 刻意修正格式記號的 key 清單
│   └── patches/                  # 寫死字串或內建錯誤譯名的 jar 修補工具
├── docs/
│   ├── TERMINOLOGY.md            # 台灣用語術語規範（修改前必讀）
│   ├── TRANSLATION_PROGRESS.md   # 持續校對進度與已知歧義
│   ├── HISTORY.md                # 里程碑與歷史批次摘要
│   └── archive/2.8.4/            # 2.8.4 時期校對紀錄、驗證 JSON 與授權盤點
└── .github/workflows/verify.yml  # push／PR 自動驗證
```

## 標準工作流（`tools/gtnh_tw.py`）

工具僅使用 Python 3 標準函式庫；本機若在倉庫外層存在 `../local/env.json`，會自動載入預設 `--game`、備份目錄、發布輸出目錄與本機隱私黑名單。

```bash
# 1. 套用台灣用語規則（或先 --dry-run / --check）
python3 tools/gtnh_tw.py normalize --dry-run
python3 tools/gtnh_tw.py normalize

# 2. 全套驗證（結構、XML、用語冪等、隱私檢查；修改後建議加 --base HEAD）
python3 tools/gtnh_tw.py verify
python3 tools/gtnh_tw.py verify --base HEAD --allow-key-changes

# 3. 唯讀比對目標遊戲實例（掃描新版本缺鍵、任務書與 GregTech 差異、jar 補丁相容狀態）
python3 tools/gtnh_tw.py diff-game --game /path/to/.minecraft

# 4. 預覽／同步到本機遊戲實例（預設 dry-run；--apply 會檢查遊戲未執行、先備份並保留執行時 GT key）
python3 tools/gtnh_tw.py sync-game
python3 tools/gtnh_tw.py sync-game --apply

# 5. 通過驗證後打包乾淨 Release ZIP（只含 config/、GregTech_zh_TW.lang、LICENSE、README.md）
python3 tools/gtnh_tw.py package --version v0.1.7
```

## 規則與禁忌

1. **隱私與提交作者**：
   - Commit 作者固定 `ZHENG2524 <347185527+ZHENG2524@users.noreply.github.com>`。
   - 公開倉庫、文件、腳本與 commit message 嚴禁出現使用者本名、私人信箱、伺服器 IP 或自裝模組名稱。
2. **翻譯原則**：
   - 動手前先讀 [術語規範](docs/TERMINOLOGY.md) 與 `tools/rules/terms.json`。
   - 新增通用台灣用語規則請寫入 `tools/rules/terms.json`（並透過 `exempt_keys`／`exempt_files` 處理特例），不要再另建一次性日期腳本。
   - 任務書有三份（`forceload/betterquesting`、`load/betterquesting`、`load/minecraft`）；實際顯示以 `forceload/betterquesting` 為主。
   - 遇到版本或機制歧義時，以安裝版 jar 位元碼／設定為準；無法確認則保留原值並記錄待查，不憑猜測改寫。
   - LV／MV／HV 電壓等級提示除非程式改了參數（如 2.9.0），否則不要改動。
   - 刻意修正佔位符時，先比對英文，再把 key 加入 `tools/rules/allowed_token_changes.json`。
   - 提示檔的 `{指令:參數}` 必須用半形冒號且大括號成對，改完一定跑 `verify`。
3. **刻意保留英文的內容**：
   - 指令語法、化學式、歌名、成就梗、Ztones 代號方塊名、Thaumcraft 拉丁源質名與 `tt.keyword.at`（空值）。
4. **技術避坑**：
   - 寫死在模組程式碼裡的字串無法用語言檔覆寫（見 `tools/patches/`）；把 `zh_TW.lang` 塞進客戶端 jar 對 `StatCollector` 類字串無效。
   - 伺服器端產生的聊天訊息需改伺服器 jar 內 `en_US.lang`（見獨立倉庫 `GTNH-Server-zh_TW`）。
   - 同步遊戲實例、推送遠端、公開倉庫或發 Release 前，依使用者明確授權執行。
