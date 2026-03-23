#!/usr/bin/env python3
"""
Google OAuth 認證工具
用途：取得 Google API 存取權杖
"""

import json
import os
import sys
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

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
    script_dir = os.path.dirname(os.path.abspath(__file__))
    client_secrets = os.path.join(script_dir, '..', 'config', 'google-oauth.json')
    client_secrets = os.path.normpath(client_secrets)
    token_file = os.path.join(script_dir, 'google-token.json')
    
    if not os.path.exists(client_secrets):
        print(f"Error: {client_secrets} not found!")
        sys.exit(1)
    
    # 執行 OAuth 流程
    flow = InstalledAppFlow.from_client_secrets_file(
        client_secrets, SCOPES)
    
    # 使用本地伺服器進行認證
    credentials = flow.run_local_server(
        port=8080,
        prompt='consent',
        authorization_prompt_message='請在瀏覽器中完成授權，然後回來這裡'
    )
    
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
    print(f"\n可用 API 權限:")
    for scope in credentials.scopes:
        print(f"  - {scope}")

if __name__ == '__main__':
    main()
