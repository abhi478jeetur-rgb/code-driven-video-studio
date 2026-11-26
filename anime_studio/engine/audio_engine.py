"""
Audio Engine for Anime Battle Production
Generates:
1. Japanese voice lines via Edge-TTS (Nanami for Beatrix, Keita for Shadow)
2. Procedural SFX: Rain, thunder, footsteps, sword unsheathe, sword clashes, mana hum, atomic explosion
3. Cinematic battle BGM synthesis & mixing via FFmpeg
"""

import os
import asyncio
import numpy as np
from scipy.io import wavfile
import subprocess

AUDIO_DIR = r"d:\Desktop\2D illustration maker\anime_studio\assets\audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

SAMPLE_RATE = 44100

def synthesize_rain(duration_sec=60.0):
    """Generate stereo ambient rainfall with continuous filtering"""
    samples = int(SAMPLE_RATE * duration_sec)
    # Pink noise approximation
    white = np.random.randn(samples)
    # Simple IIR filter for pinkish rain noise
    b = [0.049922035, -0.095993537, 0.050612699, -0.004408786]
    a = [1, -2.494956002, 2.017265875, -0.522189400]
    # Use scipy lfilter or numpy cumsum
    from scipy.signal import butter, lfilter
    b, a = butter(2, [0.01, 0.4], btype='bandpass')
    rain = lfilter(b, a, white)
    # Modulation for gusting rain
    t = np.linspace(0, duration_sec, samples)
    mod = 0.8 + 0.2 * np.sin(2 * np.pi * 0.1 * t) + 0.1 * np.sin(2 * np.pi * 0.27 * t)
    rain = rain * mod
    rain = rain / (np.max(np.abs(rain)) + 1e-6) * 0.25
    
    # Stereo shift
    rain_left = rain
    rain_right = np.roll(rain, int(SAMPLE_RATE * 0.03))
    stereo = np.column_stack((rain_left, rain_right))
    stereo_int16 = (stereo * 32767).astype(np.int16)
    path = os.path.join(AUDIO_DIR, "ambient_rain.wav")
    wavfile.write(path, SAMPLE_RATE, stereo_int16)
    print(f"Generated {path}")
    return path

def synthesize_thunder(duration_sec=4.0):
    """Synthesize deep rolling thunder"""
    samples = int(SAMPLE_RATE * duration_sec)
    t = np.linspace(0, duration_sec, samples)
    noise = np.random.randn(samples)
    from scipy.signal import butter, lfilter
    b, a = butter(2, 0.005, btype='lowpass')
    rumble = lfilter(b, a, noise)
    envelope = np.exp(-1.2 * t) * (1 - np.exp(-10 * t))
    rumble = rumble * envelope
    # Add deep sine sub-bass
    sub = 0.4 * np.sin(2 * np.pi * (55 - 15 * t) * t) * envelope
    total = (rumble + sub)
    total = total / (np.max(np.abs(total)) + 1e-6) * 0.7
    stereo = np.column_stack((total, total))
    path = os.path.join(AUDIO_DIR, "thunder.wav")
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    return path

def synthesize_sword_unsheathe():
    """High pitch metallic shimmer"""
    duration = 1.2
    samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, samples)
    f0 = 2400 + 1200 * np.exp(-4 * t)
    phase = 2 * np.pi * np.cumsum(f0) / SAMPLE_RATE
    metal = np.sin(phase) + 0.5 * np.sin(2.1 * phase) + 0.3 * np.sin(3.4 * phase)
    # Add blade friction noise
    noise = np.random.randn(samples) * 0.4
    from scipy.signal import butter, lfilter
    b, a = butter(2, [0.08, 0.3], btype='bandpass')
    noise = lfilter(b, a, noise)
    env = np.exp(-3 * t) * (1 - np.exp(-20 * t))
    sig = (metal + noise) * env
    sig = sig / (np.max(np.abs(sig)) + 1e-6) * 0.8
    path = os.path.join(AUDIO_DIR, "sword_unsheathe.wav")
    stereo = np.column_stack((sig, sig))
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    return path

def synthesize_sword_clash():
    """Violent metallic impact with high ring and bass hit"""
    duration = 2.0
    samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, samples)
    # Initial sharp click/spark
    click = np.random.randn(samples) * np.exp(-60 * t)
    # Metallic ringing frequencies
    ring = (np.sin(2 * np.pi * 3200 * t) * np.exp(-5 * t) +
            0.8 * np.sin(2 * np.pi * 4850 * t) * np.exp(-7 * t) +
            0.5 * np.sin(2 * np.pi * 6100 * t) * np.exp(-12 * t))
    # Bass shockwave punch
    punch = np.sin(2 * np.pi * (140 - 80 * t) * t) * np.exp(-8 * t)
    total = (0.6 * click + 0.8 * ring + 0.9 * punch)
    total = total / (np.max(np.abs(total)) + 1e-6) * 0.9
    path = os.path.join(AUDIO_DIR, "sword_clash.wav")
    stereo = np.column_stack((total, total))
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    return path

def synthesize_mana_hum(duration=5.0):
    """Pulsating purple atomic energy hum with crackles"""
    samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, samples)
    # Sub drone with vibrato
    f_mod = 120 + 15 * np.sin(2 * np.pi * 5 * t)
    phase = 2 * np.pi * np.cumsum(f_mod) / SAMPLE_RATE
    drone = np.sin(phase) + 0.4 * np.sin(2 * phase) + 0.2 * np.sin(4 * phase)
    # Electric crackles
    crackles = np.where(np.random.rand(samples) > 0.997, np.random.randn(samples) * 0.8, 0)
    total = drone * 0.6 + crackles * 0.4
    total = total / (np.max(np.abs(total)) + 1e-6) * 0.75
    path = os.path.join(AUDIO_DIR, "mana_hum.wav")
    stereo = np.column_stack((total, total))
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    return path

def synthesize_atomic_explosion(duration=6.0):
    """Massive sub-bass drop followed by an earth-shattering atomic shockwave"""
    samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, samples)
    # Deep pitch drop: 180Hz down to 25Hz
    f_drop = 25 + 155 * np.exp(-1.5 * t)
    phase = 2 * np.pi * np.cumsum(f_drop) / SAMPLE_RATE
    sub = np.sin(phase) * np.exp(-0.4 * t)
    # Distortion wave
    sub = np.clip(sub * 2.5, -1.0, 1.0)
    # White noise shockwave blast
    noise = np.random.randn(samples) * np.exp(-0.8 * t) * (1 - np.exp(-40 * t))
    from scipy.signal import butter, lfilter
    b, a = butter(2, 0.08, btype='lowpass')
    noise = lfilter(b, a, noise) * 1.5
    total = (0.8 * sub + 0.8 * noise)
    total = total / (np.max(np.abs(total)) + 1e-6) * 0.95
    path = os.path.join(AUDIO_DIR, "atomic_explosion.wav")
    stereo = np.column_stack((total, total))
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    return path

def synthesize_footstep():
    """Wet stone tile boot step"""
    duration = 0.5
    samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, samples)
    thud = np.sin(2 * np.pi * (100 - 60 * t) * t) * np.exp(-25 * t)
    splash = np.random.randn(samples) * np.exp(-35 * t) * 0.3
    total = thud + splash
    total = total / (np.max(np.abs(total)) + 1e-6) * 0.6
    path = os.path.join(AUDIO_DIR, "footstep.wav")
    stereo = np.column_stack((total, total))
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    return path

def synthesize_cinematic_bgm(duration=60.0):
    """Synthesize dark cinematic anime battle soundtrack with driving rhythm and bassline"""
    samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, samples)
    bgm = np.zeros(samples)
    
    # 1. Dark Bass Drone (D Minor / Eb progression)
    # Progression: D (0-15s), Bb (15-30s), C (30-45s), D Climax (45-60s)
    f_roots = [73.42, 58.27, 65.41, 73.42]  # D2, Bb1, C2, D2
    for i, root in enumerate(f_roots):
        idx_start = int(i * 15 * SAMPLE_RATE)
        idx_end = int((i + 1) * 15 * SAMPLE_RATE)
        t_sub = t[idx_start:idx_end]
        # Sawtooth wave approximation with harmonics
        tone = (np.sin(2 * np.pi * root * t_sub) +
                0.5 * np.sin(2 * np.pi * 2 * root * t_sub) +
                0.3 * np.sin(2 * np.pi * 3 * root * t_sub))
        # Slow filter sweep (breathing synth)
        filt = 0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t_sub)
        bgm[idx_start:idx_end] += tone * filt * 0.3

    # 2. Driving War Drums / Taiko-style pulse (every 0.5 seconds / 120 BPM)
    beat_interval = int(SAMPLE_RATE * 0.5)
    for b in range(0, samples - beat_interval, beat_interval):
        # Kick / Taiko
        hit_len = min(int(SAMPLE_RATE * 0.4), samples - b)
        t_hit = np.linspace(0, 0.4, hit_len)
        f_kick = 90 * np.exp(-15 * t_hit) + 35
        phase_hit = 2 * np.pi * np.cumsum(f_kick) / SAMPLE_RATE
        kick = np.sin(phase_hit) * np.exp(-8 * t_hit) * 0.45
        bgm[b:b + hit_len] += kick

    # 3. Climax intensity boost from 40s to 60s
    climax_start = int(40 * SAMPLE_RATE)
    t_climax = t[climax_start:]
    # High arpeggio / violin tension
    lead = 0.2 * np.sin(2 * np.pi * 587.33 * t_climax) * (1 + 0.3 * np.sin(2 * np.pi * 8 * t_climax))
    bgm[climax_start:] += lead

    # Normalization
    bgm = bgm / (np.max(np.abs(bgm)) + 1e-6) * 0.65
    path = os.path.join(AUDIO_DIR, "cinematic_bgm.wav")
    stereo = np.column_stack((bgm, bgm))
    wavfile.write(path, SAMPLE_RATE, (stereo * 32767).astype(np.int16))
    print(f"Generated {path}")
    return path

async def generate_voice_lines():
    """Generate Japanese anime dialogue lines using Edge-TTS"""
    import edge_tts
    
    lines = [
        # (filename, voice, rate, pitch, text)
        ("beatrix_01.mp3", "ja-JP-NanamiNeural", "+5%", "+0Hz", "何者なの…？ その圧倒的な魔力は…一体誰なの！？"),
        ("shadow_01.mp3", "ja-JP-KeitaNeural", "-10%", "-8Hz", "我が名はシャドウ。陰に潜み、陰を狩る者。"),
        ("beatrix_02.mp3", "ja-JP-NanamiNeural", "+15%", "+2Hz", "逃がしはしないわ…！"),
        ("beatrix_03.mp3", "ja-JP-NanamiNeural", "+20%", "+5Hz", "はあああっ！"),
        ("shadow_02.mp3", "ja-JP-KeitaNeural", "-15%", "-10Hz", "戯れは…ここまでだ。"),
        ("shadow_atomic.mp3", "ja-JP-KeitaNeural", "-25%", "-12Hz", "アイ・アム… アトミック…")
    ]
    
    for filename, voice, rate, pitch, text in lines:
        out_path = os.path.join(AUDIO_DIR, filename)
        communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
        await communicate.save(out_path)
        print(f"Generated voice: {out_path} -> {text}")

def main():
    print("Generating all anime SFX and BGM...")
    synthesize_rain(60.0)
    synthesize_thunder(4.0)
    synthesize_sword_unsheathe()
    synthesize_sword_clash()
    synthesize_mana_hum(5.0)
    synthesize_atomic_explosion(6.0)
    synthesize_footstep()
    synthesize_cinematic_bgm(60.0)
    
    print("Generating Japanese Voice Lines...")
    asyncio.run(generate_voice_lines())
    print("All Audio Generation Finished!")

if __name__ == "__main__":
    main()
