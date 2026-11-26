import urllib.request
import json
import time
import os
import shutil
import subprocess

TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"
VIDEO_URL = "http://localhost:18610/v1/videos/generations"
TASKS_FILE = r"D:\MuseCanvasData\pool\data\tasks.json"

PROJECT_DIR = r"d:\Desktop\2D illustration maker\projects\Wild_25"
IMG_DIR = os.path.join(PROJECT_DIR, "images")
VID_DIR = os.path.join(PROJECT_DIR, "videos")
WEB_ASSETS = r"D:\MuseCanvas\web\assets"
INSTALL_CONFIG = r"D:\MuseCanvasData\install.json"

os.makedirs(IMG_DIR, exist_ok=True)
os.makedirs(VID_DIR, exist_ok=True)
os.makedirs(WEB_ASSETS, exist_ok=True)

ANIMALS = [
    {
        "id": "animal_01", "name": "Snow Leopard", "location": "Himalayan Ridge, Ladakh",
        "prompt": "Authentic BBC Earth wildlife documentary video, 16:9 widescreen: A wild snow leopard sitting calmly on a rugged snow-dusted granite cliff in Ladakh Himalayas, soft overcast winter light, breathing softly in freezing mountain air, thick smoky-gray spotted fur, looking around mountain valley, 100% natural, candid wildlife footage, no CGI plastic look"
    },
    {
        "id": "animal_02", "name": "Red Panda", "location": "Misty Bamboo Forest, Sikkim",
        "prompt": "Natural documentary footage: A wild red panda resting on a thick mossy oak branch in the misty bamboo forests of Sikkim, rich reddish-brown coat, ringed tail hanging gently, turning head slowly, soft green forest light, authentic wildlife camera"
    },
    {
        "id": "animal_03", "name": "Bengal Tiger", "location": "River Crossing, Ranthambore",
        "prompt": "National Geographic documentary video: A majestic wild Bengal tiger wading calmly through shallow calm river water in Ranthambore at golden morning light, ripples gently radiating around its muscular paws, peaceful natural wild behavior"
    },
    {
        "id": "animal_04", "name": "Emperor Penguin", "location": "Blue Ice Shelf, Antarctica",
        "prompt": "Polar documentary video: An adult Emperor penguin standing near the edge of a deep blue Antarctic iceberg shelf, turning head smoothly, wind gently rustling feathers, soft pastel polar sky, real natural documentary style"
    },
    {
        "id": "animal_05", "name": "African Elephant", "location": "Savannah, Amboseli Kenya",
        "prompt": "Wildlife documentary footage: A large African bull elephant walking calmly across sunlit golden acacia grasslands in Amboseli, Mount Kilimanjaro in misty distant background, swinging trunk gently, natural dusty tones"
    },
    {
        "id": "animal_06", "name": "Sea Otter", "location": "Emerald Kelp Forest, Monterey Bay",
        "prompt": "Coastal nature documentary: A wild sea otter floating serenely on its back in calm emerald kelp canopy waters, tiny water beads on whiskers, preening its paws and face, gentle ocean swell, realistic marine footage"
    },
    {
        "id": "animal_07", "name": "Gray Wolf", "location": "Frosty Pine Forest, Yellowstone",
        "prompt": "Wildlife camera documentary: A wild gray wolf standing among frosty pine needles in Yellowstone, breath visible as misty vapor in cold autumn air, turning head keenly toward quiet pine trees, thick natural coat"
    },
    {
        "id": "animal_08", "name": "Polar Bear", "location": "Sea Ice Edge, Svalbard",
        "prompt": "Arctic wildlife documentary: A solitary polar bear standing calmly at the edge of turquoise meltwater pools on Svalbard sea ice, gentle Arctic breeze, lowering head naturally, realistic wild polar photography"
    },
    {
        "id": "animal_09", "name": "Mountain Gorilla", "location": "Misty Rainforest, Virunga",
        "prompt": "National Geographic footage: A silverback mountain gorilla sitting peacefully amidst lush giant lobelia plants on misty Virunga volcanic slopes, raindrops on dense dark fur, calmly chewing bamboo shoots"
    },
    {
        "id": "animal_10", "name": "Cheetah", "location": "Golden Grassland, Serengeti",
        "prompt": "Serengeti wildlife video: A sleek wild cheetah resting on a low termite mound in Serengeti plains during golden sunset, amber eyes scanning the horizon, tail flicking gently against dry grass, authentic wild nature"
    },
    {
        "id": "animal_11", "name": "Bald Eagle", "location": "Fjord Shoreline, Alaska",
        "prompt": "Coastal Alaskan wildlife footage: An adult bald eagle perched on weathered driftwood on a rocky shoreline, turning head keenly with sharp yellow eyes, mist rising from dark fjord waters in background"
    },
    {
        "id": "animal_12", "name": "Fennec Fox", "location": "Golden Dunes, Sahara Desert",
        "prompt": "Desert documentary video: A small fennec fox sitting on wind-rippled golden sand dunes in the Sahara at sunrise, huge delicate ears catching soft morning light, blinking calmly, natural gentle desert wind"
    },
    {
        "id": "animal_13", "name": "Koala", "location": "Eucalyptus Canopy, Great Ocean Road",
        "prompt": "Australian wildlife footage: A wild koala nestled comfortably in the fork of a tall eucalyptus tree, soft dappled sunlight through blue gum leaves, chewing eucalyptus leaves with slow gentle motions"
    },
    {
        "id": "animal_14", "name": "Brown Bear", "location": "Brooks River Falls, Katmai Alaska",
        "prompt": "Authentic wildlife documentary: A large brown bear standing steady on rocks at a rushing river waterfall in Katmai, watching jumping wild salmon, foaming whitewater spraying gently around its heavy paws"
    },
    {
        "id": "animal_15", "name": "Giant Panda", "location": "Misty Bamboo Valley, Sichuan",
        "prompt": "Candid forest documentary video: A giant panda sitting on damp green moss in a Sichuan bamboo forest, holding a fresh green bamboo stalk, chewing peacefully as morning fog drifts between trees"
    },
    {
        "id": "animal_16", "name": "Red Fox", "location": "Alpine Wildflower Meadow, Swiss Alps",
        "prompt": "Alpine nature footage: A wild red fox stepping delicately through blooming alpine wildflowers on a green hillside in the Swiss Alps, snow peaks in background, bushy white-tipped tail swishing gently"
    },
    {
        "id": "animal_17", "name": "Orca", "location": "Glassy Fjord, Norway",
        "prompt": "Marine documentary video: A wild orca dorsal fin slicing smoothly through mirror-like fjord waters in northern Norway, blowhole misty breath rising into crisp polar air, snow-capped mountains reflecting"
    },
    {
        "id": "animal_18", "name": "Barn Owl", "location": "Heather Moorland, Scottish Highlands",
        "prompt": "Avian documentary footage: A wild barn owl gliding silently low over purple heather moorland during sunset in the Scottish Highlands, heart-shaped white face, golden speckled wings spread wide"
    },
    {
        "id": "animal_19", "name": "Jaguar", "location": "Riverbank Bough, Pantanal Brazil",
        "prompt": "Pantanal documentary video: A muscular spotted jaguar lounging peacefully on a fallen tree trunk along a muddy riverbank in the Pantanal, dappled sunlight filtering through tropical canopy, tail swaying"
    },
    {
        "id": "animal_20", "name": "European Bison", "location": "Primeval Forest, Bialowieza",
        "prompt": "Primeval forest documentary: A massive European bison standing amidst ancient mossy oaks in Bialowieza, golden morning sunbeams cutting through forest mist, taking slow calm steps on damp leaves"
    },
    {
        "id": "animal_21", "name": "Harp Seal Pup", "location": "White Ice Floe, Gulf of St. Lawrence",
        "prompt": "Polar nature video: A fluffy whitecoat harp seal pup lying on clean sea ice, looking up with large dark curious eyes, rolling gently on its side, calm Arctic turquoise waters in background"
    },
    {
        "id": "animal_22", "name": "Iberian Lynx", "location": "Cork Oak Scrub, Sierra Morena Spain",
        "prompt": "Mediterranean wildlife documentary: A rare wild Iberian lynx seated alertly among rosemary bushes and cork oaks at dusk, long ear tufts twitching, intense amber eyes watching the brush"
    },
    {
        "id": "animal_23", "name": "Humpback Whale", "location": "Pacific Ocean, Maui Waters",
        "prompt": "Ocean documentary video: A humpback whale breaching out of deep blue Pacific ocean water during golden sunset, water showering off its long pectoral fins, crashing back with a majestic splash"
    },
    {
        "id": "animal_24", "name": "Common Kingfisher", "location": "Willow Creek, English Countryside",
        "prompt": "Close-up nature video: A common kingfisher perched quietly on a slender willow reed over a crystal chalk stream, vibrant sapphire blue and orange feathers, bobbing head attentively in soft morning light"
    },
    {
        "id": "animal_25", "name": "Arctic Fox", "location": "Wind-Swept Tundra, Nunavut",
        "prompt": "Arctic tundra documentary: An Arctic fox with a pure white winter coat curled on a snowdrift, lifting its head to sniff the cold breeze, blinking into the soft twilight polar sky"
    }
]

def submit_task(animal):
    payload = {
        "prompt": animal["prompt"],
        "duration": 10,
        "aspect_ratio": "16:9",
        "model": "video-1.0"
    }
    req = urllib.request.Request(
        VIDEO_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    )
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                tid = data.get("id") or data.get("task_id")
                return tid
        except Exception:
            time.sleep(1)
    return None

def main():
    print(f"=== Fast Dispatch: {len(ANIMALS)} Animals Wildlife Documentaries ===")
    task_map = {}
    
    # Check existing tasks file
    tracking_file = os.path.join(PROJECT_DIR, "active_tasks.json")
    if os.path.exists(tracking_file):
        try:
            task_map = json.load(open(tracking_file, "r", encoding="utf-8"))
        except:
            pass
            
    # Submit missing
    for i, a in enumerate(ANIMALS, 1):
        aid = a["id"]
        if aid in task_map:
            print(f"[{i}/25] {a['name']} already queued: {task_map[aid]}")
            continue
            
        tid = submit_task(a)
        if tid:
            task_map[aid] = tid
            print(f"[{i}/25] [DISPATCHED] {a['name']} ({a['location']}) -> {tid}")
        time.sleep(0.5)
        
    with open(tracking_file, "w", encoding="utf-8") as f:
        json.dump(task_map, f, indent=2)
        
    print(f"\nAll {len(task_map)} tasks successfully active in background pool!")
    print("Beginning non-stop monitor & asset extractor loop...")
    
    completed_videos = {}
    completed_images = {}
    
    start_time = time.time()
    while len(completed_videos) < len(ANIMALS):
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                all_tasks = json.load(f)
        except Exception:
            time.sleep(5)
            continue
            
        for a in ANIMALS:
            aid = a["id"]
            if aid in completed_videos:
                continue
            tid = task_map.get(aid)
            if not tid:
                continue
            tdata = all_tasks.get(tid, {})
            status = tdata.get("status")
            if status == "completed":
                res = tdata.get("result", {})
                fn = res.get("filename")
                if fn:
                    src = os.path.join(r"D:\MuseCanvasData\pool\data\media", fn)
                    dst_vid = os.path.join(VID_DIR, f"{aid}.mp4")
                    dst_web_vid = os.path.join(WEB_ASSETS, f"wild25_{aid}.mp4")
                    dst_img = os.path.join(IMG_DIR, f"{aid}.webp")
                    dst_web_img = os.path.join(WEB_ASSETS, f"wild25_{aid}.webp")
                    
                    if os.path.exists(src):
                        shutil.copy2(src, dst_vid)
                        shutil.copy2(src, dst_web_vid)
                        
                        # Extract pristine first frame as photo
                        subprocess.run([
                            "ffmpeg", "-y", "-ss", "00:00:01", "-i", dst_vid,
                            "-vframes", "1", "-q:v", "2", dst_img
                        ], capture_output=True)
                        shutil.copy2(dst_img, dst_web_img)
                        
                        completed_videos[aid] = dst_vid
                        completed_images[aid] = dst_img
                        print(f"  [SAVED VIDEO & PORTRAIT] {a['name']} ({len(completed_videos)}/25 ready)")
            elif status == "failed":
                print(f"  [RETRYING] {a['name']} failed. Redispatching...")
                new_tid = submit_task(a)
                if new_tid:
                    task_map[aid] = new_tid
                    with open(tracking_file, "w", encoding="utf-8") as f:
                        json.dump(task_map, f, indent=2)
                        
        print(f"Pool Progress: {len(completed_videos)}/25 complete ({int(time.time() - start_time)}s elapsed)")
        if len(completed_videos) < len(ANIMALS):
            time.sleep(10)
            
    print("\n=== All 25 Wildlife Videos & High-Res Portraits Complete! ===")
    
    # Merge Master Compilation Reel
    print("\n--- Stitching Master Compilation Reel ---")
    concat_txt = os.path.join(PROJECT_DIR, "reel_concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for a in ANIMALS:
            vid = completed_videos.get(a["id"])
            if vid and os.path.exists(vid):
                f.write(f"file '{vid.replace(chr(92), '/')}'\n")
                
    master_reel_local = os.path.join(PROJECT_DIR, "wildlife_25_master_reel.mp4")
    master_reel_web = os.path.join(WEB_ASSETS, "wildlife_25_master_reel.mp4")
    
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c", "copy", master_reel_local], check=True)
    shutil.copy2(master_reel_local, master_reel_web)
    print(f"Master Reel Ready: {master_reel_local}")
    
    # Build Infinite Canvas Project
    build_canvas(completed_images, completed_videos)

def build_canvas(completed_images, completed_videos):
    nodes = []
    connections = []
    
    # Header Node
    nodes.append({
        "id": "node-wildlife-header",
        "type": "text",
        "title": "🌍 25 Wild Animals & Natural Habitats Expedition",
        "position": {"x": 60, "y": 60},
        "width": 460,
        "height": 400,
        "metadata": {
            "content": (
                "🌿 EXPEDITION: 25 Majestic Wild Animals in Authentic Habitats\n\n"
                "📸 Visual Standard: BBC Earth / National Geographic candid documentary\n"
                "🎯 Natural Balance: Authentic fur, feathers, and habitats (zero plastic)\n"
                "⏱️ Total Clips: 25 videos (10.0s each = 250s continuous)\n"
                "🎬 Master Reel: Merged into continuous cinematic documentary\n"
                "📂 Formats: High-resolution portrait images + 16:9 full HD video nodes"
            ),
            "status": "success"
        }
    })
    
    # Master Compilation Reel Player Node
    nodes.append({
        "id": "node-master-reel",
        "type": "video",
        "title": "🎬 25 Animals Master Documentary Reel (250s Continuous)",
        "position": {"x": 560, "y": 60},
        "width": 720,
        "height": 400,
        "metadata": {
            "content": "/assets/wildlife_25_master_reel.mp4",
            "status": "success",
            "mimeType": "video/mp4",
            "naturalWidth": 1280,
            "naturalHeight": 720
        }
    })
    
    connections.append({"from": "node-wildlife-header", "to": "node-master-reel"})
    
    # Grid 5 columns x 5 rows
    col_width = 480
    row_height = 720
    cols = 5
    
    prev_vid_id = "node-master-reel"
    
    for i, a in enumerate(ANIMALS):
        aid = a["id"]
        col = i % cols
        row = i // cols
        base_x = 60 + (col * col_width)
        base_y = 520 + (row * row_height)
        
        img_node_id = f"img-{aid}"
        vid_node_id = f"vid-{aid}"
        note_node_id = f"note-{aid}"
        
        # Image Portrait Node
        nodes.append({
            "id": img_node_id,
            "type": "image",
            "title": f"#{i+1} {a['name']} (Portrait)",
            "position": {"x": base_x, "y": base_y},
            "width": 210,
            "height": 240,
            "metadata": {
                "content": f"/assets/wild25_{aid}.webp",
                "status": "success",
                "mimeType": "image/webp"
            }
        })
        
        # Animated Video Node
        nodes.append({
            "id": vid_node_id,
            "type": "video",
            "title": f"#{i+1} {a['name']} (10s Animation)",
            "position": {"x": base_x + 230, "y": base_y},
            "width": 210,
            "height": 240,
            "metadata": {
                "content": f"/assets/wild25_{aid}.mp4",
                "status": "success",
                "mimeType": "video/mp4",
                "naturalWidth": 1280,
                "naturalHeight": 720
            }
        })
        
        # Storyboard Note Node
        note_text = (
            f"📍 Habitat: {a['location']}\n"
            f"🐾 Animal: {a['name']}\n\n"
            f"🎬 Documentary Prompt:\n{a['prompt']}"
        )
        nodes.append({
            "id": note_node_id,
            "type": "text",
            "title": f"#{i+1} {a['name']}: Natural Context",
            "position": {"x": base_x, "y": base_y + 260},
            "width": 440,
            "height": 180,
            "metadata": {
                "content": note_text,
                "status": "success"
            }
        })
        
        connections.append({"from": img_node_id, "to": vid_node_id})
        connections.append({"from": vid_node_id, "to": note_node_id})
        connections.append({"from": prev_vid_id, "to": img_node_id})
        prev_vid_id = vid_node_id
        
    project_data = {
        "id": "wildlife-25-world-expedition",
        "name": "25 Wild Animals & Habitats (Images + Animations)",
        "nodes": nodes,
        "connections": connections,
        "viewport": {"x": 80, "y": 40, "k": 0.42}
    }
    
    project_path = os.path.join(WEB_ASSETS, "project_wildlife_25.json")
    with open(project_path, "w", encoding="utf-8") as f:
        json.dump(project_data, f, indent=2)
        
    # Append to all_projects.json
    all_proj_file = os.path.join(WEB_ASSETS, "all_projects.json")
    projects = []
    if os.path.exists(all_proj_file):
        try:
            projects = json.load(open(all_proj_file, "r", encoding="utf-8"))
        except:
            pass
            
    projects = [p for p in projects if p.get("id") != "wildlife-25-world-expedition"]
    projects.append(project_data)
    with open(all_proj_file, "w", encoding="utf-8") as f:
        json.dump(projects, f, indent=2)
        
    # Update install.json
    if os.path.exists(INSTALL_CONFIG):
        cfg = json.load(open(INSTALL_CONFIG, "r", encoding="utf-8"))
        plist = cfg.get("projects", [])
        plist = [p for p in plist if p.get("id") != "wildlife-25-world-expedition"]
        plist.append({
            "id": "wildlife-25-world-expedition",
            "name": "25 Wild Animals & Habitats (Images + Animations)",
            "createdAt": "2026-11-13T14:30:00.000Z",
            "updatedAt": "2026-11-13T14:30:00.000Z"
        })
        cfg["projects"] = plist
        with open(INSTALL_CONFIG, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
            
    print(f"Canvas Project Registered: {len(nodes)} nodes, {len(connections)} connections.")

if __name__ == "__main__":
    main()
