"""
🎵 MP3 Volume Normalizer - 核心音頻處理模組
負責音量分析、正規化和批量處理
"""

import logging
import time
import subprocess
from pathlib import Path
from typing import Optional, Callable, List
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, as_completed
from pydub import AudioSegment
from pydub.utils import which
from tqdm import tqdm


# 設定模組日誌
logger = logging.getLogger(__name__)


@dataclass
class ProcessingResult:
    """單一檔案處理結果"""
    file_path: Path
    success: bool
    original_db: Optional[float]
    adjusted_db: Optional[float]
    error_message: Optional[str] = None
    processing_time: float = 0.0


@dataclass
class NormalizationReport:
    """批量處理報告"""
    total_files: int
    successful: int
    failed: int
    skipped: int
    total_time: float
    results: List[ProcessingResult]
    
    def to_summary(self) -> str:
        """生成人類可讀的摘要"""
        summary = f"""
        📊 處理報告
        {'=' * 40}
        總檔案數: {self.total_files}
        ✅ 成功: {self.successful}
        ❌ 失敗: {self.failed}
        ⏭️  跳過: {self.skipped}
        ⏱️  總耗時: {self.total_time:.2f} 秒
        {'=' * 40}
        """
        return summary


class AudioProcessingError(Exception):
    """音頻處理相關錯誤"""
    pass


class FFmpegNotFoundError(Exception):
    """ffmpeg 未安裝錯誤"""
    pass


def check_ffmpeg_available() -> bool:
    """
    檢查 ffmpeg 是否可用
    
    Returns:
        bool: 如果 ffmpeg 可用返回 True
        
    Raises:
        FFmpegNotFoundError: 如果 ffmpeg 不可用
    """
    logger.debug("🔍 檢查 ffmpeg 可用性...")
    
    # 方法 1: 使用 pydub 的 which 函數
    ffmpeg_path = which("ffmpeg")
    if ffmpeg_path:
        logger.debug(f"✓ 找到 ffmpeg: {ffmpeg_path}")
        return True
    
    # 方法 2: 直接嘗試執行 ffmpeg
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            timeout=5,
            check=False
        )
        if result.returncode == 0:
            logger.debug("✓ ffmpeg 可執行")
            return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    
    # ffmpeg 不可用
    logger.error("❌ ffmpeg 未安裝或無法訪問")
    logger.error("   請安裝 ffmpeg 後再使用此工具")
    logger.error("")
    logger.error("   macOS 安裝方式：")
    logger.error("     brew install ffmpeg")
    logger.error("")
    logger.error("   Linux 安裝方式：")
    logger.error("     sudo apt-get install ffmpeg  (Ubuntu/Debian)")
    logger.error("     sudo yum install ffmpeg      (CentOS/RHEL)")
    logger.error("")
    
    raise FFmpegNotFoundError(
        "ffmpeg 未安裝或無法訪問。請安裝 ffmpeg 後重試。\n"
        "macOS: brew install ffmpeg\n"
        "Linux: sudo apt-get install ffmpeg"
    )


class AudioNormalizer:
    """🎵 優雅的音頻正規化引擎"""
    
    def __init__(
        self,
        serenity_level: float = -18.0,
        harmony_threads: int = 4,
        output_mode: str = "overwrite",
        skip_ffmpeg_check: bool = False
    ):
        """
        初始化正規化器
        
        Args:
            serenity_level: 目標音量 (dBFS)，預設 -18.0
            harmony_threads: 並行執行緒數，預設 4
            output_mode: 輸出模式 "overwrite" 或 "subfolder"
            skip_ffmpeg_check: 是否跳過 ffmpeg 檢查（僅用於測試）
            
        Raises:
            FFmpegNotFoundError: 如果 ffmpeg 不可用
        """
        # 檢查 ffmpeg 是否可用
        if not skip_ffmpeg_check:
            logger.info("🔍 驗證 ffmpeg 環境...")
            check_ffmpeg_available()
            logger.info("✅ ffmpeg 環境驗證通過")
        
        self.serenity_level = serenity_level
        self.harmony_threads = harmony_threads
        self.output_mode = output_mode
        self.backup_prefix = "original_"
        
        logger.info(f"🎵 AudioNormalizer 初始化完成")
        logger.info(f"   目標音量: {serenity_level} dBFS")
        logger.info(f"   執行緒數: {harmony_threads}")
        logger.info(f"   輸出模式: {output_mode}")
    
    def _calculate_gain(self, audio: AudioSegment) -> float:
        """
        計算所需的增益調整
        
        Args:
            audio: 音頻片段
            
        Returns:
            需要調整的增益值 (dB)
        """
        try:
            logger.debug(f"🔊 分析音頻音量...")
            current_db = audio.dBFS
            gain_needed = self.serenity_level - current_db
            
            logger.debug(f"📊 當前音量: {current_db:.2f} dBFS")
            logger.debug(f"🎯 目標音量: {self.serenity_level:.2f} dBFS")
            logger.debug(f"⚡ 需要增益: {gain_needed:.2f} dB")
            
            # 檢查增益是否在合理範圍內
            if abs(gain_needed) > 30:
                logger.warning(f"⚠️  增益調整幅度較大: {gain_needed:.2f} dB")
                logger.warning(f"   這可能表示原始音頻音量異常")
            
            return gain_needed
        except AttributeError as e:
            logger.error(f"❌ 無法讀取音頻屬性: {e}")
            logger.error(f"   建議: 檔案可能損壞或格式不正確")
            raise AudioProcessingError(f"無法分析音頻: 檔案可能損壞")
        except Exception as e:
            logger.error(f"❌ 計算增益時發生錯誤: {e}")
            logger.exception(f"   完整錯誤資訊")
            raise AudioProcessingError(f"無法計算增益: {str(e)}")
    
    def _backup_original(self, file_path: Path) -> Path:
        """
        備份原始檔案
        
        Args:
            file_path: 原始檔案路徑
            
        Returns:
            備份檔案路徑
            
        Raises:
            AudioProcessingError: 備份失敗時
        """
        try:
            logger.debug(f"🔍 檢查備份需求: {file_path.name}")
            
            # 檢查檔案是否已經是備份檔案
            if file_path.name.startswith(self.backup_prefix):
                logger.debug(f"⏭️  檔案已是備份檔案，跳過: {file_path.name}")
                raise AudioProcessingError("檔案已是備份檔案")
            
            # 建立備份檔案路徑
            backup_path = file_path.parent / f"{self.backup_prefix}{file_path.name}"
            logger.debug(f"📝 備份目標路徑: {backup_path}")
            
            # 如果備份已存在，不重複備份
            if backup_path.exists():
                logger.debug(f"✓ 備份檔案已存在，跳過重複備份: {backup_path.name}")
                logger.info(f"📦 使用現有備份: {backup_path.name}")
                return backup_path
            
            # 檢查磁碟空間（簡單檢查）
            file_size = file_path.stat().st_size
            logger.debug(f"📊 檔案大小: {file_size / 1024 / 1024:.2f} MB")
            
            # 執行備份
            logger.debug(f"🔄 開始複製檔案...")
            import shutil
            shutil.copy2(file_path, backup_path)
            
            # 驗證備份
            if backup_path.exists():
                backup_size = backup_path.stat().st_size
                if backup_size == file_size:
                    logger.info(f"✅ 備份完成並驗證: {file_path.name} -> {backup_path.name}")
                else:
                    logger.warning(f"⚠️  備份大小不符: 原始 {file_size}, 備份 {backup_size}")
            else:
                logger.error(f"❌ 備份檔案未成功創建: {backup_path}")
                raise AudioProcessingError("備份檔案創建失敗")
            
            return backup_path
            
        except AudioProcessingError:
            raise
        except PermissionError as e:
            logger.error(f"❌ 權限不足，無法備份: {file_path}")
            logger.error(f"   詳細資訊: {e}")
            logger.error(f"   建議: 請檢查檔案和目錄的讀寫權限")
            raise AudioProcessingError(f"權限不足，無法創建備份檔案")
        except OSError as e:
            logger.error(f"❌ 系統錯誤，備份失敗: {file_path}")
            logger.error(f"   詳細資訊: {e}")
            logger.error(f"   建議: 請檢查磁碟空間是否充足")
            raise AudioProcessingError(f"系統錯誤，無法創建備份: {str(e)}")
        except Exception as e:
            logger.error(f"❌ 備份檔案時發生未預期錯誤: {file_path}")
            logger.exception(f"   完整錯誤資訊: {e}")
            raise AudioProcessingError(f"備份失敗: {str(e)}")
    
    def safe_process_file(self, file_path: Path) -> ProcessingResult:
        """
        安全地處理單一檔案，包含完整錯誤處理
        
        這是一個包裝函數，提供額外的錯誤處理層級，
        確保任何未預期的錯誤都能被妥善處理並記錄。
        
        Args:
            file_path: 檔案路徑
            
        Returns:
            處理結果，包含成功/失敗狀態和詳細資訊
        """
        try:
            logger.info(f"🔄 開始安全處理: {file_path.name}")
            return self._normalize_single_file(file_path)
        except FileNotFoundError as e:
            logger.error(f"❌ 檔案不存在: {file_path}")
            logger.error(f"   詳細資訊: {e}")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message="檔案不存在，請確認檔案路徑是否正確",
                processing_time=0.0
            )
        except PermissionError as e:
            logger.error(f"❌ 權限不足: {file_path}")
            logger.error(f"   詳細資訊: {e}")
            logger.error(f"   建議: 請檢查檔案權限或以管理員身份執行")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message="權限不足，請檢查檔案權限或以管理員身份執行",
                processing_time=0.0
            )
        except AudioProcessingError as e:
            logger.error(f"❌ 音頻處理失敗: {file_path}")
            logger.error(f"   原因: {e}")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message=f"音頻處理失敗: {str(e)}",
                processing_time=0.0
            )
        except OSError as e:
            logger.error(f"❌ 系統錯誤: {file_path}")
            logger.error(f"   詳細資訊: {e}")
            logger.error(f"   建議: 請檢查磁碟空間、檔案系統狀態或檔案是否被其他程式佔用")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message=f"系統錯誤: {str(e)}。請檢查磁碟空間或檔案狀態",
                processing_time=0.0
            )
        except Exception as e:
            logger.exception(f"❌ 未預期的錯誤: {file_path}")
            logger.error(f"   錯誤類型: {type(e).__name__}")
            logger.error(f"   錯誤訊息: {e}")
            logger.error(f"   建議: 請查看完整日誌檔案以獲取更多資訊")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message=f"未知錯誤 ({type(e).__name__}): {str(e)}",
                processing_time=0.0
            )
    
    def _normalize_single_file(self, file_path: Path) -> ProcessingResult:
        """
        處理單一音頻檔案
        
        Args:
            file_path: 檔案路徑
            
        Returns:
            處理結果
        """
        start_time = time.time()
        
        try:
            logger.info(f"🎵 開始處理: {file_path.name}")
            
            # 檢查檔案是否存在
            if not file_path.exists():
                raise FileNotFoundError(f"檔案不存在: {file_path}")
            
            # 檢查是否為備份檔案
            if file_path.name.startswith(self.backup_prefix):
                logger.info(f"⏭️  跳過備份檔案: {file_path.name}")
                return ProcessingResult(
                    file_path=file_path,
                    success=False,
                    original_db=None,
                    adjusted_db=None,
                    error_message="跳過備份檔案",
                    processing_time=time.time() - start_time
                )
            
            # 備份原始檔案
            try:
                self._backup_original(file_path)
            except AudioProcessingError as e:
                if "已是備份檔案" in str(e):
                    return ProcessingResult(
                        file_path=file_path,
                        success=False,
                        original_db=None,
                        adjusted_db=None,
                        error_message="跳過備份檔案",
                        processing_time=time.time() - start_time
                    )
                raise
            
            # 載入音頻檔案
            logger.debug(f"📂 載入音頻檔案: {file_path.name}")
            try:
                audio = AudioSegment.from_mp3(str(file_path))
                logger.debug(f"✓ 音頻載入成功")
                
                # 記錄原始音頻資訊
                logger.debug(f"📊 音頻資訊:")
                logger.debug(f"   聲道數: {audio.channels}")
                logger.debug(f"   取樣率: {audio.frame_rate} Hz")
                logger.debug(f"   位元深度: {audio.sample_width * 8} bit")
                logger.debug(f"   長度: {len(audio) / 1000:.2f} 秒")
                
            except Exception as e:
                logger.error(f"❌ 無法載入音頻檔案: {file_path.name}")
                logger.error(f"   原因: {e}")
                raise AudioProcessingError(f"無法載入音頻檔案，可能是檔案損壞或格式不支援")
            
            original_db = audio.dBFS
            logger.debug(f"📊 原始音量: {original_db:.2f} dBFS")
            
            # 計算增益
            logger.debug(f"🔢 計算所需增益...")
            gain_needed = self._calculate_gain(audio)
            
            # 應用增益調整
            logger.debug(f"⚡ 應用增益調整: {gain_needed:.2f} dB")
            try:
                normalized_audio = audio.apply_gain(gain_needed)
                adjusted_db = normalized_audio.dBFS
                logger.debug(f"✓ 增益調整完成，新音量: {adjusted_db:.2f} dBFS")
            except Exception as e:
                logger.error(f"❌ 應用增益時發生錯誤: {e}")
                raise AudioProcessingError(f"無法調整音量: {str(e)}")
            
            # 決定輸出路徑
            if self.output_mode == "subfolder":
                output_dir = file_path.parent / "_normalized"
                logger.debug(f"📁 創建輸出目錄: {output_dir}")
                try:
                    output_dir.mkdir(exist_ok=True)
                except Exception as e:
                    logger.error(f"❌ 無法創建輸出目錄: {e}")
                    raise AudioProcessingError(f"無法創建輸出目錄: {str(e)}")
                output_path = output_dir / file_path.name
            else:  # overwrite
                output_path = file_path
            
            logger.debug(f"💾 輸出路徑: {output_path}")
            
            # 儲存處理後的檔案
            logger.debug(f"💾 儲存處理後的檔案...")
            try:
                # 使用高品質設定匯出，保留原始音質
                # bitrate: 320k 是 MP3 的最高品質
                # parameters: 額外的 ffmpeg 參數
                normalized_audio.export(
                    str(output_path),
                    format="mp3",
                    bitrate="320k",  # 使用最高品質位元率
                    parameters=[
                        "-q:a", "0",  # 最高品質設定
                        "-ar", str(audio.frame_rate),  # 保留原始取樣率
                    ]
                )
                logger.debug(f"✓ 檔案儲存成功（320kbps 高品質）")
            except Exception as e:
                logger.error(f"❌ 儲存檔案時發生錯誤: {e}")
                logger.error(f"   建議: 請檢查磁碟空間和寫入權限")
                raise AudioProcessingError(f"無法儲存處理後的檔案: {str(e)}")
            
            processing_time = time.time() - start_time
            
            logger.info(f"✅ 處理完成: {file_path.name} ({original_db:.2f} -> {adjusted_db:.2f} dBFS, {processing_time:.2f}s)")
            
            return ProcessingResult(
                file_path=file_path,
                success=True,
                original_db=original_db,
                adjusted_db=adjusted_db,
                error_message=None,
                processing_time=processing_time
            )
            
        except FileNotFoundError as e:
            logger.error(f"❌ 檔案不存在: {file_path}")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message="檔案不存在",
                processing_time=time.time() - start_time
            )
        except PermissionError as e:
            logger.error(f"❌ 權限不足: {file_path}")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message="權限不足",
                processing_time=time.time() - start_time
            )
        except AudioProcessingError as e:
            logger.error(f"❌ 音頻處理失敗: {file_path}, 原因: {e}")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message=str(e),
                processing_time=time.time() - start_time
            )
        except Exception as e:
            logger.exception(f"❌ 未預期的錯誤: {file_path}")
            return ProcessingResult(
                file_path=file_path,
                success=False,
                original_db=None,
                adjusted_db=None,
                error_message=f"未知錯誤: {e}",
                processing_time=time.time() - start_time
            )
    
    def normalize_folder(
        self,
        source_path: Path,
        progress_callback: Optional[Callable[[int, int, str], None]] = None
    ) -> NormalizationReport:
        """
        批量處理資料夾中的所有 MP3 檔案
        
        Args:
            source_path: 來源資料夾路徑
            progress_callback: 進度回調函數 (current, total, filename)
            
        Returns:
            處理報告
        """
        start_time = time.time()
        
        logger.info(f"🎵 開始掃描資料夾: {source_path}")
        
        # 掃描資料夾中的所有 MP3 檔案
        try:
            logger.debug(f"🔍 驗證來源路徑: {source_path}")
            source_path = Path(source_path)
            
            if not source_path.exists():
                logger.error(f"❌ 資料夾不存在: {source_path}")
                logger.error(f"   建議: 請確認路徑是否正確，或資料夾是否已被移動或刪除")
                return NormalizationReport(
                    total_files=0,
                    successful=0,
                    failed=0,
                    skipped=0,
                    total_time=0.0,
                    results=[]
                )
            
            if not source_path.is_dir():
                logger.error(f"❌ 路徑不是資料夾: {source_path}")
                logger.error(f"   建議: 請選擇一個資料夾而非檔案")
                return NormalizationReport(
                    total_files=0,
                    successful=0,
                    failed=0,
                    skipped=0,
                    total_time=0.0,
                    results=[]
                )
            
            # 檢查資料夾讀取權限
            try:
                # 嘗試列出資料夾內容以驗證讀取權限
                _ = list(source_path.iterdir())
            except PermissionError:
                logger.error(f"❌ 無法讀取資料夾: {source_path}")
                logger.error(f"   建議: 請檢查資料夾權限或以管理員身份執行")
                return NormalizationReport(
                    total_files=0,
                    successful=0,
                    failed=0,
                    skipped=0,
                    total_time=0.0,
                    results=[]
                )
            
            # 找出所有 MP3 檔案（排除備份檔案）
            logger.debug(f"🔍 掃描 MP3 檔案...")
            try:
                all_mp3_files = list(source_path.glob("*.mp3"))
                logger.debug(f"   找到 {len(all_mp3_files)} 個 MP3 檔案（包含備份）")
                
                mp3_files = [
                    f for f in all_mp3_files
                    if not f.name.startswith(self.backup_prefix)
                ]
                
                backup_files = len(all_mp3_files) - len(mp3_files)
                if backup_files > 0:
                    logger.debug(f"   排除 {backup_files} 個備份檔案")
                
            except PermissionError as e:
                logger.error(f"❌ 無法掃描資料夾: 權限不足")
                logger.error(f"   建議: 請檢查資料夾權限或以管理員身份執行")
                return NormalizationReport(
                    total_files=0,
                    successful=0,
                    failed=0,
                    skipped=0,
                    total_time=time.time() - start_time,
                    results=[]
                )
            
            total_files = len(mp3_files)
            logger.info(f"📁 找到 {total_files} 個待處理的 MP3 檔案")
            
            if total_files == 0:
                logger.warning("⚠️  資料夾中沒有找到可處理的 MP3 檔案")
                logger.warning("   建議: 請確認資料夾中包含 MP3 檔案，且檔案名稱不以 'original_' 開頭")
                return NormalizationReport(
                    total_files=0,
                    successful=0,
                    failed=0,
                    skipped=0,
                    total_time=time.time() - start_time,
                    results=[]
                )
            
            # 使用 ThreadPoolExecutor 並行處理
            results = []
            successful = 0
            failed = 0
            skipped = 0
            
            with ThreadPoolExecutor(max_workers=self.harmony_threads) as executor:
                # 提交所有任務（使用 safe_process_file 確保錯誤處理）
                future_to_file = {
                    executor.submit(self.safe_process_file, file_path): file_path
                    for file_path in mp3_files
                }
                
                # 使用 tqdm 顯示進度
                with tqdm(total=total_files, desc="🎵 處理中", unit="檔案") as pbar:
                    for idx, future in enumerate(as_completed(future_to_file), 1):
                        file_path = future_to_file[future]
                        
                        try:
                            result = future.result()
                            results.append(result)
                            
                            # 統計結果
                            if result.success:
                                successful += 1
                            elif result.error_message and "跳過" in result.error_message:
                                skipped += 1
                            else:
                                failed += 1
                            
                            # 更新進度條
                            pbar.set_postfix_str(f"✅ {successful} | ❌ {failed} | ⏭️ {skipped}")
                            pbar.update(1)
                            
                            # 呼叫進度回調（供 GUI 使用）
                            if progress_callback:
                                try:
                                    progress_callback(idx, total_files, file_path.name)
                                except Exception as e:
                                    logger.warning(f"進度回調執行失敗: {e}")
                            
                        except Exception as e:
                            logger.error(f"❌ 處理任務時發生錯誤: {file_path.name}")
                            logger.exception(f"   完整錯誤資訊: {e}")
                            logger.error(f"   建議: 請查看日誌檔案以獲取詳細資訊")
                            failed += 1
                            results.append(ProcessingResult(
                                file_path=file_path,
                                success=False,
                                original_db=None,
                                adjusted_db=None,
                                error_message=f"任務執行失敗: {str(e)}",
                                processing_time=0.0
                            ))
            
            total_time = time.time() - start_time
            
            # 生成報告
            report = NormalizationReport(
                total_files=total_files,
                successful=successful,
                failed=failed,
                skipped=skipped,
                total_time=total_time,
                results=results
            )
            
            logger.info(f"🎉 批量處理完成！")
            logger.info(report.to_summary())
            
            return report
            
        except KeyboardInterrupt:
            logger.warning("⚠️  使用者中斷處理")
            logger.info("   已處理的檔案將保留其結果")
            return NormalizationReport(
                total_files=0,
                successful=0,
                failed=0,
                skipped=0,
                total_time=time.time() - start_time,
                results=[]
            )
        except Exception as e:
            logger.exception(f"❌ 批量處理時發生未預期的錯誤")
            logger.error(f"   錯誤類型: {type(e).__name__}")
            logger.error(f"   錯誤訊息: {e}")
            logger.error(f"   建議: 請查看完整日誌檔案 (logs/normalizer.log) 以獲取更多資訊")
            return NormalizationReport(
                total_files=0,
                successful=0,
                failed=0,
                skipped=0,
                total_time=time.time() - start_time,
                results=[]
            )
