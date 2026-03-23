#!/usr/bin/env python3
"""
Google OAuth 認證工具 - 網頁版
產生授權網址，讓使用者手動授權
"""

import json
import os
import sys
from google_auth_oauthlib.flow import Flow

# 設定
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.labels',
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/drive.file',
    'https://www.googleapis.com/auth/script.external_api',
    'https://www.googleapis.com/auth/slides',
    'https://www.googleapis.com/auth/generative-language.retriever',
    'https://www.googleapis.com/auth/generative-language.tuning',
]

def main():
    # 讀取 client secret
    client_secrets = r'C:\Users\Keror\.openclaw\workspace\config\google-oauth.json'
    token_file = r'C:\Users\Keror\.openclaw\workspace\config\google-token.json'
    
    if not os.path.exists(client_secrets):
        print(f"Error: {client_secrets} not found!")
        sys.exit(1)
    
    # 建立 Flow
    flow = Flow.from_client_secrets_file(
        client_secrets, 
        scopes=SCOPES,
        redirect_uri='http://localhost:8080'
    )
    
    # 產生授權網址
    auth_url, state = flow.authorization_url(
        access_type='offline',
        prompt='consent'
    )
    
    print("=" * 60)
    print("請在瀏覽器中開啟以下網址進行授權：")
    print("=" * 60)
    print()
    print(auth_url)
    print()
    print("=" * 60)
    print()
    print("授權完成後，瀏覽器會顯示一個錯誤頁面，這是正常的")
    print("請將瀏覽器網址列中的完整 URL 複製並貼上來")
    print()
    
    # 取得 callback URL
    callback_url = input("貼上授權後的 URL: ").strip()
    
    # 完成認證
    flow.fetch_token(code=callback_url.split('code=')[1].split('&')[0])
    credentials = flow.credentials
    
    # 儲存 token
    with open(token_file, 'w') as f:
        json.dump({
            'token': credentials.token,
            'refresh_token': credentials.refresh_token,
            'token_uri': credentials.token_uri,
            'client_id': credentials.client_id,
            'client_secret': credentials.client_secret,
            'scopes': list(credentials.scopes)
        }, f, indent=2)
    
    print(f"\n✅ 認證成功！")
    print(f"Token 已儲存至: {token_file}")

if __name__ == '__main__':
    main()
