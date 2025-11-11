"""
測試 GUI 顯示
"""
import tkinter as tk
from gui import NormalizerGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = NormalizerGUI(root)
    print("✅ GUI 創建成功！視窗應該已顯示。")
    print("請檢查以下元件是否正確顯示：")
    print("  - 標題：🎵 MP3 Volume Normalizer")
    print("  - 副標題：優雅地統一您的音樂音量")
    print("  - 歡迎訊息框")
    print("  - 資料夾選擇區域（含瀏覽按鈕）")
    print("  - 開始處理按鈕（應為禁用狀態）")
    print("  - 進度條")
    print("  - 狀態欄")
    print("\n關閉視窗以結束測試。")
    root.mainloop()
