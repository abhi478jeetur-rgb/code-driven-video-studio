# 🗄️ Curated Repository & Dataset Knowledge Base

Yeh document hamare saare indexed repositories, open-source 3D datasets, aur audio datasets ka master index hai.

---

## ⚡ Quick Problem Solver Matrix (Turant Solution Talaashne Ke Liye)

| Dikkat / Task (Problem Type) | Kaunsa Tool / Dataset Istemal Karein | Asal Fayda (Why this?) | Kaise Run Karein |
|---|---|---|---|
| **Headless scraping block ho rahi ho, Cloudflare/Bot detection, low RAM** | [**`h4ckf0r0day/obscura`**](https://github.com/h4ckf0r0day/obscura) | Rust-based stealth browser, 30MB RAM footprint, masks `navigator.webdriver`, anti-fingerprinting, native CDP & MCP | `obscura serve --port 9222` |
| **High quality realistic 3D models & PBR textures (CC0 Public Domain)** | [**Poly Haven 3D Dataset**](https://polyhaven.com/models) | Photorealistic marble sculpts, normal maps, diffuse & roughness maps via public API | `fetch('https://api.polyhaven.com/files/chess_set')` |
| **Realistic chess move & capture sound effects** | [**Lichess Open Audio Dataset**](https://github.com/lichess-org/lila/tree/master/public/sound) | Official standard FIDE chess sounds for pieces, checks, captures | `new Audio('/sounds/Move.mp3')` |
| **Medieval combat SFX, sword clash, armor hits, battle music** | [**Kenney CC0 RPG Audio Dataset**](https://kenney.nl/assets/rpg-audio) | Public domain battle sounds, metal impacts, death cues, orchestral arena BGM | `new Audio('/sounds/sword_swing.ogg')` |
| **Infinite canvas, multi-agent AI video & storyboard banana** | [**`fangrui202575/muse-canvas-deploy`**](https://github.com/fangrui202575/muse-canvas-deploy) | Multi-model infinite canvas, node-based visual workflow | Docker Compose / Web UI |
| **Fast 3D procedural scenes & games bina kisi heavy engine ke** | [**`codepawl/67.js`**](https://github.com/codepawl/67.js) | Zero-bloat WebGL2 procedural engine for AI agents, JSON scene graphs | `node server.mjs` (Local server) |
| **Chess rules, legal moves validation & smart AI minimax engine** | [**`chess.js` & `stockfish.js`**](https://github.com/official-stockfish/Stockfish) | FIDE standard move generator, depth evaluation, zero server dependency | `npm install chess.js` |

---

## 🔍 Repositories & Datasets Detail

### 1. Poly Haven CC0 3D Dataset (`assets/chess_set/`)
* **Source:** https://polyhaven.com/a/chess_set
* **Local Location:** `d:\Desktop\2D illustration maker\assets\chess_set\`
* **Installed Components:**
  - `chess_set_1k.gltf` (33 PBR nodes: 32 authentic pieces + board)
  - `chess_set.bin` (Geometry buffers)
  - Full 1K PBR texture maps: `chess_set_pieces_white_diff_1k.jpg`, `chess_set_pieces_white_nor_gl_1k.jpg`, `chess_set_pieces_black_diff_1k.jpg`, `chess_set_pieces_black_nor_gl_1k.jpg`, ARM maps.
* **Usage in Game:**
  - `67js/addons/gltf` se directly load hota hai.
  - UI me `🏛️ Style: Poly Haven PBR 3D` switch dabakar real marble sculpts me khel sakte hain.

### 2. Lichess & Kenney Audio Datasets (`sounds/`)
* **Sources:**
  - Lichess Lila sound library: https://github.com/lichess-org/lila
  - Kenney RPG Audio library: https://kenney.nl/assets/rpg-audio
* **Local Location:** `d:\Desktop\2D illustration maker\sounds\`
* **Installed Sound Files:**
  - `Move.mp3`: Authentic wood/marble piece placement
  - `Capture.mp3`: Heavy piece capture strike
  - `sword_swing.ogg`: Steel blade swing
  - `armor_hit.ogg`: Heavy plate armor clash
  - `unit_defeat.ogg`: Unit defeated / vanished
  - `victory_fanfare.ogg`: Royal checkmate fanfare
  - `arena_theme.ogg`: 1.2 MB medieval orchestral arena war theme
