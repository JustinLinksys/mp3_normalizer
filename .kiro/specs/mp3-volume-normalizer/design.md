# Design Document

## Overview

MP3 Volume Normalizer 是一個優雅的音頻處理工具，採用 vibe coding style 設計理念。系統採用模組化架構，將核心音頻處理邏輯、GUI 介面和主程式入口分離，確保代碼的可維護性和可擴展性。

核心技術棧：
- **音頻處理**: pydub + ffmpeg
- **並行處理**: concurrent.futures.ThreadPoolExecutor
- **進度顯示**: tqdm
- **GUI**: tkinter (Python 內建)
- **日誌**: logging 模組

設計哲學：極簡、優雅、詩意的代碼風格，讓程式碼本身成為一種藝術表達。

## Architecture

### 系統架構圖

```mermaid
graph TD
    A[main.py 主程式入口] --> B[gui.py GUI 模組]
    A --> C[normalizer.py 核心處理模組]
    B --> C
    C --> D[pydub 音頻處理]
    C --> E[ThreadPoolExecutor 並行處理]
    C --> F[logging 日誌系統]
    D --> G[ffmpeg 底層引擎]
    B --> H[tkinter GUI 元件]
```

### 模組職責

1. **main.py** - 應用程式入口點
   - 初始化日誌系統
   - 檢查 ffmpeg 環境
   - 啟動 GUI 或 CLI 模式
   - 顯示歡迎訊息

2. **normalizer.py** - 核心音頻處理引擎
   - 音量分析與正規化
   - 檔案備份管理
   - 多執行緒處理協調
   - 錯誤處理與恢復

3. **gui.py** - 圖形使用者介面
   - 資料夾選擇（拖曳 + 瀏覽）
   - 進度顯示與狀態更新
   - 使用者互動控制
   - 結果報告展示

## Components and Interfaces

### 1. AudioNormalizer 類別 (normalizer.py)

```python
class AudioNormalizer:
    """🎵 優雅的音頻正規化引擎"""
    
    def __init__(
        self,
        serenity_level: float = -18.0,  # 目標音量 (dBFS)
        harmony_threads: int = 4,        # 並行執行緒數
        output_mode: str = "overwrite"   # "overwrite" 或 "subfolder"
    ):
        """初始化正規化器"""
        pass
    
    def normalize_folder(
        self,
        source_path: Path,
        progress_callback: Optional[Callable] = None
    ) -> NormalizationReport:
        """批量處理資料夾中的所有 MP3 檔案"""
        pass
    
    def _normalize_single_file(
        self,
        file_path: Path
    ) -> ProcessingResult:
        """處理單一音頻檔案"""
        pass
    
    def _backup_original(self, file_path: Path) -> Path:
        """備份原始檔案"""
        pass
    
    def _calculate_gain(self, audio: AudioSegment) -> float:
        """計算所需的增益調整"""
        pass
```

### 2. NormalizerGUI 類別 (gui.py)

```python
class NormalizerGUI:
    """✨ 溫暖而優雅的圖形介面"""
    
    def __init__(self, root: tk.Tk):
        """初始化 GUI 元件"""
        pass
    
    def _create_widgets(self):
        """創建所有 UI 元件"""
        pass
    
    def _on_folder_select(self):
        """處理資料夾選擇事件"""
        pass
    
    def _on_start_processing(self):
        """開始處理流程"""
        pass
    
    def _update_progress(self, current: int, total: int, filename: str):
        """更新進度顯示"""
        pass
    
    def _show_completion_report(self, report: NormalizationReport):
        """顯示處理完成報告"""
        pass
```

### 3. 資料模型

```python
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
        pass
```

## Data Models

### 檔案處理流程

```mermaid
sequenceDiagram
    participant User
    participant GUI
    participant Normalizer
    participant FileSystem
    participant FFmpeg
    
    User->>GUI: 選擇資料夾
    GUI->>Normalizer: normalize_folder(path)
    Normalizer->>FileSystem: 掃描 MP3 檔案
    
    loop 每個檔案
        Normalizer->>FileSystem: 備份原始檔案
        Normalizer->>FFmpeg: 載入音頻
        Normalizer->>FFmpeg: 分析音量
        Normalizer->>FFmpeg: 調整音量
        Normalizer->>FileSystem: 儲存處理後檔案
        Normalizer->>GUI: 更新進度
    end
    
    Normalizer->>GUI: 返回處理報告
    GUI->>User: 顯示完成訊息
```

### 配置管理

使用簡單的配置字典或可選的 config.json：

```python
DEFAULT_CONFIG = {
    "serenity_level": -18.0,      # 目標音量 (dBFS)
    "harmony_threads": 4,          # 執行緒數
    "output_mode": "overwrite",    # 輸出模式
    "backup_prefix": "original_",  # 備份前綴
    "log_level": "INFO",           # 日誌級別
    "supported_formats": [".mp3"]  # 支援的格式
}
```

## Error Handling

### 錯誤分類與處理策略

1. **環境錯誤** (Critical)
   - ffmpeg 未安裝 → 顯示安裝指引並退出
   - Python 版本不符 → 顯示版本要求

2. **檔案系統錯誤** (Recoverable)
   - 資料夾不存在 → 提示使用者重新選擇
   - 權限不足 → 記錄錯誤並跳過該檔案
   - 磁碟空間不足 → 停止處理並通知使用者

3. **音頻處理錯誤** (Recoverable)
   - 檔案損壞 → 記錄錯誤並跳過
   - 格式不支援 → 記錄警告並跳過
   - 處理超時 → 記錄錯誤並跳過

### 錯誤處理實作

```python
class AudioProcessingError(Exception):
    """音頻處理相關錯誤"""
    pass

class FFmpegNotFoundError(Exception):
    """ffmpeg 未安裝錯誤"""
    pass

def safe_process_file(file_path: Path) -> ProcessingResult:
    """安全地處理單一檔案，包含完整錯誤處理"""
    try:
        # 處理邏輯
        pass
    except FileNotFoundError:
        logger.error(f"檔案不存在: {file_path}")
        return ProcessingResult(file_path, False, None, None, "檔案不存在")
    except PermissionError:
        logger.error(f"權限不足: {file_path}")
        return ProcessingResult(file_path, False, None, None, "權限不足")
    except AudioProcessingError as e:
        logger.error(f"音頻處理失敗: {file_path}, 原因: {e}")
        return ProcessingResult(file_path, False, None, None, str(e))
    except Exception as e:
        logger.exception(f"未預期的錯誤: {file_path}")
        return ProcessingResult(file_path, False, None, None, f"未知錯誤: {e}")
```

### 日誌系統設計

```python
# 日誌配置
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    handlers=[
        logging.FileHandler('normalizer.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

# 日誌使用範例
logger.info("🎵 開始處理資料夾: {folder_path}")
logger.debug(f"檔案 {filename} 原始音量: {original_db} dBFS")
logger.warning(f"⚠️ 跳過損壞檔案: {filename}")
logger.error(f"❌ 處理失敗: {filename}, 原因: {error}")
```

## Testing Strategy

### 測試層級

1. **單元測試** (Optional)
   - 測試 `_calculate_gain()` 計算邏輯
   - 測試 `_backup_original()` 備份機制
   - 測試配置載入與驗證
   - 測試錯誤處理邏輯

2. **整合測試** (Optional)
   - 測試完整的檔案處理流程
   - 測試多執行緒處理正確性
   - 測試 GUI 與核心模組的互動

3. **手動測試場景**
   - 處理包含 100+ 檔案的資料夾
   - 測試包含損壞檔案的資料夾
   - 測試權限受限的資料夾
   - 測試 GUI 的各種使用者操作

### 測試資料準備

```python
# 測試輔助函數
def create_test_audio(duration_ms: int = 1000, db: float = -20.0) -> AudioSegment:
    """生成測試用音頻"""
    pass

def create_test_folder(num_files: int = 10) -> Path:
    """創建包含測試 MP3 的臨時資料夾"""
    pass
```

## Implementation Notes

### FFmpeg 檢查與安裝指引

```python
def check_ffmpeg() -> bool:
    """檢查 ffmpeg 是否可用"""
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def show_ffmpeg_installation_guide():
    """顯示 ffmpeg 安裝指引"""
    message = """
    🎵 需要安裝 ffmpeg
    
    macOS 安裝方式：
    brew install ffmpeg
    
    或訪問: https://ffmpeg.org/download.html
    """
    print(message)
    # 在 GUI 中也顯示此訊息
```

### 音量正規化演算法

使用 pydub 的內建功能：

```python
def normalize_audio(audio: AudioSegment, target_db: float = -18.0) -> AudioSegment:
    """
    將音頻正規化到目標音量
    
    使用 dBFS (decibels relative to full scale) 作為標準
    -18 dBFS 是常見的廣播標準
    """
    current_db = audio.dBFS
    gain_needed = target_db - current_db
    
    # 應用增益調整
    normalized = audio.apply_gain(gain_needed)
    
    return normalized
```

### 多執行緒處理策略

```python
def process_files_parallel(
    files: List[Path],
    max_workers: int = 4
) -> List[ProcessingResult]:
    """並行處理多個檔案"""
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # 提交所有任務
        future_to_file = {
            executor.submit(process_single_file, f): f 
            for f in files
        }
        
        # 使用 tqdm 顯示進度
        with tqdm(total=len(files), desc="🎵 處理中") as pbar:
            for future in as_completed(future_to_file):
                result = future.result()
                results.append(result)
                pbar.update(1)
    
    return results
```

### GUI 設計細節

```python
# 主視窗配置
window_config = {
    "title": "🎵 MP3 Volume Normalizer",
    "geometry": "600x400",
    "resizable": False,
    "background": "#f5f5f5"
}

# 色彩主題 (優雅的配色)
colors = {
    "primary": "#6366f1",      # 靛藍色
    "success": "#10b981",      # 綠色
    "warning": "#f59e0b",      # 琥珀色
    "error": "#ef4444",        # 紅色
    "background": "#f5f5f5",   # 淺灰
    "text": "#1f2937"          # 深灰
}
```

## Performance Considerations

1. **記憶體管理**
   - 使用串流處理避免一次載入所有檔案
   - 處理完單一檔案後立即釋放記憶體

2. **執行緒數量優化**
   - 預設使用 CPU 核心數
   - 可根據檔案大小動態調整

3. **I/O 優化**
   - 批次讀寫減少磁碟操作
   - 使用緩衝區提升效能

## Deployment

### 專案結構

```
mp3-volume-normalizer/
├── main.py              # 主程式入口
├── normalizer.py        # 核心處理模組
├── gui.py              # GUI 模組
├── requirements.txt    # 依賴清單
├── README.md          # 使用說明
├── config.json        # 配置檔案 (可選)
└── logs/              # 日誌目錄
    └── normalizer.log
```

### 打包建議

使用 PyInstaller 打包成獨立執行檔：

```bash
# 安裝 PyInstaller
pip install pyinstaller

# 打包成單一執行檔
pyinstaller --onefile --windowed --name "MP3Normalizer" main.py

# 包含 ffmpeg (需要手動處理)
# 將 ffmpeg 二進位檔放入專案並在打包時包含
```

### 依賴管理

```txt
# requirements.txt
pydub>=0.25.1
tqdm>=4.65.0
# tkinter 是 Python 內建模組，無需安裝
```

### 安裝與執行

```bash
# 1. 安裝 Python 依賴
pip install -r requirements.txt

# 2. 安裝 ffmpeg (macOS)
brew install ffmpeg

# 3. 執行程式
python main.py
```
