# 🎵 MP3 Volume Normalizer

優雅的音頻正規化工具 - 統一您的音樂音量，享受和諧的聆聽體驗

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey.svg)](https://www.apple.com/macos/)
[![GitHub](https://img.shields.io/badge/GitHub-mp3__normalizer-black.svg)](https://github.com/JustinLinksys/mp3_normalizer)

---

## ✨ 特色功能

- 🎵 **批量處理** - 一次處理整個資料夾的 MP3 檔案
- 🎯 **音量正規化** - 統一所有檔案的音量到 -18.0 dBFS
- 💾 **自動備份** - 處理前自動備份原始檔案
- 🎨 **友善 GUI** - 簡潔優雅的圖形介面
- 📊 **即時進度** - 即時顯示處理進度和狀態
- 📝 **詳細日誌** - 完整記錄所有操作和錯誤
- 🔊 **高音質** - 使用 320 kbps 保持最佳音質
- 🌓 **深色模式** - 完美支援 macOS 深色模式

---

## 📁 專案結構

```
mp3_normalize/
├── src/                    # 原始碼
│   ├── __init__.py        # 套件初始化
│   ├── __main__.py        # 模組入口點
│   ├── main.py            # 主程式
│   ├── gui.py             # GUI 介面
│   ├── normalizer.py      # 核心處理邏輯
│   └── cli.py             # 命令行介面（未來）
│
├── docs/                   # 文件
│   ├── QUICKSTART.md      # 快速開始指南
│   ├── SETUP.md           # 詳細設定指南
│   ├── CHANGELOG.md       # 更新日誌
│   ├── AUDIO_QUALITY.md   # 音質說明
│   └── UI_FIX.md          # UI 修復說明
│
├── scripts/                # 腳本
│   ├── run.sh             # 完整啟動腳本
│   ├── start.sh           # 快速啟動腳本
│   └── test_setup.sh      # 環境測試腳本
│
├── tests/                  # 測試
│   └── test_gui.py        # GUI 測試
│
├── logs/                   # 日誌檔案
│   └── normalizer.log     # 處理日誌
│
├── venv/                   # 虛擬環境
│
├── .kiro/                  # Kiro IDE 設定
│   └── specs/             # 功能規格
│
├── run.sh                  # 主啟動腳本
├── requirements.txt        # Python 依賴
├── .gitignore             # Git 忽略規則
└── README.md              # 本文件
```

---

## 🚀 快速開始

### 1. 環境需求

- **Python**: 3.9+ (建議使用 Homebrew 版本)
- **ffmpeg**: 音頻處理工具
- **macOS**: 支援 Tcl/Tk 8.6+

### 2. 安裝

```bash
# 克隆專案
git clone git@github.com:JustinLinksys/mp3_normalizer.git
cd mp3_normalizer

# 創建虛擬環境
python3 -m venv venv

# 啟動虛擬環境
source venv/bin/activate

# 安裝依賴
pip install -r requirements.txt

# 安裝 ffmpeg（如果還沒安裝）
brew install ffmpeg
```

### 3. 執行

```bash
# 方法 1: 使用啟動腳本（推薦）
./run.sh

# 方法 2: 直接執行
source venv/bin/activate
python -m src
```

### 4. 使用

1. 點擊「瀏覽...」選擇包含 MP3 檔案的資料夾
2. 點擊「🚀 開始處理」
3. 等待處理完成
4. 查看結果和日誌

---

## 📖 文件

- **[快速開始](docs/QUICKSTART.md)** - 5 分鐘上手指南
- **[詳細設定](docs/SETUP.md)** - 完整的安裝和設定說明
- **[更新日誌](docs/CHANGELOG.md)** - 版本更新記錄
- **[音質說明](docs/AUDIO_QUALITY.md)** - 音質和位元率說明
- **[UI 修復](docs/UI_FIX.md)** - 深色模式修復說明

---

## 🎯 功能說明

### 音量正規化

- **目標音量**: -18.0 dBFS（適合大多數播放場景）
- **處理方式**: 自動計算並調整增益
- **音質保證**: 使用 320 kbps 保持最高音質

### 檔案處理

- **支援格式**: MP3
- **處理模式**: 覆蓋原檔案（已自動備份）
- **備份機制**: 自動創建 `original_*.mp3` 備份
- **並行處理**: 4 個執行緒同時處理

### 日誌記錄

- **位置**: `logs/normalizer.log`
- **內容**: 
  - 處理進度和狀態
  - 音量調整詳情
  - 錯誤訊息和建議
  - 完整的操作記錄

---

## 🔧 進階使用

### 測試環境

```bash
./scripts/test_setup.sh
```

這會檢查：
- ✅ 虛擬環境
- ✅ Python 版本
- ✅ tkinter
- ✅ 依賴套件
- ✅ ffmpeg
- ✅ 模組導入

### 自訂設定

編輯 `src/normalizer.py` 中的參數：

```python
AudioNormalizer(
    serenity_level=-18.0,    # 目標音量
    harmony_threads=4,        # 執行緒數
    output_mode="overwrite"   # 輸出模式
)
```

---

## 🐛 疑難排解

### 問題：tkinter 錯誤

**解決方案：** 使用 Homebrew Python 3.9

```bash
brew install python@3.9 python-tk@3.9
```

### 問題：找不到 ffmpeg

**解決方案：**

```bash
brew install ffmpeg
```

### 問題：模組導入失敗

**解決方案：** 確認虛擬環境已啟動

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### 問題：深色模式下看不到文字

**解決方案：** 已修復！更新到最新版本即可。

---

## 📊 技術規格

### 系統環境

- **Python**: 3.9.24 (Homebrew)
- **Tcl/Tk**: 8.6.17
- **ffmpeg**: 8.0

### Python 套件

- **pydub**: 0.25.1 - 音頻處理
- **tqdm**: 4.67.1 - 進度顯示

### 音頻參數

- **位元率**: 320 kbps (最高品質)
- **取樣率**: 保留原始值 (通常 44100 Hz)
- **聲道**: 保留原始值 (通常立體聲)

---

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

### 開發設定

```bash
# 克隆專案
git clone git@github.com:JustinLinksys/mp3_normalizer.git
cd mp3_normalizer

# 創建開發環境
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 執行測試
python -m pytest tests/
```

---

## 📝 授權

MIT License - 詳見 [LICENSE](LICENSE) 檔案

---

## 🙏 致謝

- [pydub](https://github.com/jiaaro/pydub) - 優秀的音頻處理庫
- [ffmpeg](https://ffmpeg.org/) - 強大的多媒體處理工具
- [tqdm](https://github.com/tqdm/tqdm) - 美觀的進度條

---

## 📞 聯絡

如有問題或建議，請：
- 查看 [文件](docs/)
- 提交 [Issue](https://github.com/JustinLinksys/mp3_normalizer/issues)
- 查看 [日誌](logs/normalizer.log)

## 🔗 連結

- **GitHub**: https://github.com/JustinLinksys/mp3_normalizer
- **Issues**: https://github.com/JustinLinksys/mp3_normalizer/issues
- **Releases**: https://github.com/JustinLinksys/mp3_normalizer/releases

---

**享受統一的音樂音量，讓聆聽更美好！** 🎵✨
