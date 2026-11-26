js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('var De=(e=>(e.Image="image"')
if idx != -1:
    print(content[idx:idx + 3500])
