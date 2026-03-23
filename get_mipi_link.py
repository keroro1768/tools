import requests
import json
import base64
import re

with open(r'C:\Users\Keror\.openclaw\workspace\config\google-token.json') as f:
    t = json.load(f)['token']

# Get MIPI email
msg_id = '19d0df327332ab7e'
msg = requests.get('https://gmail.googleapis.com/gmail/v1/users/me/messages/' + msg_id + '?format=full', headers={'Authorization': 'Bearer ' + t})
data = msg.json()

# Extract body
payload = data.get('payload', {})
body = payload.get('body', {})
if body.get('data'):
    content = base64.urlsafe_b64decode(body['data']).decode('utf-8', errors='ignore')
else:
    parts = payload.get('parts', [])
    for part in parts:
        if part.get('mimeType') == 'text/html' and part.get('body', {}).get('data'):
            content = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
            break

# Find download links
links = re.findall(r'https?://[^\s<>"]+', content)
print("Found links:")
for link in links:
    print(link[:300])
