#!/usr/bin/env python3
"""
Google OAuth - 取得授權碼
"""
from google_auth_oauthlib.flow import Flow
import os

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.labels',
    'https://www.googleapis.com/auth/documents.readonly',
    'https://www.googleapis.com/auth/spreadsheets.readonly',
    'https://www.googleapis.com/auth/drive.readonly',
    'https://www.googleapis.com/auth/drive.file',
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/cloud-platform',
    'https://www.googleapis.com/auth/userinfo.email',
    'https://www.googleapis.com/auth/userinfo.profile',
]

client_secrets = r'C:\Users\Keror\.openclaw\workspace\config\google-oauth.json'
flow = Flow.from_client_secrets_file(client_secrets, scopes=SCOPES, redirect_uri='http://localhost:8080')

# 產生網址
auth_url, _ = flow.authorization_url(access_type='offline', prompt='consent')

print("=" * 60)
print("步驟 1: 在瀏覽器中開啟這個網址")
print("=" * 60)
print(auth_url)
print()
print("=" * 60)
print("步驟 2: 授權完成後，瀏覽器網址會顯示類似：")
print("   http://localhost:8080/?code=4/0AXXX...&state=...")
print("   請複製整個 URL（從 ? 開始）")
print("=" * 60)
print()

callback = input("步驟 3: 貼上授權後的網址: ").strip()

# 從 URL 取出 code
code = callback.split('code=')[1].split('&')[0]

# 交換 token
flow.fetch_token(code=code)
credentials = flow.credentials

# 儲存
import json
token_file = r'C:\Users\Keror\.openclaw\workspace\config\google-token.json'
with open(token_file, 'w') as f:
    json.dump({
        'token': credentials.token,
        'refresh_token': credentials.refresh_token,
        'token_uri': credentials.token_uri,
        'client_id': credentials.client_id,
        'client_secret': credentials.client_secret,
    }, f, indent=2)

print()
print("=" * 60)
print("✅ 授權成功！Token 已儲存")
print("=" * 60)
