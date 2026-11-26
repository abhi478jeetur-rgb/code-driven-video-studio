import urllib.request
import json
import base64
import time
import os
import shutil
import subprocess

TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"
IMAGE_URL = "http://localhost:18610/v1/images/generations"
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
        "img_prompt": "National Geographic documentary photograph of a solitary snow leopard perched calmly on a rugged snow-dusted granite cliff in Ladakh Himalayas, soft overcast winter light, natural thick smoky-gray spotted fur, authentic wild nature, candid wildlife shot, 35mm lens, no artificial plastic look",
        "vid_prompt": "Subtle natural documentary footage: Snow leopard breathing gently in cold air, scanning snowy mountain valleys below, light snow flurries drifting past"
    },
    {
        "id": "animal_02", "name": "Red Panda", "location": "Misty Bamboo Forest, Sikkim",
        "img_prompt": "Documentary wildlife photograph of a red panda resting on a thick moss-covered oak branch in a misty bamboo forest of Sikkim, rich reddish-brown coat, ringed tail hanging gently, soft diffused green forest lighting, authentic raw photography",
        "vid_prompt": "Candid documentary video: Red panda twitches ears, blinks slowly, and adjusts paws on mossy branch as gentle mist rolls through bamboo"
    },
    {
        "id": "animal_03", "name": "Bengal Tiger", "location": "River Crossing, Ranthambore",
        "img_prompt": "Authentic wildlife photo of a majestic Bengal tiger wading calmly through shallow calm river waters in Ranthambore at golden morning light, subtle water ripples, warm sunlight highlighting stripes, completely natural and unpolished",
        "vid_prompt": "Slow cinematic wildlife footage: Tiger steps gracefully through shallow stream, water rippling softly around muscular legs, morning sunlight"
    },
    {
        "id": "animal_04", "name": "Emperor Penguin", "location": "Blue Ice Shelf, Antarctica",
        "img_prompt": "BBC Earth style photograph of an Emperor penguin standing near the edge of a deep blue Antarctic iceberg shelf, pastel twilight sky, gentle frost on black and white feathers, authentic polar documentary",
        "vid_prompt": "Polar documentary video: Emperor penguin turns head smoothly looking toward calm turquoise ocean, soft Antarctic wind ruffling feathers"
    },
    {
        "id": "animal_05", "name": "African Elephant", "location": "Savannah, Amboseli Kenya",
        "img_prompt": "Classic wildlife photography of a large African bull elephant walking quietly across sunlit golden acacia grasslands, snow-capped Mount Kilimanjaro in distant background, dusty natural earth tones, authentic documentary",
        "vid_prompt": "Calm savannah documentary footage: African elephant swinging trunk gently, walking forward with slow rhythmic strides across dusty ground"
    },
    {
        "id": "animal_06", "name": "Sea Otter", "location": "Emerald Kelp Forest, Monterey Bay",
        "img_prompt": "Natural ocean wildlife photo of a sea otter floating on its back in calm emerald kelp canopy waters, tiny water beads on whiskers, holding a small sea urchin, soft coastal morning marine haze",
        "vid_prompt": "Gentle ocean documentary footage: Sea otter bobbing softly in gentle ocean swell, preening its paws and face, calm water reflections"
    },
    {
        "id": "animal_07", "name": "Gray Wolf", "location": "Frosty Pine Forest, Yellowstone",
        "img_prompt": "Authentic documentary photograph of a wild gray wolf standing among frosty pine needles in Yellowstone National Park, morning mist rising between trees, alert amber eyes, natural thick winter coat",
        "vid_prompt": "Wildlife camera trap video: Gray wolf sniffing cold crisp air, breath visible as steam, turning head toward pine forest"
    },
    {
        "id": "animal_08", "name": "Polar Bear", "location": "Sea Ice Edge, Svalbard",
        "img_prompt": "Documentary wildlife photograph of a polar bear standing at the edge of turquoise meltwater pools on Svalbard sea ice pack, soft pastel Arctic summer lighting, realistic wet white fur",
        "vid_prompt": "Arctic documentary footage: Polar bear lowering head to drink meltwater, then gazing out across expansive drift ice"
    },
    {
        "id": "animal_09", "name": "Mountain Gorilla", "location": "Misty Rainforest, Virunga",
        "img_prompt": "National Geographic photo of a silverback mountain gorilla sitting peacefully amidst lush green giant lobelia in the misty Virunga volcanic slopes, raindrops on dark dense fur, serene expression",
        "vid_prompt": "Deep jungle documentary video: Silverback gorilla peacefully chewing green foliage, mist drifting through rainforest canopy"
    },
    {
        "id": "animal_10", "name": "Cheetah", "location": "Golden Grassland, Serengeti",
        "img_prompt": "Documentary wildlife photo of a sleek cheetah resting on top of a low termite mound in Serengeti plains during golden sunset, amber eyes scanning distant acacia trees, genuine wild photography",
        "vid_prompt": "Serengeti documentary footage: Cheetah alertly shifting gaze across savannah, tail flicking gently against grass in golden light"
    },
    {
        "id": "animal_11", "name": "Bald Eagle", "location": "Fjord Shoreline, Alaska",
        "img_prompt": "Candid wildlife photo of an adult bald eagle perched on weathered driftwood on a rocky Alaskan shoreline, mist rising from dark fjord waters, sharp yellow beak, crisp plumage",
        "vid_prompt": "Coastal Alaskan footage: Bald eagle turning head keenly, blinking, feathers rustling in sea breeze against fjord background"
    },
    {
        "id": "animal_12", "name": "Fennec Fox", "location": "Golden Dunes, Sahara Desert",
        "img_prompt": "Authentic nature photograph of a small fennec fox sitting on soft wind-rippled sand dunes in the Sahara at early dawn, huge delicate ears, cream fur, warm gentle morning light",
        "vid_prompt": "Desert documentary video: Fennec fox ears swiveling gently to catch desert sounds, blinking into soft morning sunlight"
    },
    {
        "id": "animal_13", "name": "Koala", "location": "Eucalyptus Forest, Great Ocean Road",
        "img_prompt": "Natural documentary portrait of a wild koala wedged comfortably in the fork of a tall eucalyptus tree, soft dappled sunlight through blue gum leaves, textured gray fur",
        "vid_prompt": "Australian bush documentary video: Koala slowly reaching for tender eucalyptus leaves, chewing calmly in dappled tree canopy"
    },
    {
        "id": "animal_14", "name": "Brown Bear", "location": "Brooks River Falls, Katmai Alaska",
        "img_prompt": "Documentary wildlife action shot of a large brown bear standing on slippery rocks at a foaming river waterfall, water spraying, catching a wild jumping salmon, raw authentic nature",
        "vid_prompt": "Rushing river documentary footage: Brown bear tracking salmon in rushing whitewater falls, water splashing vigorously"
    },
    {
        "id": "animal_15", "name": "Giant Panda", "location": "Mountain Bamboo Valley, Sichuan",
        "img_prompt": "Photographic wildlife capture of a giant panda sitting on damp green moss in a Sichuan bamboo forest, holding a fresh green bamboo stalk, morning fog drifting in background",
        "vid_prompt": "Candid forest documentary: Giant panda stripping leaves off fresh bamboo shoot and munching steadily in tranquil misty forest"
    },
    {
        "id": "animal_16", "name": "Red Fox", "location": "Wildflower Meadow, Swiss Alps",
        "img_prompt": "Documentary photograph of a red fox stepping carefully through vibrant alpine wildflowers on a sunny hillside in the Swiss Alps, snow peaks in background, bushy white-tipped tail",
        "vid_prompt": "Alpine meadow wildlife video: Red fox pausing amidst blooming mountain flowers, ears perked, stepping softly forward"
    },
    {
        "id": "animal_17", "name": "Orca", "location": "Glassy Fjord, Norway",
        "img_prompt": "Marine documentary photograph of an orca dorsal fin slicing cleanly through mirror-still fjord waters in northern Norway, snow-capped jagged peaks reflecting on sea surface",
        "vid_prompt": "Norwegian fjord documentary footage: Orca surfacing smoothly, gentle misty blowhole breath rising into cold air, gliding ahead"
    },
    {
        "id": "animal_18", "name": "Barn Owl", "location": "Heather Moorland, Scottish Highlands",
        "img_prompt": "Wildlife photography of a barn owl gliding silently low over purple heather moorland during twilight sunset in Scotland, heart-shaped white face, golden speckled wings spread wide",
        "vid_prompt": "Slow motion avian video: Barn owl banking smoothly over rolling heather hills, feathers silent in the evening breeze"
    },
    {
        "id": "animal_19", "name": "Jaguar", "location": "Riverbank Bough, Pantanal Brazil",
        "img_prompt": "National Geographic documentary photograph of a muscular spotted jaguar lounging on a fallen tree trunk along a muddy riverbank in the Pantanal, dappled tropical river reflections",
        "vid_prompt": "Pantanal documentary footage: Jaguar yawning calmly, stretching heavy paws on river log, watching floating water hyacinths"
    },
    {
        "id": "animal_20", "name": "European Bison", "location": "Primeval Forest, Bialowieza",
        "img_prompt": "Documentary nature photo of a massive European bison standing amidst ancient mossy oaks in Bialowieza forest, golden sunbeams cutting through early morning mist, dark shaggy coat",
        "vid_prompt": "Primeval forest documentary video: European bison exhaling vapor in morning sunbeams, taking a slow deliberate step on forest floor"
    },
    {
        "id": "animal_21", "name": "Harp Seal Pup", "location": "White Ice Floe, Gulf of St. Lawrence",
        "img_prompt": "Authentic wildlife photo of a fluffy whitecoat harp seal pup lying on clean sea ice, large dark curious eyes looking up, soft Arctic blue sky, pure candid documentary",
        "vid_prompt": "Arctic wildlife footage: Harp seal pup wriggling gently on ice floe, rolling on its side, blinking curiously at camera"
    },
    {
        "id": "animal_22", "name": "Iberian Lynx", "location": "Cork Oak Scrub, Sierra Morena Spain",
        "img_prompt": "Documentary wildlife portrait of a rare Iberian lynx seated quietly among Mediterranean rosemary bushes and cork oaks at dusk, long ear tufts, intense focused gaze",
        "vid_prompt": "Mediterranean wildlife video: Iberian lynx turning head with feline precision, ears flicking, stepping stealthily through brush"
    },
    {
        "id": "animal_23", "name": "Humpback Whale", "location": "Pacific Ocean, Maui Waters",
        "img_prompt": "Marine photography of a humpback whale breaching out of deep blue Pacific ocean water, water cascades showering off long pectoral fins, golden sunset horizon, natural action",
        "vid_prompt": "Spectacular ocean documentary footage: Humpback whale bursting out of calm sea, crashing back with a majestic splash of white spray"
    },
    {
        "id": "animal_24", "name": "Common Kingfisher", "location": "Willow Creek, English Countryside",
        "img_prompt": "Wildlife photo of a common kingfisher perched on a slender reed over a clear chalk stream, iridescent sapphire and orange plumage, tiny water droplets on bill, soft natural light",
        "vid_prompt": "Tranquil creek video: Kingfisher bobbing head up and down gauging the water below, vibrant plumage shimmering in sunlight"
    },
    {
        "id": "animal_25", "name": "Arctic Fox", "location": "Wind-Swept Tundra, Nunavut",
        "img_prompt": "Authentic nature documentary photo of an Arctic fox in pristine winter white coat, curled into a compact ball on snowdrift sheltering from wind, nose tucked under bushy tail",
        "vid_prompt": "Tundra documentary footage: Arctic fox lifting head from snow, sniffing brisk wind, shaking snow dust from its thick white fur"
    }
]

def submit_image_task(item):
    payload = {
        "prompt": item["img_prompt"],
        "size": "1024x1024",
        "model": "image-1.0",
        "n": 1
    }
    req = urllib.request.Request(
        IMAGE_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    )
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                # Images might return data[0].url or task id
                return data
        except Exception as e:
            time.sleep(1)
    return None

def submit_video_task(item, b64_img):
    payload = {
        "prompt": item["vid_prompt"],
        "duration": 10,
        "aspect_ratio": "16:9",
        "model": "video-1.0",
        "image": b64_img
    }
    req = urllib.request.Request(
        VIDEO_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    )
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                tid = data.get("id") or data.get("task_id")
                return tid
        except Exception as e:
            time.sleep(1)
    return None

def main():
    print(f"=== Starting Production of {len(ANIMALS)} Animals: Images + Animations ===")
    
    # Phase 1: Generate 25 Images
    print("\n--- Phase 1: Generating 25 Wildlife Portrait Images in Background ---")
    completed_images = {} # aid -> local_path
    
    for i, a in enumerate(ANIMALS, 1):
        aid = a["id"]
        local_img = os.path.join(IMG_DIR, f"{aid}.webp")
        web_img = os.path.join(WEB_ASSETS, f"wild25_{aid}.webp")
        
        if os.path.exists(local_img):
            completed_images[aid] = local_img
            print(f"[{i}/{len(ANIMALS)}] Image already exists: {a['name']}")
            continue
            
        print(f"[{i}/{len(ANIMALS)}] Generating Image: {a['name']} ({a['location']})...")
        res = submit_image_task(a)
        if res and "data" in res and len(res["data"]) > 0:
            media_url = res["data"][0].get("url")
            # Parse filename
            fn = media_url.split("/")[-1]
            src = os.path.join(r"D:\MuseCanvasData\pool\data\media", fn)
            if os.path.exists(src):
                shutil.copy2(src, local_img)
                shutil.copy2(src, web_img)
                completed_images[aid] = local_img
                print(f"  [IMAGE SAVED] {a['name']} -> {local_img}")
            else:
                print(f"  [ERROR] Image media file not found: {src}")
        else:
            print(f"  [FAIL] Failed generating image for {a['name']}")
        time.sleep(0.5)
        
    print(f"\nPhase 1 Complete: {len(completed_images)}/25 images ready!")
    
    # Phase 2: Animate Images into Videos
    print("\n--- Phase 2: Generating 25 Video Animations with First-Frame Reference ---")
    video_tasks = {} # aid -> task_id
    
    for a in ANIMALS:
        aid = a["id"]
        local_vid = os.path.join(VID_DIR, f"{aid}.mp4")
        if os.path.exists(local_vid):
            print(f"Video already completed for {a['name']}")
            continue
            
        img_path = completed_images.get(aid)
        if not img_path or not os.path.exists(img_path):
            continue
            
        with open(img_path, "rb") as f:
            b64_img = "data:image/webp;base64," + base64.b64encode(f.read()).decode("utf-8")
            
        tid = submit_video_task(a, b64_img)
        if tid:
            video_tasks[aid] = tid
            print(f"[ANIMATION DISPATCHED] {a['name']} -> Task: {tid}")
        time.sleep(0.8) # smooth queueing across 11 accounts
        
    print(f"\nDispatched {len(video_tasks)} video tasks into pool queue. Monitoring completion...")
    
    # Phase 3: Monitor and Download Video Animations
    completed_videos = {}
    for a in ANIMALS:
        aid = a["id"]
        local_vid = os.path.join(VID_DIR, f"{aid}.mp4")
        if os.path.exists(local_vid):
            completed_videos[aid] = local_vid
            
    start_time = time.time()
    while len(completed_videos) < len(ANIMALS):
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                all_tasks = json.load(f)
        except Exception as e:
            time.sleep(5)
            continue
            
        for a in ANIMALS:
            aid = a["id"]
            if aid in completed_videos:
                continue
            tid = video_tasks.get(aid)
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
                    dst_web = os.path.join(WEB_ASSETS, f"wild25_{aid}.mp4")
                    if os.path.exists(src):
                        shutil.copy2(src, dst_vid)
                        shutil.copy2(src, dst_web)
                        completed_videos[aid] = dst_vid
                        print(f"  [VIDEO COMPLETED] {a['name']} -> {dst_vid}")
            elif status == "failed":
                print(f"  [RETRYING VIDEO] {a['name']} failed. Redispatching...")
                img_path = completed_images.get(aid)
                with open(img_path, "rb") as f:
                    b64_img = "data:image/webp;base64," + base64.b64encode(f.read()).decode("utf-8")
                new_tid = submit_video_task(a, b64_img)
                if new_tid:
                    video_tasks[aid] = new_tid
                    
        print(f"Videos Progress: {len(completed_videos)}/{len(ANIMALS)} complete ({int(time.time() - start_time)}s elapsed)")
        if len(completed_videos) < len(ANIMALS):
            time.sleep(10)
            
    print("\n=== All 25 Video Animations Finished! ===")
    
    # Phase 4: Concatenate Master Compilation Reel
    print("\n--- Phase 4: Stitching 25 Clips into Master Wildlife Film ---")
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
    print(f"Master Compilation Reel: {master_reel_local}")

    # Phase 5: Build Infinite Canvas Native Project
    print("\n--- Phase 5: Building Infinite Canvas Project ---")
    build_canvas_project(completed_images, completed_videos)

def build_canvas_project(completed_images, completed_videos):
    nodes = []
    connections = []
    
    # 1. Title/Header Node
    nodes.append({
        "id": "node-wildlife-header",
        "type": "text",
        "title": "🌍 25 Wild Animals & Natural Habitats",
        "position": {"x": 60, "y": 60},
        "width": 440,
        "height": 380,
        "metadata": {
            "content": (
                "🌿 EXPEDITION: 25 Majestic Wild Animals\n"
                "📸 Visual Tone: Natural Wildlife Documentary (BBC Earth / NatGeo)\n"
                "🎬 Animation: Subtle authentic motion (breathing, wind, ripples)\n"
                "⏱️ Total Clips: 25 individual 10s animations (250s total)\n"
                "🎞️ Master Reel: Merged into continuous cinematic documentary"
            ),
            "status": "success"
        }
    })
    
    # 2. Master Reel Player Node
    nodes.append({
        "id": "node-master-reel",
        "type": "video",
        "title": "🎬 25 Animals Master Documentary Compilation",
        "position": {"x": 540, "y": 60},
        "width": 640,
        "height": 380,
        "metadata": {
            "content": "/assets/wildlife_25_master_reel.mp4",
            "status": "success",
            "mimeType": "video/mp4",
            "naturalWidth": 1280,
            "naturalHeight": 720
        }
    })
    
    connections.append({"from": "node-wildlife-header", "to": "node-master-reel"})
    
    # Grid: 5 columns x 5 rows
    col_width = 460
    row_height = 720
    cols = 5
    
    for i, a in enumerate(ANIMALS):
        aid = a["id"]
        col = i % cols
        row = i // cols
        base_x = 60 + (col * col_width)
        base_y = 480 + (row * row_height)
        
        img_node_id = f"img-{aid}"
        vid_node_id = f"vid-{aid}"
        note_node_id = f"note-{aid}"
        
        # Image node
        nodes.append({
            "id": img_node_id,
            "type": "image",
            "title": f"#{i+1} {a['name']} (Portrait)",
            "position": {"x": base_x, "y": base_y},
            "width": 200,
            "height": 220,
            "metadata": {
                "content": f"/assets/wild25_{aid}.webp",
                "status": "success",
                "mimeType": "image/webp"
            }
        })
        
        # Video node
        nodes.append({
            "id": vid_node_id,
            "type": "video",
            "title": f"#{i+1} {a['name']} (Animation)",
            "position": {"x": base_x + 220, "y": base_y},
            "width": 200,
            "height": 220,
            "metadata": {
                "content": f"/assets/wild25_{aid}.mp4",
                "status": "success",
                "mimeType": "video/mp4",
                "naturalWidth": 1280,
                "naturalHeight": 720
            }
        })
        
        # Note node
        note_text = f"📍 Location: {a['location']}\n\n🎬 Prompt:\n{a['img_prompt']}"
        nodes.append({
            "id": note_node_id,
            "type": "text",
            "title": f"#{i+1} {a['name']}: Habitat",
            "position": {"x": base_x, "y": base_y + 240},
            "width": 420,
            "height": 180,
            "metadata": {
                "content": note_text,
                "status": "success"
            }
        })
        
        connections.append({"from": img_node_id, "to": vid_node_id})
        connections.append({"from": vid_node_id, "to": note_node_id})
        
    project_data = {
        "id": "wildlife-25-world-expedition",
        "name": "25 Wild Animals & Habitats (Images + Animations)",
        "nodes": nodes,
        "connections": connections,
        "viewport": {"x": 100, "y": 60, "k": 0.45}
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
            
    # Remove existing if any, append new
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
            "createdAt": "2026-11-13T14:00:00.000Z",
            "updatedAt": "2026-11-13T14:00:00.000Z"
        })
        cfg["projects"] = plist
        with open(INSTALL_CONFIG, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
            
    print(f"Canvas Project Registered: {len(nodes)} nodes, {len(connections)} connections.")

if __name__ == "__main__":
    main()
