#!/usr/bin/env python3
"""
2-Minute Cinematic Movie Generator
Generates a complete 120-second cinematic story:
"Chronicles of the Cyber-Samurai: The Last Guardian of Neo-Kyoto"
Stitches 12 sequential 10-second scenes with camera motion, rain FX,
and synchronized cinematic soundtrack using FFmpeg.
"""

import os
import sys
import math
import wave
import struct
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FFMPEG = r"D:\MuseCanvas\tools\ffmpeg.exe"
OUTPUT_DIR = r"D:\MuseCanvasData\merges"
os.makedirs(OUTPUT_DIR, exist_ok=True)

FINAL_VIDEO = os.path.join(OUTPUT_DIR, "cyber_samurai_2min_story.mp4")
TEMP_DIR = os.path.join(OUTPUT_DIR, "temp_story_frames")
os.makedirs(TEMP_DIR, exist_ok=True)

WIDTH, HEIGHT = 1920, 1080
FPS = 30
SCENE_DURATION = 10 # 10s per scene * 12 scenes = 120s (2 minutes)
TOTAL_SCENES = 12

print("=== Starting 2-Minute Cinematic Movie Generation ===")

# 1. Synthesize 120-Second Cinematic Audio Soundtrack
AUDIO_PATH = os.path.join(OUTPUT_DIR, "cyber_soundtrack_2min.wav")

def generate_cinematic_soundtrack(duration_sec=120, sample_rate=44100):
    print(f"[Audio] Synthesizing {duration_sec}s cinematic orchestral soundscape...")
    num_samples = int(duration_sec * sample_rate)
    
    # Chord frequencies (D minor cinematic progression: D, F, G, A, Bb, C)
    chords = [
        [73.42, 110.0, 146.83, 220.0, 261.63], # Dm
        [65.41, 98.0, 130.81, 196.0, 246.94],  # C
        [58.27, 87.31, 116.54, 174.61, 233.08], # Bb
        [55.0, 82.41, 110.0, 164.81, 220.0],   # A
    ]
    
    with wave.open(AUDIO_PATH, "w") as wav:
        wav.setnchannels(2)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        
        frames = bytearray()
        for i in range(num_samples):
            t = i / sample_rate
            
            # Select chord based on 10s scene cycle
            chord_idx = (int(t / 10)) % len(chords)
            current_chord = chords[chord_idx]
            
            # 1. Ambient drone layers
            drone = 0.0
            for freq in current_chord:
                # Add gentle vibrato / detuning
                detune = math.sin(2 * math.pi * 0.2 * t) * 0.5
                drone += math.sin(2 * math.pi * (freq + detune) * t) * 0.08
                
            # 2. Deep sub-bass pulse (heartbeat effect)
            sub_pulse = math.sin(2 * math.pi * 36.71 * t) * (0.15 * (0.5 + 0.5 * math.sin(2 * math.pi * 0.8 * t)))
            
            # 3. High melodic glockenspiel / bell resonances (pentatonic melody)
            bell_note = current_chord[int((t * 0.6) % len(current_chord))] * 4
            bell_env = math.exp(-((t % 2.5) * 2.2))
            bell = math.sin(2 * math.pi * bell_note * t) * bell_env * 0.12
            
            # 4. Synthesized Rain & Wind Noise
            # Pseudo-random noise for atmospheric rain
            noise = ((i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF * 2.0 - 1.0
            rain = noise * 0.035 * (0.8 + 0.2 * math.sin(2 * math.pi * 0.1 * t))
            
            # Combined stereo mix
            sample_val = drone + sub_pulse + bell + rain
            
            # Master volume envelope (fade-in 3s, fade-out 4s)
            fade = 1.0
            if t < 3.0:
                fade = t / 3.0
            elif t > duration_sec - 4.0:
                fade = (duration_sec - t) / 4.0
            sample_val *= fade
            
            sample_val = max(-0.95, min(0.95, sample_val))
            val_int = int(sample_val * 32767)
            
            # Write 16-bit stereo frame (L, R)
            frames.extend(struct.pack("<hh", val_int, val_int))
            
        wav.writeframes(frames)
    print(f"[Audio] Soundtrack synthesized successfully -> {AUDIO_PATH}")

generate_cinematic_soundtrack(120)

# 2. Scene Specifications & Visual Definitions
SCENES = [
    {
        "num": 1,
        "title": "Act I — The Neon Drizzle",
        "desc": "Neo-Kyoto Skyline in Twilight Rain",
        "bg_top": (15, 12, 28),
        "bg_bot": (35, 18, 55),
        "accent": (236, 72, 153), # Neon Pink
        "element": "skyline"
    },
    {
        "num": 2,
        "title": "Act I — The Ledge Watcher",
        "desc": "The Cyber-Samurai Silhouette",
        "bg_top": (10, 15, 30),
        "bg_bot": (20, 35, 60),
        "accent": (56, 189, 248), # Sky Cyan
        "element": "samurai_silhouette"
    },
    {
        "num": 3,
        "title": "Act I — Awakening of Steel",
        "desc": "Plasma Katana Energy Surge",
        "bg_top": (5, 20, 25),
        "bg_bot": (10, 45, 50),
        "accent": (45, 212, 191), # Teal
        "element": "blade_glow"
    },
    {
        "num": 4,
        "title": "Act II — Descent to Lower Spires",
        "desc": "Steam Vents & Wet Stone Stairs",
        "bg_top": (25, 15, 20),
        "bg_bot": (50, 25, 30),
        "accent": (251, 146, 60), # Amber
        "element": "stairs"
    },
    {
        "num": 5,
        "title": "Act II — The Geisha Hologram",
        "desc": "AI Dancer in Floating Petals",
        "bg_top": (20, 10, 35),
        "bg_bot": (60, 20, 50),
        "accent": (244, 114, 182), # Rose
        "element": "dancer_motif"
    },
    {
        "num": 6,
        "title": "Act II — Shadow of the Ronin",
        "desc": "Adversary Emerges from Mist",
        "bg_top": (12, 12, 18),
        "bg_bot": (30, 25, 35),
        "accent": (239, 68, 68), # Crimson
        "element": "rival"
    },
    {
        "num": 7,
        "title": "Act III — Clash of Plasma",
        "desc": "Kinetic Sparks in the Downpour",
        "bg_top": (30, 10, 15),
        "bg_bot": (70, 30, 20),
        "accent": (250, 204, 21), # Spark Gold
        "element": "clash"
    },
    {
        "num": 8,
        "title": "Act III — The Phoenix Strike",
        "desc": "Arcing Radiant Wave of Energy",
        "bg_top": (35, 20, 10),
        "bg_bot": (80, 40, 15),
        "accent": (249, 115, 22), # Fire Orange
        "element": "phoenix_arc"
    },
    {
        "num": 9,
        "title": "Act IV — The Forgotten Torii",
        "desc": "Ancient Shrine Amidst Mega-Structures",
        "bg_top": (10, 15, 25),
        "bg_bot": (25, 35, 45),
        "accent": (225, 29, 72), # Vermilion
        "element": "torii_gate"
    },
    {
        "num": 10,
        "title": "Act IV — Constellation Dragon",
        "desc": "Celestial Hologram Lighting the Clouds",
        "bg_top": (15, 10, 35),
        "bg_bot": (45, 25, 75),
        "accent": (168, 85, 247), # Celestial Violet
        "element": "dragon"
    },
    {
        "num": 11,
        "title": "Act IV — Dawn Over Neo-Kyoto",
        "desc": "First Sunlight Piercing the Purple Sky",
        "bg_top": (40, 25, 45),
        "bg_bot": (90, 50, 60),
        "accent": (253, 186, 116), # Sunrise Peach
        "element": "sunrise"
    },
    {
        "num": 12,
        "title": "Epilogue — Peace Restored",
        "desc": "Katana Sheathed, The City Breathes",
        "bg_top": (20, 25, 40),
        "bg_bot": (40, 50, 70),
        "accent": (147, 197, 253), # Morning Blue
        "element": "sheath"
    }
]

# 3. Render High-Resolution Frame for Each Scene
scene_image_paths = []

for sc in SCENES:
    img = Image.new("RGBA", (WIDTH, HEIGHT), sc["bg_top"])
    draw = ImageDraw.Draw(img)
    
    # 1. Gradient Background
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r = int(sc["bg_top"][0] * (1 - ratio) + sc["bg_bot"][0] * ratio)
        g = int(sc["bg_top"][1] * (1 - ratio) + sc["bg_bot"][1] * ratio)
        b = int(sc["bg_top"][2] * (1 - ratio) + sc["bg_bot"][2] * ratio)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b, 255))
        
    # 2. Draw Architectural Silhouettes / Cityscape
    for bx in range(0, WIDTH, 80):
        b_h = 250 + (int(math.sin(bx * 0.05 + sc["num"]) * 180) % 350)
        draw.rectangle([bx, HEIGHT - b_h, bx + 70, HEIGHT], fill=(8, 8, 14, 240))
        # Holographic window dots
        for wy in range(HEIGHT - b_h + 30, HEIGHT - 40, 35):
            for wx in range(bx + 12, bx + 60, 20):
                if (wx + wy + sc["num"]) % 3 == 0:
                    draw.rectangle([wx, wy, wx + 6, wy + 10], fill=sc["accent"] + (180,))

    # 3. Distinct Scene Centerpieces
    el = sc["element"]
    if el in ["samurai_silhouette", "sheath", "blade_glow"]:
        # Draw Cyber-Samurai silhouette
        cx = WIDTH // 2
        cy = HEIGHT - 240
        # Shoulders & Cape
        draw.polygon([(cx - 70, cy + 180), (cx + 70, cy + 180), (cx + 40, cy), (cx - 40, cy)], fill=(12, 12, 20, 255))
        # Torso & armor plate
        draw.rectangle([cx - 30, cy - 60, cx + 30, cy + 60], fill=(18, 20, 30, 255))
        # Helm & glowing visor
        draw.ellipse([cx - 24, cy - 110, cx + 24, cy - 60], fill=(10, 10, 16, 255))
        draw.line([(cx - 16, cy - 82), (cx + 16, cy - 82)], fill=sc["accent"] + (255,), width=4)
        # Katana blade
        draw.line([(cx + 40, cy + 40), (cx + 140, cy - 160)], fill=sc["accent"] + (255,), width=6)
        draw.line([(cx + 40, cy + 40), (cx + 140, cy - 160)], fill=(255, 255, 255, 255), width=2)
        
    elif el == "torii_gate":
        # Grand Vermilion Torii Gate
        cx = WIDTH // 2
        # Columns
        draw.rectangle([cx - 220, 300, cx - 180, HEIGHT], fill=(185, 28, 28, 255))
        draw.rectangle([cx + 180, 300, cx + 220, HEIGHT], fill=(185, 28, 28, 255))
        # Top crossbeam (Kasagi)
        draw.polygon([(cx - 300, 280), (cx + 300, 280), (cx + 280, 340), (cx - 280, 340)], fill=(225, 29, 72, 255))
        # Tie beam (Nuki)
        draw.rectangle([cx - 250, 420, cx + 250, 460], fill=(185, 28, 28, 255))
        
    elif el == "clash":
        # Kinetic spark explosion in center
        cx, cy = WIDTH // 2, HEIGHT // 2
        for angle_deg in range(0, 360, 15):
            rad = math.radians(angle_deg)
            length = 80 + (angle_deg * 7 % 140)
            ex = cx + math.cos(rad) * length
            ey = cy + math.sin(rad) * length
            draw.line([(cx, cy), (ex, ey)], fill=sc["accent"] + (255,), width=4)
        draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(255, 255, 255, 255))
        
    elif el == "dancer_motif":
        # Floating cherry blossom petals & energy rings
        for p in range(40):
            px = (p * 53 + sc["num"] * 30) % WIDTH
            py = (p * 79) % (HEIGHT - 100)
            draw.ellipse([px, py, px + 12, py + 8], fill=sc["accent"] + (210,))

    # 4. Atmospheric Vignette Overlay
    draw.rectangle([0, 0, WIDTH, 70], fill=(0, 0, 0, 210))
    draw.rectangle([0, HEIGHT - 80, WIDTH, HEIGHT], fill=(0, 0, 0, 210))

    # 5. Cinematic Typography (Title, Act, Description)
    draw.text((60, 22), f"CHRONICLES OF THE CYBER-SAMURAI  •  {sc['title'].upper()}", fill=(240, 240, 245, 255))
    draw.text((WIDTH - 240, 22), f"SCENE {sc['num']:02d} / 12  [0:{sc['num']*10-10:02d}]", fill=sc["accent"] + (255,))
    draw.text((60, HEIGHT - 55), f"Scene Concept: {sc['desc']}", fill=(200, 205, 220, 255))
    draw.text((WIDTH - 280, HEIGHT - 55), "PRODUCED VIA OMNISTUDIO AI", fill=(130, 140, 160, 255))

    out_frame_path = os.path.join(TEMP_DIR, f"scene_{sc['num']:02d}.png")
    img.save(out_frame_path)
    scene_image_paths.append(out_frame_path)

print(f"[Visuals] Rendered {len(scene_image_paths)} high-resolution story scene plates.")

# 4. Generate 12 Cinematic Video Clips with Pan & Zoom (Ken Burns Effect)
scene_video_paths = []
concat_txt = os.path.join(TEMP_DIR, "concat_list.txt")

with open(concat_txt, "w") as cfile:
    for idx, sc_img in enumerate(scene_image_paths, 1):
        vid_clip = os.path.join(TEMP_DIR, f"clip_{idx:02d}.mp4")
        
        # Ken Burns zoom/pan filter
        # Alternating zoom-in and zoom-out
        if idx % 2 == 1:
            vf = "zoompan=z='min(zoom+0.0015,1.25)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1920x1080:fps=30"
        else:
            vf = "zoompan=z='if(lte(zoom,1.0),1.25,max(1.0,zoom-0.0015))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1920x1080:fps=30"
            
        cmd = [
            FFMPEG, "-y",
            "-loop", "1",
            "-i", sc_img,
            "-vf", vf,
            "-t", str(SCENE_DURATION),
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-preset", "ultrafast",
            vid_clip
        ]
        
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        scene_video_paths.append(vid_clip)
        cfile.write(f"file '{vid_clip.replace(os.sep, '/')}'\n")
        print(f"  ✓ Rendered Scene Clip {idx:02d}/12 (10s @ 1080p)")

# 5. Concatenate All 12 Clips and Merge with 120s Cinematic Audio
print("[Stitching] Concatenating 12 clips into full 120-second (2-minute) Master Film...")

cmd_stitch = [
    FFMPEG, "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", concat_txt,
    "-i", AUDIO_PATH,
    "-c:v", "libx264",
    "-crf", "18",
    "-preset", "fast",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-b:a", "192k",
    "-shortest",
    FINAL_VIDEO
]

res = subprocess.run(cmd_stitch, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
if res.returncode == 0:
    print(f"\n🎉 2-MINUTE MASTER MOVIE SUCCESSFULLY GENERATED!")
    print(f"File: {FINAL_VIDEO}")
    size_mb = os.path.getsize(FINAL_VIDEO) / (1024 * 1024)
    print(f"File Size: {size_mb:.2f} MB")
else:
    print("Error during stitching:", res.stderr.decode("utf-8", errors="ignore")[:300])
