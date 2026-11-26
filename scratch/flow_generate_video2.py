import urllib.request, json, time

TOKEN = 'jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'

def bridge_call(method, path, data=None):
    url = f'http://127.0.0.1:17346{path}'
    headers = {'Authorization': f'Bearer {TOKEN}'}
    body = None
    if data is not None:
        headers['Content-Type'] = 'application/json'
        body = json.dumps(data).encode()
    req = urllib.request.Request(url, headers=headers, data=body, method=method)
    with urllib.request.urlopen(req) as res:
        return json.loads(res.read())

print("1. Switching to Google Flow tab (1562597585)...")
bridge_call('POST', '/tab', {'action': 'switch', 'tabId': 1562597585})

print("2. Reading elements...")
read_res = bridge_call('GET', '/read')
elements = read_res.get('data', {}).get('elements', [])

textbox_idx = None
submit_btn_idx = None

for el in elements:
    name = (el.get('name') or '').lower()
    role = (el.get('role') or '').lower()
    idx = el.get('index')
    if role == 'textbox' and 'what do you want to create' in name:
        textbox_idx = idx
    if role == 'button' and ('submit' in name or 'create' in name or 'send' in name or 'arrow_forward' in name):
        submit_btn_idx = idx

print(f"Textbox: {textbox_idx}, Submit button: {submit_btn_idx}")

# Also find by matching elements
for el in elements:
    idx = el.get('index')
    text = str(el.get('text') or '')
    name = str(el.get('name') or '')
    if 'arrow_forward' in text or 'arrow_forward' in name:
        print(f"Arrow forward button: [{idx}] {el.get('role')}")
        submit_btn_idx = idx

prompt = "Marabou stork playing dead upside down on Louisiana bayou mudbank, claws up, catching large catfish"

if textbox_idx:
    print(f"3. Typing prompt into [{textbox_idx}]...")
    r = bridge_call('POST', '/type', {'index': textbox_idx, 'text': prompt})
    print("Type result:", r.get('ok'))
    time.sleep(1)

    # Re-read to ensure submit button is visible
    r2 = bridge_call('GET', '/read')
    el2 = r2.get('data', {}).get('elements', [])
    for e in el2:
        if 'arrow_forward' in str(e.get('text') or '') or 'arrow_forward' in str(e.get('name') or '') or (e.get('role') == 'button' and not e.get('name')):
            print(f"Candidate submit button: [{e.get('index')}] {e.get('role')} '{e.get('name')}'")
            submit_btn_idx = e.get('index')
            break

    if submit_btn_idx:
        print(f"4. Clicking Submit [{submit_btn_idx}]...")
        c_res = bridge_call('POST', '/click', {'index': submit_btn_idx})
        print("Click result:", c_res.get('ok'))
