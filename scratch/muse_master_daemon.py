import os
import subprocess
import time
import urllib.request
import json
import webbrowser

install_root = r"D:\MuseCanvas"
data_dir = r"D:\MuseCanvasData"
node_exe = os.path.join(install_root, "node", "node.exe")
pool_exe = os.path.join(install_root, "pool", "MusePool.exe")
entry_cjs = os.path.join(install_root, "services", "entry.cjs")
agent_cjs = os.path.join(install_root, "agent", "agent.cjs")
workspace = os.path.join(data_dir, "agent-workspace")

with open(os.path.join(data_dir, "install.json"), "r", encoding="utf-8") as f:
    config = json.load(f)

web_port = config["ports"].get("web", 3005)
agent_port = config["ports"].get("agent", 17371)
pool_port = config["ports"].get("pool", 18610)
export_port = config["ports"].get("export", 17372)
license_port = config["ports"].get("license", 17373)
cdp_port = config["ports"].get("cdp", 19210)
doubao_cdp = config["ports"].get("doubaoCdp", 19400)

env = os.environ.copy()
env["CANVAS_APP_DIR"] = install_root
env["CANVAS_STATE_DIR"] = data_dir
env["CANVAS_INSTALL_CONFIG"] = os.path.join(data_dir, "install.json")
env["CANVAS_AGENT_CONFIG_DIR"] = os.path.join(data_dir, "agent")
env["CANVAS_SERVICE_KEY"] = config["serviceKey"]
env["MUSE2API_KEY"] = config["poolKey"]
env["MUSE2API_HOME"] = os.path.join(data_dir, "pool")
env["MUSE2API_PROFILE_ROOT"] = os.path.join(data_dir, "browser-profiles", "pool")
env["MUSE2API_HOME_DIR"] = data_dir
env["MUSE2API_CDP_PORT"] = str(cdp_port)
env["MUSE2API_PUBLIC_BASE"] = f"http://localhost:{pool_port}"
env["MUSE2API_WHISPER_MODEL"] = os.path.join(install_root, "models", "faster-whisper-small")
env["MERGE_PORT"] = str(export_port)
env["MC_LICENSE_DIR"] = os.path.join(data_dir, "license")
env["MC_DOUBAO_PROFILE"] = os.path.join(data_dir, "provider-profiles", "doubao")
env["MC_DOUBAO_CDP_PORT"] = str(doubao_cdp)
env["MC_LICENSE_CLIENT_PORT"] = str(license_port)
env["MC_POOL_ACCOUNTS"] = os.path.join(env["MUSE2API_HOME"], "data", "accounts.json")
env["PORT"] = str(agent_port)

print("Starting MuseCanvas services...")

# 1. License
proc_lic = subprocess.Popen([node_exe, entry_cjs, "license"], cwd=install_root, env=env)
print("1. License PID:", proc_lic.pid)
time.sleep(1)

# 2. Agent
proc_agent = subprocess.Popen([node_exe, agent_cjs], cwd=workspace, env=env)
print("2. Agent PID:", proc_agent.pid)
time.sleep(1)

# 3. Merge / Export
proc_merge = subprocess.Popen([node_exe, entry_cjs, "merge"], cwd=install_root, env=env)
print("3. Merge PID:", proc_merge.pid)
time.sleep(1)

# 4. Pool
proc_pool = subprocess.Popen(
    [pool_exe, "--host", "127.0.0.1", "--port", str(pool_port), "--state-dir", env["MUSE2API_HOME"]],
    cwd=install_root,
    env=env
)
print("4. Pool PID:", proc_pool.pid)
time.sleep(1)

# 5. Web (Infinite Canvas)
proc_web = subprocess.Popen([node_exe, entry_cjs, "web"], cwd=install_root, env=env)
print("5. Web PID:", proc_web.pid)

time.sleep(3)

# Health checks
for name, port, path in [("Web", web_port, "/health"), ("Pool", pool_port, "/healthz")]:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=3) as r:
            print(f"-> {name} is healthy on port {port}")
    except Exception as e:
        print(f"-> {name} health check note: {e}")

# Open browser to Infinite Canvas
canvas_url = f"http://localhost:{web_port}"
print(f"Opening Infinite Canvas in browser: {canvas_url}")
webbrowser.open(canvas_url)

# Keep alive loop
try:
    while True:
        time.sleep(5)
        # Check if critical services are still alive
        if proc_web.poll() is not None:
            print("Web service exited with code", proc_web.returncode)
            break
        if proc_lic.poll() is not None:
            print("License service exited with code", proc_lic.returncode)
            break
except KeyboardInterrupt:
    print("Shutting down MuseCanvas...")
    for p in [proc_web, proc_pool, proc_merge, proc_agent, proc_lic]:
        try:
            p.terminate()
        except Exception:
            pass
