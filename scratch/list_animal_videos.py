import json
import os

project_dir = r"D:\MuseCanvasData\projects\Giant_Bird_Fake_Death_Fishing"
with open(os.path.join(project_dir, "project.json"), "r", encoding="utf-8") as f:
    data = json.load(f)

print("=== ALL 20 ANIMAL / BIRD VIDEOS FOR FACEBOOK REELS & SHORTS ===")
records = []
for n in data["nodes"]:
    d = n.get("data", {})
    vid_rel = d.get("video_url", "")
    vid_file = os.path.basename(vid_rel) if vid_rel else None
    
    vid_full = os.path.join(project_dir, "assets", "videos", vid_file) if vid_file else None
    if not vid_full or not os.path.exists(vid_full):
        alt_path = os.path.join(project_dir, "assets", vid_file) if vid_file else None
        if alt_path and os.path.exists(alt_path):
            vid_full = alt_path
            
    exists = os.path.exists(vid_full) if vid_full else False
    size_mb = round(os.path.getsize(vid_full) / (1024*1024), 2) if exists else 0
    
    prompt_path = os.path.join(project_dir, d.get("prompt_file", ""))
    prompt_snippet = ""
    if os.path.exists(prompt_path):
        with open(prompt_path, "r", encoding="utf-8", errors="ignore") as pf:
            prompt_snippet = pf.read().strip()[:250]
            
    rec = {
        "id": n.get("id"),
        "title": d.get("title"),
        "location": d.get("location"),
        "fish": d.get("fish"),
        "video_file": vid_file,
        "video_full": vid_full,
        "exists": exists,
        "size_mb": size_mb,
        "prompt": prompt_snippet
    }
    records.append(rec)
    status_str = f"READY ({size_mb} MB)" if exists else "NO FILE"
    print(f"{d.get('title')} -> {vid_file} [{status_str}] | Location: {d.get('location')} | Target Fish: {d.get('fish')}")

with open(r"scratch/all_animals_summary.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
