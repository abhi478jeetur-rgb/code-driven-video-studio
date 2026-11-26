import re

js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Look for node data structure
for term in ['createText', 'createImageNode', 'createVideoNode', 'addNode', 'nodeTypes']:
    idx = 0
    while True:
        idx = content.find(term, idx)
        if idx == -1: break
        print(f"=== Found {term} at {idx} ===")
        print(content[max(0, idx - 100):min(len(content), idx + 250)])
        idx += len(term)
        if idx > 1500000: break
