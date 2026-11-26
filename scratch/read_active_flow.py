import urllib.request
import json
import time

# Switch to tab 1562597580
payload = json.dumps({'action': 'switch', 'tabId': 1562597580}).encode('utf-8')
req = urllib.request.Request('http://127.0.0.1:17346/tab', data=payload, headers={
    'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0',
    'Content-Type': 'application/json'
})
with urllib.request.urlopen(req) as resp:
    print("Switch resp:", resp.read().decode('utf-8'))

time.sleep(1)

req2 = urllib.request.Request('http://127.0.0.1:17346/read', headers={
    'Authorization': 'Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'
})
with urllib.request.urlopen(req2) as resp:
    data = json.loads(resp.read())

print("Active Tab Now:", data['data']['title'], "| URL:", data['data']['url'])
elements = data['data'].get('elements', [])
print("Interactive elements count:", len(elements))
for el in elements:
    idx = el.get('index')
    role = el.get('role')
    name = el.get('name')
    print(f"  [{idx}] {role} : '{name}'")
