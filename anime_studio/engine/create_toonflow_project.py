"""
Toonflow Infinite Canvas Project Generator
=========================================
Builds a complete visual node graph for Toonflow Infinite Canvas containing:
1. Script & Concept Nodes
2. Character Model Sheet Nodes (Shadow, Beatrix)
3. 12-Cut Storyboard Sequence (with connected edges)
4. Audio & Voice Nodes (Japanese Dialogue, SFX, BGM)
5. Sakuga 2D Engine Nodes (Cloth wave, Sprint cycle, Sword slashes, Impact frames)
6. Final 60-Second Master Video Output Node
Registers the project in Toonflow's settings.json for instant access.
"""

import os
import json
import uuid
import shutil

PROJECT_DIR = r"D:\viral\Documents\Eminence In Shadow - Anime Battle"
ASSETS_DIR = os.path.join(PROJECT_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

STUDIO_ASSETS = r"d:\Desktop\2D illustration maker\anime_studio\assets"
OUTPUT_DIR = r"d:\Desktop\2D illustration maker\anime_studio\output"

# Copy cuts, audio and final video to project assets
print("Copying assets into Toonflow project...")
shutil.copytree(os.path.join(STUDIO_ASSETS, "raw_cuts"), os.path.join(ASSETS_DIR, "raw_cuts"), dirs_exist_ok=True)
shutil.copytree(os.path.join(STUDIO_ASSETS, "audio"), os.path.join(ASSETS_DIR, "audio"), dirs_exist_ok=True)
final_video_src = os.path.join(OUTPUT_DIR, "anime_battle_60s_sakuga_final.mp4")
final_video_dest = os.path.join(ASSETS_DIR, "anime_battle_60s_sakuga_final.mp4")
shutil.copy2(final_video_src, final_video_dest)

nodes = []
edges = []

def make_id():
    return str(uuid.uuid4())

# 1. ROOT SCRIPT NODE
script_id = make_id()
nodes.append({
    "id": script_id,
    "type": "remote-textNode",
    "position": {"x": 100, "y": 300},
    "data": {
        "label": "📜 Anime Script: Shadow vs. Beatrix",
        "promptModel": [[{"type": "Write", "text": "Episode Climax: The Rooftop Duel\n\nSetting: Royal Capital Cathedral Rooftop - Midnight Torrential Rain.\n\nCharacters:\n- Shadow (Cid Kagenou): Black coat, slime blade, atomic violet mana.\n- Beatrix: War Goddess Elf, dual-hand katana, lightning reflexes.\n\nPacing: 60 Seconds / 12 Cuts / 15 FPS 2D Hand-drawn Sakuga Animation."}]],
        "model": "[\"inception\",\"inception/mercury-3\"]",
        "handles": [
            {"id": "out", "type": "source", "dataType": "STRING", "label": "Script"}
        ]
    }
})

# 2. CHARACTER MODEL SHEET NODES
char1_id = make_id()
nodes.append({
    "id": char1_id,
    "type": "remote-imageNode",
    "position": {"x": 500, "y": 100},
    "data": {
        "label": "👤 Character: Lord Shadow",
        "imagePath": "assets/raw_cuts/cut_04.jpg",
        "description": "Black trenchcoat with gold filigree, high collar wings, purple glowing mana aura.",
        "handles": [
            {"id": "in", "type": "target", "dataType": "IMAGE", "label": "Ref"},
            {"id": "out", "type": "source", "dataType": "IMAGE", "label": "Char"}
        ]
    }
})

char2_id = make_id()
nodes.append({
    "id": char2_id,
    "type": "remote-imageNode",
    "position": {"x": 500, "y": 500},
    "data": {
        "label": "👤 Character: Beatrix (Elf War Goddess)",
        "imagePath": "assets/raw_cuts/cut_07.jpg",
        "description": "Silver hair, pointed elf ears, piercing blue eyes, high-speed katana swordmaster.",
        "handles": [
            {"id": "in", "type": "target", "dataType": "IMAGE", "label": "Ref"},
            {"id": "out", "type": "source", "dataType": "IMAGE", "label": "Char"}
        ]
    }
})

# Connect script to character nodes
edges.append({"id": make_id(), "source": script_id, "target": char1_id})
edges.append({"id": make_id(), "source": script_id, "target": char2_id})

# 3. 12 STORYBOARD CUT NODES (ARRANGED SEQUENTIALLY ACROSS INFINITE CANVAS)
cut_info = [
    ("cut_01.jpg", "Cut 01: Sky Plunge (00:00 - 00:05)", "Hair & cloak upward flutter, angled rain"),
    ("cut_02.jpg", "Cut 02: Rooftop Sprint (00:05 - 00:10)", "Full 2D running gait, stride bobbing, splash particles"),
    ("cut_03.jpg", "Cut 03: Looming Silhouette (00:10 - 00:15)", "Shadow cloak billow, Beatrix skid spray, lightning"),
    ("cut_04.jpg", "Cut 04: Shadow Closeup (00:15 - 00:20)", "Chest breathing, eyelid blink, mouth speech flap"),
    ("cut_05.jpg", "Cut 05: Heavy Boot Step (00:20 - 00:25)", "Boot step physics, 40+ water splash particles, screen thud"),
    ("cut_06.jpg", "Cut 06: Cathedral Standoff (00:25 - 00:30)", "Crosswind cloth billow, rain mist, lightning bolt"),
    ("cut_07.jpg", "Cut 07: Beatrix Tension (00:30 - 00:35)", "Hair whipping across eyes, eyelid blink, mouth lip-sync"),
    ("cut_08.jpg", "Cut 08: Drawing Slime Blade (00:35 - 00:40)", "Blade unsheathe arc, neon purple electric sparks"),
    ("cut_09.jpg", "Cut 09: Supersonic Lunge (00:40 - 00:45)", "Squash & stretch speed smear, radial sonic shockwave"),
    ("cut_08.jpg", "Cut 10: Sakuga Sword Clash (00:45 - 00:49)", "Impact frames (inverted violet/BW), 70 molten sparks"),
    ("cut_11.jpg", "Cut 11: Multi-Strike Flurry (00:49 - 00:54)", "4 animated crescent sword slash arcs & spark clashes"),
    ("cut_12.jpg", "Cut 12: I Am Atomic Climax (00:54 - 01:00)", "Inward mana vortex, atomic explosion shockwave rings")
]

cut_node_ids = []
base_x = 900
base_y = 50

for i, (img_file, title, note) in enumerate(cut_info):
    c_id = make_id()
    cut_node_ids.append(c_id)
    
    # 2 rows of 6 cuts on the canvas
    row = i // 6
    col = i % 6
    pos_x = base_x + col * 400
    pos_y = base_y + row * 450
    
    nodes.append({
        "id": c_id,
        "type": "remote-imageNode",
        "position": {"x": pos_x, "y": pos_y},
        "data": {
            "label": f"🎬 {title}",
            "imagePath": f"assets/raw_cuts/{img_file}",
            "description": note,
            "handles": [
                {"id": "in", "type": "target", "dataType": "IMAGE", "label": "Prev Cut"},
                {"id": "out", "type": "source", "dataType": "IMAGE", "label": "Next Cut"}
            ]
        }
    })
    
    # Connect sequential cuts with edges
    if i > 0:
        edges.append({
            "id": make_id(),
            "source": cut_node_ids[i - 1],
            "target": c_id
        })

# 4. AUDIO & SOUND DESIGN NODE
audio_id = make_id()
nodes.append({
    "id": audio_id,
    "type": "remote-textNode",
    "position": {"x": 900, "y": 1000},
    "data": {
        "label": "🎵 17-Track Audio & Voice Engine",
        "promptModel": [[{"type": "Write", "text": "Audio Stack:\n- Japanese Voice: Beatrix (NanamiNeural) & Shadow (KeitaNeural deep pitch)\n- SFX: Ambient rain, rolling thunder, wet boot steps, metallic sword clashes, atomic bass drop\n- BGM: Dark orchestral Taiko war drums progression (120 BPM)\n- Mixed in FFmpeg with millisecond precision alignment."}]],
        "handles": [
            {"id": "out", "type": "source", "dataType": "AUDIO", "label": "Audio Mix"}
        ]
    }
})

# 5. SAKUGA 2D ANIMATION ENGINE NODE
sakuga_engine_id = make_id()
nodes.append({
    "id": sakuga_engine_id,
    "type": "remote-textNode",
    "position": {"x": 1600, "y": 1000},
    "data": {
        "label": "⚡ Sakuga 2D Animation Core (No Blender)",
        "promptModel": [[{"type": "Write", "text": "2D Animation Principles Implemented in Code:\n1. Cloth & Cape Wave Displacement (sinusoidal mesh warping)\n2. 2D Sprint Kinematics (squash & stretch, stride bobbing)\n3. Animated Crescent Sword Slash Arcs (Kenzangeki curves)\n4. Water Splash & Molten Spark Physics (parabolic gravity trajectories)\n5. Facial Animation (eyelid blinking & speech mouth flaps)\n6. Japanese Anime Impact Frames (Koma-okuri sakuga)\n\nEffective Rate: 15 FPS unique animation updates on twos for 30 FPS master."}]],
        "handles": [
            {"id": "out", "type": "source", "dataType": "ENGINE", "label": "Anim Core"}
        ]
    }
})

# 6. FINAL MASTER VIDEO NODE
master_video_id = make_id()
nodes.append({
    "id": master_video_id,
    "type": "remote-videoNode",
    "position": {"x": 2400, "y": 1000},
    "data": {
        "label": "🏆 Master Video: 60-Second Sakuga Cut",
        "videoPath": "assets/anime_battle_60s_sakuga_final.mp4",
        "description": "Full 60.00-second 720p 30fps anime action battle sequence with complete 2D hand-drawn animation, multi-track audio, and sound effects.",
        "handles": [
            {"id": "in", "type": "target", "dataType": "VIDEO", "label": "Render Input"}
        ]
    }
})

# Connect last cut, audio, and sakuga engine to final master video node
edges.append({"id": make_id(), "source": cut_node_ids[-1], "target": master_video_id})
edges.append({"id": make_id(), "source": audio_id, "target": master_video_id})
edges.append({"id": make_id(), "source": sakuga_engine_id, "target": master_video_id})

# Write canvas JSON
canvas_data = {
    "toonflowCanvas": True,
    "nodes": nodes,
    "edges": edges,
    "viewport": {
        "x": 200,
        "y": 100,
        "zoom": 0.65
    }
}

canvas_file = os.path.join(PROJECT_DIR, "画布1.json")
with open(canvas_file, "w", encoding="utf-8") as f:
    json.dump(canvas_data, f, ensure_ascii=False, indent=2)

print(f"Canvas JSON written: {canvas_file}")

# 7. REGISTER PROJECT IN TOONFLOW SETTINGS.JSON
settings_path = r"C:\Users\viral\AppData\Local\local.toonflow.desktop\stable\data\settings.json"
if os.path.exists(settings_path):
    with open(settings_path, "r", encoding="utf-8") as f:
        settings_data = json.load(f)
    
    project_entry = {
        "directory": PROJECT_DIR,
        "name": "Eminence In Shadow - Anime Battle",
        "lastOpenedAt": 1794019500000
    }
    
    # Update active project and project list
    stores = settings_data.setdefault("settings", {}).setdefault("stores", {})
    pl = stores.setdefault("toonflow.projectList", {})
    pl["project"] = project_entry
    plist = pl.setdefault("projectList", [])
    
    # Avoid duplicate
    plist = [p for p in plist if p.get("directory") != PROJECT_DIR]
    plist.insert(0, project_entry)
    pl["projectList"] = plist
    
    with open(settings_path, "w", encoding="utf-8") as f:
        json.dump(settings_data, f, ensure_ascii=False, indent=2)
        
    print(f"Registered project in Toonflow settings: {settings_path}")

print("Toonflow Infinite Canvas project creation completed successfully!")
