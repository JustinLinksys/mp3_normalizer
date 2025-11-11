# 🐙 GitHub 專案資訊

## 📍 專案連結

- **倉庫**: https://github.com/JustinLinksys/mp3_normalizer
- **Issues**: https://github.com/JustinLinksys/mp3_normalizer/issues
- **Releases**: https://github.com/JustinLinksys/mp3_normalizer/releases

---

## 🚀 快速開始

### 克隆專案

```bash
# 使用 SSH
git clone git@github.com:JustinLinksys/mp3_normalizer.git

# 或使用 HTTPS
git clone https://github.com/JustinLinksys/mp3_normalizer.git

# 進入專案目錄
cd mp3_normalizer
```

### 安裝和執行

```bash
# 創建虛擬環境
python3 -m venv venv

# 啟動虛擬環境
source venv/bin/activate

# 安裝依賴
pip install -r requirements.txt

# 安裝 ffmpeg
brew install ffmpeg

# 執行程式
./run.sh
```

---

## 📦 專案結構

```
mp3_normalizer/
├── src/          # Python 原始碼
├── docs/         # 文件
├── scripts/      # Shell 腳本
├── tests/        # 測試
├── logs/         # 日誌
└── venv/         # 虛擬環境
```

詳細說明請參考 [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

---

## 🤝 貢獻指南

### 回報問題

如果你發現 bug 或有功能建議：

1. 前往 [Issues](https://github.com/JustinLinksys/mp3_normalizer/issues)
2. 點擊 "New Issue"
3. 選擇適當的模板
4. 填寫詳細資訊

### 提交 Pull Request

1. **Fork 專案**
   ```bash
   # 在 GitHub 上點擊 Fork 按鈕
   ```

2. **克隆你的 Fork**
   ```bash
   git clone git@github.com:你的使用者名稱/mp3_normalizer.git
   cd mp3_normalizer
   ```

3. **創建功能分支**
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **進行修改**
   - 修改程式碼
   - 添加測試
   - 更新文件

5. **提交變更**
   ```bash
   git add .
   git commit -m "Add: your feature description"
   ```

6. **推送到你的 Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **創建 Pull Request**
   - 前往 GitHub
   - 點擊 "New Pull Request"
   - 填寫 PR 描述

---

## 📋 提交訊息規範

使用清晰的提交訊息：

```
類型: 簡短描述

詳細說明（可選）

相關 Issue: #123
```

### 類型

- `Add:` - 新增功能
- `Fix:` - 修復 bug
- `Update:` - 更新現有功能
- `Refactor:` - 重構程式碼
- `Docs:` - 更新文件
- `Test:` - 添加或更新測試
- `Style:` - 程式碼格式調整

### 範例

```
Add: CLI interface for batch processing

- Implement command-line argument parsing
- Add progress bar for CLI mode
- Update documentation

Related Issue: #15
```

---

## 🏷️ 版本標籤

專案使用語意化版本：`MAJOR.MINOR.PATCH`

- **MAJOR**: 不相容的 API 變更
- **MINOR**: 向後相容的功能新增
- **PATCH**: 向後相容的 bug 修復

### 創建新版本

```bash
# 更新版本號
# 編輯 src/__init__.py 中的 __version__

# 提交變更
git add .
git commit -m "Release: v1.1.0"

# 創建標籤
git tag -a v1.1.0 -m "Release version 1.1.0"

# 推送標籤
git push origin v1.1.0
```

---

## 🔄 同步 Fork

保持你的 Fork 與上游同步：

```bash
# 添加上游倉庫
git remote add upstream git@github.com:JustinLinksys/mp3_normalizer.git

# 獲取上游變更
git fetch upstream

# 合併到你的主分支
git checkout main
git merge upstream/main

# 推送到你的 Fork
git push origin main
```

---

## 📊 專案統計

### 程式碼統計

```bash
# 統計程式碼行數
find src -name "*.py" | xargs wc -l

# 統計檔案數量
find src -name "*.py" | wc -l
```

### 提交歷史

```bash
# 查看提交歷史
git log --oneline --graph

# 查看特定作者的提交
git log --author="Justin Wu"

# 查看統計資訊
git shortlog -sn
```

---

## 🛡️ 授權

本專案採用 MIT 授權 - 詳見 [LICENSE](../LICENSE) 檔案

### MIT License 重點

- ✅ 商業使用
- ✅ 修改
- ✅ 分發
- ✅ 私人使用
- ⚠️ 需保留版權聲明
- ⚠️ 無擔保

---

## 📞 聯絡方式

- **GitHub Issues**: https://github.com/JustinLinksys/mp3_normalizer/issues
- **Email**: justin@linksys.com

---

## 🌟 Star 歷史

如果這個專案對你有幫助，請給個 Star ⭐️

[![Star History](https://img.shields.io/github/stars/JustinLinksys/mp3_normalizer?style=social)](https://github.com/JustinLinksys/mp3_normalizer/stargazers)

---

## 📈 專案狀態

- **狀態**: 活躍開發中
- **版本**: 1.0.0
- **最後更新**: 2025-11-11
- **維護者**: Justin Wu

---

## 🎯 路線圖

### v1.1.0 (計劃中)
- [ ] CLI 介面實作
- [ ] 支援更多音頻格式（WAV, FLAC）
- [ ] 批量處理進度儲存

### v1.2.0 (未來)
- [ ] 可自訂目標音量
- [ ] 音量分析報告匯出
- [ ] 多語言支援

### v2.0.0 (長期)
- [ ] Web 介面
- [ ] 雲端處理支援
- [ ] API 服務

---

## 🙏 致謝

感謝所有貢獻者和使用者的支持！

### 貢獻者

- Justin Wu - 初始開發

### 使用的開源專案

- [pydub](https://github.com/jiaaro/pydub) - 音頻處理
- [ffmpeg](https://ffmpeg.org/) - 多媒體處理
- [tqdm](https://github.com/tqdm/tqdm) - 進度條

---

**感謝使用 MP3 Volume Normalizer！** 🎵✨
