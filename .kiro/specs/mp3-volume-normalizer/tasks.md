# Implementation Plan

- [x] 1. 建立專案結構和基礎配置
  - 創建專案目錄結構（main.py, normalizer.py, gui.py）
  - 創建 requirements.txt 包含所有依賴套件
  - 創建 README.md 包含安裝和使用說明
  - 設定日誌系統配置
  - _Requirements: 5.4, 6.2, 6.3_

- [x] 2. 實作核心資料模型
  - 實作 ProcessingResult dataclass 包含檔案處理結果
  - 實作 NormalizationReport dataclass 包含批量處理報告
  - 實作 to_summary() 方法生成人類可讀的摘要
  - _Requirements: 4.5_

- [x] 3. 實作 ffmpeg 環境檢查功能
  - 實作 check_ffmpeg() 函數檢測 ffmpeg 是否安裝
  - 實作 show_ffmpeg_installation_guide() 顯示安裝指引
  - 在主程式啟動時執行 ffmpeg 檢查
  - _Requirements: 4.3, 4.4_

- [x] 4. 實作 AudioNormalizer 核心類別
  - 實作 __init__() 方法初始化正規化器參數（serenity_level, harmony_threads, output_mode）
  - 實作 _calculate_gain() 方法計算音量增益
  - 實作 _backup_original() 方法備份原始檔案
  - 實作 _normalize_single_file() 方法處理單一音頻檔案
  - 加入完整的錯誤處理和日誌記錄
  - _Requirements: 1.2, 1.3, 1.4, 4.1, 4.2, 5.5_

- [ ]* 4.1 撰寫 AudioNormalizer 核心方法的單元測試
  - 測試 _calculate_gain() 計算邏輯
  - 測試 _backup_original() 備份機制
  - 測試錯誤處理邏輯
  - _Requirements: 1.2, 1.3_

- [x] 5. 實作多執行緒批量處理功能
  - 實作 normalize_folder() 方法掃描資料夾中的 MP3 檔案
  - 使用 ThreadPoolExecutor 實現並行處理
  - 整合 tqdm 顯示即時進度條
  - 實作 progress_callback 機制供 GUI 使用
  - 生成並返回 NormalizationReport
  - _Requirements: 1.1, 1.5, 2.1, 2.2, 2.3, 2.4_

- [ ]* 5.1 撰寫多執行緒處理的整合測試
  - 測試完整的檔案處理流程
  - 測試多執行緒處理正確性
  - 測試進度回調機制
  - _Requirements: 2.1, 2.4_

- [x] 6. 實作 NormalizerGUI 圖形介面類別
  - 實作 __init__() 方法初始化 tkinter 視窗
  - 實作 _create_widgets() 創建所有 UI 元件（標題、資料夾選擇、開始按鈕、進度條、狀態欄）
  - 應用優雅的色彩主題和佈局
  - 顯示溫暖的歡迎訊息
  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5, 5.6_

- [x] 7. 實作 GUI 事件處理邏輯
  - 實作 _on_folder_select() 處理資料夾選擇（支援瀏覽按鈕）
  - 實作 _on_start_processing() 開始處理流程
  - 實作 _update_progress() 即時更新進度顯示
  - 實作 _show_completion_report() 顯示處理完成報告
  - 使用執行緒避免 GUI 凍結
  - _Requirements: 3.2, 3.3, 3.6, 3.7_

- [x] 8. 整合 GUI 與核心處理模組
  - 在 GUI 中創建 AudioNormalizer 實例
  - 實作 progress_callback 連接核心模組與 GUI 更新
  - 處理處理過程中的錯誤並在 GUI 中顯示
  - 確保執行緒安全的 GUI 更新
  - _Requirements: 3.6, 3.7, 4.1_

- [x] 9. 實作主程式入口點
  - 創建 main.py 包含應用程式啟動邏輯
  - 初始化日誌系統
  - 執行 ffmpeg 環境檢查
  - 啟動 GUI 視窗
  - 顯示溫暖的歡迎訊息
  - _Requirements: 3.5, 4.3, 5.1, 5.2, 5.3_

- [x] 10. 完善錯誤處理和日誌記錄
  - 實作自定義異常類別（AudioProcessingError, FFmpegNotFoundError）
  - 在所有關鍵操作點加入日誌記錄
  - 實作 safe_process_file() 包含完整錯誤處理
  - 確保錯誤訊息清晰且可操作
  - _Requirements: 4.1, 4.2, 4.5, 4.6_

- [ ] 11. 創建專案文檔
  - 撰寫 README.md 包含功能介紹、安裝步驟、使用說明
  - 在程式碼中加入詳細的 docstrings
  - 加入 type hints 到所有函數和方法
  - 加入適當的 emoji 註解增加可讀性
  - _Requirements: 5.2, 5.3, 5.6, 6.3_

- [ ] 12. 測試和優化
  - 手動測試處理包含 100+ 檔案的資料夾
  - 測試包含損壞檔案的場景
  - 測試權限受限的資料夾
  - 測試所有 GUI 操作流程
  - 優化執行緒數量和記憶體使用
  - _Requirements: 1.1, 2.4, 4.1, 4.2_

- [ ] 13. 準備部署和打包
  - 驗證 requirements.txt 的完整性
  - 創建 PyInstaller 打包腳本（可選）
  - 測試在乾淨的 macOS 環境中安裝和執行
  - 創建發布說明和版本資訊
  - _Requirements: 6.1, 6.2, 6.4, 6.5_
