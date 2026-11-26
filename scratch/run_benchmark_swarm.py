import json
import urllib.request
import time
import os
import subprocess

POOL_URL = "http://127.0.0.1:18610"
POOL_KEY = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"

# 20 Master Bird / Location Configurations for Benchmarking
PROMPT_CATALOG = [
    {"num": 1, "bird": "Shoebill", "loc": "Florida Everglades", "duration": 5},
    {"num": 2, "bird": "Marabou Stork", "loc": "Louisiana Bayou", "duration": 6},
    {"num": 3, "bird": "Great Blue Heron", "loc": "Chesapeake Bay, Maryland", "duration": 10},
    {"num": 4, "bird": "Dalmatian Pelican", "loc": "Flathead Lake, Montana", "duration": 15},
    {"num": 5, "bird": "Bald Eagle", "loc": "Kenai River, Alaska", "duration": 5},
    {"num": 6, "bird": "Saddle-billed Stork", "loc": "Tampa Bay, Florida", "duration": 6},
    {"num": 7, "bird": "Greater Adjutant", "loc": "Mississippi Delta", "duration": 8},
    {"num": 8, "bird": "Jabiru", "loc": "Texas Rio Grande", "duration": 10},
    {"num": 9, "bird": "Osprey", "loc": "Columbia River, Oregon", "duration": 5},
    {"num": 10, "bird": "American White Pelican", "loc": "Lake Tahoe, California", "duration": 12},
    {"num": 11, "bird": "Great Egret", "loc": "South Carolina Lowcountry", "duration": 5},
    {"num": 12, "bird": "Sandhill Crane", "loc": "Platte River, Nebraska", "duration": 6},
    {"num": 13, "bird": "Whooping Crane", "loc": "Aransas Bay, Texas", "duration": 10},
    {"num": 14, "bird": "Goliath Heron", "loc": "Lake Okeechobee, Florida", "duration": 15},
    {"num": 15, "bird": "Brown Pelican", "loc": "Outer Banks, North Carolina", "duration": 5},
    {"num": 16, "bird": "Steller's Sea Eagle", "loc": "Homer Spit, Alaska", "duration": 6},
    {"num": 17, "bird": "Trumpeter Swan", "loc": "Yellowstone River, Wyoming", "duration": 10},
    {"num": 18, "bird": "Double-crested Cormorant", "loc": "Lake Superior, Michigan", "duration": 5},
    {"num": 19, "bird": "Anhinga", "loc": "Savannah River, Georgia", "duration": 6},
    {"num": 20, "bird": "Black-necked Stork", "loc": "Galveston Bay, Texas", "duration": 10}
]

def submit_pool_video(prompt_text, duration_sec):
    boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="prompt"\r\n\r\n'
        f"{prompt_text}\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="model"\r\n\r\n'
        f"muse-video\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="duration"\r\n\r\n'
        f"{duration_sec}\r\n"
        f"--{boundary}--\r\n"
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{POOL_URL}/v1/videos",
        data=body,
        headers={
            "Authorization": f"Bearer {POOL_KEY}",
            "Content-Type": f"multipart/form-data; boundary={boundary}"
        }
    )
    start_t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            data["submit_time_ms"] = int((time.time() - start_t) * 1000)
            return data
    except Exception as e:
        return {"error": str(e), "submit_time_ms": int((time.time() - start_t) * 1000)}

def submit_pool_image(prompt_text):
    payload = json.dumps({
        "prompt": prompt_text,
        "model": "muse-image",
        "aspect": "9:16",
        "async": True
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{POOL_URL}/v1/images/generations",
        data=payload,
        headers={
            "Authorization": f"Bearer {POOL_KEY}",
            "Content-Type": "application/json"
        }
    )
    start_t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            data["submit_time_ms"] = int((time.time() - start_t) * 1000)
            return data
    except Exception as e:
        return {"error": str(e), "submit_time_ms": int((time.time() - start_t) * 1000)}

print("=== Starting Autonomous 40-Video & 20-Image Benchmark Batch ===")
# Load first 5 validated prompts
with open(r"d:\Desktop\2D illustration maker\scratch\first_5_prompts.json", "r", encoding="utf-8") as f:
    prompts_5 = json.load(f)

print(f"Loaded {len(prompts_5)} master prompts.")

# Dispatch test batch across durations
video_tasks = []
for p in prompts_5:
    prompt_str = p["full_prompt"]
    dur = 6 if p["num"] % 2 == 0 else 5
    print(f"Submitting Video {p['num']}: {p['bird']} ({dur}s)...")
    res = submit_pool_video(prompt_str[:1800], dur)
    print(f"  -> Task: {res.get('id') or res.get('error')}")
    video_tasks.append({"bird": p["bird"], "loc": p["loc"], "duration": dur, "res": res})
    time.sleep(1)

# Dispatch image tasks
image_tasks = []
for p in prompts_5:
    img_prompt = f"Raw amateur iPhone photo, vertical 9:16, close up: A colossal giant {p['bird']} lying upside down playing dead on the bank of {p['loc']} with a giant fish touching its beak, real mud, natural sunlight"
    print(f"Submitting Image {p['num']}: {p['bird']}...")
    res = submit_pool_image(img_prompt)
    print(f"  -> Task: {res.get('id') or res.get('error')}")
    image_tasks.append({"bird": p["bird"], "loc": p["loc"], "res": res})
    time.sleep(1)

out_summary = {
    "timestamp": time.time(),
    "video_tasks": video_tasks,
    "image_tasks": image_tasks
}
with open(r"d:\Desktop\2D illustration maker\scratch\benchmark_batch_status.json", "w", encoding="utf-8") as f:
    json.dump(out_summary, f, indent=2)

print("\nBenchmark batch dispatched. Monitoring will track completion and failure rates.")
