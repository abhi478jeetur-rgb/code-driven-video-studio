js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('element:h.jsx(C4t,{})')
if idx != -1:
    print(content[max(0, idx - 100):min(len(content), idx + 200)])

idx2 = content.find('function C4t(')
if idx2 == -1:
    idx2 = content.find('const C4t=')
if idx2 == -1:
    idx2 = content.find('C4t=')
if idx2 != -1:
    print('--- C4t definition ---')
    print(content[max(0, idx2 - 50):min(len(content), idx2 + 400)])
