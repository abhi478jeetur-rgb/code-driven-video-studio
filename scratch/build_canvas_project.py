import os, json, shutil

WORKSPACE_PRJ = r'd:\Desktop\2D illustration maker\projects\Giant_Bird_Fake_Death_Fishing'
CANVAS_DATA_PRJ = r'D:\MuseCanvasData\projects\Giant_Bird_Fake_Death_Fishing'
WEB_ASSETS = r'D:\MuseCanvas\web\assets'
SRC_ASSETS = r'd:\Desktop\2D illustration maker\assets'
PROMPTS_FILE = r'd:\Desktop\2D illustration maker\scratch\all_20_prompts.json'

os.makedirs(WORKSPACE_PRJ, exist_ok=True)
os.makedirs(CANVAS_DATA_PRJ, exist_ok=True)
os.makedirs(WEB_ASSETS, exist_ok=True)

with open(PROMPTS_FILE, 'r', encoding='utf-8') as f:
    prompts_data = json.load(f)

# Save individual prompt files
for p in prompts_data:
    p_num = f"{p['num']:02d}"
    p_name = f"prompt_{p_num}_{p['bird'].replace(' ', '_').lower()}.txt"
    w_p_path = os.path.join(WORKSPACE_PRJ, 'prompts', p_name)
    c_p_path = os.path.join(CANVAS_DATA_PRJ, 'prompts', p_name)
    with open(w_p_path, 'w', encoding='utf-8') as pf:
        pf.write(p['full_prompt'])
    shutil.copy2(w_p_path, c_p_path)

# Copy video & image assets
video_map = {}
image_map = {}

# Check both source assets and web assets
for search_dir in [SRC_ASSETS, WEB_ASSETS, os.path.join(WORKSPACE_PRJ, 'assets')]:
    if os.path.exists(search_dir):
        for f in os.listdir(search_dir):
            full_src = os.path.join(search_dir, f)
            if f.endswith('.mp4'):
                dst1 = os.path.join(WORKSPACE_PRJ, 'assets', 'videos', f)
                dst2 = os.path.join(CANVAS_DATA_PRJ, 'assets', 'videos', f)
                dst_web = os.path.join(WEB_ASSETS, f)
                os.makedirs(os.path.dirname(dst1), exist_ok=True)
                os.makedirs(os.path.dirname(dst2), exist_ok=True)
                try:
                    shutil.copy2(full_src, dst1)
                    shutil.copy2(full_src, dst2)
                    shutil.copy2(full_src, dst_web)
                except Exception:
                    pass
                video_map[f] = f"/assets/{f}"
            elif f.endswith('.webp') or f.endswith('.png') or f.endswith('.jpg'):
                dst1 = os.path.join(WORKSPACE_PRJ, 'assets', 'images', f)
                dst2 = os.path.join(CANVAS_DATA_PRJ, 'assets', 'images', f)
                dst_web = os.path.join(WEB_ASSETS, f)
                os.makedirs(os.path.dirname(dst1), exist_ok=True)
                os.makedirs(os.path.dirname(dst2), exist_ok=True)
                try:
                    shutil.copy2(full_src, dst1)
                    shutil.copy2(full_src, dst2)
                    shutil.copy2(full_src, dst_web)
                except Exception:
                    pass
                image_map[f] = f"/assets/{f}"

# Build Canvas Project Manifest
nodes = []
x_offset = 100
y_offset = 100
col_width = 380
row_height = 520

for i, p in enumerate(prompts_data):
    col = i % 5
    row = i // 5
    pos_x = x_offset + (col * col_width)
    pos_y = y_offset + (row * row_height)
    
    p_num = f"{p['num']:02d}"
    matched_vid = None
    matched_img = None
    for vf in video_map:
        if f"video_{p_num}" in vf:
            matched_vid = video_map[vf]
    for im in image_map:
        if f"image_{p_num}" in im or f"thumb_{p_num}" in im:
            matched_img = image_map[im]
            
    status = "completed" if (matched_vid and matched_img) else ("video_ready" if matched_vid else ("image_ready" if matched_img else "queued"))

    nodes.append({
        "id": f"node-bird-{p_num}",
        "type": "canvas-card",
        "position": {"x": pos_x, "y": pos_y},
        "size": {"width": 340, "height": 480},
        "data": {
            "title": f"#{p['num']} {p['bird']}",
            "location": p['loc'],
            "fish": p.get('fish', 'Fish'),
            "status": status,
            "prompt_file": f"prompts/prompt_{p_num}_{p['bird'].replace(' ', '_').lower()}.txt",
            "prompt_length": len(p['full_prompt']),
            "video_url": matched_vid,
            "image_url": matched_img,
            "engine": "Muse / Google Flow",
            "format": "9:16 Vertical HD"
        }
    })

project_manifest = {
    "project_id": "proj_giant_bird_fishing_001",
    "name": "Giant Bird Fake-Death Fishing – Viral Wildlife Series",
    "version": "1.0.0",
    "created_at": "2026-11-13T10:35:00Z",
    "canvas_settings": {
        "theme": "dark",
        "grid_size": 20,
        "zoom": 0.85,
        "pan": {"x": 0, "y": 0}
    },
    "total_nodes": len(nodes),
    "nodes": nodes
}

# Save manifest in both project locations
with open(os.path.join(WORKSPACE_PRJ, 'project.json'), 'w', encoding='utf-8') as f:
    json.dump(project_manifest, f, indent=2)

with open(os.path.join(CANVAS_DATA_PRJ, 'project.json'), 'w', encoding='utf-8') as f:
    json.dump(project_manifest, f, indent=2)

print(f"Successfully created project with {len(nodes)} nodes!")
print(f"Project saved in:\n1. {WORKSPACE_PRJ}\n2. {CANVAS_DATA_PRJ}\n3. Web assets mirrored to {WEB_ASSETS}")
