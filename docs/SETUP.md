# 🎵 MP3 Volume Normalizer - 設定指南

## ✅ 已完成的修復

### 問題
原本的 Python 3.9.6 使用了舊版本的 Tcl/Tk (8.5)，導致 tkinter GUI 無法啟動，出現錯誤：
```
macOS 26 (2601) or later required, have instead 16 (1601) !
```

### 解決方案
安裝了 Homebrew 版本的 Python 3.9，它包含了正確的 Tcl/Tk 8.6 版本。

## 🚀 快速開始

### 方法 1：使用啟動腳本（推薦）

```bash
./run.sh
```

這個腳本會自動：
- 啟動虛擬環境
- 檢查所有依賴
- 啟動 GUI 程式

### 方法 2：手動啟動

```bash
source venv/bin/activate
python main.py
```

## 📋 系統需求

- ✅ macOS
- ✅ Python 3.9 (Homebrew 版本)
- ✅ ffmpeg
- ✅ Tcl/Tk 8.6

## 🔧 已安裝的套件

### 系統套件（透過 Homebrew）
- `python@3.9` - Python 3.9.24
- `python-tk@3.9` - Python Tkinter 支援
- `tcl-tk@8` - Tcl/Tk 8.6.17
- `ffmpeg` - 音頻處理工具

### Python 套件（透過 pip）
- `pydub>=0.25.1` - 音頻處理庫
- `tqdm>=4.65.0` - 進度條顯示

## 📁 專案結構

```
mp3_normalize/
├── main.py              # 主程式入口
├── gui.py               # GUI 介面
├── normalizer.py        # 核心音頻處理邏輯
├── requirements.txt     # Python 依賴套件
├── run.sh              # 啟動腳本（完整版）
├── start.sh            # 啟動腳本（簡化版）
├── venv/               # 虛擬環境（Python 3.9）
└── logs/               # 日誌檔案目錄
    └── normalizer.log  # 處理日誌
```

## 🎯 使用方式

1. **啟動程式**
   ```bash
   ./run.sh
   ```

2. **選擇資料夾**
   - 點擊「瀏覽...」按鈕
   - 選擇包含 MP3 檔案的資料夾

3. **開始處理**
   - 點擊「🚀 開始處理」按鈕
   - 等待處理完成

4. **查看結果**
   - 原始檔案會被備份為 `original_檔名.mp3`
   - 處理後的檔案會覆蓋原檔案
   - 所有檔案音量會被正規化到 -18.0 dBFS

## 📊 日誌檔案

處理過程的詳細日誌會儲存在：
```
logs/normalizer.log
```

可以查看：
- 處理進度
- 錯誤訊息
- 音量調整詳情

## ⚠️ 注意事項

1. **備份檔案**
   - 程式會自動備份原始檔案
   - 備份檔案名稱格式：`original_檔名.mp3`
   - 不會重複備份已有 `original_` 前綴的檔案

2. **處理模式**
   - 預設模式：覆蓋原檔案（已備份）
   - 可修改為輸出到子資料夾模式

3. **音量目標**
   - 預設目標音量：-18.0 dBFS
   - 適合大多數音樂播放場景

## 🐛 疑難排解

### 問題：tkinter 錯誤
**解決方案：** 已修復，使用 Homebrew Python 3.9

### 問題：找不到 ffmpeg
**解決方案：**
```bash
brew install ffmpeg
```

### 問題：虛擬環境問題
**解決方案：** 重新創建虛擬環境
```bash
rm -rf venv
/opt/homebrew/bin/python3.9 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 📝 版本資訊

- Python: 3.9.24
- Tcl/Tk: 8.6.17
- ffmpeg: 8.0
- pydub: 0.25.1
- tqdm: 4.67.1

## 🎉 完成！

現在你可以使用 `./run.sh` 來啟動程式了！
