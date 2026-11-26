import re

js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Let's search for how nodes are added to a project
# e.g., type:"image", type:"video", type:"text"
matches = [m.start() for m in re.finditer(r'type:\s*["\'](image|video|text|group|config)["\']', content)]
print(f"Found {len(matches)} occurrences")
for idx in matches[:5]:
    print("--- OCCURRENCE ---")
    print(content[max(0, idx - 150):min(len(content), idx + 250)])
