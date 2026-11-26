import urllib.request, json

TOKEN = "aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12"
POOL_URL = "http://localhost:18610/v1/images/generations"

prompt = "Master character concept art, full body portrait of Kaelen, a legendary futuristic cyber-ronin warrior, wearing sleek matte-black nanotech composite armor with subtle glowing cyan fiber-optic seams, traditional dark bamboo jingasa hat with a glowing neon cyan tactical visor covering his eyes, weathered long crimson red silk scarf floating in wind, high-tech plasma katana sheathed across his back, standing in rain-drenched cyberpunk Neo-Tokyo street, photorealistic 8k, cinematic lighting, Unreal Engine 5 render, dramatic contrast"

payload = {
    "prompt": prompt,
    "size": "1024x1024",
    "model": "image-1.0",
    "n": 1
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
        print("Image generation response:")
        print(json.dumps(data, indent=2))
except Exception as e:
    print(f"Image generation error: {e}")
