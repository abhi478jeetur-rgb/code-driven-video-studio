import urllib.request, json

req = urllib.request.Request('http://127.0.0.1:17346/read', headers={'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'})
res = urllib.request.urlopen(req)
data = json.loads(res.read())

elements = data.get('data', {}).get('elements', [])
print(f'Total interactive elements: {len(elements)}')

with open('d:/Desktop/2D illustration maker/scratch/flow_elements.txt', 'w', encoding='utf-8') as f:
    for el in elements:
        idx = el.get('index')
        role = el.get('role', '')
        name = el.get('name', '')
        text = el.get('text', '')
        f.write(f"[{idx}] {role}: {name} | {text}\n")
        if any(w in str(name).lower() or w in str(text).lower() or w in str(role).lower() for w in ['video', 'image', 'create', 'generate', 'send', 'prompt', 'play', 'tile', 'download']):
            print(f"[{idx}] {role}: {name} | {text}")
