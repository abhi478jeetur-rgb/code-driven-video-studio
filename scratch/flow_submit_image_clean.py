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

print("1. Selecting Image mode [1113]...")
r1 = bridge_call('POST', '/click', {'index': 1113})
print("Select Image:", r1.get('ok'))
time.sleep(1)

print("2. Closing Settings tray [563]...")
r2 = bridge_call('POST', '/click', {'index': 563})
print("Close tray:", r2.get('ok'))
time.sleep(1)

print("3. Reading active elements...")
r3 = bridge_call('GET', '/read')
elements = r3.get('data', {}).get('elements', [])
box_idx = None
submit_idx = None
for el in elements:
    idx = el.get('index')
    role = el.get('role')
    name = (el.get('name') or '').lower()
    if role == 'textbox' and 'what do you want to create' in name:
        box_idx = idx
    if 'start generation' in name or 'arrow_forward' in str(el):
        submit_idx = idx

print(f"Textbox: {box_idx}, Submit button: {submit_idx}")

img_prompt = "Great Blue Heron playing dead upside down on muddy bank of Chesapeake Bay Maryland, raw iPhone photo"

if box_idx:
    print(f"4. Typing prompt into [{box_idx}]...")
    r4 = bridge_call('POST', '/type', {'index': box_idx, 'text': img_prompt})
    print("Type result:", r4.get('ok'))
    time.sleep(1)

    # Re-read to find submit button
    r5 = bridge_call('GET', '/read')
    for el in r5.get('data', {}).get('elements', []):
        name = (el.get('name') or '').lower()
        if 'start generation' in name:
            submit_idx = el.get('index')
            break

    if submit_idx:
        print(f"5. Clicking Start generation [{submit_idx}]...")
        r6 = bridge_call('POST', '/click', {'index': submit_idx})
        print("Submit result:", r6.get('ok'))
        time.sleep(3)

print("6. Capturing screenshot...")
s_req = urllib.request.Request('http://127.0.0.1:17346/screenshot?format=png', headers={'Authorization': f'Bearer {TOKEN}'})
with urllib.request.urlopen(s_req) as s_res:
    with open('d:/Desktop/2D illustration maker/scratch/flow_image_batch2_proof.png', 'wb') as sf:
        sf.write(s_res.read())
print("Screenshot saved to flow_image_batch2_proof.png!")
