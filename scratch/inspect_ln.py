js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('function Ln(')
if idx == -1:
    idx = content.find('const Ln=')
if idx == -1:
    idx = content.find('Ln=')
if idx != -1:
    print(content[max(0, idx - 50):min(len(content), idx + 200)])
