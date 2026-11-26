js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

import re
matches = [m.start() for m in re.finditer(r'window\.[a-zA-Z0-9_\$]+\s*=', content)]
print(f"Found {len(matches)} window assignments")
for idx in matches[:15]:
    print("--- OCCURRENCE ---")
    print(content[max(0, idx - 20):min(len(content), idx + 100)])
