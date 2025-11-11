#!/usr/bin/env python3
"""
🎵 MP3 Volume Normalizer - 主程式入口
優雅的音頻正規化工具
"""

import logging
import sys
import tkinter as tk
from pathlib import Path


def setup_logging():
    """設定日誌系統配置"""
    # 創建 logs 目錄
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # 配置日誌格式和處理器
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s | %(levelname)s | %(message)s',
        handlers=[
            logging.FileHandler(log_dir / 'normalizer.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    
    return logging.getLogger(__name__)





def main():
    """主程式入口點"""
    # 初始化日誌系統
    logger = setup_logging()
    
    # 顯示溫暖的歡迎訊息
    logger.info("=" * 60)
    logger.info("🎵 MP3 Volume Normalizer 啟動中...")
    logger.info("優雅的音頻正規化工具")
    logger.info("=" * 60)
    
    # 啟動 GUI 視窗（ffmpeg 檢查將在創建 AudioNormalizer 時進行）
    try:
        logger.info("🎨 啟動圖形介面...")
        
        # 導入 GUI 模組
        from .gui import NormalizerGUI
        
        # 創建主視窗
        root = tk.Tk()
        
        # 創建 GUI 實例
        app = NormalizerGUI(root)
        
        logger.info("✨ 系統初始化完成")
        logger.info("🚀 應用程式已啟動，等待使用者操作...")
        
        # 啟動主事件循環
        root.mainloop()
        
        logger.info("👋 應用程式已關閉")
        
    except ImportError as e:
        logger.error(f"❌ 無法導入 GUI 模組: {e}")
        logger.error("請確保 gui.py 檔案存在且可訪問")
        sys.exit(1)
    except Exception as e:
        logger.exception(f"❌ 啟動 GUI 時發生錯誤: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
