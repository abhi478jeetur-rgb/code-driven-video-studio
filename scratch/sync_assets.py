import json, os, shutil

status_path = r'd:\Desktop\2D illustration maker\scratch\benchmark_remaining_swarm_status.json'
pool_tasks_path = r'D:\MuseCanvasData\pool\data\tasks.json'
pool_media_dir = r'D:\MuseCanvasData\pool\data\media'
project_assets = r'D:\MuseCanvasData\projects\Giant_Bird_Fake_Death_Fishing\assets'
web_assets = r'D:\MuseCanvas\web\assets'
workspace_assets = r'd:\Desktop\2D illustration maker\projects\Giant_Bird_Fake_Death_Fishing\assets'

os.makedirs(project_assets, exist_ok=True)
os.makedirs(web_assets, exist_ok=True)
os.makedirs(workspace_assets, exist_ok=True)

with open(status_path, 'r', encoding='utf-8') as f:
    bench = json.load(f)
with open(pool_tasks_path, 'r', encoding='utf-8') as f:
    ptasks = json.load(f)

print("=== CHECKING OPENCODE VIDEOS ===")
for item in bench.get('open_code_videos', []):
    tid = item['res']['task_id']
    tdata = ptasks.get(tid, {})
    stat = tdata.get('status', 'unknown')
    res = tdata.get('result') or {}
    fname = res.get('filename')
    num = item['num']
    bird = item['bird']
    print(f"Video {num:02d}: {bird} ({tid}) -> {stat}")
    if stat == 'completed' and fname:
        src = os.path.join(pool_media_dir, fname)
        dst_name = f"bird_video_{num:02d}.mp4"
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(project_assets, dst_name))
            shutil.copy2(src, os.path.join(web_assets, dst_name))
            shutil.copy2(src, os.path.join(workspace_assets, dst_name))
            print(f"  -> Copied {fname} to {dst_name} ({res.get('bytes')} bytes)")
        else:
            print(f"  -> File not found at {src}")

print("\n=== CHECKING KILOCODE IMAGES ===")
for item in bench.get('kilo_code_images', []):
    tid = item['res']['task_id']
    tdata = ptasks.get(tid, {})
    stat = tdata.get('status', 'unknown')
    res = tdata.get('result') or {}
    fname = res.get('filename')
    num = item['num']
    bird = item['bird']
    print(f"Image {num:02d}: {bird} ({tid}) -> {stat}")
    if stat == 'completed' and fname:
        src = os.path.join(pool_media_dir, fname)
        ext = os.path.splitext(fname)[1] or '.webp'
        dst_name = f"bird_thumb_{num:02d}{ext}"
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(project_assets, dst_name))
            shutil.copy2(src, os.path.join(web_assets, dst_name))
            shutil.copy2(src, os.path.join(workspace_assets, dst_name))
            print(f"  -> Copied {fname} to {dst_name} ({res.get('bytes')} bytes)")
        else:
            print(f"  -> File not found at {src}")

print("\n=== CHECKING CLINE IMAGES ===")
for item in bench.get('cline_images', []):
    tid = item['res']['task_id']
    tdata = ptasks.get(tid, {})
    stat = tdata.get('status', 'unknown')
    res = tdata.get('result') or {}
    fname = res.get('filename')
    num = item['num']
    bird = item['bird']
    print(f"Image {num:02d}: {bird} ({tid}) -> {stat}")
    if stat == 'completed' and fname:
        src = os.path.join(pool_media_dir, fname)
        ext = os.path.splitext(fname)[1] or '.webp'
        dst_name = f"bird_thumb_{num:02d}{ext}"
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(project_assets, dst_name))
            shutil.copy2(src, os.path.join(web_assets, dst_name))
            shutil.copy2(src, os.path.join(workspace_assets, dst_name))
            print(f"  -> Copied {fname} to {dst_name} ({res.get('bytes')} bytes)")
        else:
            print(f"  -> File not found at {src}")
