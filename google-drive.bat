@echo off
REM Google Drive 文件管理工具 - 使用 rclone
REM 設定方式：
REM   1. 執行: rclone config
REM   2. 選擇: n (New remote)
REM   3. 名稱: gdrive
REM   4. 儲存類型: 輸入 "drive" 或選擇 Google Drive
REM   5. Client ID/Secret: 留空（使用預設）
REM   6. 自動設定: 輸入 "y" 或 "n" (建議用瀏覽器登入)
REM   7. 瀏覽器會開啟，登入 Google 帳號
REM   8. 完成後回到終端，選擇 "y" 確認

REM 測試連接
echo 測試 Google Drive 連接...
rclone about gdrive:

echo.
echo 使用方式:
echo   rclone list gdrive:               - 列出根目錄
echo   rclone list gdrive:/Music          - 列出 Music 資料夾
echo   rclone copy "C:\下載" gdrive:/Music - 上傳資料夾
echo   rclone copy gdrive:/Music "C:\下載" - 下載資料夾
