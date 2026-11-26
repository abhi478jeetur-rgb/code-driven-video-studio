import urllib.request
import json
import base64
import time
import os

TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"
POOL_URL = "http://localhost:18610/v1/videos/generations"
TASKS_FILE = r"D:\MuseCanvasData\pool\data\tasks.json"
CHAR_IMG_PATH = r"D:\MuseCanvasData\pool\data\media\e3f6c95d9f734c9a919291d974c033f1.webp"

# Read master character image and encode as base64
with open(CHAR_IMG_PATH, "rb") as f:
    b64_img = "data:image/webp;base64," + base64.b64encode(f.read()).decode("utf-8")

# 12 Scenes - 10s each = 120s (2 minutes total runtime)
SCENES = [
    {
        "id": "scene_01",
        "title": "Scene 1: Rooftop Sentinel",
        "timing": "0:00 - 0:10",
        "prompt": "Cinematic camera orbiting Kaelen, the futuristic cyber-ronin warrior with matte-black armor and glowing cyan seams, wearing a dark bamboo jingasa hat and glowing cyan visor, crimson red scarf billowing in the rain, standing atop a skyscraper overlooking neon-lit Neo-Tokyo, 4k cinematic slow motion"
    },
    {
        "id": "scene_02",
        "title": "Scene 2: Alleyway Descent",
        "timing": "0:10 - 0:20",
        "prompt": "Cinematic tracking shot of Kaelen walking down into a steamy neon cyberpunk alleyway, puddles reflecting flickering holographic signs, wearing dark bamboo jingasa hat, glowing cyan visor, crimson red scarf, footsteps splashing on wet pavement, photorealistic 8k"
    },
    {
        "id": "scene_03",
        "title": "Scene 3: Drone Reconnaissance",
        "timing": "0:20 - 0:30",
        "prompt": "Close-up cinematic shot of Kaelen looking up as his glowing cyan tactical visor flashes with threat targeting data, high-tech flying surveillance drones with red searchlights scanning the rain-soaked alley above him, dramatic lighting, intense focus"
    },
    {
        "id": "scene_04",
        "title": "Scene 4: High-Speed Rooftop Chase",
        "timing": "0:30 - 0:40",
        "prompt": "Fast-paced dynamic action camera following Kaelen sprinting across wet neon metal fire escapes and leaping over rooftops, crimson red scarf trailing fluidly in the wind, dark bamboo jingasa hat firmly set, cybernetic agility, neon city blur"
    },
    {
        "id": "scene_05",
        "title": "Scene 5: The Ambush in Transit Hub",
        "timing": "0:40 - 0:50",
        "prompt": "Cinematic wide shot as Kaelen lands inside an abandoned magnetic transit hangar, surrounded by menacing quadruped security combat droids with glowing red optics, rain mist billowing through broken skylights, dramatic tension"
    },
    {
        "id": "scene_06",
        "title": "Scene 6: Plasma Blade Awakening",
        "timing": "0:50 - 1:00",
        "prompt": "Epic slow-motion medium shot of Kaelen reaching over his shoulder to draw his plasma katana, the blade igniting with searing neon cyan and electric white energy, rain drops vaporizing into steam upon touching the plasma edge, stunning lighting"
    },
    {
        "id": "scene_07",
        "title": "Scene 7: Laser Deflection Mastery",
        "timing": "1:00 - 1:10",
        "prompt": "Intense combat sequence in slow motion, enemy combat droids firing red laser bolts, Kaelen spinning and deflecting the laser blasts with his glowing cyan plasma katana, sending sparks showering across the dark metal floor"
    },
    {
        "id": "scene_08",
        "title": "Scene 8: Lightning Dash Strike",
        "timing": "1:10 - 1:20",
        "prompt": "Hyper-fast action shot: Kaelen executes a supersonic cybernetic dash through enemy lines, glowing cyan speed trails, slicing through combat droids that explode in showers of sparks and blue electricity behind him"
    },
    {
        "id": "scene_09",
        "title": "Scene 9: Goliath Titan Mech Awakens",
        "timing": "1:20 - 1:30",
        "prompt": "Low-angle cinematic reveal of a massive 30-foot heavy assault Goliath mech stomping into the hangar, steam hissing from its hydraulic joints, heavy cannons targeting Kaelen who stands unflinching, crimson scarf blowing"
    },
    {
        "id": "scene_10",
        "title": "Scene 10: The Billboard Wall-Run & Leap",
        "timing": "1:30 - 1:40",
        "prompt": "Dynamic aerial camera following Kaelen wall-running along a giant glowing holographic advertisement billboard, leaping 50 feet into the air directly above the Goliath mech, holding plasma katana overhead with both hands"
    },
    {
        "id": "scene_11",
        "title": "Scene 11: The Core Severance Strike",
        "timing": "1:40 - 1:50",
        "prompt": "Climactic slow-motion strike: Kaelen plunges his glowing cyan plasma katana into the power core of the Goliath mech, triggering a blinding cinematic shockwave of blue plasma electricity and mechanical collapse"
    },
    {
        "id": "scene_12",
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
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            task_id = data.get("id") or data.get("task_id")
            print(f"[SUBMITTED] {scene['id']} -> Task: {task_id}")
            return task_id
    except urllib.error.HTTPError as e:
        print(f"[ERROR] {scene['id']} -> HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')}")
        return None
    except Exception as e:
        print(f"[ERROR] {scene['id']} -> {e}")
        return None

if __name__ == "__main__":
    print("=== Dispatching 12 Sequential Film Scenes (120s / 2 Minutes Total) ===")
    dispatched = {}
    for scene in SCENES:
        tid = submit_task(scene)
        if tid:
            dispatched[scene["id"]] = {
                "task_id": tid,
                "title": scene["title"],
                "timing": scene["timing"],
                "prompt": scene["prompt"]
            }
        time.sleep(1) # stagger 1 sec to balance queue
    
    with open("scratch/cyber_ronin_dispatched.json", "w", encoding="utf-8") as f:
        json.dump(dispatched, f, indent=2)
    print(f"\nSuccessfully dispatched {len(dispatched)}/12 scenes into Muse Pool!")
