js_path = r'D:\MuseCanvas\web\assets\index-CMGohMjK.js'
with open(js_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

idx = content.find('B=Di(Q=>Q.projects.find(ue=>ue.id===a))')
if idx != -1:
    sub = content[idx:idx + 12000]
    import re
    m = re.findall(r'd\.useEffect\(\(\)=>\{[^;]+;', sub)
    for effect in m[:10]:
        print("Effect:", effect[:120])
