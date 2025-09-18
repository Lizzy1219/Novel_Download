# Novel Download - 《全知讀者視角》（Omniscient Reader's Viewpoint）

這是一個簡單的 Python 爬蟲程式，可以自動從指定小說網站下載《全知讀者視角》內容，並以 `.txt` 檔案形式保存。
**本專案僅供學習使用，請勿用於任何商業用途。**

---

## 功能
- 自動抓取小說各章節內容
- 將內容依序寫入本地 `全知讀者視角.txt`
- 支援多章節連續下載，直到最後一章自動停止

---

## 安裝方式
1. 下載專案到本地
    ```bash
    git clone https://github.com/Lizzy1219/Novel_Download.git`
    cd Novel_Download
    ```
2. 手動安裝套件
    ```bash
    pip install requests lxml
    ```

---

## 使用方式
執行程式後檔案會保存在`全知讀者視角.txt`，下載進度將會在終端顯示。

---

## 注意事項
- 本專案僅供個人學習與練習Python爬蟲技術使用。
- 請勿將下載好的小說上傳到任何平台以避免版權爭議。