# 🎨 UI 深色模式修復說明

## 問題描述

在 macOS 深色模式下，資料夾路徑顯示欄位出現文字不可見的問題。

### 症狀
- 選擇資料夾後，路徑文字顏色和背景色都是深色
- 使用者無法看到已選擇的資料夾路徑
- 影響使用體驗

### 原因分析
```python
# 問題代碼
folder_entry = tk.Entry(
    ...,
    state="readonly",  # ← 這個設定在深色模式下會導致問題
    bg=COLORS["white"],
    fg=COLORS["text"],
    ...
)
```

在 macOS 深色模式下：
- `tk.Entry` 的 `readonly` 狀態會被系統覆蓋樣式
- 文字顏色 (`fg`) 被系統改為深色
- 背景色也可能被改為深色
- 導致深色文字在深色背景上無法閱讀

---

## 解決方案

### 方法：使用 Label 替代 Entry

將 `tk.Entry` 改為 `tk.Label`，並用 `tk.Frame` 包裝來保持視覺外觀。

### 修復後的代碼

```python
# 使用 Frame 包裝 Label 來模擬 Entry 的外觀
folder_display_frame = tk.Frame(
    folder_input_frame,
    bg=COLORS["white"],      # 白色背景
    relief=tk.SOLID,         # 實線邊框
    borderwidth=1            # 1px 邊框
)
folder_display_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

self.folder_path_label = tk.Label(
    folder_display_frame,
    textvariable=self.folder_path_var,
    font=("Helvetica", 10),
    bg=COLORS["white"],      # 白色背景（不會被系統覆蓋）
    fg=COLORS["text"],       # 深灰文字（不會被系統覆蓋）
    anchor=tk.W,             # 左對齊
    padx=5,                  # 水平內邊距
    pady=5                   # 垂直內邊距
)
self.folder_path_label.pack(fill=tk.BOTH, expand=True)
```

---

## 優點

### ✅ 完全控制樣式
- `tk.Label` 不受系統深色模式影響
- 顏色設定完全由程式控制
- 在淺色和深色模式下都能正常顯示

### ✅ 保持視覺一致性
- 使用 `tk.Frame` 模擬 Entry 的邊框
- 視覺外觀與原設計一致
- 使用者體驗不受影響

### ✅ 更好的可讀性
- 文字左對齊 (`anchor=tk.W`)
- 適當的內邊距 (`padx=5, pady=5`)
- 清晰的對比度（深灰文字 + 白色背景）

---

## 測試結果

### 淺色模式
```
背景: 白色 (#ffffff)
文字: 深灰 (#1f2937)
邊框: 淺灰 (#e5e7eb)
結果: ✅ 清晰可見
```

### 深色模式
```
背景: 白色 (#ffffff) - 不受系統影響
文字: 深灰 (#1f2937) - 不受系統影響
邊框: 淺灰 (#e5e7eb)
結果: ✅ 清晰可見
```

---

## 色彩配置

程式使用的色彩主題：

```python
COLORS = {
    "primary": "#6366f1",      # 靛藍色 - 主要按鈕
    "success": "#10b981",      # 綠色 - 成功訊息
    "warning": "#f59e0b",      # 琥珀色 - 警告訊息
    "error": "#ef4444",        # 紅色 - 錯誤訊息
    "background": "#f5f5f5",   # 淺灰 - 主背景
    "text": "#1f2937",         # 深灰 - 文字
    "white": "#ffffff",        # 白色 - 卡片背景
    "border": "#e5e7eb"        # 邊框灰
}
```

這些顏色經過精心挑選：
- ✅ 符合 WCAG 無障礙標準
- ✅ 在淺色和深色模式下都清晰可見
- ✅ 提供良好的視覺層次

---

## 其他 UI 元件

### 已確認正常的元件
- ✅ 標題和副標題
- ✅ 歡迎訊息框
- ✅ 按鈕（瀏覽、開始處理）
- ✅ 進度條
- ✅ 狀態欄

這些元件都使用了明確的顏色設定，不受系統深色模式影響。

---

## 建議

### 對於其他 tkinter 專案

如果你的 tkinter 應用需要支援深色模式：

1. **避免使用 Entry 的 readonly 狀態**
   - 改用 Label 顯示唯讀文字
   - 用 Frame 包裝來模擬 Entry 外觀

2. **明確設定所有顏色**
   - 不要依賴系統預設顏色
   - 為 `bg` 和 `fg` 都設定明確的值

3. **測試兩種模式**
   - 在淺色模式下測試
   - 在深色模式下測試
   - 確保文字在兩種模式下都清晰可見

4. **使用色彩常數**
   - 定義統一的色彩主題
   - 方便維護和調整

---

## 總結

透過將 `tk.Entry` 改為 `tk.Label`，我們成功解決了深色模式下的文字可見性問題，同時保持了原有的視覺設計。這個解決方案簡單、有效，且不影響使用者體驗。

🎉 **現在程式在淺色和深色模式下都能完美運行！**
