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

print("1. Reading elements before opening settings...")
read_res = bridge_call('GET', '/read')
elements = read_res.get('data', {}).get('elements', [])
settings_idx = None
for el in elements:
    name = (el.get('name') or '').lower()
    text = (el.get('text') or '').lower()
    if 'settings trigger' in name or 'settings trigger' in text:
        settings_idx = el.get('index')
        break

print(f"Settings trigger: {settings_idx}")
if not settings_idx:
    settings_idx = 563

print("2. Clicking Settings trigger...")
bridge_call('POST', '/click', {'index': settings_idx})
time.sleep(1)

print("3. Reading settings tray...")
tray_read = bridge_call('GET', '/read')
tray_elements = tray_read.get('data', {}).get('elements', [])

image_mode_idx = None
for el in tray_elements:
    name = (el.get('name') or '').strip()
    role = el.get('role')
    idx = el.get('index')
    if role in ('button', 'tab', 'menuitem', 'radio') and name.lower() in ('image', 'images'):
        print(f"Found Image option: [{idx}] {role} '{name}'")
        image_mode_idx = idx
        break

if image_mode_idx:
    print(f"4. Selecting Image mode [{image_mode_idx}]...")
    bridge_call('POST', '/click', {'index': image_mode_idx})
    time.sleep(1)

# Close settings tray by clicking settings trigger again
print("5. Closing settings tray...")
# Re-read to get fresh settings trigger index
r_close = bridge_call('GET', '/read')
for el in r_close.get('data', {}).get('elements', []):
    if 'settings trigger' in (el.get('name') or '').lower() or 'settings trigger' in (el.get('text') or '').lower():
        bridge_call('POST', '/click', {'index': el.get('index')})
        break
time.sleep(1)

# Now read to find textbox and submit button
print("6. Reading active page for textbox...")
r_box = bridge_call('GET', '/read')
box_idx = None
for el in r_box.get('data', {}).get('elements', []):
    if el.get('role') == 'textbox' and 'what do you want to create' in (el.get('name') or '').lower():
        box_idx = el.get('index')
        break

print(f"Textbox index: {box_idx}")
if box_idx:
    img_prompt = "Great Blue Heron lying upside down playing dead at muddy edge of Chesapeake Bay Maryland, claws sticking up, raw iPhone photo"
    print(f"7. Typing prompt into [{box_idx}]...")
    bridge_call('POST', '/type', {'index': box_idx, 'text': img_prompt})
    time.sleep(1)

    # Re-read to get start generation button
    r_sub = bridge_call('GET', '/read')
    sub_idx = None
    for el in r_sub.get('data', {}).get('elements', []):
        if (el.get('name') or '').lower() in ('start generation', 'submit') or 'arrow_forward' in str(el):
            sub_idx = el.get('index')
            break

    print(f"Submit button: {sub_idx}")
    if sub_idx:
        print(f"8. Clicking submit [{sub_idx}]...")
        res = bridge_call('POST', '/click', {'index': sub_idx})
        print("Submit result:", res)
