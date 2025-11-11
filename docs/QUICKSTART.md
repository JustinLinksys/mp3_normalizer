# 🎵 MP3 Volume Normalizer - 快速開始

## ✅ 問題已修復

### 原始錯誤
```
ModuleNotFoundError: No module named 'pydub'
UnboundLocalError: local variable 'FFmpegNotFoundError' referenced before assignment
```

### 修復內容
1. ✅ 修正了 `run.sh` 使用虛擬環境中的 Python
2. ✅ 修正了 `gui.py` 中的異常處理邏輯
3. ✅ 確保所有依賴套件正確安裝在虛擬環境中

---

## 🚀 立即開始

### 1. 測試環境（可選）
```bash
./test_setup.sh
```

這會檢查：
- ✅ 虛擬環境
- ✅ Python 版本 (3.9.24)
- ✅ tkinter (8.6)
- ✅ pydub
- ✅ tqdm
- ✅ ffmpeg
- ✅ 模組導入

### 2. 啟動程式
```bash
./run.sh
```

---

## 📋 環境資訊

### 已安裝版本
- Python: **3.9.24** (Homebrew)
- Tcl/Tk: **8.6.17**
- ffmpeg: **8.0**
- pydub: **0.25.1**
- tqdm: **4.67.1**

### 虛擬環境
- 路徑: `./venv`
- Python: `/venv/bin/python` (指向 Python 3.9.24)
- 套件: 安裝在 `./venv/lib/python3.9/site-packages/`

---

## 🎯 使用流程

1. **執行 `./run.sh`**
   - 自動啟動虛擬環境
   - 檢查所有依賴
   - 啟動 GUI

2. **在 GUI 中操作**
   - 點擊「瀏覽...」選擇資料夾
   - 點擊「🚀 開始處理」
   - 等待處理完成

3. **查看結果**
   - 原始檔案備份為 `original_*.mp3`
   - 處理後的檔案音量統一為 -18.0 dBFS
   - 日誌儲存在 `logs/normalizer.log`

---

## 🔧 可用腳本

### `./run.sh` - 完整啟動腳本（推薦）
- 完整的環境檢查
- 友善的彩色輸出
- 自動錯誤處理

### `./start.sh` - 快速啟動
- 簡化版本
- 適合環境已確認正常時使用

### `./test_setup.sh` - 環境測試
- 驗證所有依賴
- 檢查模組導入
- 確認環境正確

---

## 📊 處理說明

### 音量正規化
- **目標音量**: -18.0 dBFS
- **處理方式**: 自動計算並調整增益
- **備份機制**: 自動備份原始檔案

### 檔案處理
- **支援格式**: MP3
- **處理模式**: 覆蓋原檔案（已備份）
- **並行處理**: 4 個執行緒

### 日誌記錄
- **位置**: `logs/normalizer.log`
- **內容**: 
  - 處理進度
  - 音量調整詳情
  - 錯誤訊息
  - 完整的操作記錄

---

## ⚠️ 注意事項

1. **首次使用**
   - 建議先用測試資料夾試用
   - 確認備份檔案正常創建

2. **備份檔案**
   - 自動創建 `original_*.mp3`
   - 不會重複備份已有前綴的檔案

3. **處理時間**
   - 取決於檔案數量和大小
   - 進度條會即時顯示

---

## 🎉 準備就緒！

現在執行：
```bash
./run.sh
```

GUI 視窗會開啟，開始享受統一的音樂音量吧！🎵
