import os
import subprocess
import time
import urllib.request
import json

install_root = r"D:\MuseCanvas"
data_dir = r"D:\MuseCanvasData"
node_exe = os.path.join(install_root, "node", "node.exe")
pool_exe = os.path.join(install_root, "pool", "MusePool.exe")

with open(os.path.join(data_dir, "install.json"), "r", encoding="utf-8") as f:
    config = json.load(f)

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
env["MUSE2API_CDP_PORT"] = str(config["ports"]["cdp"])
env["MUSE2API_PUBLIC_BASE"] = "http://localhost:" + str(config["ports"]["pool"])
env["MUSE2API_WHISPER_MODEL"] = os.path.join(install_root, "models", "faster-whisper-small")
env["MERGE_PORT"] = str(config["ports"]["export"])
env["MC_LICENSE_DIR"] = os.path.join(data_dir, "license")
env["MC_DOUBAO_PROFILE"] = os.path.join(data_dir, "provider-profiles", "doubao")
env["MC_DOUBAO_CDP_PORT"] = str(config["ports"]["doubaoCdp"])
env["MC_LICENSE_CLIENT_PORT"] = str(config["ports"]["license"])
env["MC_POOL_ACCOUNTS"] = os.path.join(env["MUSE2API_HOME"], "data", "accounts.json")
env["PORT"] = str(config["ports"]["agent"])

# Start license service
license_entry = os.path.join(install_root, "services", "entry.cjs")
print("Starting license service...")
proc_lic = subprocess.Popen(
    [node_exe, license_entry, "license"],
    cwd=install_root,
    env=env,
    creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
)
print("License PID:", proc_lic.pid)
time.sleep(2)

# Check license health
headers = {"x-canvas-service-key": config["serviceKey"]}
req = urllib.request.Request(f"http://127.0.0.1:{config['ports']['license']}/health", headers=headers)
try:
    with urllib.request.urlopen(req) as resp:
        print("License health:", resp.read().decode())
except Exception as e:
    print("License health error:", e)

# Start pool
print("Starting pool...")
proc_pool = subprocess.Popen(
    [pool_exe, "--host", "127.0.0.1", "--port", str(config["ports"]["pool"]), "--state-dir", env["MUSE2API_HOME"]],
    cwd=install_root,
    env=env,
    creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
)
print("Pool PID:", proc_pool.pid)
time.sleep(4)

# Check pool health
try:
    with urllib.request.urlopen("http://127.0.0.1:18610/healthz") as resp:
        print("Pool health:", resp.read().decode())
except Exception as e:
    print("Pool health error:", e)
