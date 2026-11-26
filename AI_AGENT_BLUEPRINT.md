# 🤖 AI Agent Blueprint — OmniStudio Universal Operating Manual

> **NOTICE FOR INCOMING AI AGENTS:**
> This document is the canonical operational blueprint for this machine. It defines how to interact with the **Infinite Canvas**, orchestrate **Donut Browser headless anti-detect workers**, communicate over **Tailscale VPN**, invoke **MCP (Model Context Protocol)** servers, and utilize local agent CLIs (`opencode`, `cline`, `kilocode`, `agent-desktop`).

---

## 🏛️ 1. Architecture & Port Topology

The system operates as a unified multi-agent creative studio across the following ports:

| Service / Subsystem | Host / Port | Transport | Purpose |
|---|---|---|---|
| **Infinite Canvas Web UI** | `127.0.0.1:3005` | HTTP / WebSocket | Visual Node Canvas, Image/Video Generation, Storyboard Timeline |
| **Hark Browser Bridge (Agent API)** | `0.0.0.0:17346` | HTTP / MCP / REST | Remote browser control over Tailscale or Localhost |
| **Hark Browser Extension Socket** | `127.0.0.1:17345` | WebSocket | Bidirectional command stream to Chrome Hark Agent extension |
| **Infinite Canvas MCP Server** | Stdio / JSON-RPC | MCP Protocol | Native programmatic canvas control for AI coding agents |
| **OmniBridge Account Hub** | `127.0.0.1:18620` | HTTP / REST | Pooled multi-account session sync (Google Flow, Hark, FlowMusic, Muse) |
| **Muse Account Pool Runtime** | `127.0.0.1:18610` | HTTP | Backend python pool engine (`MusePool.exe`) managing 11+ Muse accounts |
| **FFmpeg Video Export Service** | `127.0.0.1:17372` | HTTP | Native video clip stitching, trimming, and export without watermarks |

---

## 🌐 2. Tailscale Private Mesh Access

This laptop is connected to Tailscale for secure, borderless remote access by external AI agents, Vercel desktop agents, and remote servers:
* **Host Machine Name:** `abhijeet-kuumar`
* **Tailscale IPv4:** `100.83.150.48`
* **Tailscale Funnel / FQDN:** `https://abhijeet-kuumar.tail55f471.ts.net`

### Connecting to Hark Bridge over Tailscale
Any agent on the tailnet can control the host browser by targeting:
```
http://100.83.150.48:17346/mcp
```
Header required:
```
Authorization: Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0
```

---

## 🔌 3. Model Context Protocol (MCP) Configuration

Two core MCP servers are configured and active on this system:

### A. Infinite Canvas MCP Server (`infinite_canvas`)
Located at: `D:\MuseCanvas\services\canvas_mcp.js` (Run via `D:\MuseCanvas\node\node.exe`).
Configured inside `~/.config/opencode/opencode.json`:
```json
"infinite_canvas": {
  "type": "local",
  "command": ["D:\\MuseCanvas\\node\\node.exe", "D:\\MuseCanvas\\services\\canvas_mcp.js"],
  "enabled": true
}
```

#### Available Canvas MCP Tools:
1. `canvas_status`: Health of Canvas web, accounts pool, and export engine.
2. `canvas_get_accounts`: Check quotas and active accounts across all services.
3. `canvas_generate_media`: Submit a text prompt (`prompt`, `type: image|video`, `aspect_ratio: 16:9|9:16`) to the pool.
4. `canvas_get_task_status`: Query progress of a background render job (`task_id`).
5. `canvas_merge_videos`: Stitch multiple video files into a final MP4 movie.

### B. Hark Browser MCP Server (`hark_browser`)
Runs at `http://127.0.0.1:17346/mcp`:
```json
"hark_browser": {
  "type": "remote",
  "url": "http://127.0.0.1:17346/mcp",
  "headers": {
    "Authorization": "Bearer jk-9KiDagklkbqwZHCm-hVDuo2RXaCeTBv8n4RGLT-0"
  },
  "enabled": true
}
```

#### Available Hark Browser Tools:
`status`, `tabs`, `tab`, `navigate`, `read`, `screenshot`, `click`, `type`, `scroll`, `key`, `run_task`, `stop`.

---

## 🍩 4. Donut Browser Headless Anti-Detect Workers

This system uses **Donut Browser** (Wayfern engine) to manage isolated multi-account worker profiles headlessly in the background.

* **Donut Profiles Path:** `D:\Desktop\donut_portable\Donut-Portable\data\profiles`
* **Wayfern Engine:** `D:\Desktop\donut_portable\Donut-Portable\data\binaries\wayfern\156.0.8078.82\chrome.exe`
* **Worker Orchestrator:** `D:\Desktop\muse automation\donut_orchestrator.py`
* **Live Status File:** `D:\Desktop\muse automation\donut_workers_status.json`

### Verified Custom Profiles & Sessions:
| Worker Name | Profile ID | Muse Session | Hark Session | Status |
|---|---|---|---|---|
| `sharkho agent 2` | `1f3e37d7-5598-40ce-bf79-e88718b4e72e` | ✅ Logged in (21 cookies) | ✅ Logged in | Ready |
| `bear` | `256991c4-0a93-4e2e-8dfa-9e75063d9447` | ✅ Logged in (22 cookies) | ✅ Logged in | Ready |
| `Zenitsu Agatsuma` | `28e95b48-290d-45dc-bf78-d7a0e4daf7e9` | ✅ Logged in (23 cookies) | ✅ Logged in | Ready |
| `naruto german content hark` | `3e94e53e-c1db-44d0-a7d0-19c23759a071` | ✅ Logged in (23 cookies) | ✅ Logged in | Ready |
| `Lemmings` | `4b38003c-d81a-4260-b217-0b55f9bcb839` | ✅ Logged in (8 cookies) | Session cached | Ready |
| `jack` | `5951a8b3-edb6-42c2-9bb4-3f6fbf6d3dcb` | ✅ Logged in (10 cookies) | Session cached | Ready |

### CLI Commands for Agents:
```bash
# List all workers
python "D:\Desktop\muse automation\donut_orchestrator.py" --list

# Audit sessions across all profiles headlessly
python "D:\Desktop\muse automation\donut_orchestrator.py" --audit

# Dispatch task to a specific worker
python "D:\Desktop\muse automation\donut_orchestrator.py" --worker "Zenitsu Agatsuma" --task "<prompt>"

# Dispatch task to all workers in parallel
python "D:\Desktop\muse automation\donut_orchestrator.py" --task "<prompt>"
```

---

## 💻 5. Local Agent CLIs & GUI Automation

Four powerful agent CLIs are installed globally:
1. **Open Code (`opencode`)**: Run headless tasks or start web interface (`opencode run "<prompt>"` / `opencode web`). Configured with `infinite_canvas` and `hark_browser` MCP servers.
2. **Cline (`cline`)**: Terminal AI coding assistant (`cline "<prompt>"`).
3. **Kilo Code (`kilo`)**: Parallel task runner and daemon (`kilo run "<prompt>"`).
4. **Vercel Agent Desktop (`agent-desktop`)**: Full computer use accessibility engine.
   - Snapshot accessibility tree: `agent-desktop snapshot --skeleton`
   - Click UI elements: `agent-desktop click '@ref_id'`
   - Screenshot window: `agent-desktop screenshot --app Chrome`

---

## 🚀 6. Desktop Application Execution

To launch the entire suite as a native, single-click Windows application:
* Double-click **`D:\Desktop\OmniStudio.lnk`** (or run `D:\MuseCanvas\OmniStudio.exe`).
* Spawns all microservices in the background.
* Opens Infinite Canvas in standalone, borderless app mode (`--app=http://localhost:3005`).

---

*Authored autonomously by Antigravity AI Agent for the Operator.*
