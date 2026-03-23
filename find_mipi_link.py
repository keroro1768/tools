import requests
import json
import base64
import re

with open(r'C:\Users\Keror\.openclaw\workspace\config\google-token.json') as f:
    t = json.load(f)['token']

# Get the MIPI email
msg_id = '19d0df327332ab7e'
msg = requests.get(f'https://gmail.googleapis.com/gmail/v1/users/me/messages/{msg_id}?format=full', headers={'Authorization': 'Bearer ' + t})
data = msg.json()

# Get HTML content
payload = data.get('payload', {})
parts = payload.get('parts', [])

for part in parts:
    if part.get('mimeType') == 'text/html':
        body = part.get('body', {})
        if body.get('data'):
            html = base64.urlsafe_b64decode(body['data']).decode('utf-8', errors='ignore')
            # Find download link
            links = re.findall(r'href=["\']([^"\'\s]+)["\']', html)
            for link in links:
                if 'download' in link.lower() or 'mipi.org' in link.lower():
                    print('Link:', link[:200])
