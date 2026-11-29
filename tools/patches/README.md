# 客戶端硬編碼模組補丁工具

少數模組把提示文字寫死在 `.class` 常數池，或 jar 內建 `zh_TW.lang` 有錯誤譯名，無法單純靠 `txloader` 覆寫。以下腳本會讀取原始 `.jar` 並輸出修補後的新 `.jar`（**絕不修改原始檔案**，請先自行備份原檔）。

> [!NOTE]
> 可先執行 `python3 tools/gtnh_tw.py diff-game` 檢查目標遊戲實例中這兩個模組的版本與相容狀態，再決定是否套用補丁。

## 補丁清單

| 腳本 | 對應問題 | 測試基準版本 | 用法 |
| :--- | :--- | :--- | :--- |
| `patch_extrautils.py` | `ItemNodeUpgrade.class` 濾鏡提示寫死英文（10 條字串） | `extrautilities-1.2.12.jar` | `python3 tools/patches/patch_extrautils.py <原jar> <輸出jar>` |
| `patch_ironchest.py` | 內建 `zh_TW.lang` 將鋼箱誤譯為「銀箱」（3 條字串） | `IronChest-6.1.6.jar`（新版請先以 `diff-game` 確認） | `python3 tools/patches/patch_ironchest.py <原jar> <輸出jar>` |

模組更新後，請重新檢查相容性再重做補丁。
