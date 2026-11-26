js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('onCreateProject:fI')
if idx != -1:
    print(content[max(0, idx - 1000):idx])
