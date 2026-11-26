js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = 0
while True:
    idx = content.find('17371', idx)
    if idx == -1: break
    print(f"=== Found 17371 at {idx} ===")
    print(content[max(0, idx - 100):min(len(content), idx + 200)])
    idx += 5
