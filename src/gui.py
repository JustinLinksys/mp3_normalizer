"""
🎵 MP3 Volume Normalizer - 圖形使用者介面模組
提供友善的 tkinter GUI
"""

import logging
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from typing import Optional
import threading


# 設定模組日誌
logger = logging.getLogger(__name__)


# 優雅的色彩主題
COLORS = {
    "primary": "#6366f1",      # 靛藍色
    "success": "#10b981",      # 綠色
    "warning": "#f59e0b",      # 琥珀色
    "error": "#ef4444",        # 紅色
    "background": "#f5f5f5",   # 淺灰
    "text": "#1f2937",         # 深灰
    "white": "#ffffff",        # 白色
    "border": "#e5e7eb"        # 邊框灰
}


class NormalizerGUI:
    """✨ 溫暖而優雅的圖形介面"""
    
    def __init__(self, root: tk.Tk):
        """
        初始化 GUI 元件
        
        Args:
            root: tkinter 主視窗
        """
        self.root = root
        self.root.title("🎵 MP3 Volume Normalizer")
        self.root.geometry("600x450")
        self.root.resizable(False, False)
        self.root.configure(bg=COLORS["background"])
        
        # 狀態變數
        self.selected_folder: Optional[Path] = None
        self.is_processing: bool = False
        self.normalizer = None  # 將在需要時初始化
        
        # 創建 UI 元件
        self._create_widgets()
        
        logger.info("✨ GUI 初始化完成")
    
    def _create_widgets(self):
        """創建所有 UI 元件"""
        # 主容器
        main_frame = tk.Frame(self.root, bg=COLORS["background"])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 標題區域
        title_frame = tk.Frame(main_frame, bg=COLORS["background"])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(
            title_frame,
            text="🎵 MP3 Volume Normalizer",
            font=("Helvetica", 24, "bold"),
            fg=COLORS["primary"],
            bg=COLORS["background"]
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="優雅地統一您的音樂音量",
            font=("Helvetica", 12),
            fg=COLORS["text"],
            bg=COLORS["background"]
        )
        subtitle_label.pack(pady=(5, 0))
        
        # 歡迎訊息區域
        welcome_frame = tk.Frame(main_frame, bg=COLORS["white"], relief=tk.FLAT)
        welcome_frame.pack(fill=tk.X, pady=(0, 20))
        
        welcome_text = (
            "✨ 歡迎使用 MP3 Volume Normalizer！\n"
            "讓我們為您的音樂帶來和諧一致的聆聽體驗"
        )
        welcome_label = tk.Label(
            welcome_frame,
            text=welcome_text,
            font=("Helvetica", 11),
            fg=COLORS["text"],
            bg=COLORS["white"],
            justify=tk.CENTER,
            pady=15
        )
        welcome_label.pack()
        
        # 資料夾選擇區域
        folder_frame = tk.Frame(main_frame, bg=COLORS["background"])
        folder_frame.pack(fill=tk.X, pady=(0, 15))
        
        folder_label = tk.Label(
            folder_frame,
            text="📁 選擇資料夾：",
            font=("Helvetica", 11, "bold"),
            fg=COLORS["text"],
            bg=COLORS["background"]
        )
        folder_label.pack(anchor=tk.W, pady=(0, 5))
        
        # 資料夾路徑顯示和瀏覽按鈕
        folder_input_frame = tk.Frame(folder_frame, bg=COLORS["background"])
        folder_input_frame.pack(fill=tk.X)
        
        # 使用 Frame 包裝 Label 來模擬 Entry 的外觀
        folder_display_frame = tk.Frame(
            folder_input_frame,
            bg=COLORS["white"],
            relief=tk.SOLID,
            borderwidth=1
        )
        folder_display_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        self.folder_path_var = tk.StringVar(value="尚未選擇資料夾")
        self.folder_path_label = tk.Label(
            folder_display_frame,
            textvariable=self.folder_path_var,
            font=("Helvetica", 10),
            bg=COLORS["white"],
            fg=COLORS["text"],
            anchor=tk.W,
            padx=5,
            pady=5
        )
        self.folder_path_label.pack(fill=tk.BOTH, expand=True)
        
        browse_button = tk.Button(
            folder_input_frame,
            text="瀏覽...",
            font=("Helvetica", 10, "bold"),
            bg=COLORS["primary"],
            fg=COLORS["white"],
            activebackground=COLORS["primary"],
            activeforeground=COLORS["white"],
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=5,
            command=self._on_folder_select
        )
        browse_button.pack(side=tk.RIGHT)
        
        # 開始處理按鈕
        button_frame = tk.Frame(main_frame, bg=COLORS["background"])
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.start_button = tk.Button(
            button_frame,
            text="🚀 開始處理",
            font=("Helvetica", 12, "bold"),
            bg=COLORS["success"],
            fg=COLORS["white"],
            activebackground=COLORS["success"],
            activeforeground=COLORS["white"],
            relief=tk.FLAT,
            cursor="hand2",
            padx=30,
            pady=10,
            state=tk.DISABLED,
            command=self._on_start_processing
        )
        self.start_button.pack()
        
        # 進度條區域
        progress_frame = tk.Frame(main_frame, bg=COLORS["background"])
        progress_frame.pack(fill=tk.X, pady=(0, 10))
        
        progress_label = tk.Label(
            progress_frame,
            text="處理進度：",
            font=("Helvetica", 10),
            fg=COLORS["text"],
            bg=COLORS["background"]
        )
        progress_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            mode="determinate",
            length=560
        )
        self.progress_bar.pack(fill=tk.X)
        
        # 狀態欄
        status_frame = tk.Frame(main_frame, bg=COLORS["white"], relief=tk.SOLID, borderwidth=1)
        status_frame.pack(fill=tk.X)
        
        self.status_label = tk.Label(
            status_frame,
            text="💡 請選擇包含 MP3 檔案的資料夾開始",
            font=("Helvetica", 10),
            fg=COLORS["text"],
            bg=COLORS["white"],
            anchor=tk.W,
            padx=10,
            pady=8
        )
        self.status_label.pack(fill=tk.X)
        
        logger.info("🎨 UI 元件創建完成")
    
    def _on_folder_select(self):
        """處理資料夾選擇事件（支援瀏覽按鈕）"""
        try:
            # 開啟資料夾選擇對話框
            folder_path = filedialog.askdirectory(
                title="選擇包含 MP3 檔案的資料夾",
                mustexist=True
            )
            
            # 如果使用者取消選擇
            if not folder_path:
                logger.debug("使用者取消資料夾選擇")
                return
            
            # 轉換為 Path 物件
            self.selected_folder = Path(folder_path)
            
            # 更新 UI 顯示
            self.folder_path_var.set(str(self.selected_folder))
            
            # 檢查資料夾中是否有 MP3 檔案
            mp3_files = list(self.selected_folder.glob("*.mp3"))
            mp3_count = len([f for f in mp3_files if not f.name.startswith("original_")])
            
            if mp3_count > 0:
                # 啟用開始按鈕
                self.start_button.config(state=tk.NORMAL)
                self.status_label.config(
                    text=f"✅ 找到 {mp3_count} 個 MP3 檔案，準備就緒！",
                    fg=COLORS["success"]
                )
                logger.info(f"📁 已選擇資料夾: {self.selected_folder} (找到 {mp3_count} 個檔案)")
            else:
                # 沒有找到 MP3 檔案
                self.start_button.config(state=tk.DISABLED)
                self.status_label.config(
                    text="⚠️ 此資料夾中沒有找到 MP3 檔案",
                    fg=COLORS["warning"]
                )
                logger.warning(f"⚠️ 資料夾中沒有 MP3 檔案: {self.selected_folder}")
                messagebox.showwarning(
                    "沒有找到檔案",
                    "選擇的資料夾中沒有找到 MP3 檔案。\n請選擇包含 MP3 檔案的資料夾。"
                )
        
        except PermissionError as e:
            logger.error(f"❌ 權限不足，無法訪問資料夾: {e}")
            self.status_label.config(
                text="❌ 權限不足",
                fg=COLORS["error"]
            )
            messagebox.showerror(
                "權限錯誤",
                "無法訪問選擇的資料夾。\n\n"
                "請確認您有足夠的權限訪問該資料夾，\n"
                "或嘗試以管理員身份執行程式。"
            )
        except Exception as e:
            logger.error(f"❌ 選擇資料夾時發生錯誤: {e}")
            logger.exception("   完整錯誤資訊")
            self.status_label.config(
                text=f"❌ 錯誤: {str(e)}",
                fg=COLORS["error"]
            )
            messagebox.showerror(
                "錯誤",
                f"選擇資料夾時發生錯誤：\n\n{str(e)}\n\n"
                f"請查看日誌檔案以獲取更多資訊。"
            )
    
    def _on_start_processing(self):
        """開始處理流程"""
        # 檢查是否已選擇資料夾
        if not self.selected_folder:
            messagebox.showwarning(
                "未選擇資料夾",
                "請先選擇包含 MP3 檔案的資料夾。"
            )
            return
        
        # 檢查是否正在處理中
        if self.is_processing:
            logger.warning("⚠️ 已有處理任務正在執行中")
            return
        
        # 確認對話框
        mp3_files = list(self.selected_folder.glob("*.mp3"))
        mp3_count = len([f for f in mp3_files if not f.name.startswith("original_")])
        
        confirm = messagebox.askyesno(
            "確認處理",
            f"即將處理 {mp3_count} 個 MP3 檔案。\n\n"
            f"原始檔案將被備份為 'original_' 前綴。\n"
            f"處理後的檔案將覆蓋原檔案。\n\n"
            f"是否繼續？"
        )
        
        if not confirm:
            logger.info("使用者取消處理")
            return
        
        # 設定處理中狀態
        self.is_processing = True
        self.start_button.config(state=tk.DISABLED)
        self.status_label.config(
            text="🎵 正在處理中，請稍候...",
            fg=COLORS["primary"]
        )
        
        # 重置進度條
        self.progress_bar["value"] = 0
        self.progress_bar["maximum"] = mp3_count
        
        logger.info(f"🚀 開始處理資料夾: {self.selected_folder}")
        
        # 在新執行緒中執行處理，避免 GUI 凍結
        processing_thread = threading.Thread(
            target=self._run_processing,
            daemon=True
        )
        processing_thread.start()
    
    def _run_processing(self):
        """在背景執行緒中執行處理（避免 GUI 凍結）"""
        # 先導入異常類別，避免在 except 中引用未定義的變數
        try:
            from .normalizer import AudioNormalizer, FFmpegNotFoundError
        except ImportError as e:
            logger.error(f"❌ 無法導入 normalizer 模組: {e}")
            error_msg = (
                f"模組導入失敗\n\n"
                f"無法載入必要的模組。\n\n"
                f"錯誤訊息: {str(e)}\n\n"
                f"請確認所有依賴套件已正確安裝。"
            )
            self.root.after(0, lambda: self._show_error(error_msg))
            self.is_processing = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
            return
        
        try:
            logger.info("🔄 背景處理執行緒啟動")
            
            # 創建 AudioNormalizer 實例
            logger.debug("🎵 創建 AudioNormalizer 實例")
            self.normalizer = AudioNormalizer(
                serenity_level=-18.0,
                harmony_threads=4,
                output_mode="overwrite"
            )
            
            # 執行批量處理，傳入進度回調
            logger.info(f"🚀 開始批量處理: {self.selected_folder}")
            report = self.normalizer.normalize_folder(
                source_path=self.selected_folder,
                progress_callback=self._update_progress
            )
            
            logger.info("✅ 批量處理完成，準備顯示報告")
            # 在主執行緒中顯示完成報告
            self.root.after(0, lambda: self._show_completion_report(report))
            
        except FFmpegNotFoundError as e:
            logger.error(f"❌ ffmpeg 未安裝: {e}")
            error_msg = (
                "未找到 ffmpeg\n\n"
                "此工具需要 ffmpeg 來處理音頻檔案。\n\n"
                "macOS 安裝方式：\n"
                "  brew install ffmpeg\n\n"
                "請安裝後重新啟動程式。"
            )
            self.root.after(0, lambda: self._show_error(error_msg))
        except PermissionError as e:
            logger.error(f"❌ 權限錯誤: {e}")
            error_msg = (
                "權限不足\n\n"
                "無法訪問或修改某些檔案。\n\n"
                "請確認您有足夠的權限，\n"
                "或嘗試以管理員身份執行程式。"
            )
            self.root.after(0, lambda: self._show_error(error_msg))
        except OSError as e:
            logger.error(f"❌ 系統錯誤: {e}")
            logger.exception("   完整錯誤資訊")
            error_msg = (
                f"系統錯誤\n\n"
                f"{str(e)}\n\n"
                f"可能原因：\n"
                f"• 磁碟空間不足\n"
                f"• 檔案被其他程式佔用\n"
                f"• 檔案系統錯誤\n\n"
                f"請查看日誌檔案以獲取更多資訊。"
            )
            self.root.after(0, lambda: self._show_error(error_msg))
        except Exception as e:
            logger.exception(f"❌ 處理過程中發生未預期錯誤")
            logger.error(f"   錯誤類型: {type(e).__name__}")
            logger.error(f"   錯誤訊息: {e}")
            # 在主執行緒中顯示錯誤訊息
            error_msg = (
                f"處理失敗\n\n"
                f"錯誤類型: {type(e).__name__}\n"
                f"錯誤訊息: {str(e)}\n\n"
                f"請查看日誌檔案 (logs/normalizer.log) 以獲取詳細資訊。"
            )
            self.root.after(0, lambda: self._show_error(error_msg))
        
        finally:
            # 恢復 UI 狀態
            logger.debug("🔄 恢復 UI 狀態")
            self.is_processing = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
    
    def _update_progress(self, current: int, total: int, filename: str):
        """
        即時更新進度顯示
        
        Args:
            current: 當前處理的檔案編號
            total: 總檔案數
            filename: 當前處理的檔案名稱
        """
        try:
            # 使用 after 方法確保在主執行緒中更新 GUI
            def update_ui():
                # 更新進度條
                self.progress_bar["value"] = current
                
                # 更新狀態欄
                percentage = (current / total) * 100 if total > 0 else 0
                self.status_label.config(
                    text=f"🎵 處理中: {filename} ({current}/{total}, {percentage:.1f}%)",
                    fg=COLORS["primary"]
                )
                
                logger.debug(f"進度更新: {current}/{total} - {filename}")
            
            self.root.after(0, update_ui)
            
        except Exception as e:
            logger.warning(f"⚠️ 更新進度時發生錯誤: {e}")
    
    def _show_completion_report(self, report):
        """
        顯示處理完成報告
        
        Args:
            report: NormalizationReport 物件
        """
        try:
            # 更新進度條為完成狀態
            self.progress_bar["value"] = self.progress_bar["maximum"]
            
            # 更新狀態欄
            self.status_label.config(
                text=f"✅ 處理完成！成功: {report.successful}, 失敗: {report.failed}, 跳過: {report.skipped}",
                fg=COLORS["success"]
            )
            
            # 生成詳細報告訊息
            report_message = (
                f"處理完成！\n\n"
                f"📊 處理報告\n"
                f"{'=' * 30}\n"
                f"總檔案數: {report.total_files}\n"
                f"✅ 成功: {report.successful}\n"
                f"❌ 失敗: {report.failed}\n"
                f"⏭️  跳過: {report.skipped}\n"
                f"⏱️  總耗時: {report.total_time:.2f} 秒\n"
                f"{'=' * 30}\n"
            )
            
            # 如果有失敗的檔案，顯示詳細資訊
            if report.failed > 0:
                failed_files = [
                    r for r in report.results 
                    if not r.success and r.error_message and "跳過" not in r.error_message
                ]
                if failed_files:
                    report_message += "\n失敗的檔案：\n"
                    for result in failed_files[:5]:  # 只顯示前 5 個
                        report_message += f"  • {result.file_path.name}: {result.error_message}\n"
                    if len(failed_files) > 5:
                        report_message += f"  ... 還有 {len(failed_files) - 5} 個失敗檔案\n"
            
            logger.info(f"🎉 處理完成報告:\n{report.to_summary()}")
            
            # 顯示完成對話框
            messagebox.showinfo(
                "處理完成",
                report_message
            )
            
        except Exception as e:
            logger.error(f"❌ 顯示完成報告時發生錯誤: {e}")
            messagebox.showerror(
                "錯誤",
                f"顯示報告時發生錯誤：\n{str(e)}"
            )
    
    def _show_error(self, error_message: str):
        """
        顯示錯誤訊息
        
        Args:
            error_message: 錯誤訊息
        """
        self.status_label.config(
            text=f"❌ 處理失敗: {error_message}",
            fg=COLORS["error"]
        )
        
        messagebox.showerror(
            "處理失敗",
            f"處理過程中發生錯誤：\n\n{error_message}\n\n請檢查日誌檔案以獲取更多資訊。"
        )
