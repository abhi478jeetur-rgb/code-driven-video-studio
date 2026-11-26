js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

target = 'onRehydrateStorage:()=>()=>{Di.setState({hydrated:!0})}}))'
idx = content.find(target)
print('Target index:', idx)
if idx != -1:
    print(content[idx:idx + len(target) + 50])
