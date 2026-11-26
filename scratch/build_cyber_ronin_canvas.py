import json
import os
import shutil

PROJECT_ID = "cyber-ronin-master-film"
PROJECT_NAME = "Cyber-Ronin: Neo-Tokyo Awakening (2-Minute Film)"
WEB_ASSETS = r"D:\MuseCanvas\web\assets"
INSTALL_CONFIG = r"D:\MuseCanvasData\install.json"
NATIVE_PROJECT_FILE = os.path.join(WEB_ASSETS, "native_project.json")

SCENES = [
    {
        "id": "scene_01",
        "num": 1,
        "title": "Scene 1: Rooftop Sentinel",
        "timing": "0:00 - 0:10",
        "story": "Kaelen surveys rain-drenched Neo-Tokyo from a sky-high ledge. Crimson scarf billows in high altitude winds.",
        "prompt": "Cinematic camera orbiting Kaelen, the futuristic cyber-ronin warrior with matte-black armor and glowing cyan seams, wearing a dark bamboo jingasa hat and glowing cyan visor, crimson red scarf billowing in the rain, standing atop a skyscraper overlooking neon-lit Neo-Tokyo, 4k cinematic slow motion"
    },
    {
        "id": "scene_02",
        "num": 2,
        "title": "Scene 2: Alleyway Descent",
        "timing": "0:10 - 0:20",
        "story": "Stepping down into narrow neon alleyways. Holographic advertisements cast cyan and magenta reflections across puddles.",
        "prompt": "Cinematic tracking shot of Kaelen walking down into a steamy neon cyberpunk alleyway, puddles reflecting flickering holographic signs, wearing dark bamboo jingasa hat, glowing cyan visor, crimson red scarf, footsteps splashing on wet pavement, photorealistic 8k"
    },
    {
        "id": "scene_03",
        "num": 3,
        "title": "Scene 3: Drone Reconnaissance",
        "timing": "0:20 - 0:30",
        "story": "Corporate hunter-killer drones hum overhead. Kaelen's cyan visor flashes with combat threat indicators.",
        "prompt": "Close-up cinematic shot of Kaelen looking up as his glowing cyan tactical visor flashes with threat targeting data, high-tech flying surveillance drones with red searchlights scanning the rain-soaked alley above him, dramatic lighting, intense focus"
    },
    {
        "id": "scene_04",
        "num": 4,
        "title": "Scene 4: High-Speed Rooftop Chase",
        "timing": "0:30 - 0:40",
        "story": "Acrobatic sprint across wet fire escapes and rooftop catwalks. Neon city streaks by in supersonic motion.",
        "prompt": "Fast-paced dynamic action camera following Kaelen sprinting across wet neon metal fire escapes and leaping over rooftops, crimson red scarf trailing fluidly in the wind, dark bamboo jingasa hat firmly set, cybernetic agility, neon city blur"
    },
    {
        "id": "scene_05",
        "num": 5,
        "title": "Scene 5: The Ambush in Transit Hub",
        "timing": "0:40 - 0:50",
        "story": "Landing inside an industrial magnetic transit hangar. Quadruped combat droids activate with glowing red optics.",
        "prompt": "Cinematic wide shot as Kaelen lands inside an abandoned magnetic transit hangar, surrounded by menacing quadruped security combat droids with glowing red optics, rain mist billowing through broken skylights, dramatic tension"
    },
    {
        "id": "scene_06",
        "num": 6,
        "title": "Scene 6: Plasma Blade Awakening",
        "timing": "0:50 - 1:00",
        "prompt": "Epic slow-motion medium shot of Kaelen reaching over his shoulder to draw his plasma katana, the blade igniting with searing neon cyan and electric white energy, rain drops vaporizing into steam upon touching the plasma edge, stunning lighting",
        "story": "Unsheathing the plasma katana. Searing cyan energy ignites in the rain, vaporizing water droplets into rising steam."
    },
    {
        "id": "scene_07",
        "num": 7,
        "title": "Scene 7: Laser Deflection Mastery",
        "timing": "1:00 - 1:10",
        "story": "Surgical blade work. Deflecting concentrated red laser pulses in mid-air, showering sparks across steel floors.",
        "prompt": "Intense combat sequence in slow motion, enemy combat droids firing red laser bolts, Kaelen spinning and deflecting the laser blasts with his glowing cyan plasma katana, sending sparks showering across the dark metal floor"
    },
    {
        "id": "scene_08",
        "num": 8,
        "title": "Scene 8: Lightning Dash Strike",
        "timing": "1:10 - 1:20",
        "story": "Instant acceleration. Slicing clean through front ranks of security mechs before they can recalibrate.",
        "prompt": "Hyper-fast action shot: Kaelen executes a supersonic cybernetic dash through enemy lines, glowing cyan speed trails, slicing through combat droids that explode in showers of sparks and blue electricity behind him"
    },
    {
        "id": "scene_09",
        "num": 9,
        "title": "Scene 9: Goliath Titan Mech Awakens",
        "timing": "1:20 - 1:30",
        "story": "A 30-foot Goliath assault mech breaches the hangar floor. Heavy hydraulic cannons lock onto the ronin.",
        "prompt": "Low-angle cinematic reveal of a massive 30-foot heavy assault Goliath mech stomping into the hangar, steam hissing from its hydraulic joints, heavy cannons targeting Kaelen who stands unflinching, crimson scarf blowing"
    },
    {
        "id": "scene_10",
        "num": 10,
        "title": "Scene 10: Billboard Wall-Run & Leap",
        "timing": "1:30 - 1:40",
        "story": "Wall-running the perimeter holographic sign, launching 50 feet airborne directly above the titan's armored head.",
        "prompt": "Dynamic aerial camera following Kaelen wall-running along a giant glowing holographic advertisement billboard, leaping 50 feet into the air directly above the Goliath mech, holding plasma katana overhead with both hands"
    },
    {
        "id": "scene_11",
        "num": 11,
        "title": "Scene 11: The Core Severance Strike",
        "timing": "1:40 - 1:50",
        "story": "Driving the plasma blade straight into the titan's thorium power core. Blinding EMP shockwave ripples outward.",
        "prompt": "Climactic slow-motion strike: Kaelen plunges his glowing cyan plasma katana into the power core of the Goliath mech, triggering a blinding cinematic shockwave of blue plasma electricity and mechanical collapse"
    },
    {
        "id": "scene_12",
        "num": 12,
        "title": "Scene 12: Dawn Over Neo-Tokyo",
        "timing": "1:50 - 2:00",
        "story": "The Goliath collapses into inert steel. Kaelen sheathes his blade and steps toward the golden neon sunrise.",
        "prompt": "Cinematic wide vista: As smoke clears, Kaelen smoothly sheathes his plasma katana with a mechanical click, bamboo jingasa hat tipped down, crimson scarf waving gently as the golden neon dawn rises over the misty Neo-Tokyo skyline, triumphant ending"
    }
]

def build_project():
    nodes = []
    connections = []
    
    # 1. Synopsis Node
    synopsis_text = (
        "🎬 FILM: Cyber-Ronin: Neo-Tokyo Awakening\n"
        "⏱️ Total Runtime: 2:00 Minutes (120.0s exact)\n"
        "🎨 Style: Photorealistic 8K Cyberpunk, Unreal Engine 5 aesthetic\n\n"
        "👤 Master Character Anchor:\n"
        "• Name: Kaelen the Cyber-Ronin\n"
        "• Visage: Dark bamboo jingasa hat, glowing neon cyan visor\n"
        "• Attire: Matte-black nanotech armor, cyan fiber seams, crimson red scarf\n"
        "• Weapon: High-frequency cyan plasma katana\n\n"
        "📋 Pipeline Architecture:\n"
        "1. Character Concept Art generated & locked as First-Frame reference\n"
        "2. 12 Sequential Shots (10.0s each) generated with visual consistency\n"
        "3. Merged via FFmpeg stream-copy into seamless 120s master film\n"
        "4. Synchronized onto Infinite Canvas with native playback nodes"
    )
    nodes.append({
        "id": "node-synopsis",
        "type": "text",
        "title": "📋 Film Overview & Master Storyboard",
        "position": {"x": 60, "y": 80},
        "width": 420,
        "height": 440,
        "metadata": {
            "content": synopsis_text,
            "status": "success"
        }
    })
    
    # 2. Master Character Hero Card
    nodes.append({
        "id": "node-kaelen-hero-card",
        "type": "image",
        "title": "👤 Kaelen - Master Character Concept (Anchored)",
        "position": {"x": 520, "y": 80},
        "width": 400,
        "height": 440,
        "metadata": {
            "content": "/assets/character_kaelen_master.webp",
            "status": "success",
            "mimeType": "image/webp"
        }
    })
    
    # 3. Master 2-Minute Film Player
    nodes.append({
        "id": "node-master-film-player",
        "type": "video",
        "title": "🎬 MASTER FILM: Neo-Tokyo Awakening (2:00 Full Movie)",
        "position": {"x": 960, "y": 80},
        "width": 720,
        "height": 440,
        "metadata": {
            "content": "/assets/cyber_ronin_2min_master.mp4",
            "status": "success",
            "mimeType": "video/mp4",
            "naturalWidth": 1280,
            "naturalHeight": 720
        }
    })
    
    connections.append({"from": "node-synopsis", "to": "node-kaelen-hero-card"})
    connections.append({"from": "node-kaelen-hero-card", "to": "node-master-film-player"})
    
    # 4. 12 Scene Media Nodes + Storyboard Notes (Grid 4 columns x 3 rows)
    col_width = 460
    row_height = 680
    cols = 4
    
    prev_scene_id = "node-kaelen-hero-card"
    
    for i, s in enumerate(SCENES):
        col = i % cols
        row = i // cols
        base_x = 60 + (col * col_width)
        base_y = 580 + (row * row_height)
        
        vid_node_id = f"video-{s['id']}"
        note_node_id = f"note-{s['id']}"
        vid_asset_name = f"cyber_ronin_{s['id']}.mp4"
        
        # Check if video file exists in web assets
        has_vid = os.path.exists(os.path.join(WEB_ASSETS, vid_asset_name))
        
        nodes.append({
            "id": vid_node_id,
            "type": "video" if has_vid else "config",
            "title": f"#{s['num']} {s['title']} ({s['timing']})",
            "position": {"x": base_x, "y": base_y},
            "width": 420,
            "height": 320,
            "metadata": {
                "content": f"/assets/{vid_asset_name}" if has_vid else "Generating...",
                "status": "success" if has_vid else "processing",
                "mimeType": "video/mp4",
                "naturalWidth": 1280,
                "naturalHeight": 720
            }
        })
        
        note_content = (
            f"⏱️ Timeline: {s['timing']} (10.0s)\n"
            f"🎭 Choreography: {s['story']}\n\n"
            f"📝 Generation Prompt:\n{s['prompt']}"
        )
        nodes.append({
            "id": note_node_id,
            "type": "text",
            "title": f"Storyboard #{s['num']}: Notes",
            "position": {"x": base_x, "y": base_y + 340},
            "width": 420,
            "height": 280,
            "metadata": {
                "content": note_content,
                "status": "success"
            }
        })
        
        # Connect previous scene to this scene
        connections.append({"from": prev_scene_id, "to": vid_node_id})
        connections.append({"from": vid_node_id, "to": note_node_id})
        prev_scene_id = vid_node_id
        
    # Connect last scene to master film player
    connections.append({"from": prev_scene_id, "to": "node-master-film-player"})
    
    project_data = {
        "id": PROJECT_ID,
        "name": PROJECT_NAME,
        "nodes": nodes,
        "connections": connections,
        "viewport": {"x": 100, "y": 60, "k": 0.55}
    }
    
    # Save project JSON
    with open(NATIVE_PROJECT_FILE, "w", encoding="utf-8") as f:
        json.dump(project_data, f, indent=2)
    print(f"Native Canvas Project created: {NATIVE_PROJECT_FILE} with {len(nodes)} nodes & {len(connections)} connections.")
    
    # Update install.json projects list
    if os.path.exists(INSTALL_CONFIG):
        with open(INSTALL_CONFIG, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        projects = cfg.get("projects", [])
        if not any(p.get("id") == PROJECT_ID for p in projects):
            projects.append({
                "id": PROJECT_ID,
                "name": PROJECT_NAME,
                "createdAt": "2026-11-13T13:15:00.000Z",
                "updatedAt": "2026-11-13T13:15:00.000Z"
            })
            cfg["projects"] = projects
            with open(INSTALL_CONFIG, "w", encoding="utf-8") as f:
                json.dump(cfg, f, indent=2)
            print(f"Updated {INSTALL_CONFIG} with project entry.")

if __name__ == "__main__":
    build_project()
