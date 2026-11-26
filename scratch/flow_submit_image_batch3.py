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

print("1. Reading active elements...")
r = bridge_call('GET', '/read')
elements = r.get('data', {}).get('elements', [])
box_idx = None
for el in elements:
    if el.get('role') == 'textbox' and 'what do you want to create' in (el.get('name') or '').lower():
        box_idx = el.get('index')
        break

print(f"Textbox index: {box_idx}")
prompt = "Colossal Bald Eagle playing dead upside down on pebbled bank of Kenai River Alaska, talons in air, giant salmon touching beak, raw iPhone photo"

if box_idx:
    print(f"2. Typing prompt into [{box_idx}]...")
    r_type = bridge_call('POST', '/type', {'index': box_idx, 'text': prompt})
    print("Type result:", r_type.get('ok'))
    time.sleep(1)

    r_sub = bridge_call('GET', '/read')
    sub_idx = None
    for el in r_sub.get('data', {}).get('elements', []):
        if (el.get('name') or '').lower() in ('start generation', 'submit') or 'arrow_forward' in str(el):
            sub_idx = el.get('index')
            break

    print(f"Submit button index: {sub_idx}")
    if sub_idx:
        print(f"3. Clicking Start generation [{sub_idx}]...")
        r_click = bridge_call('POST', '/click', {'index': sub_idx})
        print("Click result:", r_click.get('ok'))

time.sleep(4)
print("4. Capturing screenshot...")
s_req = urllib.request.Request('http://127.0.0.1:17346/screenshot?format=png', headers={'Authorization': f'Bearer {TOKEN}'})
with urllib.request.urlopen(s_req) as s_res:
    with open('d:/Desktop/2D illustration maker/scratch/flow_image_batch3_proof.png', 'wb') as sf:
        sf.write(s_res.read())
print("Saved flow_image_batch3_proof.png!")
