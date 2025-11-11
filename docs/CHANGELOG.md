# 🎵 MP3 Volume Normalizer - 更新日誌

## 2025-11-11 - 深色模式修復

### 🐛 修復的問題

#### 問題：資料夾路徑顯示在深色模式下看不清楚
- **症狀**: 選擇資料夾後，路徑文字顏色和背景色都是深色，無法閱讀
- **原因**: macOS 深色模式下，`tk.Entry` 的 `readonly` 狀態會導致文字顏色變深
- **影響**: 使用者無法看到已選擇的資料夾路徑

### ✅ 解決方案

將資料夾路徑顯示從 `tk.Entry` 改為 `tk.Label`：

**修改前：**
```python
folder_entry = tk.Entry(
    folder_input_frame,
    textvariable=self.folder_path_var,
    font=("Helvetica", 10),
    state="readonly",
    bg=COLORS["white"],
    fg=COLORS["text"],
    relief=tk.SOLID,
    borderwidth=1
)
```

**修改後：**
```python
# 使用 Frame 包裝 Label 來模擬 Entry 的外觀
folder_display_frame = tk.Frame(
    folder_input_frame,
    bg=COLORS["white"],
    relief=tk.SOLID,
    borderwidth=1
)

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
```

### 🎨 改進效果

- ✅ 文字在淺色和深色模式下都清晰可見
- ✅ 保持原有的視覺外觀（邊框、背景色）
- ✅ 文字左對齊，更易閱讀
- ✅ 適當的內邊距，視覺更舒適

---

## 2025-11-11 - 環境設定修復

### 🐛 修復的問題

#### 1. ModuleNotFoundError: No module named 'pydub'
- **原因**: `run.sh` 使用系統 Python 而非虛擬環境中的 Python
- **修復**: 改用虛擬環境中的 `python` 命令

#### 2. UnboundLocalError: FFmpegNotFoundError
- **原因**: 在 except 區塊中引用未導入的異常類別
- **修復**: 將 import 移到 try 區塊外部，添加 ImportError 處理

#### 3. tkinter 版本問題
- **原因**: 系統 Python 使用舊版 Tcl/Tk 8.5
- **修復**: 使用 Homebrew Python 3.9（包含 Tcl/Tk 8.6）

---

## 📋 當前版本資訊

### 系統環境
- **Python**: 3.9.24 (Homebrew)
- **Tcl/Tk**: 8.6.17
- **ffmpeg**: 8.0

### Python 套件
- **pydub**: 0.25.1
- **tqdm**: 4.67.1

### 功能特性
- ✅ 圖形使用者介面 (GUI)
- ✅ 批量 MP3 音量正規化
- ✅ 自動備份原始檔案
- ✅ 即時進度顯示
- ✅ 詳細日誌記錄
- ✅ 完整錯誤處理
- ✅ 深色模式支援

---

## 🚀 使用方式

### 啟動程式
```bash
./run.sh
```

### 測試環境
```bash
./test_setup.sh
```

### 快速啟動
```bash
./start.sh
```

---

## 2025-11-11 - 音質保留修復

### 🐛 修復的問題

#### 問題：處理後的 MP3 檔案變小，音質下降
- **症狀**: 調整音量後，檔案大小明顯變小
- **原因**: pydub 的 `export()` 使用預設的低位元率（~128 kbps）
- **影響**: 音質下降，細節損失

### ✅ 解決方案

在匯出時明確指定高品質參數：

```python
normalized_audio.export(
    str(output_path),
    format="mp3",
    bitrate="320k",  # 使用最高品質位元率
    parameters=[
        "-q:a", "0",  # 最高品質設定
        "-ar", str(audio.frame_rate),  # 保留原始取樣率
    ]
)
```

### 🎵 改進效果

- ✅ 使用 320 kbps（MP3 最高品質）
- ✅ 保留原始取樣率
- ✅ 檔案大小與原始檔案相近
- ✅ 音質完全保留
- ✅ 記錄詳細音頻資訊（聲道、取樣率、位元深度）

---

## 📝 已知問題

目前沒有已知問題。

---

## 🔮 未來計劃

- [ ] 支援更多音頻格式（WAV, FLAC, AAC）
- [ ] 可自訂目標音量
- [ ] 批量處理進度儲存/恢復
- [ ] 音量分析報告匯出
- [ ] 命令行介面 (CLI) 模式

---

## 📞 回報問題

如果遇到任何問題，請查看：
- `logs/normalizer.log` - 詳細日誌
- `QUICKSTART.md` - 快速開始指南
- `SETUP.md` - 詳細設定指南
