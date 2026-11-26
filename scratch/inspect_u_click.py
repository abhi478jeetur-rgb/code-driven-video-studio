js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('{key:"projects",icon:h.jsx(_ye,{className:"size-4"}),label:N("canvas.projects"),onClick:u}')
if idx != -1:
    print(content[max(0, idx - 500):min(len(content), idx + 200)])
