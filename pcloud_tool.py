#!/usr/bin/env python3
"""
pCloud 文件管理工具
功能：上傳、下載、列出文件
"""

from pcloud import PyCloud
import os
import sys

# 設定你的 pCloud 帳號
PCLOUD_USERNAME = "keroroTW1768@gmail.com"
# 密碼會在首次使用時提示輸入，或直接設定
PCLOUD_PASSWORD = "Keroro@925pcloud"

def get_pcloud():
    """初始化 pCloud 連接"""
    if not PCLOUD_PASSWORD or PCLOUD_PASSWORD == "你的pCloud密碼":
        print("❌ 請先設定 pCloud 密碼")
        print("   編輯此文件，修改 PCLOUD_PASSWORD 變量")
        sys.exit(1)
    return PyCloud(PCLOUD_USERNAME, PCLOUD_PASSWORD)

def list_files(path="/"):
    """列出文件夾內容"""
    try:
        pc = get_pcloud()
        result = pc.listfolder(path=path)
        print(f"\n📁 {path} 內容：")
        print("-" * 40)
        for item in result.get('metadata', []):
            if item.get('isfolder'):
                print(f"📂 {item['name']}/")
            else:
                size = item.get('size', 0) / (1024 * 1024)
                print(f"📄 {item['name']} ({size:.2f} MB)")
        return result
    except Exception as e:
        print(f"❌ 錯誤：{e}")
        return None

def upload_file(local_path, remote_path="/"):
    """上傳文件到 pCloud"""
    try:
        pc = get_pcloud()
        filename = os.path.basename(local_path)
        target_path = remote_path if remote_path != "/" else "/"

        print(f"📤 上傳中：{local_path} → pCloud:{target_path}/{filename}")
        result = pc.uploadfile(files=[local_path], path=target_path)

        print("✅ 上傳成功！")
        return result
    except Exception as e:
        print(f"❌ 上傳錯誤：{e}")
        return None

def download_file(remote_path, local_path="."):
    """從 pCloud 下載文件"""
    try:
        pc = get_pcloud()
        filename = os.path.basename(remote_path)
        target_path = local_path

        print(f"📥 下載中：pCloud:{remote_path} → {target_path}/{filename}")
        result = pc.downloadfile(path=remote_path, dst=target_path)

        print("✅ 下載成功！")
        return result
    except Exception as e:
        print(f"❌ 下載錯誤：{e}")
        return None

def download_folder(remote_folder, local_path="."):
    """下載整個文件夾（ZIP格式）"""
    try:
        pc = get_pcloud()
        filename = os.path.basename(remote_folder.rstrip('/')) + ".zip"
        target_path = local_path

        print(f"📦 下載文件夾：pCloud:{remote_folder} → {target_path}/{filename}")
        result = pc.getzip(path=remote_folder, dst=target_path)

        print("✅ 下載成功！")
        return result
    except Exception as e:
        print(f"❌ 下載錯誤：{e}")
        return None

def main():
    import argparse

    parser = argparse.ArgumentParser(description="pCloud 文件管理工具")
    subparsers = parser.add_subparsers(dest="command", help="可用指令")

    # list 指令
    parser_list = subparsers.add_parser("list", help="列出文件夾內容")
    parser_list.add_argument("path", nargs="?", default="/", help="遠端路徑（預設：/）")

    # upload 指令
    parser_upload = subparsers.add_parser("upload", help="上傳文件")
    parser_upload.add_argument("local_path", help="本地文件路徑")
    parser_upload.add_argument("remote_path", nargs="?", default="/", help="遠端目標路徑（預設：/）")

    # download 指令
    parser_download = subparsers.add_parser("download", help="下載文件")
    parser_download.add_argument("remote_path", help="遠端文件路徑")
    parser_download.add_argument("local_path", nargs="?", default=".", help="本地目標路徑（預設：目前目錄）")

    # download-folder 指令
    parser_dlfolder = subparsers.add_parser("download-folder", help="下載整個文件夾（ZIP）")
    parser_dlfolder.add_argument("remote_folder", help="遠端文件夾路徑")
    parser_dlfolder.add_argument("local_path", nargs="?", default=".", help="本地目標路徑（預設：目前目錄）")

    args = parser.parse_args()

    if args.command == "list":
        list_files(args.path)
    elif args.command == "upload":
        upload_file(args.local_path, args.remote_path)
    elif args.command == "download":
        download_file(args.remote_path, args.local_path)
    elif args.command == "download-folder":
        download_folder(args.remote_folder, args.local_path)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
