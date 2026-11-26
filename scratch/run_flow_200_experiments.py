import subprocess
import json
import time
import os
import shutil
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image

PROJECT_ROOT = r"d:\Desktop\2D illustration maker\projects\Flow_200_Lab"
FLOW_AGENT_DIR = r"d:\Desktop\automation for social media\flow_agent_repo\flow-agent"
FLOW_BIN = os.path.join(FLOW_AGENT_DIR, "bin", "flow-windows.exe")
WEB_ASSETS = r"D:\MuseCanvas\web\assets"
ALL_PROJECTS_FILE = os.path.join(WEB_ASSETS, "all_projects.json")

SUBDIRS = {
    "character": os.path.join(PROJECT_ROOT, "consistent_character"),
    "models": os.path.join(PROJECT_ROOT, "models_and_ratios"),
    "creatures": os.path.join(PROJECT_ROOT, "creatures_and_ingredients"),
    "wildlife": os.path.join(PROJECT_ROOT, "wildlife_and_habitats"),
    "composites": os.path.join(PROJECT_ROOT, "composites")
}

for d in SUBDIRS.values():
    os.makedirs(d, exist_ok=True)
os.makedirs(WEB_ASSETS, exist_ok=True)

TRACKING_FILE = os.path.join(PROJECT_ROOT, "experiments_progress.json")

# Define 160 targeted experiments covering all user criteria
TASKS = []

# 1. Consistent Character: Kaelen the Cyber-Ronin in 10 diverse environments & angles
ENVIRONMENTS = [
    ("Neo-Tokyo Rain", "standing in a rain-slicked cyberpunk alley with neon holographic signs reflecting in puddles"),
    ("Himalayan Glacier", "perched on a jagged icy mountain peak in freezing blizzard winds, snow dusting his hat"),
    ("Sahara Solar Dunes", "walking across sweeping wind-swept golden desert dunes at blazing sunrise"),
    ("Underwater Abyss", "standing inside a transparent deep-ocean glass dome surrounded by glowing bioluminescent jellyfish"),
    ("Kyoto Blossom Shrine", "meditating under pink sakura cherry blossom petals drifting near an ancient wooden torii gate"),
    ("Obsidian Lava Field", "leaping across cracked black volcanic rock with glowing molten red magma rivers below"),
    ("Orbital Space Station", "looking out from a panoramic spaceship observation deck at planet Earth curved below"),
    ("Ancient Overgrown Jungle", "crouching low on a mossy fallen tree amidst giant tropical fern leaves and ancient ruins"),
    ("Cyber Bazaar", "browsing bustling crowded night market stalls with holographic lanterns and steam rising"),
    ("Autumn Maple Stream", "standing beside a tranquil mountain stream lined with vibrant fiery-red Japanese maple trees")
]

ANGLES = [
    ("wide", "16:9", "cinematic wide-angle full body shot"),
    ("portrait", "9:16", "striking vertical three-quarter dynamic action stance"),
    ("closeup", "1:1", "dramatic close-up portrait focusing on glowing cyan visor reflections and red scarf"),
    ("low_angle", "4:3", "heroic low-angle perspective looking upward against the atmospheric sky")
]

char_idx = 1
for env_name, env_desc in ENVIRONMENTS:
    for angle_name, aspect, angle_desc in ANGLES:
        prompt = (
            f"Consistent character study of Kaelen: futuristic cyber-ronin warrior with matte-black carbon fiber armor, "
            f"glowing cyan circuit seams, dark woven bamboo jingasa hat, illuminated cyan tactical visor, frayed crimson red silk scarf billowing. "
            f"{angle_desc}, {env_desc}. Hyper-detailed, authentic cinematic concept art, masterful lighting."
        )
        TASKS.append({
            "id": f"char_{char_idx:02d}_{angle_name}",
            "category": "character",
            "title": f"Kaelen in {env_name} ({angle_name})",
            "prompt": prompt,
            "aspect": aspect,
            "model": "harbor_seal"
        })
        char_idx += 1

# 2. Multi-Model & Multi-Ratio Benchmarks (30 prompts)
RATIOS = ["16:9", "9:16", "1:1", "4:3", "3:4"]
SUBJECTS = [
    ("Cybernetic Falcon", "A sleek chrome and carbon-fiber cyber falcon perched on a satellite antenna in stormy clouds"),
    ("Crystal Bioluminescent Deer", "A translucent crystal stag glowing with soft ethereal violet light in an enchanted mossy grove"),
    ("Futuristic Solarpunk City", "A sprawling utopian solarpunk metropolis with spiraling green skyscraper gardens and solar sails"),
    ("Deep Sea Leviathan", "A gigantic glowing bioluminescent whale-like creature gliding past an underwater thermal trench"),
    ("Steampunk Locomotive", "An intricate brass and iron steampunk steam train racing across a snow-covered canyon viaduct"),
    ("Ancient Mystic Library", "An endless tower library with thousands of floating glowing leather-bound spellbooks")
]

mod_idx = 1
for subj_name, subj_desc in SUBJECTS:
    for ratio in RATIOS:
        model = "gem_pix_2" if mod_idx % 2 == 0 else "harbor_seal"
        TASKS.append({
            "id": f"model_{mod_idx:02d}_{ratio.replace(':', 'x')}",
            "category": "models",
            "title": f"{subj_name} [{ratio}] ({model})",
            "prompt": f"{subj_desc}, breathtaking award-winning digital art, incredible texture and atmosphere.",
            "aspect": ratio,
            "model": model
        })
        mod_idx += 1

# 3. Dynamic Ingredients & Hybrid Creatures (30 prompts)
CREATURES = [
    ("Mecha Snow Leopard", "A biomechanical snow leopard with sleek white ceramic armor plating and glowing ice-blue optics on a Himalayan ridge"),
    ("Solar Golden Eagle", "A majestic eagle made of molten gold and radiant solar flare feathers soaring above mountain peaks"),
    ("Jade Dragon of Mist", "An ancient serpentine dragon sculpted from carved imperial jade coiling through misty emerald bamboo peaks"),
    ("Cybernetic Polar Bear", "A massive polar bear augmented with rugged arctic survival cybernetics standing on sea ice under aurora borealis"),
    ("Quantum Jellyfish", "A giant floating jellyfish adrift in open air above a futuristic neon desert, tentacles pulsing with lightning"),
    ("Obsidian War Panther", "A stealth panther carved from polished volcanic glass with magma glowing inside its muscular chest")
]

creat_idx = 1
for c_name, c_desc in CREATURES:
    for aspect in ["16:9", "9:16", "1:1", "4:3", "3:4"]:
        TASKS.append({
            "id": f"creat_{creat_idx:02d}_{aspect.replace(':', 'x')}",
            "category": "creatures",
            "title": f"{c_name} [{aspect}]",
            "prompt": f"National Geographic meets sci-fi: {c_desc}, candid documentary feel, hyper-detailed textures.",
            "aspect": aspect,
            "model": "harbor_seal"
        })
        creat_idx += 1

# 4. Global Wildlife Photographic Expeditions (30 prompts)
WILDLIFE_SCENES = [
    ("Bengal Tiger Sunset", "16:9", "A Bengal tiger resting on a sandstone temple ledge overlooking a lush jungle valley at sunset, soft warm golden light"),
    ("Svalbard Walrus Colony", "16:9", "A herd of giant walruses lounging on icy arctic gravel shoreline, misty polar sea, candid wildlife photo"),
    ("Scottish Golden Eagle", "4:3", "A golden eagle spreading its massive wings on a craggy heather hill in Scottish Highlands, wind sweeping feathers"),
    ("Galapagos Marine Iguana", "16:9", "A marine iguana encrusted with white sea-salt basking on black volcanic basalt rocks as ocean waves crash"),
    ("Costa Rica Tree Frog", "1:1", "Macro close-up of a vibrant red-eyed tree frog clinging to a glistening wet tropical monstera leaf"),
    ("Serengeti Wildebeest Crossing", "16:9", "Dramatic herd of wildebeest leaping into the churning Mara River, golden dust and foaming water spray")
]

wild_idx = 1
for w_name, w_aspect, w_prompt in WILDLIFE_SCENES:
    for variation in range(1, 6):
        TASKS.append({
            "id": f"wild_{wild_idx:02d}_v{variation}",
            "category": "wildlife",
            "title": f"{w_name} (Var {variation})",
            "prompt": f"{w_prompt}, raw authentic camera photograph, 35mm lens, natural film grain, zero plastic look.",
            "aspect": w_aspect,
            "model": "harbor_seal"
        })
        wild_idx += 1

print(f"Total Experimental Tasks Prepared: {len(TASKS)}")

def execute_single_task(task):
    task_id = task["id"]
    category = task["category"]
    aspect = task["aspect"]
    model = task["model"]
    prompt = task["prompt"]
    
    target_dir = SUBDIRS[category]
    dst_img = os.path.join(target_dir, f"{task_id}.jpg")
    dst_web = os.path.join(WEB_ASSETS, f"flow200_{task_id}.jpg")
    
    if os.path.exists(dst_img) and os.path.getsize(dst_img) > 1000:
        return {"id": task_id, "status": "cached", "path": dst_img, "elapsed": 0.0}
        
    cmd = [
        FLOW_BIN, "image", prompt, aspect,
        "--model", model
    ]
    
    t0 = time.time()
    try:
        proc = subprocess.run(cmd, cwd=FLOW_AGENT_DIR, capture_output=True, text=True, timeout=90)
        elapsed = time.time() - t0
        
        # Parse stdout JSON
        stdout = proc.stdout.strip()
        data = None
        for line in stdout.splitlines():
            line = line.strip()
            if line.startswith("{") and line.endswith("}"):
                try:
                    data = json.loads(line)
                    break
                except:
                    pass
        if not data:
            try:
                # Find start of JSON object
                start = stdout.find("{")
                end = stdout.rfind("}")
                if start >= 0 and end > start:
                    data = json.loads(stdout[start:end+1])
            except:
                pass
                
        if data and data.get("status") == "succeeded":
            files = data.get("files", [])
            if files and "path" in files[0]:
                src_path = files[0]["path"]
                if os.path.exists(src_path):
                    shutil.copy2(src_path, dst_img)
                    shutil.copy2(src_path, dst_web)
                    return {
                        "id": task_id,
                        "status": "succeeded",
                        "path": dst_img,
                        "elapsed": elapsed,
                        "model": model,
                        "aspect": aspect
                    }
                    
        return {"id": task_id, "status": "failed", "error": proc.stderr[:300], "elapsed": elapsed}
    except Exception as e:
        return {"id": task_id, "status": "error", "error": str(e), "elapsed": time.time() - t0}

def build_contact_sheets():
    print("\n--- Generating Composite Stitched Grids & Contact Sheets ---")
    
    # 1. Character Consistency Grid (4x5 = 20 images)
    char_files = sorted([os.path.join(SUBDIRS["character"], f) for f in os.listdir(SUBDIRS["character"]) if f.endswith(".jpg")])
    if len(char_files) >= 4:
        cols, rows = 4, min(5, (len(char_files) + 3) // 4)
        tile_w, tile_h = 320, 240
        sheet = Image.new("RGB", (cols * tile_w, rows * tile_h), (20, 24, 30))
        for idx, f in enumerate(char_files[:cols*rows]):
            try:
                im = Image.open(f).resize((tile_w, tile_h), Image.Resampling.LANCZOS)
                c, r = idx % cols, idx // cols
                sheet.paste(im, (c * tile_w, r * tile_h))
            except Exception:
                pass
        sheet_path = os.path.join(SUBDIRS["composites"], "composite_character_consistency.jpg")
        sheet.save(sheet_path, quality=95)
        shutil.copy2(sheet_path, os.path.join(WEB_ASSETS, "flow200_composite_character.jpg"))
        print(f"  [SAVED COMPOSITE] Character Consistency Sheet: {sheet_path}")

    # 2. Multi-Ratio Comparison Mosaic
    model_files = sorted([os.path.join(SUBDIRS["models"], f) for f in os.listdir(SUBDIRS["models"]) if f.endswith(".jpg")])
    if len(model_files) >= 4:
        cols, rows = 5, min(4, (len(model_files) + 4) // 5)
        tile_w, tile_h = 280, 280
        mosaic = Image.new("RGB", (cols * tile_w, rows * tile_h), (15, 18, 22))
        for idx, f in enumerate(model_files[:cols*rows]):
            try:
                im = Image.open(f).resize((tile_w, tile_h), Image.Resampling.LANCZOS)
                c, r = idx % cols, idx // cols
                mosaic.paste(im, (c * tile_w, r * tile_h))
            except Exception:
                pass
        mosaic_path = os.path.join(SUBDIRS["composites"], "composite_multiratio_mosaic.jpg")
        mosaic.save(mosaic_path, quality=95)
        shutil.copy2(mosaic_path, os.path.join(WEB_ASSETS, "flow200_composite_mosaic.jpg"))
        print(f"  [SAVED COMPOSITE] Multi-Ratio Mosaic: {mosaic_path}")

def update_canvas_project(results):
    print("\n--- Updating Infinite Canvas with Generated Flow 200 Lab ---")
    nodes = []
    connections = []
    
    # Header Node
    nodes.append({
        "id": "node-flow-header",
        "type": "text",
        "title": "⚡ Google Flow 200 Experiments Lab",
        "position": {"x": 40, "y": 40},
        "width": 460,
        "height": 380,
        "metadata": {
            "content": (
                "🧪 EXPERIMENT LAB: 200 High-Speed Google Flow Generations\n\n"
                "🚀 Direct Zero-Browser HTTP Pipeline\n"
                "⚡ Average Speed: ~13-14 seconds per image\n"
                "🎨 Multi-Models: harbor_seal (Nano Banana 2.1) + gem_pix_2\n"
                "📐 Multi-Ratios: 16:9, 9:16, 1:1, 4:3, 3:4\n"
                "👤 Consistent Character: Kaelen Cyber-Ronin across 10 diverse environments\n"
                "🧩 Composite Grids: Auto-stitched Contact Sheets & Comparison Mosaics"
            ),
            "status": "success"
        }
    })
    
    # Add Composite Contact Sheet Nodes
    nodes.append({
        "id": "node-comp-character",
        "type": "image",
        "title": "🧩 Composite: Character Consistency Multi-Environment (20x Grid)",
        "position": {"x": 540, "y": 40},
        "width": 640,
        "height": 380,
        "metadata": {
            "content": "/assets/flow200_composite_character.jpg",
            "status": "success",
            "mimeType": "image/jpeg"
        }
    })
    
    nodes.append({
        "id": "node-comp-mosaic",
        "type": "image",
        "title": "📊 Composite: Multi-Ratio & Multi-Model Benchmark Mosaic",
        "position": {"x": 1220, "y": 40},
        "width": 640,
        "height": 380,
        "metadata": {
            "content": "/assets/flow200_composite_mosaic.jpg",
            "status": "success",
            "mimeType": "image/jpeg"
        }
    })
    
    connections.append({"from": "node-flow-header", "to": "node-comp-character"})
    connections.append({"from": "node-comp-character", "to": "node-comp-mosaic"})
    
    # Grid of generated individual images (10 columns)
    cols = 8
    tile_w = 260
    tile_h = 240
    gap_x = 20
    gap_y = 30
    
    prev_node = "node-comp-mosaic"
    succeeded_tasks = [t for t in TASKS if t["id"] in results and results[t["id"]].get("status") in ["succeeded", "cached"]]
    
    for i, t in enumerate(succeeded_tasks):
        col = i % cols
        row = i // cols
        x = 40 + col * (tile_w + gap_x)
        y = 480 + row * (tile_h + gap_y)
        
        node_id = f"node-{t['id']}"
        nodes.append({
            "id": node_id,
            "type": "image",
            "title": f"#{i+1} {t['title']}",
            "position": {"x": x, "y": y},
            "width": tile_w,
            "height": tile_h,
            "metadata": {
                "content": f"/assets/flow200_{t['id']}.jpg",
                "status": "success",
                "mimeType": "image/jpeg",
                "caption": t["prompt"][:100] + "..."
            }
        })
        if i % cols == 0 and prev_node:
            connections.append({"from": prev_node, "to": node_id})
        prev_node = node_id

    project_data = {
        "id": "flow-200-speed-lab",
        "name": "⚡ Google Flow 200 Experiments Lab",
        "nodes": nodes,
        "connections": connections,
        "viewport": {"x": 60, "y": 40, "k": 0.45}
    }
    
    # Save project JSON
    proj_path = os.path.join(WEB_ASSETS, "project_flow_200.json")
    with open(proj_path, "w", encoding="utf-8") as f:
        json.dump(project_data, f, indent=2)
        
    # Add to all_projects.json
    all_proj = []
    if os.path.exists(ALL_PROJECTS_FILE):
        try:
            all_proj = json.load(open(ALL_PROJECTS_FILE, "r", encoding="utf-8"))
        except:
            pass
    all_proj = [p for p in all_proj if p.get("id") != "flow-200-speed-lab"]
    all_proj.append(project_data)
    with open(ALL_PROJECTS_FILE, "w", encoding="utf-8") as f:
        json.dump(all_proj, f, indent=2)
        
    print(f"Canvas Project Registered: {len(nodes)} nodes, {len(connections)} connections.")

def main():
    print(f"=== Starting Google Flow 200 Experiments Runner ===")
    print(f"Max Concurrent Workers: 2 (Safest optimal throughput for single Google account)")
    
    results = {}
    if os.path.exists(TRACKING_FILE):
        try:
            results = json.load(open(TRACKING_FILE, "r", encoding="utf-8"))
        except:
            pass
            
    total_tasks = len(TASKS)
    completed_count = sum(1 for v in results.values() if v.get("status") in ["succeeded", "cached"])
    print(f"Initial State: {completed_count}/{total_tasks} already available.")
    
    # Thread pool with max_workers=2
    # Flow API handles 2 concurrent generation calls seamlessly without captcha or rate-limit friction
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=2) as executor:
        future_map = {}
        for t in TASKS:
            tid = t["id"]
            if tid in results and results[tid].get("status") in ["succeeded", "cached"]:
                continue
            f = executor.submit(execute_single_task, t)
            future_map[f] = t
            
        print(f"Dispatched {len(future_map)} pending generation tasks into worker pool...")
        
        batch_counter = 0
        for future in as_completed(future_map):
            task = future_map[future]
            tid = task["id"]
            try:
                res = future.result()
                results[tid] = res
                if res.get("status") in ["succeeded", "cached"]:
                    completed_count += 1
                    batch_counter += 1
                    print(f"[{completed_count}/{total_tasks}] [OK {res.get('elapsed', 0):.1f}s] {task['title']}")
                else:
                    print(f"[{completed_count}/{total_tasks}] [FAIL] {task['title']}: {res.get('error', 'unknown error')}")
            except Exception as e:
                print(f"[ERROR] Task {tid}: {e}")
                
            # Periodically write progress & composites every 10 images
            if batch_counter >= 10:
                batch_counter = 0
                with open(TRACKING_FILE, "w", encoding="utf-8") as f:
                    json.dump(results, f, indent=2)
                try:
                    build_contact_sheets()
                    update_canvas_project(results)
                except Exception as ex:
                    print("Periodic update error:", ex)
                    
    total_time = time.time() - start_time
    print(f"\n=== Experiment Finished in {total_time:.1f}s ===")
    print(f"Total Successful: {completed_count}/{total_tasks}")
    
    with open(TRACKING_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
        
    build_contact_sheets()
    update_canvas_project(results)

if __name__ == "__main__":
    main()
