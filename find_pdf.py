import requests
import json
import base64
import re

with open(r'C:\Users\Keror\.openclaw\workspace\config\google-token.json') as f:
    t = json.load(f)['token']

# Get the email
msg = requests.get('https://gmail.googleapis.com/gmail/v1/users/me/messages/19d0e20c16886095?format=full', headers={'Authorization': 'Bearer ' + t})
data = msg.json()

# Get body
parts = data.get('payload', {}).get('parts', [])
for part in parts:
    if part.get('mimeType') == 'text/html':
        body = part.get('body', {}).get('data')
        if body:
            html = base64.urlsafe_b64decode(body).decode('utf-8', errors='ignore')
            links = re.findall(r'href=["\']([^"\'\s]+)["\']', html)
            for link in links:
                if 'pdf' in link.lower() or 'download' in link.lower() or 'mipi' in link.lower():
                    print('Link:', link[:200])
