"""
Anime Master Composer (Sakuga 2D Engine Integration):
=====================================================
Renders 60.0 seconds (1,800 frames @ 30 FPS) of true frame-by-frame 2D animation:
- Cloth & Cape Wave Displacement (Fluid Fabric Mesh Physics)
- 2D Running Stride Cycle with Squash, Stretch, Bobbing, and Foot Splashes
- Animated Crescent Sword Slash Arcs & Smear Frames (Kenzangeki Sakuga)
- Facial Animation: Eyelid Blinking and Mouth Lip-Sync Articulation
- Physics Particle Simulation (Water Droplets, Sparks, Mana Inward Vortex)
- Multiplexed with 17-channel Japanese dialogue, SFX, and Taiko Battle BGM!
"""

import os
import sys
import subprocess
import cv2
import numpy as np

from vfx_engine import AnimeVFX
from cinematics import apply_camera_transform, ease_in_out, ease_out_expo
from sakuga_2d_engine import Sakuga2DAnimator

STUDIO_DIR = r"d:\Desktop\2D illustration maker\anime_studio"
RAW_CUTS_DIR = os.path.join(STUDIO_DIR, r"assets\raw_cuts")
AUDIO_DIR = os.path.join(STUDIO_DIR, r"assets\audio")
OUTPUT_DIR = os.path.join(STUDIO_DIR, r"output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

WIDTH = 1280
HEIGHT = 720
FPS = 30

def load_image(filename):
    path = os.path.join(RAW_CUTS_DIR, filename)
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(f"Cannot load cut image: {path}")
    return img

def main():
    print("=" * 70)
    print("STARTING TRUE 2D FRAME-BY-FRAME SAKUGA ANIME COMPOSITION")
    print("1,800 FRAMES (60.0 SECONDS) @ 15 FPS UNIQUE ANIMATION ON TWOS")
    print("=" * 70)

    # 1. Load source keyframe illustrations
    print("Loading scene illustrations...")
    img_cut01 = load_image("cut_01.jpg")
    img_cut02 = load_image("cut_02.jpg")
    img_cut03 = load_image("cut_03.jpg")
    img_cut04 = load_image("cut_04.jpg")
    img_cut05 = load_image("cut_05.jpg")
    img_cut06 = load_image("cut_06.jpg")
    img_cut07 = load_image("cut_07.jpg")
    img_cut08 = load_image("cut_08.jpg")
    img_cut09 = load_image("cut_09.jpg")
    img_cut11 = load_image("cut_11.jpg")
    img_cut12 = load_image("cut_12.jpg")
    
    vfx = AnimeVFX(WIDTH, HEIGHT)
    sakuga = Sakuga2DAnimator(WIDTH, HEIGHT)
    
    temp_raw_video = os.path.join(OUTPUT_DIR, "raw_sakuga_video_60s.mp4")
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(temp_raw_video, fourcc, FPS, (WIDTH, HEIGHT))
    
    total_frames = 60 * FPS  # 1800 frames
    print(f"Rendering {total_frames} frames to {temp_raw_video}...")

    global_frame = 0

    # -------------------------------------------------------------
    # CUT 01: 00:00 - 00:05 (150 frames) -> Beatrix Sky Dive & Plunge
    # -------------------------------------------------------------
    print("Animating Cut 01: Sky Plunge & Hair Flutter...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        # 1. Cloth & Hair wave animation (hair whipped upwards by high speed fall)
        anim_img = sakuga.animate_cloth_and_hair(img_cut01, t, amp_x=16.0, amp_y=6.0, freq=0.03, speed=7.0, wind_dir=-1.0)
        # 2. Squash & Stretch adjusting descent angle
        stretch = 1.0 + 0.08 * np.sin(2 * np.pi * t * 2.0)
        anim_img = sakuga.apply_squash_and_stretch(anim_img, scale_x=1.0 / stretch, scale_y=stretch, anchor=(0.5, 0.5))
        # 3. Dynamic camera tracking
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.28,
                                       pan_start=(0.5, 0.35), pan_end=(0.5, 0.65),
                                       progress=prog, easing_fn=ease_in_out)
        # 4. Angled heavy rain & lightning
        frame = vfx.render_rain(frame, global_frame, intensity=1.2)
        flash = np.exp(-((f - 32) ** 2) / 8.0) * 0.7 if abs(f - 32) < 8 else 0.0
        frame = vfx.apply_lightning_flash(frame, flash)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 02: 00:05 - 00:10 (150 frames) -> Beatrix Sprint Cycle
    # -------------------------------------------------------------
    print("Animating Cut 02: Rooftop Sprint Cycle with Foot Splashes...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        # Sprint stride frequency: ~2.8 steps per second
        stride_phase = (t * 2.8) % 1.0
        
        # 1. Sprint cycle kinematics (lean, bob, squash, stretch)
        sprint_img = sakuga.animate_sprint_step(img_cut02, stride_phase)
        # 2. Cloth & ponytail billowing behind in wind
        sprint_img = sakuga.animate_cloth_and_hair(sprint_img, t, amp_x=12.0, amp_y=3.0, freq=0.04, speed=9.0, wind_dir=1.0)
        
        # 3. Camera horizontal tracking
        frame = apply_camera_transform(sprint_img, WIDTH, HEIGHT,
                                       zoom_start=1.1, zoom_end=1.2,
                                       pan_start=(0.4, 0.5), pan_end=(0.6, 0.5),
                                       progress=prog, easing_fn=ease_in_out)
        
        # 4. Footstep water splash bursts every half-stride (at contact)
        step_idx = int(t * 5.6)
        t_since_step = (t * 5.6 - step_idx) / 5.6
        boot_pos = (int(WIDTH * 0.45 + (stride_phase - 0.5) * 60), int(HEIGHT * 0.88))
        frame = sakuga.render_particle_burst(frame, boot_pos, t_since_step, count=35, color=(240, 245, 255), particle_type="water")
        
        frame = vfx.render_rain(frame, global_frame, intensity=1.3)
        frame = vfx.render_radial_speed_lines(frame, center=(int(WIDTH * 0.6), int(HEIGHT * 0.5)), intensity=0.45, num_lines=45)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 03: 00:10 - 00:15 (150 frames) -> Looming Silhouette & Skidding Halt
    # -------------------------------------------------------------
    print("Animating Cut 03: Looming Cloak Waves & Skidding...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        # 1. Shadow's cloaked silhouette billowing intensely
        anim_img = sakuga.animate_cloth_and_hair(img_cut03, t, amp_x=18.0, amp_y=5.0, freq=0.02, speed=4.5, wind_dir=-1.0)
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.18,
                                       pan_start=(0.5, 0.65), pan_end=(0.5, 0.4),
                                       progress=prog, easing_fn=ease_in_out)
        
        # Beatrix skidding halt spray in background during first 45 frames (t=0 to 1.5s)
        if f < 45:
            skid_t = f / 45.0
            skid_pos = (int(WIDTH * 0.72), int(HEIGHT * 0.55))
            frame = sakuga.render_particle_burst(frame, skid_pos, skid_t * 0.5, count=25, color=(200, 210, 230), particle_type="water")
            
        frame = vfx.render_rain(frame, global_frame, intensity=1.1)
        flash = np.exp(-((f - 60) ** 2) / 10.0) * 0.85 if abs(f - 60) < 10 else 0.0
        frame = vfx.apply_lightning_flash(frame, flash)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 04: 00:15 - 00:20 (150 frames) -> Lord Shadow Breathing, Blink & Lip-Sync
    # -------------------------------------------------------------
    print("Animating Cut 04: Shadow Breathing, Eyelid Blink & Lip-Sync...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        # 1. Torso breathing (slow rise and fall)
        breath = 1.0 + 0.025 * np.sin(2 * np.pi * t * 0.8)
        breath_img = sakuga.apply_squash_and_stretch(img_cut04, scale_x=1.0 / breath, scale_y=breath, anchor=(0.5, 0.95))
        # 2. Cloak collar flutter
        anim_img = sakuga.animate_cloth_and_hair(breath_img, t, amp_x=10.0, amp_y=3.0, freq=0.035, speed=4.0, wind_dir=1.0)
        
        # 3. Blink at frame 40 and frame 110 (lasts 4 frames)
        blink_val = 0.0
        for blink_f in [40, 110]:
            if 0 <= f - blink_f < 5:
                blink_val = np.sin((f - blink_f) / 5.0 * np.pi)
                
        # 4. Lip-Sync mouth movement while speaking Shadow Line 1 (t=16s to 19s -> f=30 to f=120)
        mouth_val = 0.0
        if 30 <= f <= 125:
            # Rhythmic speech cadence
            mouth_val = 0.5 + 0.5 * np.sin(2 * np.pi * (f - 30) / 10.0) * (0.8 + 0.2 * np.sin(f * 0.3))
            
        anim_img = sakuga.animate_face_features(anim_img, blink_val=blink_val, mouth_val=mouth_val,
                                                eye_pos=(0.5, 0.38), mouth_pos=(0.5, 0.49))
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.1, zoom_end=1.35,
                                       pan_start=(0.5, 0.45), pan_end=(0.5, 0.38),
                                       progress=prog, easing_fn=ease_in_out)
        
        frame = vfx.render_rain(frame, global_frame, intensity=0.8)
        pulse = 0.3 + 0.15 * np.sin(2 * np.pi * t * 1.5)
        frame = vfx.apply_purple_mana_glow(frame, pulse=pulse, center=(WIDTH // 2, int(HEIGHT * 0.4)))
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 05: 00:20 - 00:25 (150 frames) -> Heavy Boot Step with Water Splashes
    # -------------------------------------------------------------
    print("Animating Cut 05: Boot Steps & Splash Physics...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        anim_img = sakuga.animate_cloth_and_hair(img_cut05, t, amp_x=8.0, amp_y=2.5, freq=0.03, speed=3.5, wind_dir=1.0)
        
        # Boot steps occur at f=35 and f=95
        shake = 0
        step_pos = (int(WIDTH * 0.5), int(HEIGHT * 0.85))
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.2,
                                       pan_start=(0.45, 0.5), pan_end=(0.55, 0.55),
                                       progress=prog, easing_fn=ease_in_out)
        
        for step_f in [35, 95]:
            if 0 <= f - step_f < 20:
                t_splash = (f - step_f) / 30.0
                frame = sakuga.render_particle_burst(frame, step_pos, t_splash, count=45, color=(240, 245, 255), particle_type="water")
                frame = sakuga.render_particle_burst(frame, step_pos, t_splash, count=20, color=(255, 80, 220), particle_type="spark")
                if f - step_f < 6:
                    shake = int((6 - (f - step_f)) * 2)
                    
        frame = vfx.apply_camera_shake(frame, shake)
        frame = vfx.render_rain(frame, global_frame, intensity=1.1)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 06: 00:25 - 00:30 (150 frames) -> Cathedral Standoff in Storm
    # -------------------------------------------------------------
    print("Animating Cut 06: Cathedral Standoff & Crosswinds...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        anim_img = sakuga.animate_cloth_and_hair(img_cut06, t, amp_x=14.0, amp_y=4.0, freq=0.02, speed=5.5, wind_dir=1.0)
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.2, zoom_end=1.02,
                                       pan_start=(0.5, 0.5), pan_end=(0.5, 0.48),
                                       progress=prog, easing_fn=ease_in_out)
        
        frame = vfx.render_rain(frame, global_frame, intensity=1.2)
        flash = np.exp(-((f - 75) ** 2) / 12.0) * 0.7 if abs(f - 75) < 12 else 0.0
        frame = vfx.apply_lightning_flash(frame, flash)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 07: 00:30 - 00:35 (150 frames) -> Beatrix Facial Blink & Lip-Sync
    # -------------------------------------------------------------
    print("Animating Cut 07: Beatrix Hair Whip, Blink & Speech...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        # 1. Hair strands whipping across face
        anim_img = sakuga.animate_cloth_and_hair(img_cut07, t, amp_x=14.0, amp_y=4.0, freq=0.04, speed=6.0, wind_dir=-1.0)
        
        # 2. Eyelid blink at f=35 and f=100
        blink_val = 0.0
        for blink_f in [35, 100]:
            if 0 <= f - blink_f < 5:
                blink_val = np.sin((f - blink_f) / 5.0 * np.pi)
                
        # 3. Lip-sync when speaking Beatrix Line 2: "逃がしはしないわ…！" (f=45 to f=110)
        mouth_val = 0.0
        if 45 <= f <= 115:
            mouth_val = 0.6 + 0.4 * np.sin(2 * np.pi * (f - 45) / 8.0) * (0.8 + 0.2 * np.cos(f * 0.4))
            
        anim_img = sakuga.animate_face_features(anim_img, blink_val=blink_val, mouth_val=mouth_val,
                                                eye_pos=(0.5, 0.42), mouth_pos=(0.5, 0.58))
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.3,
                                       pan_start=(0.5, 0.5), pan_end=(0.5, 0.45),
                                       progress=prog, easing_fn=ease_in_out)
        
        frame = vfx.render_rain(frame, global_frame, intensity=1.0)
        flash = np.exp(-((f - 45) ** 2) / 6.0) * 0.9 if abs(f - 45) < 8 else 0.0
        frame = vfx.apply_lightning_flash(frame, flash)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 08: 00:35 - 00:40 (150 frames) -> Drawing Blade & Mana Arc
    # -------------------------------------------------------------
    print("Animating Cut 08: Drawing Jet-Black Slime Blade...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        anim_img = sakuga.animate_cloth_and_hair(img_cut08, t, amp_x=12.0, amp_y=3.5, freq=0.03, speed=4.5, wind_dir=1.0)
        
        # Lip-sync for Shadow Line 2: "戯れは…ここまでだ。" (f=60 to f=130)
        mouth_val = 0.0
        if 60 <= f <= 130:
            mouth_val = 0.45 + 0.45 * np.sin(2 * np.pi * (f - 60) / 11.0)
        anim_img = sakuga.animate_face_features(anim_img, blink_val=0.0, mouth_val=mouth_val,
                                                eye_pos=(0.5, 0.38), mouth_pos=(0.5, 0.49))
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.25,
                                       pan_start=(0.55, 0.5), pan_end=(0.48, 0.45),
                                       progress=prog, easing_fn=ease_in_out)
        
        # Blade drawn at f=15 to f=45: glowing purple mana arc ignites along the blade
        if f >= 15:
            draw_prog = min(1.0, (f - 15) / 25.0)
            frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.55), int(HEIGHT * 0.7)),
                                                  (int(WIDTH * 0.5), int(HEIGHT * 0.45)),
                                                  (int(WIDTH * 0.42), int(HEIGHT * 0.25)),
                                                  draw_prog, color=(255, 60, 220), thickness=6)
            
        frame = vfx.render_rain(frame, global_frame, intensity=0.9)
        pulse = 0.2 + 0.6 * prog + 0.1 * np.sin(f * 0.3)
        frame = vfx.apply_purple_mana_glow(frame, pulse=pulse, center=(int(WIDTH * 0.5), int(HEIGHT * 0.5)))
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 09: 00:40 - 00:45 (150 frames) -> Supersonic Lunge (Forward Thrust)
    # -------------------------------------------------------------
    print("Animating Cut 09: Supersonic Lunge with Sonic Shockwave Rings...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        # Body stretches along the lunge vector
        stretch = 1.0 + 0.18 * ease_out_expo(prog)
        anim_img = sakuga.apply_squash_and_stretch(img_cut09, scale_x=1.0 / stretch, scale_y=stretch, anchor=(0.5, 0.5))
        anim_img = sakuga.animate_cloth_and_hair(anim_img, t, amp_x=20.0, amp_y=5.0, freq=0.05, speed=12.0, wind_dir=1.0)
        
        # Battle cry mouth open
        anim_img = sakuga.animate_face_features(anim_img, blink_val=0.0, mouth_val=0.85, eye_pos=(0.5, 0.42), mouth_pos=(0.5, 0.56))
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.45,
                                       pan_start=(0.5, 0.5), pan_end=(0.5, 0.45),
                                       progress=prog, easing_fn=ease_out_expo)
        
        # Sword thrust blade glow
        frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.4), int(HEIGHT * 0.6)),
                                              (int(WIDTH * 0.48), int(HEIGHT * 0.48)),
                                              (int(WIDTH * 0.55), int(HEIGHT * 0.35)),
                                              min(1.0, prog * 1.5), color=(255, 255, 255), thickness=12)
        
        frame = vfx.render_rain(frame, global_frame, intensity=1.4)
        frame = vfx.render_radial_speed_lines(frame, center=(WIDTH // 2, int(HEIGHT * 0.45)), intensity=0.75 + 0.25 * prog, num_lines=85)
        shake = int(prog * 5)
        frame = vfx.apply_camera_shake(frame, shake)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 10: 00:45 - 00:49 (120 frames) -> SAKUGA SWORD CLASH & IMPACT FRAMES
    # -------------------------------------------------------------
    print("Animating Cut 10: Sakuga Sword Clash & Molten Sparks Burst...")
    base_clash = cv2.addWeighted(img_cut09, 0.4, img_cut11, 0.6, 0)
    clash_point = (WIDTH // 2, HEIGHT // 2)
    
    for f in range(120):
        t = f / 30.0
        prog = f / 120.0
        
        frame = apply_camera_transform(base_clash, WIDTH, HEIGHT,
                                       zoom_start=1.35, zoom_end=1.1,
                                       pan_start=(0.5, 0.5), pan_end=(0.5, 0.5),
                                       progress=prog, easing_fn=ease_out_expo)
        
        # Signature Japanese Anime Impact Frames (Koma-okuri Sakuga)
        if f in [0, 1, 3]:
            frame = vfx.render_impact_frame(frame, mode="invert_purple")
        elif f == 2:
            frame = vfx.render_impact_frame(frame, mode="invert_bw")
        else:
            decay = np.exp(-f / 15.0)
            
            # Massive shower of 70 molten sparks bursting radially from blade contact
            frame = sakuga.render_particle_burst(frame, clash_point, t, count=70, color=(255, 120, 240), particle_type="spark")
            # Radial slash arcs flying out
            if f < 25:
                frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.2), int(HEIGHT * 0.8)),
                                                      clash_point,
                                                      (int(WIDTH * 0.8), int(HEIGHT * 0.2)),
                                                      min(1.0, f / 12.0), color=(255, 255, 255), thickness=14)
                
            frame = vfx.apply_purple_mana_glow(frame, pulse=decay * 0.9, center=clash_point)
            frame = vfx.apply_lightning_flash(frame, decay * 0.7)
            if decay > 0.1:
                frame = vfx.render_radial_speed_lines(frame, center=clash_point, intensity=decay * 0.9, num_lines=100)
            shake = int(decay * 16)
            frame = vfx.apply_camera_shake(frame, shake)
            frame = vfx.render_rain(frame, global_frame, intensity=1.5)
            
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 11: 00:49 - 00:54 (150 frames) -> MULTI-STRIKE SWORD FLURRY
    # -------------------------------------------------------------
    print("Animating Cut 11: Real Animated Sword Flurry (Kenzangeki Choreography)...")
    for f in range(150):
        t = f / 30.0
        prog = f / 150.0
        
        anim_img = sakuga.animate_cloth_and_hair(img_cut11, t, amp_x=16.0, amp_y=4.5, freq=0.04, speed=8.0, wind_dir=1.0)
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.1, zoom_end=1.25,
                                       pan_start=(0.48, 0.52), pan_end=(0.52, 0.48),
                                       progress=prog, easing_fn=ease_in_out)
        
        # 4 distinct choreographed sword slashes sweeping across the frame:
        # Slash 1: f=0 to 35 -> Beatrix diagonal down-right slash (White/Silver)
        if 0 <= f < 35:
            slash_prog = (f - 0) / 25.0
            frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.15), int(HEIGHT * 0.2)),
                                                  (int(WIDTH * 0.5), int(HEIGHT * 0.45)),
                                                  (int(WIDTH * 0.85), int(HEIGHT * 0.8)),
                                                  slash_prog, color=(240, 245, 255), thickness=10)
        # Slash 2: f=35 to 70 -> Shadow counter-cleave up-left (Neon Purple)
        elif 35 <= f < 70:
            slash_prog = (f - 35) / 25.0
            frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.85), int(HEIGHT * 0.75)),
                                                  (int(WIDTH * 0.5), int(HEIGHT * 0.5)),
                                                  (int(WIDTH * 0.15), int(HEIGHT * 0.25)),
                                                  slash_prog, color=(255, 50, 220), thickness=12)
            # Spark burst at intersection
            frame = sakuga.render_particle_burst(frame, (WIDTH // 2, HEIGHT // 2), (f - 35) / 30.0, count=35, color=(255, 100, 240), particle_type="spark")
        # Slash 3: f=70 to 105 -> Horizontal cross slash
        elif 70 <= f < 105:
            slash_prog = (f - 70) / 25.0
            frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.1), int(HEIGHT * 0.45)),
                                                  (int(WIDTH * 0.5), int(HEIGHT * 0.52)),
                                                  (int(WIDTH * 0.9), int(HEIGHT * 0.48)),
                                                  slash_prog, color=(255, 255, 255), thickness=11)
        # Slash 4: f=105 to 150 -> Rapid twin cross slashes
        else:
            slash_prog = (f - 105) / 30.0
            frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.2), int(HEIGHT * 0.8)),
                                                  (int(WIDTH * 0.5), int(HEIGHT * 0.5)),
                                                  (int(WIDTH * 0.8), int(HEIGHT * 0.2)),
                                                  slash_prog, color=(255, 60, 220), thickness=12)
            frame = sakuga.render_sword_slash_arc(frame, (int(WIDTH * 0.2), int(HEIGHT * 0.2)),
                                                  (int(WIDTH * 0.5), int(HEIGHT * 0.5)),
                                                  (int(WIDTH * 0.8), int(HEIGHT * 0.8)),
                                                  slash_prog, color=(240, 245, 255), thickness=10)
            frame = sakuga.render_particle_burst(frame, (WIDTH // 2, HEIGHT // 2), (f - 105) / 30.0, count=50, color=(255, 150, 250), particle_type="spark")
            
        shake = int(np.random.choice([0, 2, 4, 1]))
        frame = vfx.apply_camera_shake(frame, shake)
        frame = vfx.render_rain(frame, global_frame, intensity=1.4)
        
        writer.write(frame)
        global_frame += 1

    # -------------------------------------------------------------
    # CUT 12: 00:54 - 01:00 (180 frames) -> I AM ATOMIC (MANA VORTEX & BLAST)
    # -------------------------------------------------------------
    print("Animating Cut 12: I Am Atomic Mana Vortex & Detonation...")
    sword_tip = (WIDTH // 2, int(HEIGHT * 0.35))
    
    for f in range(180):
        t = f / 30.0
        prog = f / 180.0
        
        anim_img = sakuga.animate_cloth_and_hair(img_cut12, t, amp_x=18.0, amp_y=5.0, freq=0.03, speed=5.0, wind_dir=1.0)
        
        # Lip-sync for "アイ・アム… アトミック…" (f=15 to f=80)
        mouth_val = 0.0
        if 15 <= f <= 80:
            mouth_val = 0.5 + 0.5 * np.sin(2 * np.pi * (f - 15) / 12.0)
        anim_img = sakuga.animate_face_features(anim_img, blink_val=0.0, mouth_val=mouth_val,
                                                eye_pos=(0.5, 0.4), mouth_pos=(0.5, 0.52))
        
        frame = apply_camera_transform(anim_img, WIDTH, HEIGHT,
                                       zoom_start=1.05, zoom_end=1.3,
                                       pan_start=(0.5, 0.65), pan_end=(0.5, 0.35),
                                       progress=prog, easing_fn=ease_in_out)
        
        if f < 90:
            # Phase 1: Swirling Mana Vortex converging into blade tip
            mana_t = f / 30.0
            frame = sakuga.render_mana_vortex(frame, sword_tip, mana_t, count=140)
            
            pulse = 0.4 + 0.5 * (f / 90.0) + 0.15 * np.sin(f * 0.4)
            frame = vfx.apply_purple_mana_glow(frame, pulse=pulse, center=sword_tip)
            frame = vfx.render_rain(frame, global_frame, intensity=1.2 * (1.0 - (f / 90.0) * 0.6))
        else:
            # Phase 2: ATOMIC DETONATION (Frame 90 to 180)
            det_f = f - 90
            det_prog = det_f / 90.0
            
            if det_f in [0, 1, 3]:
                frame = vfx.render_impact_frame(frame, mode="invert_purple")
            elif det_f == 2:
                frame = vfx.render_impact_frame(frame, mode="invert_bw")
            else:
                flash = max(0.0, 1.0 - det_prog * 1.4)
                frame = vfx.apply_lightning_flash(frame, flash)
                
                # Expanding spherical shockwave rings
                r_ring1 = int(det_prog * WIDTH * 1.2)
                r_ring2 = max(0, int((det_prog - 0.2) * WIDTH * 1.2))
                cv2.circle(frame, sword_tip, r_ring1, (255, 120, 240), 12)
                if r_ring2 > 0:
                    cv2.circle(frame, sword_tip, r_ring2, (255, 255, 255), 6)
                    
                pulse = max(0.0, 0.95 - det_prog * 0.7)
                frame = vfx.apply_purple_mana_glow(frame, pulse=pulse, center=(WIDTH // 2, HEIGHT // 2))
                frame = vfx.render_radial_speed_lines(frame, center=sword_tip, intensity=pulse, num_lines=120)
                shake = int((1.0 - det_prog) * 12)
                frame = vfx.apply_camera_shake(frame, shake)
                
            if f >= 160:
                fade = (180 - f) / 20.0
                frame = (frame.astype(np.float32) * fade).astype(np.uint8)
                
        writer.write(frame)
        global_frame += 1

    writer.release()
    print(f"\nVisual rendering complete! Total frames: {global_frame} ({global_frame / FPS:.2f} seconds).")

    # -------------------------------------------------------------
    # 2. AUDIO MULTIPLEXING WITH FFMPEG (17-Track Mix)
    # -------------------------------------------------------------
    print("\nMultiplexing Audio & Video with FFmpeg...")
    final_anime_video = os.path.join(OUTPUT_DIR, "anime_battle_60s_sakuga_final.mp4")
    
    bgm = os.path.join(AUDIO_DIR, "cinematic_bgm.wav")
    rain = os.path.join(AUDIO_DIR, "ambient_rain.wav")
    thunder = os.path.join(AUDIO_DIR, "thunder.wav")
    footstep = os.path.join(AUDIO_DIR, "footstep.wav")
    sword_sheathe = os.path.join(AUDIO_DIR, "sword_unsheathe.wav")
    sword_clash = os.path.join(AUDIO_DIR, "sword_clash.wav")
    mana_hum = os.path.join(AUDIO_DIR, "mana_hum.wav")
    atomic_boom = os.path.join(AUDIO_DIR, "atomic_explosion.wav")
    
    beatrix_01 = os.path.join(AUDIO_DIR, "beatrix_01.mp3")
    shadow_01 = os.path.join(AUDIO_DIR, "shadow_01.mp3")
    beatrix_02 = os.path.join(AUDIO_DIR, "beatrix_02.mp3")
    beatrix_03 = os.path.join(AUDIO_DIR, "beatrix_03.mp3")
    shadow_02 = os.path.join(AUDIO_DIR, "shadow_02.mp3")
    shadow_atomic = os.path.join(AUDIO_DIR, "shadow_atomic.mp3")

    filter_complex = (
        "[1:a]volume=0.6[a_bgm];"
        "[2:a]volume=0.35[a_rain];"
        "[3:a]adelay=1000|1000,volume=0.7[a_th1];"
        "[3:a]adelay=26000|26000,volume=0.7[a_th2];"
        "[4:a]adelay=21000|21000,volume=0.6[a_step1];"
        "[4:a]adelay=23000|23000,volume=0.6[a_step2];"
        "[5:a]adelay=35500|35500,volume=0.8[a_sheathe];"
        "[7:a]adelay=36000|36000,volume=0.5[a_mana1];"
        "[6:a]adelay=45000|45000,volume=1.0[a_clash];"
        "[7:a]adelay=52000|52000,volume=0.7[a_mana2];"
        "[8:a]adelay=57000|57000,volume=1.2[a_atomic];"
        "[9:a]adelay=11500|11500,volume=1.1[v_bea1];"
        "[10:a]adelay=16000|16000,volume=1.2[v_sha1];"
        "[11:a]adelay=31500|31500,volume=1.1[v_bea2];"
        "[12:a]adelay=37000|37000,volume=1.2[v_sha2];"
        "[13:a]adelay=41500|41500,volume=1.1[v_bea3];"
        "[14:a]adelay=54500|54500,volume=1.3[v_sha3];"
        "[a_bgm][a_rain][a_th1][a_th2][a_step1][a_step2][a_sheathe][a_mana1][a_clash][a_mana2][a_atomic][v_bea1][v_sha1][v_bea2][v_sha2][v_bea3][v_sha3]amix=inputs=17:duration=first:dropout_transition=2[aout]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", temp_raw_video,
        "-i", bgm,
        "-i", rain,
        "-i", thunder,
        "-i", footstep,
        "-i", sword_sheathe,
        "-i", sword_clash,
        "-i", mana_hum,
        "-i", atomic_boom,
        "-i", beatrix_01,
        "-i", shadow_01,
        "-i", beatrix_02,
        "-i", shadow_02,
        "-i", beatrix_03,
        "-i", shadow_atomic,
        "-filter_complex", filter_complex,
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "256k",
        "-t", "60",
        final_anime_video
    ]
    
    print("Executing FFmpeg encoding...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print("FFmpeg Error:", res.stderr)
        sys.exit(1)
        
    # Remove raw temporary video to preserve disk space
    if os.path.exists(temp_raw_video):
        os.remove(temp_raw_video)
        print("Temporary uncompressed video cleaned up successfully.")

    print("=" * 70)
    print("ANIME 2D SAKUGA MASTER VIDEO GENERATED SUCCESSFULLY!")
    print(f"Output: {final_anime_video}")
    print("=" * 70)

if __name__ == "__main__":
    main()
