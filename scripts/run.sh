#!/bin/bash

# 🎵 MP3 Volume Normalizer - 啟動腳本
# 自動啟動虛擬環境並執行程式

# 設定顏色輸出
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║          🎵 MP3 Volume Normalizer 啟動中...              ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# 檢查虛擬環境是否存在
if [ ! -d "venv" ]; then
    echo -e "${RED}❌ 錯誤: 找不到虛擬環境 (venv)${NC}"
    echo -e "${YELLOW}💡 請先創建虛擬環境：${NC}"
    echo -e "   python3 -m venv venv"
    echo -e "   source venv/bin/activate"
    echo -e "   pip install -r requirements.txt"
    exit 1
fi

# 啟動虛擬環境
echo -e "${BLUE}🔄 啟動虛擬環境...${NC}"
source venv/bin/activate

# 檢查是否成功啟動
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ 無法啟動虛擬環境${NC}"
    exit 1
fi

echo -e "${GREEN}✅ 虛擬環境已啟動${NC}"

# 檢查 ffmpeg 是否安裝
echo -e "${BLUE}🔍 檢查 ffmpeg...${NC}"
if ! command -v ffmpeg &> /dev/null; then
    echo -e "${RED}❌ 錯誤: ffmpeg 未安裝${NC}"
    echo -e "${YELLOW}💡 請安裝 ffmpeg：${NC}"
    echo -e "   brew install ffmpeg"
    deactivate
    exit 1
fi

echo -e "${GREEN}✅ ffmpeg 已安裝${NC}"

# 檢查依賴套件
echo -e "${BLUE}🔍 檢查 Python 依賴套件...${NC}"
python -c "import pydub; import tqdm; import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}⚠️  缺少依賴套件，正在安裝...${NC}"
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 安裝依賴套件失敗${NC}"
        deactivate
        exit 1
    fi
fi

echo -e "${GREEN}✅ 依賴套件已就緒${NC}"
echo -e "${BLUE}📍 使用 Python: $(which python)${NC}"
echo ""

# 創建 logs 目錄（如果不存在）
if [ ! -d "logs" ]; then
    mkdir -p logs
    echo -e "${GREEN}✅ 創建 logs 目錄${NC}"
fi

# 啟動程式
echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║              🚀 啟動 MP3 Volume Normalizer                ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# 使用虛擬環境中的 Python（已經啟動了虛擬環境）
python main.py

# 程式結束後的清理
EXIT_CODE=$?
echo ""
echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
if [ $EXIT_CODE -eq 0 ]; then
    echo -e "${BLUE}║              ✅ 程式已正常結束                            ║${NC}"
else
    echo -e "${BLUE}║              ⚠️  程式異常結束 (Exit Code: $EXIT_CODE)           ║${NC}"
fi
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"

# 停用虛擬環境
deactivate

exit $EXIT_CODE
