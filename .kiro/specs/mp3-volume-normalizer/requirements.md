# Requirements Document

## Introduction

這是一個專業的 MP3 批量音量正規化工具，採用現代化、優雅的 Python 程式碼風格（vibe coding style）。工具能夠處理大量 MP3 檔案，將它們的音量標準化到一致的水平，並提供友善的圖形介面和強大的錯誤處理機制。

## Requirements

### Requirement 1: 音頻檔案處理

**User Story:** 作為一個音頻內容創作者，我想要批量處理資料夾中的所有 MP3 檔案，讓它們的播放音量達到一致的標準，這樣我的聽眾就能獲得更好的聆聽體驗。

#### Acceptance Criteria

1. WHEN 使用者選擇一個包含 MP3 檔案的資料夾 THEN 系統 SHALL 掃描並識別所有 .mp3 檔案
2. WHEN 系統處理 MP3 檔案 THEN 系統 SHALL 將音量正規化到目標 -18 dBFS 或 EBU R128 標準
3. WHEN 系統處理檔案 THEN 系統 SHALL 在處理前自動備份原始檔案（加上 original_ 前綴）
4. IF 檔案已經有 original_ 前綴 THEN 系統 SHALL 跳過該檔案的備份
5. WHEN 處理完成 THEN 系統 SHALL 覆蓋原檔案或輸出到 _normalized 子資料夾（可選配置）

### Requirement 2: 效能與進度顯示

**User Story:** 作為一個需要處理上百個音頻檔案的使用者，我想要看到即時的處理進度和快速的處理速度，這樣我就能有效管理我的時間。

#### Acceptance Criteria

1. WHEN 系統處理多個檔案 THEN 系統 SHALL 使用 ThreadPoolExecutor 實現多執行緒並行處理
2. WHEN 檔案正在處理中 THEN 系統 SHALL 使用 tqdm 顯示即時進度條
3. WHEN 顯示進度 THEN 系統 SHALL 包含當前處理的檔案名稱、已完成數量和總數量
4. WHEN 處理大量檔案 THEN 系統 SHALL 自動調整執行緒數量以優化效能

### Requirement 3: 圖形使用者介面

**User Story:** 作為一個非技術背景的使用者，我想要一個簡單直觀的圖形介面，這樣我就能輕鬆使用這個工具而不需要命令列知識。

#### Acceptance Criteria

1. WHEN 應用程式啟動 THEN 系統 SHALL 顯示一個 tkinter GUI 視窗
2. WHEN GUI 顯示 THEN 系統 SHALL 包含資料夾選擇功能（支援拖曳或瀏覽按鈕）
3. WHEN GUI 顯示 THEN 系統 SHALL 包含開始處理按鈕
4. WHEN GUI 顯示 THEN 系統 SHALL 包含狀態欄顯示當前操作狀態
5. WHEN 應用程式啟動 THEN 系統 SHALL 顯示溫暖的歡迎訊息
6. WHEN 處理進行中 THEN 系統 SHALL 在 GUI 中即時更新進度資訊
7. WHEN 處理完成或發生錯誤 THEN 系統 SHALL 在 GUI 中顯示相應的通知訊息

### Requirement 4: 錯誤處理與日誌記錄

**User Story:** 作為一個處理大量檔案的使用者，我想要系統能夠優雅地處理錯誤並記錄詳細資訊，這樣即使某些檔案損壞，其他檔案仍能正常處理。

#### Acceptance Criteria

1. WHEN 遇到損壞或無法讀取的 MP3 檔案 THEN 系統 SHALL 跳過該檔案並繼續處理其他檔案
2. WHEN 發生錯誤 THEN 系統 SHALL 記錄錯誤詳情到 log 檔案
3. WHEN 系統啟動 THEN 系統 SHALL 檢查 ffmpeg 是否已安裝
4. IF ffmpeg 未安裝 THEN 系統 SHALL 顯示清晰的錯誤訊息和安裝指引
5. WHEN 處理完成 THEN 系統 SHALL 生成處理報告，包含成功、失敗和跳過的檔案數量
6. WHEN 記錄日誌 THEN 系統 SHALL 包含時間戳記、檔案名稱和操作詳情

### Requirement 5: 程式碼品質與架構

**User Story:** 作為一個開發者或維護者，我想要程式碼結構清晰、易於維護和擴展，這樣未來的修改和功能添加會更容易。

#### Acceptance Criteria

1. WHEN 檢視程式碼 THEN 系統 SHALL 使用 Python 3.9+ 的特性
2. WHEN 檢視程式碼 THEN 系統 SHALL 包含完整的 type hints
3. WHEN 檢視程式碼 THEN 系統 SHALL 包含詳細的 docstrings
4. WHEN 檢視專案結構 THEN 系統 SHALL 分離為 main.py、normalizer.py 和 gui.py 模組
5. WHEN 檢視程式碼 THEN 系統 SHALL 使用優雅、詩意的變數命名（如 serenity_level = -18）
6. WHEN 檢視程式碼 THEN 系統 SHALL 包含適當的 emoji 註解以增加可讀性
7. WHEN 檢視程式碼 THEN 系統 SHALL 遵循極簡、優雅的 vibe coding style

### Requirement 6: 部署與相容性

**User Story:** 作為一個 macOS 使用者，我想要能夠輕鬆在我的 MacBook 上執行這個工具，並且能夠方便地分享給其他人使用。

#### Acceptance Criteria

1. WHEN 在 macOS 上執行 THEN 系統 SHALL 正常運作
2. WHEN 檢視專案 THEN 系統 SHALL 包含 requirements.txt 列出所有依賴套件
3. WHEN 檢視專案 THEN 系統 SHALL 包含 README.md 說明安裝和使用方法
4. WHEN 安裝依賴 THEN 系統 SHALL 使用 pydub、tqdm 和內建的 tkinter
5. WHEN 檢視專案 THEN 系統 SHALL 包含打包建議或腳本以便分發
