js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

import re
matches = [m.start() for m in re.finditer(r'case\s+De\.Video\b|type\s*===\s*De\.Video\b', content)]
print(f"Found {len(matches)} occurrences")
for idx in matches[:5]:
    print("--- OCCURRENCE ---")
    print(content[max(0, idx - 50):min(len(content), idx + 200)])
