import urllib.request
import json

req = urllib.request.Request('http://127.0.0.1:17346/read', headers={
    'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'
})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read())

page = data.get('data', {})
print("Title:", page.get('title'))
print("URL:", page.get('url'))
outline = page.get('outline', [])
print(f"Total Interactive Elements: {len(outline)}")
for el in outline[:30]:
    idx = el.get('index')
    role = el.get('role')
    name = el.get('name')
    print(f"  [{idx}] {role}: {name}")
