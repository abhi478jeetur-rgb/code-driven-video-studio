import re

js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Look for nodeTypes = { ... }
m = re.search(r'nodeTypes\s*=\s*\{([^}]+)\}', content)
if m:
    print('nodeTypes:', m.group(0))

# Also look for node definitions
# e.g., createNode or similar
for term in ['customNode', 'imageNode', 'videoNode', 'textNode', 'noteNode', 'nodeTypes']:
    idx = content.find(term)
    if idx != -1:
        print(f"=== Found {term} at {idx} ===")
        print(content[max(0, idx - 100):min(len(content), idx + 300)])
