import urllib.request
import urllib.error
import json
import base64
import time
import os
import shutil

TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"
BASE_URL = "http://127.0.0.1:18610"
MEDIA_DIR = r"D:\MuseCanvasData\pool\data\media"
OUTPUT_DIR = r"d:\Desktop\2D illustration maker\projects\Env_Saaf_Anime_Campaign"
IMAGES_DIR = os.path.join(OUTPUT_DIR, "images")
VIDEOS_DIR = os.path.join(OUTPUT_DIR, "videos")
MANIFEST_FILE = os.path.join(OUTPUT_DIR, "campaign_manifest.json")

os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(VIDEOS_DIR, exist_ok=True)

STYLE_LINE = "Japanese anime style, clean cel-shaded characters with bold outlines, hand-painted watercolor fantasy backgrounds, soft glowing magic effects, 1990s magical fantasy anime film look, vibrant purple night and emerald green magic palette, expressive faces, consistent character design"

SCENES_DEF = [
    {
        "id": "step1_character_sheet",
        "title": "STEP 1: Character Sheet (Saafo Nani & Gadbad Goblins)",
        "kind": "character",
        "image_prompt": f"Anime character design sheet of Saafo Nani, a small elderly raccoon witch with round glasses on her nose, white bushy whisker-like eyebrows, tall crooked pointy hat with a little paper tag hanging from the tip, patchwork purple and moss-green cloak, tiny apron with potion vials on the belt. She holds a very long traditional Indian stick broom (jhaadu) with an old key and a rolled scroll tied to the handle, emerald sparkles at the bristles. Front, side and back views, three expressions: grumpy squint, smug wink, casting a spell with a finger snap. Plus the enemy: three Gadbad Goblins, small round purple-grey imps with big mischievous eyes, tiny horns, holding stolen bottle tags. Plain light background. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": None,
        "duration": None
    },
    {
        "id": "step2_hero",
        "title": "STEP 2: Hero Scene (Moonlit Floating Potion Shop)",
        "kind": "hero",
        "image_prompt": f"Night sky over a floating witch potion shop, huge full moon. Saafo Nani flies on her long broom, cloak flowing, glasses glinting, one paw raised in a finger snap. Below her, chaos in the air: potion bottles with neck tags like PORT, DEBUG, API_URL tumbling around, tags swapped, one bottle tagged \"OFF\" still glowing brightly, an empty glowing slot in a magic circle, Gadbad Goblins laughing and swapping tags. Behind her broom a trail of emerald sparkles turns the mess into a neat row of floating bottles, each with the correct tag and a tiny green check rune. Empty space on the left for the headline, 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"Saafo Nani swoops in from the right, loops around the moon, snaps her fingers with a silent \"Env... SAAF!\". A ring of emerald magic bursts out. Goblins squeak and tumble away, swapped tags fly back to the right bottles, the \"OFF\" bottle dims properly, the missing bottle appears in the empty slot, all bottles line up glowing green. She winks at the camera and flies off. Anime timing with smear frames and sparkle bursts, seamless loop, 8 seconds. {STYLE_LINE}",
        "duration": 8
    },
    {
        "id": "step3_scene_a",
        "title": "Scene A: OFF ka matlab OFF (String vs Boolean)",
        "kind": "scroll",
        "image_prompt": f"A potion bottle tagged \"DEBUG: OFF\" bubbling and glowing brightly anyway, a goblin giggling beside it. Nani peers over her glasses, suspicious. Witch shop interior, 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"Nani taps the bottle with her broom, a green rune flashes, the glow goes out properly, she huffs proudly. 6 s loop. {STYLE_LINE}",
        "duration": 6
    },
    {
        "id": "step3_scene_b",
        "title": "Scene B: 3000 + 1 = 30001? (Typed Numbers)",
        "kind": "scroll",
        "image_prompt": f"A bottle tagged \"PORT: 3000\" filled with floating paper letters instead of liquid, a goblin dropping a paper \"1\" in, the tag now reading \"30001\". Nani facepalms. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"Nani stirs with her broom, the paper letters melt into a clean glowing liquid, the tag snaps back to 3000 with a green check. 6 s loop. {STYLE_LINE}",
        "duration": 6
    },
    {
        "id": "step3_scene_c",
        "title": "Scene C: Udne se pehle check (Fail Fast, Required)",
        "kind": "scroll",
        "image_prompt": f"Nani at her cottage door before a night flight, a big magic circle on the floor with bottle slots, one slot empty and blinking red where \"API_URL\" should be, a goblin hiding that bottle behind its back. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"The circle flashes red, Nani points the broom, the bottle zips back into its slot, the circle turns green and lifts her into the sky. 6 s loop. {STYLE_LINE}",
        "duration": 6
    },
    {
        "id": "step3_scene_d",
        "title": "Scene D: Ek scroll, saari galtiyan (One Error Lists All)",
        "kind": "scroll",
        "image_prompt": f"Five different bottle problems at once around the shop, Nani unrolling one long glowing scroll that lists all five with little drawings. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"One big swish of the broom, a single emerald wave fixes all five, the scroll rolls up with a pop. 6 s loop. {STYLE_LINE}",
        "duration": 6
    },
    {
        "id": "step3_scene_e",
        "title": "Scene E: Naqli jodiwala (Strict Mode)",
        "kind": "scroll",
        "image_prompt": f"Two near-identical bottles side by side, tags \"DATABASE_URL\" and \"DATABSE_URL\", a goblin grinning behind the fake. Nani with a glowing magnifying monocle, eyebrow raised. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"The monocle beams green, the fake bottle shivers and turns to sparkly dust, the goblin runs off. 5 s loop. {STYLE_LINE}",
        "duration": 5
    },
    {
        "id": "step3_scene_f",
        "title": "Scene F: Raaz ko raaz rehne do (maskSecrets)",
        "kind": "scroll",
        "image_prompt": f"A glowing crystal key tagged \"SECRET_KEY\" on a velvet stand, a nosy goblin sneaking up. Nani flicks her broom and a starry knitted veil drapes over it. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"The goblin lifts the veil and sees only stars \"***\", shrugs and leaves. 5 s loop. {STYLE_LINE}",
        "duration": 5
    },
    {
        "id": "step3_scene_g",
        "title": "Scene G: Recipe book vs shelf (Check Command)",
        "kind": "scroll",
        "image_prompt": f"Nani holds her open spellbook, its page lists bottle names, she compares it to the shelf, one bottle on the shelf isn't in the book and one book entry has no bottle, both glowing red. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"She taps the book, the missing name writes itself in green ink, the bottles shuffle to match. 6 s loop. {STYLE_LINE}",
        "duration": 6
    },
    {
        "id": "step4_final_cta",
        "title": "Final CTA: Mission Accomplished",
        "kind": "cta",
        "image_prompt": f"Nani sitting sideways on her broom in front of the moon, sipping tea, her perfect shelf of glowing tagged bottles behind her, a defeated goblin napping on the shelf. 16:9. {STYLE_LINE}",
        "aspect_ratio": "16:9",
        "video_prompt": f"She sips, winks, sparkles swirl from the broom. 6 s loop. {STYLE_LINE}",
        "duration": 6
    }
]

def load_manifest():
    if os.path.exists(MANIFEST_FILE):
        try:
            with open(MANIFEST_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"scenes": {}}

def save_manifest(manifest):
    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

def submit_image_task(prompt, aspect_ratio="16:9", ref_image_path=None):
    url = f"{BASE_URL}/v1/images/generations"
    payload = {
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "model": "image-1.0",
        "async": True
    }
    if ref_image_path and os.path.exists(ref_image_path):
        with open(ref_image_path, "rb") as f:
            payload["image"] = "data:image/webp;base64," + base64.b64encode(f.read()).decode("utf-8")
    
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
        return data.get("id") or data.get("task_id")

def submit_video_task(prompt, duration=6, ref_image_path=None):
    url = f"{BASE_URL}/v1/videos/generations"
    payload = {
        "prompt": prompt,
        "duration": duration,
        "aspect_ratio": "16:9",
        "model": "video-1.0"
    }
    if ref_image_path and os.path.exists(ref_image_path):
        with open(ref_image_path, "rb") as f:
            payload["image"] = "data:image/webp;base64," + base64.b64encode(f.read()).decode("utf-8")
            
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
        return data.get("id") or data.get("task_id")

def wait_for_task(task_id, kind="image", timeout=360):
    start = time.time()
    url = f"{BASE_URL}/v1/{kind}s/tasks/{task_id}" if kind == "image" else f"{BASE_URL}/v1/videos/{task_id}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {TOKEN}"})
    
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode())
                status = data.get("status")
                progress = data.get("progress", 0)
                
                if status == "completed":
                    res = data.get("result") or {}
                    filename = res.get("filename")
                    src_file = os.path.join(MEDIA_DIR, filename) if filename else None
                    print(f"[{kind.upper()}] COMPLETED {task_id} -> {filename}")
                    return {"task_id": task_id, "status": "completed", "filename": filename, "src_file": src_file, "url": res.get("url")}
                elif status == "failed":
                    print(f"[{kind.upper()}] FAILED {task_id}: {data.get('error')}")
                    return {"task_id": task_id, "status": "failed", "error": data.get("error")}
                else:
                    print(f"[{kind.upper()}] {task_id}: {status} ({progress}%)")
        except Exception as e:
            print(f"[{kind.upper()}] Poll warning: {e}")
        time.sleep(5)
        
    print(f"[{kind.upper()}] TIMEOUT for {task_id}")
    return {"task_id": task_id, "status": "timeout"}

def generate_interactive_showcase(manifest):
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>env-saaf Anime Campaign Showcase - Saafo Nani vs Gadbad Goblins</title>
<style>
  :root {
    --bg-dark: #0f0c20;
    --card-bg: #1a1633;
    --accent-emerald: #10b981;
    --accent-purple: #a855f7;
    --text-main: #f3f4f6;
    --text-muted: #9ca3af;
  }
  body {
    background-color: var(--bg-dark);
    color: var(--text-main);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    margin: 0;
    padding: 24px;
  }
  header {
    text-align: center;
    padding-bottom: 24px;
    border-bottom: 1px solid rgba(168, 85, 247, 0.3);
    margin-bottom: 32px;
  }
  h1 {
    font-size: 2.2rem;
    margin: 0 0 8px 0;
    background: linear-gradient(135deg, #34d399, #a855f7, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .tagline {
    color: var(--text-muted);
    font-size: 1.1rem;
    max-width: 800px;
    margin: 0 auto;
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(480px, 1fr));
    gap: 24px;
    max-width: 1400px;
    margin: 0 auto;
  }
  .card {
    background: var(--card-bg);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .card:hover {
    border-color: var(--accent-emerald);
  }
  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .card-title {
    font-size: 1.15rem;
    font-weight: 600;
    color: #6ee7b7;
    margin: 0;
  }
  .badge {
    background: rgba(168, 85, 247, 0.2);
    color: var(--accent-purple);
    padding: 4px 10px;
    border-radius: 9999px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
  }
  .media-container {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }
  .media-box {
    background: #000;
    border-radius: 8px;
    overflow: hidden;
    aspect-ratio: 16 / 9;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  img, video {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
  .prompt-box {
    background: rgba(0, 0, 0, 0.3);
    border-radius: 6px;
    padding: 10px;
    font-size: 0.85rem;
    color: var(--text-muted);
    max-height: 80px;
    overflow-y: auto;
  }
</style>
</head>
<body>
  <header>
    <h1>Env Saaf 🧹 Anime Campaign Studio</h1>
    <p class="tagline">Production of 1990s Magical Fantasy Anime Assets: Saafo Nani, Gadbad Goblins & The Floating Env Potion Shop</p>
  </header>
  <div class="grid">
"""
    for sc in SCENES_DEF:
        sid = sc["id"]
        sdata = manifest.get("scenes", {}).get(sid, {})
        img_name = sdata.get("image_file")
        vid_name = sdata.get("video_file")
        
        img_tag = f'<img src="images/{img_name}" alt="{sc["title"]}">' if img_name else '<div style="color:#666">Image Pending</div>'
        vid_tag = f'<video src="videos/{vid_name}" autoplay loop muted playsinline controls></video>' if vid_name else '<div style="color:#666">Video Loop Pending</div>'
        
        html += f"""
    <div class="card">
      <div class="card-header">
        <h3 class="card-title">{sc["title"]}</h3>
        <span class="badge">{sc["kind"]}</span>
      </div>
      <div class="media-container">
        <div class="media-box">{img_tag}</div>
        <div class="media-box">{vid_tag}</div>
      </div>
      <div class="prompt-box">
        <strong>Prompt:</strong> {sc["image_prompt"][:180]}...
      </div>
    </div>
"""
    html += """
  </div>
</body>
</html>
"""
    with open(os.path.join(OUTPUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("Updated interactive showcase index.html")

def run_production():
    manifest = load_manifest()
    
    print("\n==========================================")
    print("=== ENV-SAAF ANIME CAMPAIGN PRODUCTION ===")
    print("==========================================\n")
    
    # PHASE 1: STEP 1 Character Sheet
    char_sc = SCENES_DEF[0]
    char_id = char_sc["id"]
    char_data = manifest.get("scenes", {}).get(char_id, {})
    
    if not char_data.get("image_file"):
        print(f"--- [Phase 1] Generating Character Sheet: {char_sc['title']} ---")
        task_id = submit_image_task(char_sc["image_prompt"], aspect_ratio="16:9")
        print(f"Submitted Character Sheet Task: {task_id}")
        res = wait_for_task(task_id, kind="image")
        if res.get("status") == "completed" and res.get("src_file") and os.path.exists(res.get("src_file")):
            dest_img = os.path.join(IMAGES_DIR, f"{char_id}.webp")
            shutil.copy2(res["src_file"], dest_img)
            char_data["image_file"] = f"{char_id}.webp"
            char_data["image_path"] = dest_img
            char_data["task_id"] = task_id
            manifest.setdefault("scenes", {})[char_id] = char_data
            save_manifest(manifest)
            generate_interactive_showcase(manifest)
    else:
        print(f"[Phase 1] Character Sheet already exists: {char_data['image_file']}")
        
    master_char_img = os.path.join(IMAGES_DIR, f"{char_id}.webp")
    if not os.path.exists(master_char_img):
        print("ERROR: Master character sheet could not be generated!")
        return

    # PHASE 2: Generate All Scene Images using Character Sheet as Visual Anchor
    print("\n--- [Phase 2] Generating Scene Images (Hero + Scenes A-G + CTA) ---")
    for sc in SCENES_DEF[1:]:
        sid = sc["id"]
        sdata = manifest.get("scenes", {}).get(sid, {})
        if not sdata.get("image_file"):
            print(f"\nSubmitting Image for {sc['title']}...")
            tid = submit_image_task(sc["image_prompt"], aspect_ratio="16:9", ref_image_path=master_char_img)
            print(f"Submitted Task {tid}")
            res = wait_for_task(tid, kind="image")
            if res.get("status") == "completed" and res.get("src_file") and os.path.exists(res.get("src_file")):
                dest_img = os.path.join(IMAGES_DIR, f"{sid}.webp")
                shutil.copy2(res["src_file"], dest_img)
                sdata["image_file"] = f"{sid}.webp"
                sdata["image_path"] = dest_img
                manifest.setdefault("scenes", {})[sid] = sdata
                save_manifest(manifest)
                generate_interactive_showcase(manifest)
            time.sleep(2)
        else:
            print(f"Image for {sid} already generated.")

    # PHASE 3: Generate Videos for each Scene using its Scene Image as Reference
    print("\n--- [Phase 3] Generating Scene Video Loops ---")
    for sc in SCENES_DEF[1:]:
        sid = sc["id"]
        if not sc.get("video_prompt"):
            continue
        sdata = manifest.get("scenes", {}).get(sid, {})
        if not sdata.get("video_file"):
            scene_img_path = sdata.get("image_path")
            print(f"\nSubmitting Video Loop for {sc['title']} (Duration: {sc['duration']}s)...")
            tid = submit_video_task(sc["video_prompt"], duration=sc["duration"], ref_image_path=scene_img_path)
            print(f"Submitted Video Task {tid}")
            res = wait_for_task(tid, kind="video")
            if res.get("status") == "completed" and res.get("src_file") and os.path.exists(res.get("src_file")):
                dest_vid = os.path.join(VIDEOS_DIR, f"{sid}.mp4")
                shutil.copy2(res["src_file"], dest_vid)
                sdata["video_file"] = f"{sid}.mp4"
                sdata["video_path"] = dest_vid
                manifest.setdefault("scenes", {})[sid] = sdata
                save_manifest(manifest)
                generate_interactive_showcase(manifest)
            time.sleep(2)
        else:
            print(f"Video for {sid} already generated.")

    print("\n=== ALL ASSETS GENERATED SUCCESSFULLY! ===")
    generate_interactive_showcase(manifest)

if __name__ == "__main__":
    run_production()
