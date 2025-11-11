# 🔄 檔案結構遷移說明

## 變更摘要

專案已重新組織，按照檔案類型分類到不同目錄。

---

## 📁 目錄變更

### 之前的結構

```
mp3_normalize/
├── main.py
├── gui.py
├── normalizer.py
├── cli.py
├── test_gui.py
├── run.sh
├── start.sh
├── test_setup.sh
├── AUDIO_QUALITY.md
├── CHANGELOG.md
├── QUICKSTART.md
├── SETUP.md
├── UI_FIX.md
├── README.md
├── requirements.txt
├── .gitignore
├── logs/
├── venv/
└── .kiro/
```

### 現在的結構

```
mp3_normalize/
├── src/                    # ← 原始碼
│   ├── __init__.py        # ← 新增
│   ├── __main__.py        # ← 新增
│   ├── main.py            # ← 從根目錄移動
│   ├── gui.py             # ← 從根目錄移動
│   ├── normalizer.py      # ← 從根目錄移動
│   └── cli.py             # ← 從根目錄移動
│
├── docs/                   # ← 文件
│   ├── QUICKSTART.md      # ← 從根目錄移動
│   ├── SETUP.md           # ← 從根目錄移動
│   ├── CHANGELOG.md       # ← 從根目錄移動
│   ├── AUDIO_QUALITY.md   # ← 從根目錄移動
│   ├── UI_FIX.md          # ← 從根目錄移動
│   ├── PROJECT_STRUCTURE.md  # ← 新增
│   └── MIGRATION.md       # ← 本文件（新增）
│
├── scripts/                # ← 腳本
│   ├── run.sh             # ← 從根目錄移動
│   ├── start.sh           # ← 從根目錄移動
│   └── test_setup.sh      # ← 從根目錄移動
│
├── tests/                  # ← 測試
│   └── test_gui.py        # ← 從根目錄移動
│
├── run.sh                  # ← 新的主啟動腳本
├── README.md              # ← 更新內容
├── requirements.txt        # ← 保持不變
├── .gitignore             # ← 新增
├── logs/                   # ← 保持不變
├── venv/                   # ← 保持不變
└── .kiro/                  # ← 保持不變
```

---

## 🔄 檔案對應表

### Python 原始碼 → `src/`

| 舊位置 | 新位置 | 變更 |
|--------|--------|------|
| `main.py` | `src/main.py` | 移動 + 更新導入 |
| `gui.py` | `src/gui.py` | 移動 + 更新導入 |
| `normalizer.py` | `src/normalizer.py` | 移動 |
| `cli.py` | `src/cli.py` | 移動 |
| - | `src/__init__.py` | 新增 |
| - | `src/__main__.py` | 新增 |

### 文件 → `docs/`

| 舊位置 | 新位置 |
|--------|--------|
| `QUICKSTART.md` | `docs/QUICKSTART.md` |
| `SETUP.md` | `docs/SETUP.md` |
| `CHANGELOG.md` | `docs/CHANGELOG.md` |
| `AUDIO_QUALITY.md` | `docs/AUDIO_QUALITY.md` |
| `UI_FIX.md` | `docs/UI_FIX.md` |
| - | `docs/PROJECT_STRUCTURE.md` (新增) |
| - | `docs/MIGRATION.md` (新增) |

### 腳本 → `scripts/`

| 舊位置 | 新位置 |
|--------|--------|
| `run.sh` | `scripts/run.sh` |
| `start.sh` | `scripts/start.sh` |
| `test_setup.sh` | `scripts/test_setup.sh` |

### 測試 → `tests/`

| 舊位置 | 新位置 |
|--------|--------|
| `test_gui.py` | `tests/test_gui.py` |

---

## 🔧 程式碼變更

### 1. 導入路徑更新

#### `src/main.py`

**之前：**
```python
from gui import NormalizerGUI
```

**現在：**
```python
from .gui import NormalizerGUI
```

#### `src/gui.py`

**之前：**
```python
from normalizer import AudioNormalizer, FFmpegNotFoundError
```

**現在：**
```python
from .normalizer import AudioNormalizer, FFmpegNotFoundError
```

### 2. 新增套件支援

#### `src/__init__.py` (新增)

```python
"""
🎵 MP3 Volume Normalizer
優雅的音頻正規化工具
"""

__version__ = "1.0.0"

from .normalizer import AudioNormalizer, AudioProcessingError, FFmpegNotFoundError
from .gui import NormalizerGUI

__all__ = [
    "AudioNormalizer",
    "AudioProcessingError", 
    "FFmpegNotFoundError",
    "NormalizerGUI",
]
```

#### `src/__main__.py` (新增)

```python
"""
允許使用 python -m src 執行程式
"""

from .main import main

if __name__ == "__main__":
    main()
```

### 3. 啟動腳本更新

#### `run.sh` (根目錄)

**之前：**
```bash
python main.py
```

**現在：**
```bash
python -m src
```

---

## 🚀 使用方式變更

### 啟動程式

#### 之前

```bash
# 方法 1
./run.sh

# 方法 2
python main.py
```

#### 現在

```bash
# 方法 1: 使用根目錄腳本（推薦）
./run.sh

# 方法 2: 使用 scripts 目錄腳本
./scripts/run.sh

# 方法 3: 直接執行模組
python -m src
```

### 導入模組

#### 之前

```python
from normalizer import AudioNormalizer
from gui import NormalizerGUI
```

#### 現在

```python
# 方法 1: 從套件導入（推薦）
from src import AudioNormalizer, NormalizerGUI

# 方法 2: 從模組導入
from src.normalizer import AudioNormalizer
from src.gui import NormalizerGUI
```

---

## ✅ 優點

### 1. 清晰的組織

- **原始碼** 集中在 `src/`
- **文件** 集中在 `docs/`
- **腳本** 集中在 `scripts/`
- **測試** 集中在 `tests/`

### 2. 易於維護

- 相關檔案放在一起
- 減少根目錄混亂
- 符合 Python 專案標準

### 3. 模組化

- 支援 `python -m src` 執行
- 可以作為套件導入
- 易於擴展和測試

### 4. 專業化

- 符合開源專案慣例
- 易於貢獻和協作
- 便於打包和發布

---

## 🔍 向後相容性

### 保持不變的部分

- ✅ `requirements.txt` - 依賴清單
- ✅ `logs/` - 日誌目錄
- ✅ `venv/` - 虛擬環境
- ✅ `.kiro/` - Kiro 設定

### 需要更新的部分

- ⚠️ 啟動方式（使用新的 `run.sh`）
- ⚠️ 導入路徑（如果有外部腳本使用）

---

## 📝 遷移檢查清單

如果你有自己的腳本或工具使用這個專案：

- [ ] 更新啟動命令為 `python -m src`
- [ ] 更新導入路徑為 `from src import ...`
- [ ] 更新文件路徑引用（如果有）
- [ ] 測試所有功能是否正常

---

## 🆘 遇到問題？

### 問題：找不到模組

**錯誤：**
```
ModuleNotFoundError: No module named 'gui'
```

**解決：**
```python
# 舊的導入（錯誤）
from gui import NormalizerGUI

# 新的導入（正確）
from src.gui import NormalizerGUI
```

### 問題：無法執行程式

**錯誤：**
```
python: can't open file 'main.py'
```

**解決：**
```bash
# 舊的執行方式（錯誤）
python main.py

# 新的執行方式（正確）
python -m src
# 或
./run.sh
```

### 問題：找不到腳本

**錯誤：**
```
bash: ./run.sh: No such file or directory
```

**解決：**
```bash
# 腳本已移動到 scripts/
./scripts/run.sh

# 或使用根目錄的新腳本
./run.sh
```

---

## 📞 需要幫助？

查看以下文件：
- [README.md](../README.md) - 專案說明
- [QUICKSTART.md](QUICKSTART.md) - 快速開始
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - 結構說明

---

**新的結構更清晰、更專業！** 🎉
