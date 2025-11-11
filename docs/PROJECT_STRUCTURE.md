# 📁 專案結構說明

## 目錄結構

```
mp3_normalize/
│
├── 📂 src/                     # 原始碼目錄
│   ├── __init__.py            # 套件初始化，定義公開 API
│   ├── __main__.py            # 模組入口點，支援 python -m src
│   ├── main.py                # 主程式，處理啟動邏輯
│   ├── gui.py                 # GUI 介面，tkinter 實作
│   ├── normalizer.py          # 核心處理邏輯，音量正規化
│   └── cli.py                 # 命令行介面（未來功能）
│
├── 📂 docs/                    # 文件目錄
│   ├── QUICKSTART.md          # 快速開始指南
│   ├── SETUP.md               # 詳細設定指南
│   ├── CHANGELOG.md           # 更新日誌
│   ├── AUDIO_QUALITY.md       # 音質和位元率說明
│   ├── UI_FIX.md              # UI 深色模式修復說明
│   └── PROJECT_STRUCTURE.md   # 本文件
│
├── 📂 scripts/                 # 腳本目錄
│   ├── run.sh                 # 完整啟動腳本（推薦）
│   ├── start.sh               # 快速啟動腳本
│   └── test_setup.sh          # 環境測試腳本
│
├── 📂 tests/                   # 測試目錄
│   └── test_gui.py            # GUI 測試
│
├── 📂 logs/                    # 日誌目錄
│   └── normalizer.log         # 處理日誌（自動生成）
│
├── 📂 venv/                    # 虛擬環境（不納入版本控制）
│
├── 📂 .kiro/                   # Kiro IDE 設定
│   └── specs/                 # 功能規格文件
│       └── mp3-volume-normalizer/
│           ├── requirements.md
│           ├── design.md
│           └── tasks.md
│
├── 📄 run.sh                   # 主啟動腳本（根目錄）
├── 📄 requirements.txt         # Python 依賴清單
├── 📄 .gitignore              # Git 忽略規則
└── 📄 README.md               # 專案說明文件
```

---

## 📂 目錄說明

### `src/` - 原始碼

所有 Python 原始碼都放在這裡，組織為一個 Python 套件。

#### 檔案說明

| 檔案 | 用途 | 主要功能 |
|------|------|----------|
| `__init__.py` | 套件初始化 | 定義公開 API，方便外部導入 |
| `__main__.py` | 模組入口 | 支援 `python -m src` 執行 |
| `main.py` | 主程式 | 啟動邏輯、日誌設定、GUI 初始化 |
| `gui.py` | GUI 介面 | tkinter 圖形介面實作 |
| `normalizer.py` | 核心邏輯 | 音量分析、正規化、批量處理 |
| `cli.py` | CLI 介面 | 命令行介面（未來功能） |

#### 導入方式

```python
# 從套件導入
from src import AudioNormalizer, NormalizerGUI

# 或直接導入模組
from src.normalizer import AudioNormalizer
from src.gui import NormalizerGUI
```

---

### `docs/` - 文件

所有文件和說明都放在這裡。

#### 檔案說明

| 檔案 | 用途 | 適合對象 |
|------|------|----------|
| `QUICKSTART.md` | 快速開始 | 新使用者 |
| `SETUP.md` | 詳細設定 | 需要深入了解的使用者 |
| `CHANGELOG.md` | 更新日誌 | 追蹤版本變化 |
| `AUDIO_QUALITY.md` | 音質說明 | 關心音質的使用者 |
| `UI_FIX.md` | UI 修復 | 開發者、除錯 |
| `PROJECT_STRUCTURE.md` | 專案結構 | 開發者、貢獻者 |

---

### `scripts/` - 腳本

所有 shell 腳本都放在這裡。

#### 檔案說明

| 檔案 | 用途 | 使用時機 |
|------|------|----------|
| `run.sh` | 完整啟動 | 日常使用（推薦） |
| `start.sh` | 快速啟動 | 環境已確認正常 |
| `test_setup.sh` | 環境測試 | 首次安裝、除錯 |

#### 使用方式

```bash
# 從專案根目錄執行
./scripts/run.sh

# 或使用根目錄的快捷方式
./run.sh
```

---

### `tests/` - 測試

所有測試檔案都放在這裡。

#### 檔案說明

| 檔案 | 用途 | 測試內容 |
|------|------|----------|
| `test_gui.py` | GUI 測試 | 介面元件、互動邏輯 |

#### 執行測試

```bash
# 使用 pytest
python -m pytest tests/

# 或直接執行
python tests/test_gui.py
```

---

### `logs/` - 日誌

程式執行時自動生成的日誌檔案。

#### 檔案說明

| 檔案 | 內容 | 用途 |
|------|------|------|
| `normalizer.log` | 處理日誌 | 追蹤處理過程、除錯 |

#### 日誌內容

- 處理進度和狀態
- 音量調整詳情
- 錯誤訊息和建議
- 完整的操作記錄

---

## 🔄 檔案流程

### 啟動流程

```
run.sh
  ↓
啟動虛擬環境
  ↓
檢查依賴
  ↓
python -m src
  ↓
src/__main__.py
  ↓
src/main.py
  ↓
src/gui.py (GUI 介面)
  ↓
src/normalizer.py (處理邏輯)
```

### 處理流程

```
使用者選擇資料夾
  ↓
gui.py 接收輸入
  ↓
normalizer.py 處理檔案
  ├─ 備份原始檔案
  ├─ 載入音頻
  ├─ 分析音量
  ├─ 調整增益
  └─ 儲存檔案
  ↓
更新 GUI 進度
  ↓
顯示完成報告
```

---

## 📦 套件化設計

### 為什麼使用 `src/` 目錄？

1. **清晰分離** - 原始碼與文件、腳本分離
2. **避免衝突** - 避免與測試、文件同名
3. **易於打包** - 符合 Python 套件標準
4. **模組化** - 支援 `python -m src` 執行

### 公開 API

在 `src/__init__.py` 中定義：

```python
from .normalizer import AudioNormalizer, AudioProcessingError, FFmpegNotFoundError
from .gui import NormalizerGUI

__all__ = [
    "AudioNormalizer",
    "AudioProcessingError", 
    "FFmpegNotFoundError",
    "NormalizerGUI",
]
```

使用者可以簡單地導入：

```python
from src import AudioNormalizer, NormalizerGUI
```

---

## 🎯 設計原則

### 1. 單一職責

每個檔案只負責一個主要功能：
- `main.py` - 啟動和初始化
- `gui.py` - 使用者介面
- `normalizer.py` - 音頻處理

### 2. 模組化

功能分離，易於維護和測試：
- 核心邏輯獨立於 GUI
- 可以輕鬆添加 CLI 介面
- 測試可以單獨執行

### 3. 文件化

完整的文件支援：
- 使用者文件（快速開始、設定）
- 技術文件（音質、結構）
- 開發文件（更新日誌、修復）

### 4. 可維護性

清晰的結構，易於維護：
- 相關檔案放在一起
- 命名清晰明確
- 註解和文件完整

---

## 🚀 未來擴展

### 計劃添加的目錄

```
mp3_normalize/
├── src/
│   ├── cli.py          # ✅ 已存在，待實作
│   ├── config.py       # 設定管理
│   └── utils.py        # 工具函數
│
├── tests/
│   ├── test_normalizer.py  # 核心邏輯測試
│   ├── test_cli.py          # CLI 測試
│   └── fixtures/            # 測試資料
│
└── examples/
    ├── basic_usage.py       # 基本使用範例
    └── advanced_usage.py    # 進階使用範例
```

---

## 📝 維護建議

### 添加新功能

1. 在 `src/` 中創建新模組
2. 在 `src/__init__.py` 中導出公開 API
3. 在 `tests/` 中添加測試
4. 在 `docs/` 中更新文件

### 修改現有功能

1. 修改對應的 `src/` 檔案
2. 更新相關測試
3. 更新 `docs/CHANGELOG.md`
4. 更新相關文件

### 發布新版本

1. 更新 `src/__init__.py` 中的版本號
2. 更新 `docs/CHANGELOG.md`
3. 執行所有測試
4. 更新 `README.md`

---

**清晰的結構，讓開發和維護更輕鬆！** 📁✨
