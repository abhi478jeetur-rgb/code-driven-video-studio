import json, urllib.request, time, os

POOL_URL = "http://127.0.0.1:18610"
POOL_KEY = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"

with open(r'd:\Desktop\2D illustration maker\scratch\all_20_prompts.json', 'r', encoding='utf-8') as f:
    all_prompts = json.load(f)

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

print("=== Submitting Remaining 15 Videos (Prompts 6 to 20 for OpenCode) ===")
remaining_video_tasks = []
for p in all_prompts[5:]:
    dur = 5 if p['num'] % 2 != 0 else (6 if p['num'] % 4 != 0 else 10)
    print(f"Submitting Video {p['num']:02d}: {p['bird']} ({dur}s)...")
    res = submit_pool_video(p['full_prompt'][:1800], dur)
    print(f"  -> Task: {res.get('id') or res.get('error')}")
    remaining_video_tasks.append({
        "num": p['num'],
        "agent": "OpenCode",
        "bird": p['bird'],
        "loc": p['loc'],
        "duration": dur,
        "res": res
    })
    time.sleep(0.5)

print("\n=== Submitting 10 Images for KiloCode (Birds 1 to 10) ===")
kilocode_image_tasks = []
for p in all_prompts[:10]:
    img_prompt = f"Raw amateur iPhone photo, vertical 9:16: Colossal {p['bird']} playing dead upside down on bank of {p['loc']}, real mud and water"
    print(f"Submitting KiloCode Image {p['num']:02d}: {p['bird']}...")
    res = submit_pool_image(img_prompt)
    print(f"  -> Task: {res.get('id') or res.get('error')}")
    kilocode_image_tasks.append({
        "num": p['num'],
        "agent": "KiloCode",
        "bird": p['bird'],
        "res": res
    })
    time.sleep(0.5)

print("\n=== Submitting 10 Images for Cline (Birds 11 to 20) ===")
cline_image_tasks = []
for p in all_prompts[10:]:
    img_prompt = f"Raw amateur iPhone photo, vertical 9:16: Giant massive {p['bird']} lying upside down on bank of {p['loc']}, catching fish"
    print(f"Submitting Cline Image {p['num']:02d}: {p['bird']}...")
    res = submit_pool_image(img_prompt)
    print(f"  -> Task: {res.get('id') or res.get('error')}")
    cline_image_tasks.append({
        "num": p['num'],
        "agent": "Cline",
        "bird": p['bird'],
        "res": res
    })
    time.sleep(0.5)

batch_summary = {
    "dispatched_at": time.time(),
    "open_code_videos": remaining_video_tasks,
    "kilo_code_images": kilocode_image_tasks,
    "cline_images": cline_image_tasks
}

with open(r'd:\Desktop\2D illustration maker\scratch\benchmark_remaining_swarm_status.json', 'w', encoding='utf-8') as f:
    json.dump(batch_summary, f, indent=2)

print("\nAll tasks dispatched successfully! Summary saved to benchmark_remaining_swarm_status.json")
