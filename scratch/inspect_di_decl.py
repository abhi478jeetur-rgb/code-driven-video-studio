js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('Di=$l()(hv(')
if idx != -1:
    print('Found Di=$l()(hv( at', idx)
    print(content[idx:idx + 500])
