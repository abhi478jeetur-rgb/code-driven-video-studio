import urllib.request, json

# 1. Switch to Flow Music tab (1562597586)
req = urllib.request.Request(
    'http://127.0.0.1:17346/tab',
    headers={'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0', 'Content-Type': 'application/json'},
    data=json.dumps({'action': 'switch', 'tabId': 1562597586}).encode()
)
res = urllib.request.urlopen(req)
print('Switched to tab:', res.read().decode())

# 2. Read page elements
req = urllib.request.Request(
    'http://127.0.0.1:17346/read',
    headers={'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'}
)
res = urllib.request.urlopen(req)
data = json.loads(res.read())
elements = data.get('data', {}).get('elements', [])
print(f'Total elements in Flow Music: {len(elements)}')

with open('d:/Desktop/2D illustration maker/scratch/music_elements.txt', 'w', encoding='utf-8') as f:
    for el in elements:
        f.write(f"[{el.get('index')}] {el.get('role')}: {el.get('name')} | {el.get('text')}\n")
        name = str(el.get('name') or '')
        text = str(el.get('text') or '')
        role = str(el.get('role') or '')
        if any(w in name.lower() or w in text.lower() or w in role.lower() for w in ['chat', 'message', 'prompt', 'send', 'compose', 'create', 'search', 'textbox', 'input', 'new']):
            print(f"[{el.get('index')}] {role}: {name} | {text}")
