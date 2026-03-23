@echo off
REM pCloud 文件管理工具
REM 用法：
REM   pcloud.bat list [遠端路徑]        - 列出文件夾內容
REM   pcloud.bat upload 本地路徑 [遠端]  - 上傳文件
REM   pcloud.bat download 遠端路徑 [本地] - 下載文件
REM   pcloud.bat download-folder 遠端文件夾 [本地] - 下載整個文件夾

REM 設定 pCloud 密碼
set PCLOUD_PASSWORD=你的pCloud密碼

REM 切換到工具目錄
cd /d "%~dp0"

REM 執行 Python 腳本
python tools\pcloud_tool.py %*

REM 暫停（可選）
@pause
