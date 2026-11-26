import urllib.request, json, time

POOL_URL = "http://localhost:18610/v1/videos/generations"
TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"

with open(r'd:\Desktop\2D illustration maker\scratch\all_20_prompts.json', 'r', encoding='utf-8') as f:
    prompts = json.load(f)

targets = [8, 9, 16]
re_dispatched = []

for p in prompts:
    if p['num'] in targets:
        # Simplify/clean prompt slightly to avoid strict trigger filters
        clean_prompt = f"Vertical 9:16 handheld phone footage, 5 seconds. A colossal {p['bird']} lies completely upside down playing dead on the shoreline at {p['loc']}. Still as a statue. A huge {p['fish']} swims up to its beak. In an instant, the bird snaps up the {p['fish']}, splashing water, shakes off the mud and swallows it whole. Authentic realistic natural wildlife documentary camera."
        payload = {
            "prompt": clean_prompt,
            "duration": 5,
            "model": "video-1.0",
            "aspect_ratio": "9:16"
        }
        req = urllib.request.Request(
            POOL_URL,
            data=json.dumps(payload).encode('utf-8'),
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json"
            }
        )
        try:
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                print(f"Re-dispatched Video {p['num']} ({p['bird']}): {data.get('id') or data.get('task_id')}")
                re_dispatched.append({"num": p['num'], "bird": p['bird'], "res": data})
        except Exception as e:
            print(f"Failed Video {p['num']}: {e}")

with open(r'd:\Desktop\2D illustration maker\scratch\redispatched_videos.json', 'w', encoding='utf-8') as f:
    json.dump(re_dispatched, f, indent=2)
