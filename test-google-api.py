#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open(r'C:\Users\Keror\.openclaw\workspace\config\google-token.json') as f:
    t = json.load(f)['token']

print("=" * 50)
print("TEST 1: Gmail API - Recent Messages")
print("=" * 50)
r = requests.get('https://gmail.googleapis.com/gmail/v1/users/me/messages?maxResults=3', 
                 headers={'Authorization': f'Bearer {t}'})
if r.status_code == 200:
    msgs = r.json().get('messages', [])
    print(f"OK - {len(msgs)} messages found")
    for m in msgs[:3]:
        print(f"  - {m['id']}")
else:
    print(f"Error: {r.status_code}")

print()
print("=" * 50)
print("TEST 2: Google Drive API - Files")
print("=" * 50)
r = requests.get('https://www.googleapis.com/drive/v3/files?pageSize=5', 
                 headers={'Authorization': f'Bearer {t}'})
if r.status_code == 200:
    files = r.json().get('files', [])
    print(f"OK - {len(files)} files found")
    for f in files[:5]:
        print(f"  - {f.get('name', 'Untitled')}")
else:
    print(f"Error: {r.status_code}")

print()
print("=" * 50)
print("TEST 3: Google Sheets API")
print("=" * 50)
r = requests.get('https://sheets.googleapis.com/v4/spreadsheets', 
                 headers={'Authorization': f'Bearer {t}'})
if r.status_code == 200:
    sheets = r.json().get('spreadsheets', [])
    print(f"OK - {len(sheets)} spreadsheets found")
    for s in sheets[:3]:
        title = s.get('properties', {}).get('title', 'Untitled')
        print(f"  - {title}")
else:
    print(f"Error: {r.status_code}")

print()
print("=" * 50)
print("TEST 4: Google Docs API")
print("=" * 50)
r = requests.get('https://docs.googleapis.com/v1/documents', 
                 headers={'Authorization': f'Bearer {t}'})
if r.status_code == 200:
    docs = r.json().get('documents', [])
    print(f"OK - {len(docs)} documents found")
    for d in docs[:3]:
        print(f"  - {d.get('title', 'Untitled')}")
else:
    print(f"Error: {r.status_code}")

print()
print("=" * 50)
print("ALL TESTS COMPLETE!")
print("=" * 50)
