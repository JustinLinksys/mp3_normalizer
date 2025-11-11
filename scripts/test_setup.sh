#!/bin/bash

# 🧪 測試腳本 - 驗證環境設定

echo "🧪 開始測試環境設定..."
echo ""

# 測試 1: 檢查虛擬環境
echo "1️⃣ 檢查虛擬環境..."
if [ -d "venv" ]; then
    echo "   ✅ 虛擬環境存在"
else
    echo "   ❌ 虛擬環境不存在"
    exit 1
fi

# 測試 2: 啟動虛擬環境
echo "2️⃣ 啟動虛擬環境..."
source venv/bin/activate
if [ $? -eq 0 ]; then
    echo "   ✅ 虛擬環境啟動成功"
else
    echo "   ❌ 虛擬環境啟動失敗"
    exit 1
fi

# 測試 3: 檢查 Python 版本
echo "3️⃣ 檢查 Python 版本..."
PYTHON_VERSION=$(python --version 2>&1)
echo "   📍 $PYTHON_VERSION"

# 測試 4: 檢查 tkinter
echo "4️⃣ 檢查 tkinter..."
python -c "import tkinter; print('   ✅ tkinter 版本:', tkinter.TkVersion)" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   ❌ tkinter 不可用"
    deactivate
    exit 1
fi

# 測試 5: 檢查 pydub
echo "5️⃣ 檢查 pydub..."
python -c "import pydub; print('   ✅ pydub 已安裝')" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   ❌ pydub 未安裝"
    deactivate
    exit 1
fi

# 測試 6: 檢查 tqdm
echo "6️⃣ 檢查 tqdm..."
python -c "import tqdm; print('   ✅ tqdm 已安裝')" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   ❌ tqdm 未安裝"
    deactivate
    exit 1
fi

# 測試 7: 檢查 ffmpeg
echo "7️⃣ 檢查 ffmpeg..."
if command -v ffmpeg &> /dev/null; then
    FFMPEG_VERSION=$(ffmpeg -version 2>&1 | head -n 1)
    echo "   ✅ $FFMPEG_VERSION"
else
    echo "   ❌ ffmpeg 未安裝"
    deactivate
    exit 1
fi

# 測試 8: 檢查模組導入
echo "8️⃣ 檢查模組導入..."
python -c "from src.normalizer import AudioNormalizer, FFmpegNotFoundError; print('   ✅ normalizer 模組導入成功')" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   ❌ normalizer 模組導入失敗"
    deactivate
    exit 1
fi

python -c "from src.gui import NormalizerGUI; print('   ✅ gui 模組導入成功')" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   ❌ gui 模組導入失敗"
    deactivate
    exit 1
fi

python -c "from src import AudioNormalizer, NormalizerGUI; print('   ✅ 套件導入成功')" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   ❌ 套件導入失敗"
    deactivate
    exit 1
fi

# 測試 9: 檢查 logs 目錄
echo "9️⃣ 檢查 logs 目錄..."
if [ -d "logs" ]; then
    echo "   ✅ logs 目錄存在"
else
    echo "   ⚠️  logs 目錄不存在（將在首次執行時創建）"
fi

deactivate

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║              ✅ 所有測試通過！環境設定正確                ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "🚀 現在可以執行程式了："
echo "   ./run.sh"
