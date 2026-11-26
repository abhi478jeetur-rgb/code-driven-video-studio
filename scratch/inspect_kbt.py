js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('kBt(')
if idx != -1:
    print(content[max(0, idx - 200):min(len(content), idx + 600)])

idx2 = content.find('PBt(')
if idx2 != -1:
    print('--- PBt ---')
    print(content[max(0, idx2 - 200):min(len(content), idx2 + 600)])
