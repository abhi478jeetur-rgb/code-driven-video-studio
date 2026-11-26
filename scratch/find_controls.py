import urllib.request
import json

req = urllib.request.Request('http://127.0.0.1:17346/read', headers={
    'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'
})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read())

print("=== Controls in Google Flow ===")
for el in data['data'].get('elements', []):
    idx = el.get('index')
    role = el.get('role')
    name = el.get('name', '')
    if any(k in name.lower() for k in ['video', 'model', 'veo', 'banana', 'nano', 'settings', 'crop', 'x4', 'agent', 'create', 'image']):
        print(f"  [{idx}] {role} : '{name}'")
