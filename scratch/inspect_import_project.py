js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

import re
matches = [m.start() for m in re.finditer(r'importProject\b', content)]
print(f"Found {len(matches)} occurrences of importProject")
for idx in matches:
    print("--- OCCURRENCE ---")
    print(content[max(0, idx - 100):min(len(content), idx + 250)])
