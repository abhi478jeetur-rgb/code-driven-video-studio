import urllib.request, json, time

POOL_TOKEN = 'aacd546f599f5051779395089b2a27149bb585c26d9090b9db5cbe7f5df4ed12'
status_file = 'd:/Desktop/2D illustration maker/scratch/benchmark_batch_status.json'

with open(status_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

headers = {'Authorization': f'Bearer {POOL_TOKEN}'}

results = {
    'videos': [],
    'images': []
}

for item in data.get('video_tasks', []):
    tid = item['res']['task_id']
    url = f'http://127.0.0.1:18610/v1/tasks/{tid}'
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            t_data = json.loads(resp.read())
            results['videos'].append({
                'bird': item['bird'],
                'loc': item['loc'],
                'duration': item['duration'],
                'task_id': tid,
                'status': t_data.get('status'),
                'progress': t_data.get('progress'),
                'result': t_data.get('result'),
                'error': t_data.get('error'),
                'meta': t_data.get('meta')
            })
    except Exception as e:
        results['videos'].append({'task_id': tid, 'error': str(e)})

for item in data.get('image_tasks', []):
    tid = item['res']['task_id']
    url = f'http://127.0.0.1:18610/v1/tasks/{tid}'
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            t_data = json.loads(resp.read())
            results['images'].append({
                'bird': item['bird'],
                'loc': item['loc'],
                'task_id': tid,
                'status': t_data.get('status'),
                'progress': t_data.get('progress'),
                'result': t_data.get('result'),
                'error': t_data.get('error'),
                'meta': t_data.get('meta')
            })
    except Exception as e:
        results['images'].append({'task_id': tid, 'error': str(e)})

with open('d:/Desktop/2D illustration maker/scratch/benchmark_batch_results.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2)

print("Benchmark tasks checked:")
print("Videos:")
for v in results['videos']:
    print(f"  {v.get('bird')} ({v.get('duration')}s): status={v.get('status')}, prog={v.get('progress')}, err={v.get('error')}")

print("Images:")
for im in results['images']:
    print(f"  {im.get('bird')}: status={im.get('status')}, prog={im.get('progress')}, err={im.get('error')}")
