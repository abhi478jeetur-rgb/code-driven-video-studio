import urllib.request
import json
import time

tasks = [
    ('image', 'task_83e6abea3c854d7d8b7e'),
    ('image', 'task_f33a767731c44be0ac60'),
    ('video', 'task_63b2426c5c794409abd0'),
    ('video', 'task_bc5ba3875d514c8f85b1')
]

headers = {'Authorization': 'Bearer aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12'}

print("=== Live Task Status Check ===")
for kind, tid in tasks:
    if kind == 'video':
        url = f'http://127.0.0.1:18610/v1/videos/{tid}'
    else:
        url = f'http://127.0.0.1:18610/v1/images/tasks/{tid}'
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            status = data.get("status")
            progress = data.get("progress")
            account = data.get("account")
            err = data.get("error")
            res = data.get("result") or data.get("url")
            print(f"[{kind.upper()}] {tid} | Status: {status} ({progress}%) | Account: {account} | Result: {res} | Err: {err}")
    except Exception as e:
        print(f"[{kind.upper()}] {tid} | Error: {e}")
