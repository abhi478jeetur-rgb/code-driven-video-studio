import urllib.request
import json

req = urllib.request.Request('http://127.0.0.1:17346/read', headers={
    'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'
})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read())

elements = data['data'].get('elements', [])
print(f"Total elements: {len(elements)}")
for el in elements:
    idx = el.get('index')
    role = el.get('role')
    name = el.get('name')
    print(f"  [{idx}] {role} : '{name}'")
