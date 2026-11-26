import urllib.request
import json
import base64
import time
import os
import shutil
import subprocess

TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"
POOL_URL = "http://localhost:18610/v1/videos/generations"
TASKS_FILE = r"D:\MuseCanvasData\pool\data\tasks.json"
CHAR_IMG_PATH = r"D:\MuseCanvasData\pool\data\media\e3f6c95d9f734c9a919291d974c033f1.webp"

OUTPUT_DIR = r"d:\Desktop\2D illustration maker\projects\Cyber_Ronin\assets"
WEB_ASSETS_DIR = r"D:\MuseCanvas\web\assets"
MASTER_VIDEO_LOCAL = r"d:\Desktop\2D illustration maker\projects\Cyber_Ronin\cyber_ronin_2min_master.mp4"
MASTER_VIDEO_WEB = r"D:\MuseCanvas\web\assets\cyber_ronin_2min_master.mp4"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(WEB_ASSETS_DIR, exist_ok=True)

# Master character base64
with open(CHAR_IMG_PATH, "rb") as f:
    b64_img = "data:image/webp;base64," + base64.b64encode(f.read()).decode("utf-8")

SCENES = [
    {
        "id": "scene_01",
        "num": 1,
        "title": "Scene 1: Rooftop Sentinel",
        "timing": "0:00 - 0:10",
        "prompt": "Cinematic camera orbiting Kaelen, the futuristic cyber-ronin warrior with matte-black armor and glowing cyan seams, wearing a dark bamboo jingasa hat and glowing cyan visor, crimson red scarf billowing in the rain, standing atop a skyscraper overlooking neon-lit Neo-Tokyo, 4k cinematic slow motion"
    },
    {
        "id": "scene_02",
        "num": 2,
        "title": "Scene 2: Alleyway Descent",
        "timing": "0:10 - 0:20",
        "prompt": "Cinematic tracking shot of Kaelen walking down into a steamy neon cyberpunk alleyway, puddles reflecting flickering holographic signs, wearing dark bamboo jingasa hat, glowing cyan visor, crimson red scarf, footsteps splashing on wet pavement, photorealistic 8k"
    },
    {
        "id": "scene_03",
        "num": 3,
        "title": "Scene 3: Drone Reconnaissance",
        "timing": "0:20 - 0:30",
        "prompt": "Close-up cinematic shot of Kaelen looking up as his glowing cyan tactical visor flashes with threat targeting data, high-tech flying surveillance drones with red searchlights scanning the rain-soaked alley above him, dramatic lighting, intense focus"
    },
    {
        "id": "scene_04",
        "num": 4,
        "title": "Scene 4: High-Speed Rooftop Chase",
        "timing": "0:30 - 0:40",
        "prompt": "Fast-paced dynamic action camera following Kaelen sprinting across wet neon metal fire escapes and leaping over rooftops, crimson red scarf trailing fluidly in the wind, dark bamboo jingasa hat firmly set, cybernetic agility, neon city blur"
    },
    {
        "id": "scene_05",
        "num": 5,
        "title": "Scene 5: The Ambush in Transit Hub",
        "timing": "0:40 - 0:50",
        "prompt": "Cinematic wide shot as Kaelen lands inside an abandoned magnetic transit hangar, surrounded by menacing quadruped security combat droids with glowing red optics, rain mist billowing through broken skylights, dramatic tension"
    },
    {
        "id": "scene_06",
        "num": 6,
        "title": "Scene 6: Plasma Blade Awakening",
        "timing": "0:50 - 1:00",
        "prompt": "Epic slow-motion medium shot of Kaelen reaching over his shoulder to draw his plasma katana, the blade igniting with searing neon cyan and electric white energy, rain drops vaporizing into steam upon touching the plasma edge, stunning lighting"
    },
    {
        "id": "scene_07",
        "num": 7,
        "title": "Scene 7: Laser Deflection Mastery",
        "timing": "1:00 - 1:10",
        "prompt": "Intense combat sequence in slow motion, enemy combat droids firing red laser bolts, Kaelen spinning and deflecting the laser blasts with his glowing cyan plasma katana, sending sparks showering across the dark metal floor"
    },
    {
        "id": "scene_08",
        "num": 8,
        "title": "Scene 8: Lightning Dash Strike",
        "timing": "1:10 - 1:20",
        "prompt": "Hyper-fast action shot: Kaelen executes a supersonic cybernetic dash through enemy lines, glowing cyan speed trails, slicing through combat droids that explode in showers of sparks and blue electricity behind him"
    },
    {
        "id": "scene_09",
        "num": 9,
        "title": "Scene 9: Goliath Titan Mech Awakens",
        "timing": "1:20 - 1:30",
        "prompt": "Low-angle cinematic reveal of a massive 30-foot heavy assault Goliath mech stomping into the hangar, steam hissing from its hydraulic joints, heavy cannons targeting Kaelen who stands unflinching, crimson scarf blowing"
    },
    {
        "id": "scene_10",
        "num": 10,
        "title": "Scene 10: The Billboard Wall-Run & Leap",
        "timing": "1:30 - 1:40",
        "prompt": "Dynamic aerial camera following Kaelen wall-running along a giant glowing holographic advertisement billboard, leaping 50 feet into the air directly above the Goliath mech, holding plasma katana overhead with both hands"
    },
    {
        "id": "scene_11",
        "num": 11,
        "title": "Scene 11: The Core Severance Strike",
        "timing": "1:40 - 1:50",
        "prompt": "Climactic slow-motion strike: Kaelen plunges his glowing cyan plasma katana into the power core of the Goliath mech, triggering a blinding cinematic shockwave of blue plasma electricity and mechanical collapse"
    },
    {
        "id": "scene_12",
        "num": 12,
        "title": "Scene 12: Dawn Over Neo-Tokyo",
        "timing": "1:50 - 2:00",
        "prompt": "Cinematic wide vista: As smoke clears, Kaelen smoothly sheathes his plasma katana with a mechanical click, bamboo jingasa hat tipped down, crimson scarf waving gently as the golden neon dawn rises over the misty Neo-Tokyo skyline, triumphant ending"
    }
]

def submit_task(scene):
    payload = {
        "prompt": scene["prompt"],
        "duration": 10,
        "aspect_ratio": "16:9",
        "model": "video-1.0",
        "image": b64_img
    }
    req = urllib.request.Request(
        POOL_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json"
        }
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                tid = data.get("id") or data.get("task_id")
                print(f"[DISPATCHED] {scene['id']} -> Task ID: {tid}")
                return tid
        except Exception as e:
            print(f"[RETRY] {scene['id']} attempt {attempt+1}: {e}")
            time.sleep(2)
    return None

def main():
    print("=== Step 1: Submitting 12 Scene Video Tasks to Pool ===")
    task_map = {} # scene_id -> task_id
    scene_info = {} # task_id -> scene
    
    for s in SCENES:
        tid = submit_task(s)
        if tid:
            task_map[s["id"]] = tid
            scene_info[tid] = s
        time.sleep(1.2) # smooth queueing across accounts

    print(f"\nDispatched {len(task_map)}/12 tasks. Beginning monitoring loop...")
    
    # Step 2: Monitoring Loop
    completed_videos = {} # scene_id -> local_filepath
    start_time = time.time()
    
    while len(completed_videos) < len(task_map):
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                all_tasks = json.load(f)
        except Exception as e:
            print(f"Error reading tasks.json: {e}")
            time.sleep(5)
            continue
            
        print(f"\n--- Progress Update [{int(time.time() - start_time)}s elapsed] ({len(completed_videos)}/12 completed) ---")
        for s in SCENES:
            sid = s["id"]
            if sid in completed_videos:
                continue
            tid = task_map.get(sid)
            if not tid:
                continue
            tdata = all_tasks.get(tid, {})
            status = tdata.get("status", "unknown")
            prog = tdata.get("progress", 0)
            acc = tdata.get("account", "unassigned")
            
            if status == "completed":
                res = tdata.get("result", {})
                fn = res.get("filename")
                if fn:
                    src_path = os.path.join(r"D:\MuseCanvasData\pool\data\media", fn)
                    dst_scene = os.path.join(OUTPUT_DIR, f"{sid}.mp4")
                    dst_web = os.path.join(WEB_ASSETS_DIR, f"cyber_ronin_{sid}.mp4")
                    if os.path.exists(src_path):
                        shutil.copy2(src_path, dst_scene)
                        shutil.copy2(src_path, dst_web)
                        completed_videos[sid] = dst_scene
                        print(f"  [COMPLETED & DOWNLOADED] {sid} ({s['title']}) -> {dst_scene}")
                    else:
                        print(f"  [ERROR] Source file missing for {sid}: {src_path}")
            elif status == "failed":
                print(f"  [FAILED] {sid} (Task: {tid}) -> Error: {tdata.get('error')}. Redispatching...")
                new_tid = submit_task(s)
                if new_tid:
                    task_map[sid] = new_tid
                    scene_info[new_tid] = s
            else:
                print(f"  [PROCESSING] {sid} | Prog: {prog}% | Acc: {acc} | Status: {status}")
                
        if len(completed_videos) < len(task_map):
            time.sleep(10)
            
    print("\n=== All 12 Video Clips Generated and Verified! ===")
    
    # Step 3: Concatenation via FFmpeg
    print("=== Step 3: Concatenating 12 Clips into 2-Minute Master Film ===")
    concat_list_path = os.path.join(OUTPUT_DIR, "scenes_concat.txt")
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for s in SCENES:
            sid = s["id"]
            vid_path = completed_videos[sid].replace("\\", "/")
            f.write(f"file '{vid_path}'\n")
            
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_list_path,
        "-c", "copy",
        MASTER_VIDEO_LOCAL
    ]
    print(f"Running: {' '.join(ffmpeg_cmd)}")
    subprocess.run(ffmpeg_cmd, check=True)
    shutil.copy2(MASTER_VIDEO_LOCAL, MASTER_VIDEO_WEB)
    print(f"[MASTER FILM READY] -> {MASTER_VIDEO_LOCAL}")
    print(f"[WEB ASSET READY] -> {MASTER_VIDEO_WEB}")
    
    # Verify duration
    probe_cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", MASTER_VIDEO_LOCAL]
    res = subprocess.run(probe_cmd, capture_output=True, text=True)
    dur = float(res.stdout.strip() or 0)
    print(f"Final Merged Video Duration: {dur:.2f} seconds ({dur/60:.2f} minutes)")

if __name__ == "__main__":
    main()
