js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

import re
m = re.search(r'const\s+De\s*=\s*\{([^}]+)\}', content)
if m:
    print('const De =', m.group(0))
else:
    # search for De={...} or var De={...}
    m2 = re.search(r'De\s*=\s*\{[^\}]*Image[^\}]*\}', content)
    if m2:
        print('De enum:', m2.group(0))
