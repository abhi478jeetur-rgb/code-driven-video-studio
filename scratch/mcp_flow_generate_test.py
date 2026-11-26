import subprocess, json, time

cmd = [
    'node',
    r'D:\Documents\Muse 2 API extension permanent\bridge\hark-bridge\bridge.js',
    '--mcp-stdio',
    '--remote', 'http://127.0.0.1:17346',
    '--token', 'jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0'
]

p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

def send_rpc(method, params=None, req_id=1):
    payload = {'jsonrpc': '2.0', 'id': req_id, 'method': method}
    if params:
        payload['params'] = params
    p.stdin.write(json.dumps(payload) + '\n')
    p.stdin.flush()
    res_str = p.stdout.readline()
    try:
        return json.loads(res_str)
    except:
        return res_str

start_time = time.time()
print("1. [MCP] Initialize connection...")
send_rpc('initialize', {'protocolVersion': '2024-11-05'}, 1)

print("2. [MCP] Reading active Flow tab elements...")
r_read = send_rpc('tools/call', {'name': 'read', 'arguments': {}}, 2)
read_text = r_read.get('result', {}).get('content', [{}])[0].get('text', '')

textbox_idx = None
submit_idx = None

for line in read_text.split('\n'):
    if 'textbox' in line.lower() and 'what do you want to create' in line.lower():
        # extract [123]
        idx_str = line.split(']')[0].replace('[', '').strip()
        if idx_str.isdigit():
            textbox_idx = int(idx_str)
    if 'start generation' in line.lower() or 'arrow_forward' in line.lower():
        idx_str = line.split(']')[0].replace('[', '').strip()
        if idx_str.isdigit():
            submit_idx = int(idx_str)

print(f"Found via MCP: Textbox [{textbox_idx}], Submit [{submit_idx}]")

prompt = "Saddle-billed stork playing dead upside down on Tampa Bay Florida mangrove bank, raw iPhone footage"

if textbox_idx:
    print(f"3. [MCP] Typing prompt into [{textbox_idx}]...")
    r_type = send_rpc('tools/call', {'name': 'type', 'arguments': {'index': textbox_idx, 'text': prompt}}, 3)
    print("Type result:", r_type.get('result', {}).get('content', [{}])[0].get('text', '')[:100])
    time.sleep(1)

    print("4. [MCP] Re-reading to find fresh submit button...")
    r_read2 = send_rpc('tools/call', {'name': 'read', 'arguments': {}}, 4)
    read_text2 = r_read2.get('result', {}).get('content', [{}])[0].get('text', '')
    for line in read_text2.split('\n'):
        if 'start generation' in line.lower():
            idx_str = line.split(']')[0].replace('[', '').strip()
            if idx_str.isdigit():
                submit_idx = int(idx_str)
                break

    if submit_idx:
        print(f"5. [MCP] Clicking Start generation [{submit_idx}]...")
        r_click = send_rpc('tools/call', {'name': 'click', 'arguments': {'index': submit_idx}}, 5)
        print("Click result:", r_click.get('result', {}).get('content', [{}])[0].get('text', '')[:100])

print("6. [MCP] Taking verification screenshot...")
time.sleep(3)
r_shot = send_rpc('tools/call', {'name': 'screenshot', 'arguments': {}}, 6)
for item in r_shot.get('result', {}).get('content', []):
    if item.get('type') == 'image':
        import base64
        with open('d:/Desktop/2D illustration maker/scratch/mcp_flow_control_proof.png', 'wb') as f:
            f.write(base64.b64decode(item.get('data', '')))
        print("Proof screenshot saved to scratch/mcp_flow_control_proof.png!")

elapsed = time.time() - start_time
print(f"\nAll operations executed via MCP in {elapsed:.2f} seconds!")
p.terminate()
